"""Table of measurements (METHOD.md, sections 1 to 4) with the coordinates of the map.

Reads data/measurements.json (typed in by hand, with source and page) and
results/figure_readings.json (from read_figures.py). Computes for every entry gamma, chi, proper
acceleration, the two force ratios, a0 where it applies and the region of chi, and works out the
values that are means, differences or readings. Writes results/measurements.json and .csv.
R is measured/predicted power as quoted by the source's own prediction; for damping times it is
predicted/measured time. The comparison with each approximation is a later step.
Usage: python code/build_table.py
"""
import csv, json, math
from pathlib import Path

import numpy as np
from scipy import constants as C

from coordinates import M, chi_field, chi_ring, eta_lab, eta_rest, proper_acceleration

ROOT = Path(__file__).resolve().parents[1]
c, e, hbar = C.c, C.e, C.hbar
ME = C.m_e * c**2 / e / 1e9                       # GeV
MP = C.m_p * c**2 / e / 1e9
MU = C.atomic_mass * c**2 / e / 1e9               # GeV per atomic mass unit
RE = C.physical_constants["classical electron radius"][0]
CGAMMA = 4 * math.pi / 3 * RE / ME**3             # m / GeV^3
BOUNDS = [(0.0017, "I"), (0.019, "II"), (0.2, "III"), (1, "IV"), (10, "V"), (float("inf"), "VI")]


def region(chi):
    return next(r for b, r in BOUNDS if chi < b)


def mass(entry):
    """(kg, GeV, charge) of the particle; ions with the atomic mass number times the mass unit."""
    p, cond = entry["particle"], entry["conditions"]
    if p in ("electron", "positron"):
        return float(M["electron"]), ME, 1
    if p == "proton":
        return float(M["proton"]), MP, 1
    return cond["A"] * C.atomic_mass, cond["A"] * MU, cond["Z"]


def radius(cond, gamma, mGeV):
    """Bending radius in m, from the first of the stated quantities that is there."""
    if "rho_m" in cond:
        return cond["rho_m"]
    p_over_c = math.sqrt(gamma**2 - 1) * mGeV * 1e9 / c     # T m
    if "B_T" in cond:
        return p_over_c / cond["B_T"]
    f = cond["rho_from"]
    if "B_T" in f:
        return math.sqrt((f["E_GeV"] / mGeV)**2 - 1) * mGeV * 1e9 / c / f["B_T"]
    if "I2_per_m" in f:
        return 2 * math.pi / f["I2_per_m"]
    E = cond["E_GeV"]
    U = f["U0_keV"] * 1e-6 if "U0_keV" in f else 2 * E * f["circumference_m"] / c / f["tau_y_s"]
    return CGAMMA * E**4 / U


