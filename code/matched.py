"""Classical and quantum predictions for tungsten and germanium under the SAME conditions: the field as a function of the distance from the row of atoms,
electrons spread evenly over it, the detection threshold, the thickness, the unaligned crystal as reference.

Added after the review of the paper: before, the classical value was the quantum one divided by G at a single chi, which is no prediction for a spread of fields.
Inputs: data/crystal_inputs.json, "axial" (from the papers of Baier and Katkov, and of NA63). Nothing is adjusted. Emission as in a constant field at every point.
  quantum           spectrum of Baier and Katkov, energy lost along the path
  quantum, no loss  the same at constant electron energy (this is what NA63 calculate for germanium)
  classical, no loss    approximation (1): classical spectrum at constant electron energy
  classical             approximation (2): classical spectrum, electron slowed by the classical power (Landau-Lifshitz)
"full" counts all photons above the threshold. "to E" leaves out photons above the beam energy, which the classical spectrum contains and no electron can emit: the milder version for the classical formula.
All values are enhancements: radiated energy above threshold, over thickness, times radiation length over beam energy.
Writes results/matched.json.   Usage: python code/matched.py     (6 s with 9 processes)
"""
import json, math
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy import constants as C
from scipy.special import kv

ROOT = Path(__file__).resolve().parents[1]
AL, MC2 = C.fine_structure, C.m_e * C.c**2 / C.e * 1e-9          # GeV
LC = C.hbar / (C.m_e * C.c)                                      # m
XI = np.geomspace(1e-8, 80, 8000)
_y = kv(5 / 3, XI) * XI
_c = np.concatenate([[0], np.cumsum((_y[1:] + _y[:-1]) / 2 * np.diff(np.log(XI)))])
INT53, K23 = _c[-1] - _c, kv(2 / 3, XI)                          # integral of K_5/3 from xi to infinity; K_2/3
LX = np.log(XI)


def G(x):
    return (1 + 4.8 * (1 + x) * np.log(1 + 1.7 * x) + 2.44 * x * x) ** (-2 / 3)


def spectrum(E, chi, y, quantum):
    """Energy per length and per photon energy (1/m), y = photon over electron energy. Integrates to (2/3)(alpha/LC) m c^2 chi^2 [G]."""
    u = y / (1 - y) if quantum else y
    xi = np.clip(2 * u / (3 * chi), XI[0], None)
    lx = np.log(np.minimum(xi, XI[-1]))
    b = np.where(xi < XI[-1], np.interp(lx, LX, INT53), 0)
    if quantum:
        b = b + np.where(xi < XI[-1], y * y / (1 - y) * np.interp(lx, LX, K23), 0)
    return AL / LC / (math.sqrt(3) * math.pi) * y * b * MC2 / E


def field(p, E, n=900):
    """chi over the distance from the axis, and the share of electrons there."""
    x = np.linspace(0, 1, n + 1) ** 2 * p["x0"]
    x[0] = 1e-9
    w = np.gradient(x) / p["x0"]
    w[0] /= 2; w[-1] /= 2
    cs = E / p["eps_s_GeV"] if "eps_s_GeV" in p else p["V0_eV"] * E * 1e9 * C.hbar * C.c / C.e / (p["a_s_A"] * 1e-10 * (MC2 * 1e9) ** 3)
    return w / w.sum(), cs, 2 * cs * np.sqrt(x) / ((x + p["eta"]) * (x + p["eta"] + 1))


def power(p, E, quantum):
    """Mean energy lost per metre (GeV/m), all photons."""
    w, _, c = field(p, E)
    return 2 / 3 * AL / LC * MC2 * np.sum(w * c * c * (G(c) if quantum else 1))


def seen(p, E, thr, top, quantum, n=260):
    """Energy per metre in photons between thr and top (GeV)."""
    w, _, c = field(p, E)
    hi = min(top, E * (1 - 1e-9)) if quantum else top
    if hi <= thr:
        return 0.0
    om = np.geomspace(max(thr, 1e-5 * E), hi, n)
    if quantum:                                                  # finer towards the upper end
        om = np.unique(np.concatenate([om, np.linspace(om[0], hi, n)]))
    s = np.array([np.sum(w * spectrum(E, c, o / E, quantum)) for o in om])
    return float(np.trapezoid(s * om, np.log(om)))


def path(p, E, quantum, n=4000):
    """Electron energy along the crystal; every electron sees the mean loss, as in Baier and Katkov."""
    X0, ds = p["X0_mm"] * 1e-3, p["thickness_mm"] * 1e-3 / n
    grid = np.geomspace(E * 1e-3, E, 400)                        # rate of loss, GeV per metre
    tab = np.array([power(p, e, quantum) + p["incoherent"] * e / X0 for e in grid])
    rate = lambda e: np.interp(e, grid, tab)
    e = E
    for _ in range(n):
        e -= ds * rate(e - ds / 2 * rate(e))
    return e, rate


