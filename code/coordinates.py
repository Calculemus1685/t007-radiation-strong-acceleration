"""Coordinates of the map (METHOD.md, section 1). Definitions only, no measurement enters.

Computed here: chi, proper acceleration, radiation force over applied force, classical power,
the quantum factor G(chi) from the photon spectrum, and the chi values that bound the regimes.
Constants: CODATA as shipped with scipy (version recorded in the output).
Writes data/coordinates.json.   Usage: python code/coordinates.py
"""
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import scipy
from mpmath import mp, mpf, pi, sqrt, log, quad, besselk, findroot, inf
from scipy import constants as C

mp.dps = 40
ROOT = Path(__file__).resolve().parents[1]
c, hbar, e = mpf(C.c), mpf(C.hbar), mpf(C.e)
alpha = mpf(C.fine_structure)
M = {"electron": mpf(C.m_e), "proton": mpf(C.m_p)}


def crit_E(m, Z=1):
    """Critical field in V/m for a particle of mass m (kg) and charge Z e."""
    return m**2 * c**3 / (Z * e * hbar)


def chi_ring(gamma, rho, m):
    """Circular orbit: beta^2 gamma^2 (hbar/mc)/rho. Rest-frame acceleration times hbar/(m c^3)."""
    g = mpf(gamma)
    return (g**2 - 1) * hbar / (m * c) / mpf(rho)


def chi_field(gamma, E_perp, m, Z=1):
    """Transverse force q E_perp (V/m; for a magnet beta c B)."""
    return mpf(gamma) * mpf(E_perp) / crit_E(m, Z)


def proper_acceleration(chi, m):
    return mpf(chi) * m * c**3 / hbar


def power_classical(chi, m, Z=1):
    """Lienard power in W."""
    return mpf(2) / 3 * Z**2 * alpha * (m * c**2)**2 / hbar * mpf(chi)**2


def eta_lab(chi, gamma, Z=1):
    """(power / v) over the applied transverse force, in the laboratory."""
    g = mpf(gamma)
    beta = sqrt(1 - 1 / g**2)
    return mpf(2) / 3 * Z**2 * alpha * g * mpf(chi) / beta


def eta_rest(chi, Z=1):
    return mpf(2) / 3 * Z**2 * alpha * mpf(chi)


def G_fit(chi):
    """Baier et al., as quoted in arXiv:1206.6577 eq. 7 and arXiv:1910.13377; stated accuracy 2%."""
    x = mpf(chi)
    return (1 + mpf("4.8") * (1 + x) * log(1 + mpf("1.7") * x) + mpf("2.44") * x**2) ** (-mpf(2) / 3)


def G_exact(chi):
    """Quantum over classical power, integral over the photon spectrum in a constant field.
    Formula: Blackburn, arXiv:1910.13377, eq. 20."""
    x = mpf(chi)

    def f(y):
        d = 2 + 3 * x * y
        return 2 * y**2 * besselk(mpf(5) / 3, y) / d**2 + 36 * x**2 * y**3 * besselk(mpf(2) / 3, y) / d**4

    return 9 * sqrt(3) / (8 * pi) * quad(f, [0, mpf("0.01"), mpf("0.1"), 1, 4, 12, 40, 100])


def g_task(x):
    """The integral is done with 20 digits; the closed formulas use 40."""
    mp.dps = 20
    return float(G_exact(mpf(x)))


def root_task(task):
    mp.dps = 20
    g, start = task
    return float(findroot(lambda x: G_exact(x) - g, (mpf(start), mpf(start) * mpf("1.02")), tol=1e-10))


def main():
    out = {"scipy": scipy.__version__, "alpha": float(alpha), "definitions": "METHOD.md section 1"}
    out["critical_field_V_per_m"] = {k: float(crit_E(m)) for k, m in M.items()}
    out["critical_field_T"] = {k: float(crit_E(m) / c) for k, m in M.items()}
    out["proper_acceleration_at_chi_1_m_per_s2"] = {k: float(proper_acceleration(1, m)) for k, m in M.items()}
    out["power_at_chi_1_W"] = {k: float(power_classical(1, m)) for k, m in M.items()}
    out["eta_rest_at_chi_1"] = float(eta_rest(1))
    grid = ["1e-5", "1e-4", "1e-3", "1e-2", "0.1", "1", "10", "100", "1000"]
    roots = [(0.99, "0.0017"), (0.9, "0.0193"), (0.7, "0.080"), (0.5, "0.2")]
    with ProcessPoolExecutor(8) as pool:
        gs, rs = pool.map(g_task, grid), pool.map(root_task, roots)
        gs, rs = list(gs), list(rs)
    out["G"] = [{"chi": float(x), "exact": v, "fit": float(G_fit(x))} for x, v in zip(grid, gs)]
    out["chi_where_G_equals"] = {str(g): v for (g, _), v in zip(roots, rs)}
    out["check_small_chi_slope_over_55sqrt3_16"] = float((1 - mpf(gs[0])) / mpf(grid[0]) / (55 * sqrt(3) / 16))
    (ROOT / "data" / "coordinates.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
