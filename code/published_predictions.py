"""Published predictions recomputed with our own code (besides code/crystal_loss.py), and the
ranges of use of the approximations.

1. Energy lost by a beam in the field of the opposing bunch (hep-ex/0012055, Table 2, five designs
   simulated by the authors with GUINEA-PIG): here classical power times G in the field of a rigid
   Gaussian bunch (Bassetti and Erskine), weighted with the luminosity, WITHOUT the pinch.
2. Energy lost by an electron in a laser pulse (arXiv:1709.01861, eq. 1 and p. 10): step by step
   through the pulse, with the Landau-Lifshitz force, with and without G.
3. chi of the ranges of use, against the printed values.
Writes results/published_predictions.json and results/ranges_of_use.json.   Usage: python code/published_predictions.py
"""
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy import constants as C
from scipy.special import wofz

from coordinates import g_task

ROOT = Path(__file__).resolve().parents[1]
MC2 = C.m_e * C.c**2 / C.e                    # eV
AL = C.fine_structure
LC = C.hbar / (C.m_e * C.c)
RE = AL * LC


def G(x):
    return (1 + 4.8 * (1 + x) * np.log(1 + 1.7 * x) + 2.44 * x * x) ** (-2 / 3)


def bunch_field(x, y, sx, sy):
    """|field| of a Gaussian line charge, in units of (line density * e / m c^2 ... r_e): 2/r far outside."""
    if abs(sx / sy - 1) < 1e-3:
        r2 = x**2 + y**2
        return 2 * (1 - np.exp(-r2 / (2 * sx**2))) / np.sqrt(np.maximum(r2, 1e-60))
    s = np.sqrt(2 * (sx**2 - sy**2))
    a, b = np.abs(x), np.abs(y)
    w = wofz((a + 1j * b) / s) - np.exp(-a**2 / (2 * sx**2) - b**2 / (2 * sy**2)) * wofz((a * sy / sx + 1j * b * sx / sy) / s)
    return 2 * np.sqrt(np.pi) / s * np.abs(w)


def beam_loss(E_GeV, N, ex, ey, bx, by, sz):
    """Mean loss (MeV) weighted with the density of both bunches; also over the whole bunch; mean chi."""
    g = E_GeV * 1e9 / MC2
    sx, sy = np.sqrt(ex * bx / g), np.sqrt(ey * by / g)
    u = np.linspace(-6, 6, 241)
    X, Y = np.meshgrid(u * sx, u * sy, indexing="ij")
    f = bunch_field(X, Y, sx, sy)
    wb = np.exp(-(X / sx)**2 / 2 - (Y / sy)**2 / 2)
    z = np.linspace(-5, 5, 201) * sz                      # position inside the opposing bunch; path = z/2
    lam = N / (np.sqrt(2 * np.pi) * sz) * np.exp(-z**2 / (2 * sz**2))
    k = 2 * RE * f[..., None] * lam                       # force / m c^2, 1/m; 2: electric plus magnetic
    chi = g * LC * k
    p = 2 / 3 * RE * g**2 * k**2 * G(chi) * MC2 / 1e6     # MeV per metre
    loss = p.sum(-1) * (z[1] - z[0]) / 2
    # Luminosity weight, loss of the collision energy: two beams, each having passed half of the opposing
    # bunch on average when a collision happens; together the loss of one particle in one full passage.
    return {"lum_weighted_MeV": float((loss * wb**2).sum() / (wb**2).sum()),
            "whole_bunch_MeV": float((loss * wb).sum() / wb.sum()),
            "disruption_x_y": [float(2 * N * RE * sz / (g * s * (sx + sy))) for s in (sx, sy)],
            "chi_max": float(chi.max())}


def pulse(gamma, a0, fwhm_fs, omega, quantum):
    """Head-on plane wave, field a0 exp(-phi^2/s^2) cos(phi), s = omega t/sqrt(2 ln 2); Landau-Lifshitz."""
    s = omega * fwhm_fs * 1e-15 / np.sqrt(2 * np.log(2))
    phi = np.linspace(-4 * s, 4 * s, 200001)
    e = a0 * np.exp(-phi**2 / s**2) * np.cos(phi)
    h = phi[1] - phi[0]
    b = C.hbar * omega / (C.m_e * C.c**2)
    g, top = float(gamma), 0.0
    e2 = np.abs(e) * 2 * b
    for q in e2:                                          # chi = 2 gamma a b; dgamma/dt = -(2/3) alpha chi^2 mc^2/hbar
        chi = g * q
        top = max(top, chi)
        d = AL * 2 / 3 * chi * chi / b * h / 2
        g -= d * (G(chi) if quantum else 1)
    return 1 - g / gamma, top


