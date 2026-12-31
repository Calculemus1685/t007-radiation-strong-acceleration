"""Measured over predicted for the four approximations (METHOD.md, section 4), the gaps (section 5),
the ranges of use (section 6) and the conditions (section 7).

Reads results/measurements.json, crystal_loss.json, matched.json, figure_readings.json, ranges_of_use.json.
Keys of the approximations: "1" to "4" as in METHOD.md; "1q" and "2q": path as in (1) and (2), but the light calculated with quantum theory. NA63 print such curves; they do not test the classical power.
"to E": photons above the beam energy left out of the classical spectrum (the milder version for the classical formula).
Writes results/comparison.json and results/comparison.csv.   Usage: python code/compare.py
The limits are arguments of grade() and uses(), so that the fixed variations can be run.
"""
import csv, json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOUNDS = {"II": 0.0017025, "III": 0.019332, "IV": 0.20079, "V": 1.0, "VI": 10.0}      # data/coordinates.json; METHOD section 1
load = lambda n: json.loads((ROOT / "results" / n).read_text())


def G(x):
    return (1 + 4.8 * (1 + x) * math.log(1 + 1.7 * x) + 2.44 * x * x) ** (-2 / 3)


def bin_of(chi):
    """Region, decade by decade in region I."""
    if chi is None:
        return None
    r = "I"
    for k, b in BOUNDS.items():
        if chi >= b:
            r = k
    return r if r != "I" else f"I 1e{math.floor(math.log10(chi))}"


def chi_power(e, crystal, matched):
    """Mean chi weighted with the radiated power, calculated for the crystal and beam of the entry."""
    if e["id"] in matched:
        return matched[e["id"]]["chi_mean_power_weighted"]
    k = {"si_pos_2021_6.2mm": ("Si", 6.2, 50, "below 30 microrad", "LL"), "c_el_2021_1.5mm": ("C", 1.5, 80, "below psi1", "LLG")}.get(e["id"])
    if e["id"].startswith("si_pos_2019"):
        k = ("Si", float(e["id"].split("_")[3][:-2]), 50, "none", "LL")
    return next((c["chi_mean_power_weighted"] for c in crystal if (c["crystal"], c["thickness_mm"], c["E_GeV"], c["cut"], c["model"]) == k), None)