def coordinates(entry):
    """gamma, chi (mean and highest), Z, mass, a0, and how chi was obtained."""
    k = entry["conditions"]
    m, mG, Z = mass(entry)
    t = k["type"]
    if t == "none":
        return None
    out = {"gamma": k.get("gamma") or (k["E_GeV"] / mG if "E_GeV" in k else None), "a0": None}
    if t == "ring":
        rho = radius(k, out["gamma"], mG)
        chi = float(chi_ring(out["gamma"], rho, m))
        out["bending_radius_m"] = rho
        top = chi
        if "E_max_GeV" in k:
            top = float(chi_ring(k["E_max_GeV"] / mG, rho, m))
        if "B_peak_T" in k:
            top = max(top, float(chi_field(out["gamma"], k["B_peak_T"] * c, m)))
        out.update(chi=chi, chi_max=top, how="computed: energy and bending radius or field")
        if k.get("E_is_upper_limit"):
            out["how"] += " (energy is an upper limit)"
    elif t == "kinetic":
        out["gamma"] = 1 + k["T_keV"] * 1e-6 / mG
        bg = math.sqrt(out["gamma"]**2 - 1)
        out["chi"] = out["chi_max"] = float(chi_field(bg, k["B_T"] * c, m))
        out["how"] = "computed: momentum across the field"
    elif t == "thermal":
        bg = math.sqrt(2 * C.k * k["T_K"] / (m * c**2))      # mean square of two transverse directions
        out["gamma"] = math.sqrt(1 + bg**2)
        out["chi"] = out["chi_max"] = float(chi_field(bg, k["B_T"] * c, m))
        out["how"] = "computed: thermal momentum across the field, start of the cooling"
    elif t == "chi_quoted":
        E = k["E_GeV"]
        lin = lambda q: k[q]["chi"] * E / k[q]["E_GeV"]
        chi = lin("chi_linear") if "chi_linear" in k else k.get("chi")
        top = lin("chi_peak_linear") if "chi_peak_linear" in k else k.get("chi_peak") or chi
        out.update(chi=chi, chi_max=top, how="quoted by the source")
        if chi is None:
            out.update(chi=top, how="quoted by the source, highest value only")
    elif t == "laser":
        w = hbar * 2 * math.pi * c / (k["wavelength_um"] * 1e-6) / (m * c**2)
        f = w * (1 + math.cos(math.radians(k["angle_deg"])))
        g = out["gamma"]
        out.update(a0=k["a0"], chi=g * k["a0"] * f, how="computed: energy, a0, wavelength, angle; peak of the pulse")
        out["chi_max"] = max(k.get("E_max_GeV", k["E_GeV"]) / mG * k.get("a0_max", k["a0"]) * f, out["chi"])
    elif t == "betatron":
        kp = math.sqrt(4 * math.pi * RE * k["n_e_cm3"] * 1e6)
        kb = kp / math.sqrt(2 * out["gamma"])
        out.update(a0=k["K"], chi=out["gamma"] * k["K"] * kb * hbar / (m * c), how="computed: strength K and plasma density; peak of the oscillation")
        out["chi_max"] = out["chi"]
    elif t == "beam_beam":
        g = out["gamma"]
        sx, sy = (math.sqrt(en * b / g) for en, b in zip(k["emittance_norm_m"], k["beta_m"]))
        out.update(chi=5 / 6 * k["N"] * RE**2 * g / (C.alpha * k["sigma_z_m"] * (sx + sy)), beam_size_m=[sx, sy],
                   how="computed: mean over the bunch, standard formula (5/6) N r_e^2 gamma/(alpha sigma_z (sigma_x + sigma_y)), no pinch")
        out["chi_max"] = 12 / 5 * out["chi"]
    out["a_m_per_s2"] = float(proper_acceleration(out["chi"], m))
    out["eta_lab"] = float(eta_lab(out["chi"], out["gamma"], Z))
    out["eta_rest"] = float(eta_rest(out["chi"], Z))
    out["region"], out["region_max"] = region(out["chi"]), region(out["chi_max"])
    return out


def find(readings, fig, panel):
    return next(q for q in readings[fig]["readings"] if q["panel"] == panel)


