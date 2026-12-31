"""Energy lost by electrons and positrons in aligned crystals, own calculation, against the values
printed by NA63 (arXiv:2008.10411, Table II). Inputs: data/crystal_inputs.json.

Classical paths in the thermally averaged Doyle-Turner potential of planes (positrons, Si (110)) or
strings (electrons, diamond <100>), with the radiation force of the Landau-Lifshitz equation:
    dgamma/ds = -(2/3) r_e (F/mc^2)^2 gamma^2 [ x G(chi) ],   the direction of motion is unchanged by it.
Scattering at single nuclei and electrons follows eqs. 11 to 13 and 29 of the paper, halved as there.
The electron density follows from the potential by Poisson's equation.
Force models: none = Lorentz force only, energy radiated at constant gamma ("no back-reaction");
LL; LLG = with quantum factor G (fit formula).
Writes results/crystal_loss.json.   Usage: python code/crystal_loss.py      (about 1 min, 10 processes)
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy import constants as C

ROOT = Path(__file__).resolve().parents[1]
INP = json.loads((ROOT / "data" / "crystal_inputs.json").read_text())
MC2 = C.m_e * C.c**2 / C.e                     # eV
ALPHA = C.fine_structure
RE = ALPHA * C.hbar / (C.m_e * C.c) * 1e10     # classical electron radius, angstrom
LC = C.hbar / (C.m_e * C.c) * 1e10             # reduced Compton wavelength, angstrom
E2 = RE * MC2                                  # e^2, eV angstrom
A0 = RE / ALPHA**2                             # Bohr radius, angstrom


def G(x):
    return (1 + 4.8 * (1 + x) * np.log(1 + 1.7 * x) + 2.44 * x * x) ** (-2 / 3)


def tables(kind, n):
    """Force on a positron (eV/angstrom, over mc^2) and densities of nuclei and electrons on one cell."""
    dt, cr = INP["doyle_turner"][kind], INP["crystals"][kind]
    a, rho2 = np.array(dt["a"]), 2 * cr["u1_A"]**2
    c = np.array(dt["b"]) / (4 * np.pi**2) + rho2
    Z = dt["Z"]
    if kind == "Si":
        L = cr["plane_spacing_A"]
        dens = 8 / (L * 2 * np.sqrt(2))**3
        x = np.arange(n) * L / n
        U, F, N = np.zeros(n), np.zeros(n), np.zeros(n)
        lap = np.zeros(n)
        for k in range(-6, 8):
            d = x - k * L
            for ai, ci in zip(a, c):
                u = 2 * np.sqrt(np.pi) * A0**2 * dens * L * (E2 / A0) * ai / np.sqrt(ci) * np.exp(-d**2 / ci)
                U += u; F += u * 2 * d / ci; lap += u * (4 * d**2 / ci**2 - 2 / ci)
            N += dens * L / np.sqrt(np.pi * rho2) * np.exp(-d**2 / rho2)
        fields = [F / MC2]
    else:
        aa = cr["lattice_A"]
        L, dens = aa / (2 * np.sqrt(2)), 8 / aa**3
        g = np.arange(n) * L / n
        X, Y = np.meshgrid(g, g, indexing="ij")
        U, FX, FY, N, lap = (np.zeros((n, n)) for _ in range(5))
        for i in range(-4, 6):
            for j in range(-4, 6):
                dx, dy = X - i * L, Y - j * L
                r2 = dx**2 + dy**2
                for ai, ci in zip(a, c):
                    u = (E2 / A0) * 2 * A0**2 / aa * ai / ci * np.exp(-r2 / ci)
                    U += u; FX += u * 2 * dx / ci; FY += u * 2 * dy / ci; lap += u * (4 * r2 / ci**2 - 4 / ci)
                N += np.exp(-r2 / rho2) / (np.pi * rho2 * aa)
        fields = [FX / MC2, FY / MC2]
    ne = np.clip(Z * N + lap / (4 * np.pi * E2), 0, None)
    ne *= Z * dens / ne.mean()                               # the fit goes slightly negative far out
    return L, U, fields, N, ne, dens, Z


def run(task):
    kind, d_mm, E, cut, model, npart, step, seed = task
    rng = np.random.default_rng(seed)
    planar = kind == "Si"
    n = 4096 if planar else 512
    L, U, F, N, ne, dens, Z = tables(kind, n)
    sign = 1 if planar else -1
    g0 = E * 1e9 / MC2
    # scattering: mean square angle (both directions) per angstrom times gamma^2, halved as in the paper
    invX0 = 4 * ALPHA * RE**2 * dens * Z**2 * np.log(184 * Z**(-1 / 3))
    kn = 0.5 * 4 * np.pi / ALPHA * invX0 / dens
    ke = 0.5 * 4 * np.pi * RE**2 * (np.log(2 * g0**2 * MC2 / (10 * Z)) - 1)
    K = (kn * N + ke * ne).ravel()
    dim = 1 if planar else 2
    # entry angles inside the cut, positions uniform in one cell
    if planar:
        sig = [INP["beam_rms_microrad"][f"Si {d_mm}"]]
        lim = (0, 30) if cut.startswith("below") else (0, np.inf)
    else:
        sig = INP["beam_rms_microrad"][f"C {E}"]
        p = INP["psi1_microrad"][str(E)]
        lim = {"none": (0, np.inf), "2-4 psi1": (2 * p, 4 * p), "below psi1": (0, p)}[cut]
    ang = np.zeros((0, dim))
    while len(ang) < npart:
        t = rng.normal(size=(40 * npart, dim)) * np.array(sig)
        r = np.sqrt((t**2).sum(1))
        ang = np.concatenate([ang, t[(r >= lim[0]) & (r < lim[1])]])
    v = ang[:npart].T.copy() * 1e-6
    x = rng.random((dim, npart)) * L
    g = np.full(npart, g0)
    lost = np.zeros(npart); incoh = np.zeros(npart)          # energy radiated, units of mc^2
    ds = step * 1e4                                          # micrometre -> angstrom
    steps = int(round(d_mm * 1e7 / ds))
    sx = sx2 = sp = 0.0
    NS = 5                                                   # scattering every NS steps
    f = [q.ravel() for q in F]
    scale = n / L
    for i in range(steps):
        x += 0.5 * ds * v
        q = x * scale
        k = np.floor(q)
        w = q - k
        k = k.astype(np.int64) % n
        if planar:
            k0, w0 = k[0], w[0]
            fx = f[0]; a = fx[k0]
            fo = (a + w0 * (fx[(k0 + 1) % n] - a))[None]
            idx = k0
        else:
            i0, j0 = k; i1, j1 = (i0 + 1) % n, (j0 + 1) % n
            wx, wy = w
            p00, p10, p01, p11 = i0 * n + j0, i1 * n + j0, i0 * n + j1, i1 * n + j1
            w11 = wx * wy; w10 = wx - w11; w01 = wy - w11; w00 = 1 - wx - w01
            fo = np.array([h[p00] * w00 + h[p10] * w10 + h[p01] * w01 + h[p11] * w11 for h in f])
            idx = p00
        ge = g if model != "none" else g0
        v += sign * ds * fo / ge
        f2 = (fo**2).sum(0)
        chi = np.sqrt(f2) * ge * LC
        sx += chi.mean(); sx2 += (chi**2).mean()
        de = 2 / 3 * RE * f2 * ge * ge * ds
        if model == "LLG":
            de = de * G(chi)
        lost += de
        sp += (de * chi).sum()                               # for the mean chi weighted with the radiated power
        if model != "none":
            g -= de
        if i % NS == 0:
            s = np.sqrt(K[idx] * ds * NS / 2) / ge
            dv = s * rng.normal(size=(dim, npart))
            v += dv
            # loss eq. 29 with both transverse directions; in the planar case the second one is unseen
            th2 = (dv**2).sum(0) * (2 / dim)
            db = ALPHA / (2 * np.pi) * ge**3 * th2
            incoh += db
            if model != "none":
                g -= db
        x += 0.5 * ds * v
    tot = (lost + incoh) / g0
    return {"crystal": kind, "thickness_mm": d_mm, "E_GeV": E, "cut": cut, "model": model, "particles": npart,
            "step_um": step, "chi_mean": sx / steps, "chi_rms": float(np.sqrt(sx2 / steps)), "chi_mean_power_weighted": float(sp / lost.sum()),
            "loss_percent": 100 * tot.mean(), "loss_stat": 100 * tot.std() / np.sqrt(npart),
            "loss_incoherent_percent": 100 * (incoh / g0).mean(), "well_depth_eV": float(U.max() - U.min())}


def main():
    rows = INP["published"]["rows"]
    quick = "--quick" in sys.argv
    tasks = []
    for r in rows:
        kind, d, E, cut = r[:4]
        for m in ("none", "LL", "LLG"):
            if kind == "C" and cut == "2-4 psi1" and m != "LLG":      # printed for LLG only, not needed elsewhere
                continue
            tasks.append((kind, d, E, cut, m, 200 if quick else (3000 if kind == "Si" else 700), 0.04 if kind == "Si" else 0.03, len(tasks)))
    # the same case with half the step: is the step small enough?
    checks = [("C", 1.0, 80, "below psi1", "LLG", 700, 0.015, 900), ("C", 1.0, 80, "below psi1", "LLG", 700, 0.03, 901),
              ("Si", 2.0, 50, "none", "LL", 700, 0.02, 902), ("Si", 2.0, 50, "none", "LL", 700, 0.04, 903)]
    tasks += checks
    tasks.sort(key=lambda t: -t[1] / t[6])
    with ProcessPoolExecutor(10) as ex:
        res = list(ex.map(run, tasks))
    done = dict(zip(tasks, res))
    step = [done[t] for t in checks]
    res = [done[t] for t in tasks if t not in checks]
    if not quick:
        (ROOT / "results" / "crystal_loss.json").write_text(json.dumps({"cases": res, "step_check": step}, indent=1) + "\n")
    look = {(r["crystal"], r["thickness_mm"], r["E_GeV"], r["cut"], r["model"]): r for r in res}
    for r in rows:
        a = {m: look.get(tuple(r[:4]) + (m,), {"loss_percent": float("nan")}) for m in ("none", "LL", "LLG")}
        b = a["LL" if r[0] == "Si" else "LLG"]
        print(f"{r[0]} {r[1]} mm {r[2]} GeV {r[3]:18s} chi {b['chi_mean']:.4f}/{r[4]} rms {b['chi_rms']:.4f}/{r[5]} "
              f"loss {b['loss_percent']:.1f}+-{b['loss_stat']:.1f}/{r[7]}  none {a['none']['loss_percent']:.1f} LL {a['LL']['loss_percent']:.1f} LLG {a['LLG']['loss_percent']:.1f}")
    for q in step:
        print("step check", q["crystal"], q["step_um"], round(q["loss_percent"], 2), "+-", round(q["loss_stat"], 2))


if __name__ == "__main__":
    main()