def four(e, crystal, fig, matched):
    """R for (1) no back-reaction, (2) Landau-Lifshitz, (3) with G, (4) photon by photon; how obtained."""
    R, chi, o = e["R"], e["chi"], {}
    if R is None or chi is None:
        return o
    err = e["R_error"]
    if e["class"] in "AC" and chi < BOUNDS["II"]:
        g = G(chi)
        if e["quantity"] == "motion":
            o["1"] = {"R": None, "how": "predicts no damping at all", "excluded_by_sigma": e["value"] / e["error"] if e["error"] else None}
        else:
            o["1"] = {"R": R, "err": err, "how": "authors' prediction or formula; loss per turn is too small to change it"}
        o["2"] = {"R": R, "err": err, "how": "as printed"}
        o["3"] = {"R": R / g, "err": err / g if err else None, "how": "computed: divided by G", "difference_from_2": 1 / g - 1}
        o["4"] = {"R": R / g, "err": err / g if err else None, "how": "same mean as (3)"}
        return o
    if e["id"].startswith(("ge_", "w_")):
        o["3"] = {"R": R, "err": err, "how": "quoted curve (read off)"}
        m = matched[e["id"]]                                   # own prediction / printed curve is the same ratio for all: a common factor of calculation and curve drops out
        for n, k in (("1", "classical, no loss, full"), ("1 to E", "classical, no loss, to E"), ("2", "classical, full"), ("2 to E", "classical, to E")):
            q = m[m["same as printed"]] / m[k]
            o[n] = {"R": R * q, "err": err * q, "model": abs(m["own_over_printed"] - 1) * R * q, "how": "computed: own classical over own quantum prediction for the same field distribution and threshold, times the printed curve"}
        return o
    names = {"si_pos_2021_6.2mm": ("na63_2021_positrons", "6.2 mm"), "c_el_2021_1.5mm": ("na63_2021_electrons", "1.5 mm"),
             "si_pos_2018_3.8mm": ("na63_2018", "3.8 mm"), "si_pos_2018_10mm": ("na63_2018", "10 mm")}
    if e["id"].startswith("si_pos_2019"):
        _, _, _, d, a = e["id"].split("_")
        names[e["id"]] = ("na63_2019_thin" if d == "1.1mm" else "na63_2019", d.replace("mm", " mm") + ", " + a.replace("microrad", " microrad"))
    if e["id"] in names:
        k, panel = names[e["id"]]
        q = next(r for r in fig[k]["readings"] if r["panel"] == panel)["ratio"]
        label = {"no_reaction": "1q", "no_reaction_quantum": "1q", "LL": "2q", "LL_with_G": "3", "LL_with_G_classical_spectrum": "3 (classical spectrum)",
                 "stochastic": "4", "stochastic_beyond_LCFA": "4", "stochastic_LCFA": "4 (constant field)"}
        for n, v in q.items():
            o[label[n]] = {"R": v["R"], "err": v.get("stat"), "how": "quoted curve summed; quantum spectrum along the path of the approximation, statistical error only"}
        case = {"si_pos_2021_6.2mm": ("Si", 6.2, 50, "below 30 microrad", "LL", 0.84, 20),
                "c_el_2021_1.5mm": ("C", 1.5, 80, "below psi1", "LL_with_G", 0.93, 54)}.get(e["id"])
        if case:                                               # measured energy, as a share of the beam energy
            share = q[case[4]]["R"] * case[5] * case[6]        # curve integral = r x loss along the path, NA63 2020 Table II
            o["measured_loss_percent"] = share
            for m, n in (("none", "1"), ("LL", "2"), ("LLG", "3")):
                c = next(c for c in crystal if (c["crystal"], c["thickness_mm"], c["E_GeV"], c["cut"], c["model"]) == case[:4] + (m,))
                o[n + " computed"] = {"R": share / c["loss_percent"], "how": f"own loss along the path {c['loss_percent']:.1f}%, fully in that approximation"}
        return o
    if e["id"].startswith("poder"):
        o["2" if e["id"].endswith("LL") else "3"] = {"R": R, "err": None, "how": "quoted"}
    return o


def grade(entries, good=0.10, rough=0.30, classes="A", key="chi", binning=bin_of):
    """Grades of METHOD section 5 for every bin."""
    bins = {}
    for e in entries:
        b = binning(e[key])
        if b and e["table"] == "main":
            bins.setdefault(b, []).append(e)
    out = {}
    for b, es in bins.items():
        a = [e for e in es if e["class"] in classes and e["R_error"]]
        g1 = [e for e in a if e["R_error"] <= good]
        g2 = [e for e in a if e["R_error"] <= rough]
        groups = sorted({e["group"] for e in g2})
        if g1 or len(groups) > 1:
            g = "tested"
        elif g2:
            g = "tested once, roughly"
        elif any(e["class"] in "BC" for e in es):
            g = "relative or fitted only"
        else:
            g = "entries without a usable error"
        out[b] = {"grade": g, "groups_absolute": groups, "best_error": min((e["R_error"] for e in g2), default=None),
                  "motion_absolute": sorted({e["group"] for e in g2 if e["quantity"] == "motion"}),
                  "entries": {c: sum(e["class"] == c for e in es) for c in "ABCD"}}
    return out


def order(b):
    if b in BOUNDS:
        return (1, list(BOUNDS).index(b))
    return (0, int(b.split("1e")[1]))


