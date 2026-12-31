"""Which part of the light heated the metal block at the Advanced Light Source? (added after the second review)

The block stood behind 254 micrometres of beryllium, in most runs also behind aluminium or plastic. Here the classical spectrum of the bending magnet is sent through the beryllium
and aluminium with the absorption tables of NIST, and compared (a) with the unfiltered power, (b) with the heat that the source predicts (calorimetry_osti876323, Appendix C).
Powers per metre of beam width at 17.25 m, 320 mA. Constants from scipy; nothing is adjusted.
Inputs: data/heat_inputs.json. Writes results/heat_share.json.   Usage: python code/heat_share.py      (1 s)
"""
import json, math
from pathlib import Path

import numpy as np
from scipy import constants as C
from scipy.special import kv

ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT / "data/heat_inputs.json").read_text())
MC2 = C.m_e * C.c**2 / C.e                                        # eV
x = np.geomspace(1e-7, 60, 30001)                                 # photon energy over critical energy
f = kv(5 / 3, x) * x
S = x * (np.sum((f[1:] + f[:-1]) / 2 * np.diff(np.log(x))) - np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(np.log(x)))]))      # x times the integral of K_5/3 from x
S /= np.trapezoid(S, x)


def mu(el, E):
    """Mass attenuation coefficient, cm2/g, E in eV; log-log between the lines of the table, which holds the absorption edge twice."""
    t = np.array(D["attenuation"][el]["rows"])
    e = t[:, 0] * 1e6
    e[1:][np.diff(e) == 0] *= 1 + 1e-9
    return np.exp(np.interp(np.log(E), np.log(e), np.log(t[:, 1])))      # below 1 keV the value at 1 keV is kept: 254 micrometres of beryllium then pass less than 1e-12


def heat(E_GeV, B, al, el=1.0):
    """Power behind the filters, W per metre of width; el scales the thickness of all filters."""
    g, rho = E_GeV * 1e9 / MC2, E_GeV * 1e9 / (C.c * B)
    total = C.e * g**4 / (3 * C.epsilon_0 * rho) * D["current_A"] / (2 * math.pi * D["distance_m"])
    E = x * 1.5 * C.hbar * C.c / C.e * g**3 / rho
    A = D["attenuation"]
    return total * np.trapezoid(S * np.exp(-el * 1e-4 * (mu("Be", E) * A["Be"]["density_g_cm3"] * D["beryllium_um"] + mu("Al", E) * A["Al"]["density_g_cm3"] * al)), x)


out = {"runs": []}
for r in D["runs"]:
    g, rho = r["E_GeV"] * 1e9 / MC2, r["E_GeV"] * 1e9 / (C.c * r["B_T"])
    total = C.e * g**4 / (3 * C.epsilon_0 * rho) * D["current_A"] / (2 * math.pi * D["distance_m"])      # W per metre of width; loss per turn e^2 g^4/(3 eps0 rho), here per ampere
    Ec = 1.5 * C.hbar * C.c / C.e * g**3 / rho
    E = x * Ec
    for fl in r["filters"]:
        T = np.exp(-mu("Be", E) * D["attenuation"]["Be"]["density_g_cm3"] * D["beryllium_um"] * 1e-4 - mu("Al", E) * D["attenuation"]["Al"]["density_g_cm3"] * fl["Al_um"] * 1e-4)
        seen = np.trapezoid(S * T, x)
        cum = np.concatenate([[0], np.cumsum((S[1:] * T[1:] + S[:-1] * T[:-1]) / 2 * np.diff(x))]) / seen
        out["runs"].append({"E_GeV": r["E_GeV"], "critical_energy_keV": Ec / 1e3, "Al_um": fl["Al_um"], "unfiltered_W_per_m": total, "own_heat_W_per_m": total * seen, "printed_heat_W_per_m": fl["printed_W_per_m"],
                            "own_over_printed": total * seen / fl["printed_W_per_m"], "share_printed": fl["printed_W_per_m"] / total, "photons_5_to_95_percent_of_heat_keV": [float(np.interp(q, cum, E)) / 1e3 for q in (.05, .95)],
                            "share_of_power_where_less_than_1_percent_passes": float(np.trapezoid(S * (T < .01), x))})
        h = heat(r["E_GeV"], r["B_T"], fl["Al_um"])
        assert abs(h / out["runs"][-1]["own_heat_W_per_m"] - 1) < 1e-9
        out["runs"][-1]["percent_change_of_heat_for_1_percent_more"] = {"field": 100 * (heat(r["E_GeV"], 1.01 * r["B_T"], fl["Al_um"]) / h - 1), "energy": 100 * (heat(1.01 * r["E_GeV"], r["B_T"], fl["Al_um"]) / h - 1), "absorption": 100 * (heat(r["E_GeV"], r["B_T"], fl["Al_um"], 1.01) / h - 1)}
heaviest = min(D["other_printed_W_per_m"].values())
out["share_printed_thickest_filter"] = heaviest / next(r["unfiltered_W_per_m"] for r in out["runs"] if r["E_GeV"] == 1.894)
(ROOT / "results/heat_share.json").write_text(json.dumps(out, indent=1) + "\n")
for r in out["runs"]:
    print({k: np.round(v, 4).tolist() if not isinstance(v, dict) else v for k, v in r.items()})
print(out["share_printed_thickest_filter"])