def enhancement(p, E, thr, quantum, loss, top, n=40):
    X0, L = p["X0_mm"] * 1e-3, p["thickness_mm"] * 1e-3
    lim = E if top == "to E" else 60 * E
    bg = lambda e: p["incoherent"] * e / X0 * max(0, 1 - thr / e)      # ordinary bremsstrahlung in the aligned crystal, as a share of that in the unaligned one
    photons = lambda e: seen(p, e, thr, lim, quantum) + bg(e)
    if not loss:
        return photons(E) * X0 / E
    end, rate = path(p, E, quantum)
    if thr == 0 and top == "full":
        return (E - end) / L * X0 / E
    e = np.geomspace(end, E, n)                                  # energy seen = integral over the energy lost of (seen/lost)
    return float(np.trapezoid([photons(v) / rate(v) for v in e], e)) / L * X0 / E


def fixed_distance(p, E, quantum, n=4000):
    """All photons, but every electron keeps its distance from the axis (the other extreme to 'every electron sees the mean')."""
    w, _, c = field(p, E)
    e, ds = np.full(len(c), float(E)), p["thickness_mm"] * 1e-3 / n
    for _ in range(n):                                           # implicit step, stable where the loss is steep
        k = 2 / 3 * AL / LC * MC2 * (c / E) ** 2 * e * (G(c * e / E) if quantum else 1) + p["incoherent"] / (p["X0_mm"] * 1e-3)
        e = e / (1 + k * ds)
    return float(np.sum(w * (1 - e / E))) * p["X0_mm"] / p["thickness_mm"]


def chi_along_path(p, E, n=60):
    """Mean chi weighted with the radiated power, averaged over the energies the electron has inside the crystal (weight: energy lost in the field)."""
    end, rate = path(p, E, True)
    e = np.linspace(end, E, n)
    P, X = [], []
    for v in e:
        w, _, c = field(p, v)
        q = w * c * c * G(c)
        P.append(power(p, v, True) / rate(v)); X.append(np.sum(q * c) / q.sum())
    return float(np.trapezoid(np.array(P) * X, e) / np.trapezoid(P, e))


def row(task):
    key, p, E, thr, printed = task
    w, cs, c = field(p, E)
    P = w * c * c * G(c)
    r = {"id": f"{key}_{E}GeV", "E_GeV": E, "threshold_GeV": thr, "chi_s": cs, "chi_highest": float(c.max()), "chi_mean_unweighted": float(np.sum(w * c)),
         "chi_mean_power_weighted": float(np.sum(P * c) / P.sum()), "chi_mean_power_weighted_along_path": chi_along_path(p, E), "G_effective": float(P.sum() / np.sum(w * c * c)), "largest_possible": p["X0_mm"] / p["thickness_mm"], "printed_quantum": printed}
    r["quantum"] = enhancement(p, E, thr, True, True, "full")
    r["quantum, no loss"] = enhancement(p, E, thr, True, False, "full")
    for top in ("to E", "full"):
        r["classical, no loss, " + top] = enhancement(p, E, thr, False, False, top)
        r["classical, " + top] = enhancement(p, E, thr, False, True, top)
    if thr == 0:
        r["fixed distance"] = {"quantum": fixed_distance(p, E, True), "classical": fixed_distance(p, E, False)}
    r["same as printed"] = "quantum" if p["printed_includes_loss"] else "quantum, no loss"
    r["own_over_printed"] = r[r["same as printed"]] / printed
    return {k: float(v) if isinstance(v, np.floating) else v for k, v in r.items()}


def main():
    inp = json.loads((ROOT / "data/crystal_inputs.json").read_text())["axial"]
    rd = json.loads((ROOT / "results/figure_readings.json").read_text())
    tasks = []
    for key, p in inp.items():
        if isinstance(p, dict):
            printed = {round(r["x"]): r["theory"] for r in next(q for q in rd[p["figure"]]["readings"] if q["panel"] == p["panel"])["rows"]}
            tasks += [(key, p, E, thr, printed[E]) for E, thr in zip(p["E_GeV"], p["threshold_GeV"])]
    with ProcessPoolExecutor(9) as ex:
        out = list(ex.map(row, tasks))
    for r in out:
        print(r["id"], {k: round(v, 3) for k, v in r.items() if isinstance(v, float)}, r.get("fixed distance", ""))
    # test of the spectra: the integral over all photons against the closed formulas
    chk = []
    for x in (.01, .1, 1., 5.):
        y = np.unique(np.concatenate([np.geomspace(1e-7, .5, 20001), 1 - np.geomspace(1e-9, .5, 20001)]))
        z = np.geomspace(1e-7, 60 * 1.5 * x, 40001)
        n = 2 / 3 * AL / LC * MC2 * x * x
        q, k = (float(np.trapezoid(spectrum(100., np.full_like(v, x), v, f) * 100, v)) / n for v, f in ((y, True), (z, False)))
        chk.append({"chi": x, "quantum_over_classical_power": q, "fit_formula": float(G(x)), "classical_over_Larmor": k})
    print(chk)
    (ROOT / "results/matched.json").write_text(json.dumps({"rows": out, "spectrum_check": chk}, indent=1) + "\n")


if __name__ == "__main__":
    main()