def main():
    sl = {"SLC": (45.6, 4e10, 6000e-8, 1200e-8, 3.6e-3, 3.7e-3, 920e-6, 49),
          "NLC-90": (45.6, 1e10, 400e-8, 6e-8, 10e-3, 0.10e-3, 125e-6, 125),
          "NLC-90 (low)": (45.6, 1e10, 400e-8, 6e-8, 90e-3, 0.10e-3, 125e-6, 18),
          "TESLA-90": (45.6, 2e10, 1000e-8, 3e-8, 15e-3, 0.4e-3, 400e-6, 44),
          "TESLA-90 (low)": (45.6, 2e10, 1000e-8, 3e-8, 135e-3, 0.4e-3, 400e-6, 1)}
    out = {"beam_beam": {"source": "slc_zfactory, Table 2", "rows": {k: dict(beam_loss(*v[:-1]), printed_MeV=v[-1]) for k, v in sl.items()}}}
    w = 2.4e15
    las = {"source": "poder2018, eq. 1 and p. 10: gamma 4000, a0 10, 42 fs, 'about 40%'"}
    t0 = 2 * RE / (3 * C.c)
    q = np.sqrt(np.pi / np.log(2)) * t0 * 42e-15 * w**2 * 4000 * 100 / 2
    las["their_formula"] = q / (1 + q)
    for g in (4000, 1.2e9 / MC2):
        for name, quant in (("LL", False), ("LL_with_G", True)):
            l, top = pulse(g, 10, 42, w, quant)
            las[f"gamma_{g:.0f}_{name}"] = {"loss": float(l), "chi_peak": float(top)}
    las["peak_after_GeV"] = {n: 1.2 * (1 - las[f"gamma_{1.2e9 / MC2:.0f}_{n}"]["loss"]) for n in ("LL", "LL_with_G")}
    las["peak_after_printed_GeV"] = {"LL": 0.78, "LL_with_G": 0.90, "measured": 0.96}
    out["laser"] = las
    (ROOT / "results" / "published_predictions.json").write_text(json.dumps(out, indent=1) + "\n")

    U = json.loads((ROOT / "data" / "uses.json").read_text())
    table = {e["id"]: e for e in json.loads((ROOT / "results" / "measurements.json").read_text())["entries"]}
    res = []
    for d in U["beam_beam"]["designs"]:
        r = {"use": "colliding beams", "formula": "quantum", "name": d["name"], "built": d.get("built", False), "chi_printed": d["printed"],
             "chi_max_printed": d.get("printed_max"), "source": d["source"]}
        if "N" in d:
            r["chi_computed"] = 5 / 6 * d["N"] * RE**2 * d["E_GeV"] * 1e9 / MC2 / (AL * d["sz"] * (d["sx"] + d["sy"]))
        res.append(r)
    f = U["beam_beam"]["fccee_photon"]
    res.append({"use": "colliding beams", "formula": "quantum", "name": "FCC-ee 365", "built": False, "source": f["source"],
                "chi_computed": f["mean_photon_MeV"] * 1e6 / (8 / (15 * np.sqrt(3)) * 1.5 * f["E_GeV"] * 1e9)})
    for d in U["rings"]["designs"]:
        g = d["E_GeV"] * 1e9 / MC2
        res.append({"use": "storage rings", "formula": "classical", "name": d["name"], "built": False, "source": d["source"],
                    "chi_computed": g**2 * LC / d["rho_m"], "loss_computed_GeV": 4 * np.pi / 3 * RE * MC2 * g**4 / d["rho_m"] / 1e9,
                    "loss_printed_GeV": d["loss_GeV"]})
    for i in U["rings"]["from_table"]:
        res.append({"use": "proton rings" if table[i]["particle"] == "proton" else "storage rings", "formula": "classical", "name": table[i]["place"], "built": True, "source": table[i]["source"], "chi_computed": table[i]["chi"]})
    p = U["pulsars"]
    for s in p["limit"]["stars"]:
        x = 2 * np.pi * p["limit"]["R_m"] / (C.c * s["P_s"]) * s["B_T"] * C.c * C.e * LC / (C.m_e * C.c**2)
        c = np.sqrt(1.5 * x / AL)
        res.append({"use": "pulsars", "formula": "classical", "name": s["name"] + ", radiation balances the surface field", "built": True,
                    "chi_computed": c, "source": "pulsar_petri2019 eqs. 25, 27; pulsar_validity2022 Table 1"})
    q = p["polar_cap"]
    c = q["gamma"]**2 * LC / q["rho_m"]
    res.append({"use": "pulsars", "formula": "classical", "name": "polar cap, primary particles", "built": True, "chi_computed": c, "source": q["source"]})
    c = p["cascade_pairs"]["chi"]
    res.append({"use": "pulsars", "formula": "classical and quantum", "name": "polar cap, pairs of the cascade", "built": True, "chi_computed": c, "source": p["cascade_pairs"]["source"]})
    star = [r for r in res if r["use"] == "pulsars"]           # the integral itself, not the fit formula: they differ by up to 1%
    with ProcessPoolExecutor(5) as ex:
        for r, g in zip(star, ex.map(g_task, [str(r["chi_computed"]) for r in star])):
            r["G_there"] = g
    (ROOT / "results" / "ranges_of_use.json").write_text(json.dumps({"ranges": res, "scattering": U["scattering"]}, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    for r in res:
        print(r["use"], "|", r["name"], "|", *(f"{k}={r[k]:.3g}" for k in ("chi_printed", "chi_computed", "loss_printed_GeV", "loss_computed_GeV", "G_there") if r.get(k) is not None))


if __name__ == "__main__":
    main()