def numbers(entry, readings):
    """Measured value, error, prediction, R and its error, all as floats or None."""
    v, s, p = entry["value"], entry["error"] if "error" in entry else None, entry["prediction"]
    extra = {}
    if v == "reading":
        fig, panel, i = entry["reading"]
        r = find(readings, fig, panel)["rows"][i]
        assert abs(r["x"] / entry["conditions"]["E_GeV"] - 1) < 0.01, entry["id"]
        v, s, p = r["value"], r["error"], r["theory"]
        if "second_reading" in entry:
            fig, panel, i = entry["second_reading"]
            q = find(readings, fig, panel)["rows"][i]
            extra["second_reading"] = {"value": q["value"], "error": q["error"], "prediction": q["theory"]}
    elif v == "spectrum":
        fig, panel, name = entry["spectrum"]
        q = find(readings, fig, panel)["ratio"]
        v, s = q[name]["R"], q[name].get("stat")
        extra["R_other_simulations"] = {n: x["R"] for n, x in q.items() if n != name}
    elif v == "mean":
        x = np.array(entry["values"])
        v, extra["scatter"], extra["n"] = float(x.mean()), float(x.std(ddof=1)), len(x)
        s = extra["scatter"] if s == "scatter" else entry["error_percent_scale"] / 100
    elif v == "from_percent":
        v = 1 + entry["measured_over_calculated_minus_1_percent"] / 100
        s = v * entry["error_percent"] / 100
    elif v == "shift":
        q = entry["shift"]
        v, p = q["before"] - q["after"], q["before"] - q["after_predicted"]
        extra["prediction_error"] = q["after_predicted_error"]
    elif v == "computed":
        q = entry["difference_of"]
        m = np.subtract(q["measured_270"], q["measured_120"])
        rad = q["radiation_270"] - q["radiation_120"]
        other = np.subtract(q["estimated_total_270"], q["estimated_total_120"]) - rad
        each = m - other
        v, p, extra["two_pressures"] = float(each.mean()), rad, each.tolist()
    if p == "computed":                              # cyclotron cooling, 9 m c^3/(8 e^2 Omega^2), Gauss units
        w = e * entry["conditions"]["B_T"] / C.m_e
        p = 9 * c / (8 * RE * w**2) * 1e3            # ms; e^2 = r_e m c^2
    R = sR = None
    if entry.get("difference_not_ratio"):
        extra["R_meaning"] = "difference, no ratio"
    elif v is not None and p:
        R = p / v if entry.get("inverse") else v / p
        rel = [s / v if s else 0.0, extra["prediction_error"] / p if "prediction_error" in extra else 0.0]
        sR = R * math.hypot(*rel) if s else None     # no error on the measured value: no error on R
    return v, s, p, R, sR, extra


COLUMNS = ["id", "table", "group", "place", "year", "particle", "quantity", "observable", "unit", "value", "error", "error_kind",
           "prediction", "prediction_from", "R", "R_error", "class", "reason", "gamma", "chi", "chi_max", "region", "region_max",
           "a_m_per_s2", "eta_lab", "eta_rest", "a0", "chi_from", "source", "page", "second_hand", "own_evaluation", "note"]


def main():
    data = json.loads((ROOT / "data" / "measurements.json").read_text())
    readings = json.loads((ROOT / "results" / "figure_readings.json").read_text())
    keys = {r["key"] for r in csv.DictReader(open(ROOT / "code" / "sources.csv"))}
    rows = []
    for x in data["entries"]:
        assert x["source"] in keys, x["source"]
        assert x["cls"] in "ABCD" and x["table"] in ("main", "second") and x["page"], x["id"]
        assert x["cls"] != "B" or x.get("reference"), x["id"]
        v, s, p, R, sR, extra = numbers(x, readings)
        co = coordinates(x) or {}
        row = {k: x.get(k) for k in COLUMNS}
        row.update(value=v, error=s, prediction=p, R=R, R_error=sR, chi_from=co.get("how") or x["conditions"].get("why"))
        row["class"] = x["cls"]
        row.update({k: co.get(k) for k in ("gamma", "chi", "chi_max", "region", "region_max", "a_m_per_s2", "eta_lab", "eta_rest", "a0")})
        row["details"] = {**extra, **{k: co[k] for k in ("bending_radius_m", "beam_size_m") if k in co}, "geometry_source": x["conditions"].get("geometry_source")}
        for k in ("value_range", "free_space_eV", "shielded_eV", "second_reason", "reference", "lower_bound"):
            if k in x:
                row["details"][k] = x[k]
        rows.append(row)
    (ROOT / "results" / "measurements.json").write_text(json.dumps({"entries": rows, "closed": data["closed"]}, indent=1, ensure_ascii=False) + "\n")
    with open(ROOT / "results" / "measurements.csv", "w", newline="") as f:
        w = csv.DictWriter(f, COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        g = lambda q, n=4: "-" if q is None else f"{q:.{n}g}"
        print(f"{r['id'][:34]:34s} {r['table'][:3]} {r['class']} {r['quantity'][:6]:6s} chi {g(r['chi'],3):>8s} {r['region'] or '-':3s} "
              f"value {g(r['value']):>8s} +- {g(r['error'],3):>7s} pred {g(r['prediction']):>7s}  R {g(r['R'])} +- {g(r['R_error'],2)}")


if __name__ == "__main__":
    main()