def uses(ranges, grades, coordinate=lambda r: r.get("chi_printed") or r.get("chi_computed"), binning=bin_of, regular=2):
    """O1 per use and region. Regular use: at least two designs, codes or models in the bin."""
    t = {}
    for r in ranges:
        if coordinate(r) is not None:
            t.setdefault((r["use"], binning(coordinate(r))), []).append(r["name"])
    out = []
    for (u, b), names in sorted(t.items(), key=lambda x: (x[0][0], order(x[0][1]))):
        g = grades.get(b, {"grade": "empty"})["grade"]
        ok = g.startswith("tested")
        # the quantum factor cannot be told from the classical formula in region I
        out.append({"use": u, "bin": b, "names": names, "regular": len(names) >= regular, "grade": g,
                    "O1": "not met" if ok else ("met" if len(names) >= regular else "one use only")})
    return out


def damping_sum(rows):
    """Total damping rate, 1/x + 1/y + 1/z: fixed by the radiated power alone, however the planes share it."""
    m = sum(1 / v for v, _, _ in rows)
    p = sum(1 / q for _, _, q in rows)
    s = math.sqrt(sum((d / v**2) ** 2 for v, d, _ in rows))
    return {"R": m / p, "err": s / p, "sigma": (m / p - 1) / (s / p)}


def apart(o):
    """Which neighbouring approximations a measurement separates: R differ by more than 2 standard deviations."""
    out = {}
    for a, b in (("1", "2"), ("1", "3"), ("2", "3"), ("1q", "2q"), ("1q", "3"), ("1q", "4"), ("2q", "3"), ("3", "4")):
        x, y = o.get(a), o.get(b)
        if x and y and x["R"] and y["R"] and x.get("err") and y.get("err"):
            out[a + "|" + b] = abs(x["R"] - y["R"]) / max(x["err"], y["err"])
    return out


def span(E, cls):
    """Reach of a class along chi, gamma and radiation force over applied force (laboratory)."""
    es = [e for e in E if e["table"] == "main" and e["class"] == cls and e["R_error"] and e["chi"]]
    return {k: [min(e[k] for e in es), max(e[k] for e in es)] for k in ("chi", "gamma", "eta_lab")} if es else None


def main():
    E, cr, fig, use = load("measurements.json")["entries"], load("crystal_loss.json")["cases"], load("figure_readings.json"), load("ranges_of_use.json")
    mt = {r["id"]: r for r in load("matched.json")["rows"]}
    rows = []
    for e in E:
        r = {k: e[k] for k in ("id", "table", "group", "quantity", "class", "chi", "R", "R_error")}
        r["bin"] = bin_of(e["chi"])
        r["approximations"] = four(e, cr, fig, mt)
        r["chi_power"] = chi_power(e, cr, mt) if e["class"] == "B" else None
        r["separates_by_sigma"] = apart(r["approximations"])
        r["sigma"] = None
        if e["error"] and e["prediction"] is not None and e["class"] in "ABC":      # on the measured quantity itself (A24)
            s = math.hypot(e["error"], e.get("prediction_error") or 0)
            r["sigma"] = (e["value"] - e["prediction"]) / s
            r["beyond_limit"] = abs(r["sigma"]) > 3 and abs(e["R"] - 1) > 0.02
        rows.append(r)
    A = [r for r in rows if r["class"] == "A" and r["table"] == "main" and r["sigma"] is not None]
    g = grade(E)
    v = {e["id"]: e for e in E}
    t = lambda i: (v[i]["value"], v[i]["error"], v[i]["prediction"])
    sums = {"SLC 1995 positrons, x+y+z": damping_sum([t(f"slc_damping_1995_p{k}") for k in "hvl"]),
            "SLC 1995 positrons, x+y": damping_sum([t(f"slc_damping_1995_p{k}") for k in "hv"]),
            "SLC 1995 electrons, x+y": damping_sum([t(f"slc_damping_1995_e{k}") for k in "hv"]),
            "ATF off, x+y+z": damping_sum([t(f"atf_damping_off_{k}") for k in ("horizontal", "vertical_first_set", "longitudinal")]),
            "ATF off, x+y": damping_sum([t(f"atf_damping_off_{k}") for k in ("horizontal", "vertical_first_set")]),
            "ATF on, x+y+z": damping_sum([t(f"atf_damping_on_{k}") for k in ("horizontal", "vertical_first_set", "longitudinal")]),
            "ATF on, x+y": damping_sum([t(f"atf_damping_on_{k}") for k in ("horizontal", "vertical_first_set")])}
    for k in ("linac", "ring", "synchrotron"):
        sums[f"SLC 1992 {k}, x+y"] = damping_sum([t(f"slc_damping_1992_{k}_{q}") for q in "hv"])

    def mean(ids):
        w = [1 / v[i]["R_error"]**2 for i in ids]
        m = sum(a * v[i]["R"] for a, i in zip(w, ids)) / sum(w)
        return {"n": len(ids), "R": m, "err": sum(w)**-0.5, "chi2": sum(a * (v[i]["R"] - m)**2 for a, i in zip(w, ids)),
                "chi2_against_1": sum(a * (v[i]["R"] - 1)**2 for a, i in zip(w, ids))}
    vert = [r["id"] for r in A if r["quantity"] == "motion" and (r["id"][-1] == "v" or "vertical" in r["id"])]
    rest = [r["id"] for r in A if r["quantity"] == "motion" and r["id"] not in vert]
    scan = [i for i in vert + rest if "_tune" in i]                                 # settings away from the working point (D27)
    at = lambda ids: [i for i in ids if i not in scan]
    ener = [r["id"] for r in A if r["quantity"] == "energy"]
    out = {"rows": rows, "gaps": {b: g[b] for b in sorted(g, key=order)}, "uses": uses(use["ranges"], g),
           "scattering": use["scattering"], "damping_sums": sums,
           "means_absolute": {"energy": mean(ener), "motion, vertical": mean(vert), "motion, horizontal and longitudinal": mean(rest),
                              "motion, vertical, usual settings": mean(at(vert)), "motion, horizontal and longitudinal, usual settings": mean(at(rest)),
                              "motion, vertical, SLC 1992 all tunes": mean([i for i in vert if "_tune" in i or i == "slc_damping_1992_synchrotron_v"])},
           "beyond_limit_absolute": [(r["id"], r["R"], r["sigma"]) for r in A if r["beyond_limit"]],
           "tension_absolute": [(r["id"], r["R"], r["sigma"]) for r in A if 2 < abs(r["sigma"]) <= 3],
           "n_absolute_with_error": len(A), "reach": {c: span(E, c) for c in "ABC"}}
    (ROOT / "results" / "comparison.json").write_text(json.dumps(out, indent=1) + "\n")
    with (ROOT / "results" / "comparison.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "table", "group", "quantity", "class", "chi", "bin", "sigma", "approximation", "R", "R_error", "how"])
        for r in rows:
            for n, a in r["approximations"].items():
                if isinstance(a, dict):
                    w.writerow([r["id"], r["table"], r["group"], r["quantity"], r["class"], r["chi"], r["bin"], r["sigma"], n, a["R"], a.get("err"), a["how"]])
    for k in ("gaps", "damping_sums", "means_absolute"):
        print("==", k)
        for a, b in out[k].items():
            print("  ", a, b)
    print("== reach", out["reach"])
    print("== separates continuous loss from photon by photon:", [(r["id"], r["separates_by_sigma"]["3|4"]) for r in rows if r["separates_by_sigma"].get("3|4", 0) > 0.01])
    print("== uses"); [print("  ", *u.values(), sep=" | ") for u in out["uses"]]
    for k in ("beyond_limit_absolute", "tension_absolute"):
        print("==", k, out[k])
    print("== above region I and with a number")
    for r in rows:
        if r["approximations"] and r["chi"] and r["chi"] > 0.0017:
            print("  ", r["id"], r["class"], f"{r['chi']:.3g}", {n: (round(a["R"], 3), round(a["err"], 3) if a.get("err") else None) if isinstance(a, dict) else round(a, 1) for n, a in r["approximations"].items()})


if __name__ == "__main__":
    main()
