"""Self-examination: how the grades, O1, O2 and S2 change when the coordinates, the rule for inclusion
or the treatment of errors are changed.

'fixed' = written into METHOD.md section 9 before any result; 'added' = thought of in phase 4, after the results.
Reads results/measurements.json, comparison.json, ranges_of_use.json, crystal_loss.json; writes results/variations.json.
Usage: python code/variations.py      (1 s)
"""
import copy, json, math

import numpy as np
from scipy.stats import chi2, norm

from compare import G, ROOT, bin_of, grade, load, order, uses

E = load("measurements.json")["entries"]
U = load("ranges_of_use.json")["ranges"]
CMP = load("comparison.json")
ROW = {r["id"]: r for r in CMP["rows"]}
V = {e["id"]: e for e in E}
MEAN = lambda r: r.get("chi_printed") or r.get("chi_computed")
PEAK = lambda r: r.get("chi_max_printed") or (12 / 5 * MEAN(r) if r["use"] == "colliding beams" else MEAN(r))      # 12/5: rigid Gaussian bunch
MP_ME = 1836.152673
ETA = 0.0048649                                                   # data/coordinates.json, eta_rest at chi = 1
# beam energies in GeV; for the two named by collision energy half of it; the others from data/uses.json
ENERGY = {"LEP2": 104.5, "CEPC 240": 120, "ILC 250": 125, "ILC 500": 250, "ILC 1000": 500, "CLIC 3000": 1500, "FCC-ee 365": 182.5,
          "FCC-ee 45.6": 45.6, "FCC-ee 175": 175, "plasma, flat, 1 TeV": 500, "plasma, flat, 3 TeV": 1500, "plasma, flat, 15 TeV": 7500,
          "plasma, round, 15 TeV": 7500, "structure, flat, 1 TeV": 500, "laser plasma, round, 15 TeV": 7500,
          "structure, flat, 3 TeV": 1500, "structure, round, 15 TeV": 7500, "laser plasma, flat, 1 TeV": 500, "laser plasma, flat, 3 TeV": 1500}
RING = {"SURF II, NIST": "surf2_tungsten", "Advanced Light Source, Berkeley (calorimeter)": "als_heat_1.5GeV", "ALBA, Barcelona": "alba_loss_2018",
        "LEP 2, CERN": "lep_loss_scale", "BESSY II, Berlin": "bessy2_light", "Metrology Light Source, Berlin": "mls_light",
        "IOTA, Fermilab, single electron": "iota_damping_vertical", "SPS, CERN": "sps_protons_270_minus_120", "HERA-p, DESY": "hera_p_loss"}


def gamma_of(r):
    if r["name"] in ENERGY:
        return ENERGY[r["name"]] / 0.51099895e-3
    if r["name"] in RING:
        return V[RING[r["name"]]]["gamma"]
    return 2.3e7 if r["name"].startswith("polar cap, primary") else None      # the other pulsar entries state no gamma


def decade(name):
    return lambda x: None if x is None else f"{name} 1e{math.floor(math.log10(x))}"


def verdict(entries=E, ranges=U, coordinate=MEAN, regular=2, binning=bin_of, **kw):
    g = grade(entries, binning=binning, **kw)
    u = uses(ranges, g, coordinate, binning, regular)
    key = (lambda b: order(b)) if binning is bin_of else (lambda b: int(b.split("1e")[1]))
    return {"grades": {b: g[b]["grade"] for b in sorted(g, key=key)},
            "O1_met": sorted(f"{x['use']}: {x['bin']}" for x in u if x["O1"] == "met"),
            "covered": sorted(f"{x['use']}: {x['bin']}" for x in u if x["O1"] == "not met")}


def changed(f, ids=None, **new):
    """Copy of the table with some fields changed in the entries picked by f."""
    out = copy.deepcopy(E)
    for e in out:
        if f(e):
            e.update({k: (v(e) if callable(v) else v) for k, v in new.items()})
    return out


def main():
    base = verdict()
    cases = {}

    def add(name, kind, v):
        v["kind"] = kind
        v["O1_gained"] = [x for x in v["O1_met"] if x not in base["O1_met"]]
        v["O1_lost"] = [x for x in base["O1_met"] if x not in v["O1_met"]]
        v["O1_lost_because_tested"] = [x for x in v["O1_lost"] if v["grades"].get(x.split(": ")[1], "").startswith("tested")]      # the rest: designs moved to another bin, or fewer than asked
        v["changed_grades"] = {b: [base["grades"].get(b), g] for b, g in v["grades"].items() if g != base["grades"].get(b)}
        cases[name] = v

    first = [e for e in E if not e["second_hand"]]
    for name, kw in {"good up to 5%": dict(good=0.05), "good up to 20%": dict(good=0.20), "rough up to 20%": dict(rough=0.20), "rough up to 50%": dict(rough=0.50),
                     "highest chi": dict(key="chi_max", coordinate=PEAK), "B counted as absolute": dict(classes="AB"),
                     "second hand left out": dict(entries=first), "B absolute, second hand left out": dict(classes="AB", entries=first),
                     "B absolute, highest chi": dict(classes="AB", key="chi_max", coordinate=PEAK),
                     "B absolute, 5% and 20%": dict(classes="AB", good=0.05, rough=0.20)}.items():
        add(name, "fixed", verdict(**kw))

    # coordinates
    pe = lambda e: e["particle"] == "proton" and e["chi"]
    f = MP_ME ** 2
    add("protons with the electron's critical field", "added, coordinates",
        verdict(changed(pe, chi=lambda e: e["chi"] * f), coordinate=lambda r: MEAN(r) * (f if r["use"] == "proton rings" else 1)))
    acc = lambda e: e["a_m_per_s2"]
    a_use = lambda r: MEAN(r) * 2.32742e29 * (MP_ME if r["use"] == "proton rings" else 1)
    for e in E:
        e["_a"] = acc(e)
    add("acceleration in decades", "added, coordinates", verdict(key="_a", coordinate=a_use, binning=decade("a")))
    add("chi in decades throughout", "added, coordinates", verdict(binning=decade("chi")))
    add("gamma in decades", "added, coordinates", verdict(key="gamma", coordinate=gamma_of, binning=decade("gamma")))
    add("radiation over applied force (laboratory) in decades", "added, coordinates",
        verdict(key="eta_lab", coordinate=lambda r: ETA * MEAN(r) * gamma_of(r) if gamma_of(r) else None, binning=decade("eta")))
    for x in (0.5, 2):
        add(f"region limits times {x:g}", "added, coordinates", verdict(changed(lambda e: e["chi"], chi=lambda e: e["chi"] / x), coordinate=lambda r: MEAN(r) / x))

    # inclusion
    for g in sorted({e["group"] for e in E if e["table"] == "main" and e["class"] == "A" and e["R_error"]}):
        add(f"without {g}", "added, inclusion", verdict([e for e in E if e["group"] != g]))
    add("energy only", "added, inclusion", verdict([e for e in E if e["quantity"] == "energy"]))
    add("motion only", "added, inclusion", verdict([e for e in E if e["quantity"] == "motion"]))
    add("ALS heat counted as fitted", "added, inclusion", verdict(changed(lambda e: e["group"] == "als_calorimetry", **{"class": "C"})))
    add("ALS heat counted as fitted, energy only", "added, inclusion",
        verdict([e for e in changed(lambda e: e["group"] == "als_calorimetry", **{"class": "C"}) if e["quantity"] == "energy"]))
    add("only tests of the whole loss (heat behind filters and light at one wavelength left out)", "added, inclusion", verdict([e for e in E if e["group"] not in ("als_calorimetry", "surf2")]))
    add("LEP counted as absolute", "added, inclusion", verdict(changed(lambda e: e["id"] == "lep_loss_scale", **{"class": "A"})))
    add("fitted entries counted as absolute (A, B, C)", "added, inclusion", verdict(classes="ABC"))
    add("without the tune scan of phase 4", "added, inclusion", verdict([e for e in E if "_tune" not in e["id"]]))
    add("shielded gold beams in the main list", "added, inclusion", verdict(changed(lambda e: e["group"] == "rhic_coasting", table="main")))
    add("one design is regular use", "added, inclusion", verdict(regular=1))
    add("three designs are regular use", "added, inclusion", verdict(regular=3))
    add("built machines only", "added, inclusion", verdict(ranges=[r for r in U if r["built"]]))
    add("closed crystal measurements assumed absolute, 10%", "added, inclusion",
        verdict(E + [dict(V["w_149GeV"], id="assumed_V", chi=3.0, **{"class": "A", "R_error": 0.1}), dict(V["w_35GeV"], id="assumed_IV", chi=0.5, **{"class": "A", "R_error": 0.1})]))

    pw = {r["id"]: r["chi_power"] for r in CMP["rows"] if r.get("chi_power")}
    add("crystals at the chi weighted with the radiated power", "added, coordinates", verdict(changed(lambda e: e["id"] in pw, chi=lambda e: pw[e["id"]])))
    add("the same, B counted as absolute", "added, coordinates", verdict(changed(lambda e: e["id"] in pw, chi=lambda e: pw[e["id"]]), classes="AB"))

    # errors
    q = V["sps_protons_270_minus_120"]
    a, b = q["details"]["two_pressures"]
    sps = abs(a - b) / 2 / q["prediction"]
    add("SPS protons with the spread of the two pressures as error", "added, errors", verdict(changed(lambda e: e["id"] == q["id"], R_error=sps)))
    add("SLC collisions, 'about 20%' taken as an absolute error", "added, errors",
        verdict(changed(lambda e: e["id"] == "slc_beamstrahlung", **{"class": "A", "R_error": 0.2})))
    add("all errors doubled", "added, errors", verdict(changed(lambda e: e["R_error"], R_error=lambda e: 2 * e["R_error"])))
    add("Poder 2018 as absolute, error of the prediction only", "added, errors",
        verdict(changed(lambda e: e["group"] == "gemini_2018b", **{"class": "A", "R_error": lambda e: e["R"] * {"poder_2018_LL": 0.05 / 0.42, "poder_2018_LL_with_G": 0.03 / 0.30}[e["id"]]})))
    for s in (0.1, 0.2):
        add(f"B absolute, common error of {100 * s:.0f}% added to it", "added, errors",
            verdict(changed(lambda e: e["class"] == "B" and e["R_error"], R_error=lambda e: math.hypot(e["R_error"], s)), classes="AB"))

    n_fixed = [c for c in cases.values() if c["kind"] == "fixed"]
    stable = {x: {"fixed": sum(x in c["O1_met"] for c in n_fixed), "tested in": sum(x in c["O1_lost_because_tested"] for c in n_fixed), "of": len(n_fixed)} for x in base["O1_met"]}

    # ------------------------------------------------------------------ damping times (O2)
    A = [e for e in E if e["table"] == "main" and e["class"] == "A" and e["R_error"]]
    sig = lambda e, k=1, s=0: (e["value"] - e["prediction"]) / math.hypot(k * e["error"], s * e["prediction"])
    over = lambda k=1, s=0, ids=A: [e["id"] for e in ids if abs(sig(e, k, s)) > 3 and abs(e["R"] - 1) > 0.02]
    vert = [e for e in A if e["quantity"] == "motion" and (e["id"].endswith("_v") or e["id"].endswith(("ev", "pv")) or "vertical" in e["id"])]
    hori = [e for e in A if e["quantity"] == "motion" and e not in vert]
    usual = lambda l: [e for e in l if "_tune" not in e["id"]]

    def mean(l):
        w = [e["R_error"] ** -2 for e in l]
        m = sum(x * e["R"] for x, e in zip(w, l)) / sum(w)
        s, c = sum(w) ** -0.5, sum(x * (e["R"] - m) ** 2 for x, e in zip(w, l))
        k = max(1, math.sqrt(c / (len(l) - 1))) if len(l) > 1 else 1
        need = lambda n: math.sqrt(max(0, ((1 - m) / n) ** 2 - (k * s) ** 2))
        return {"n": len(l), "R": m, "err": s, "chi2": c, "scale": k, "err_scaled": k * s, "sigma": (m - 1) / s, "sigma_scaled": (m - 1) / (k * s),
                "common_error_for_2_sigma": need(2), "common_error_for_3_sigma": need(3), "range": [min(e["R"] for e in l), max(e["R"] for e in l)]}

    ring = lambda l, g: [e for e in l if e["group"] == g]
    scan = [e for e in E if e["id"].startswith(("slc_damping_1992_tune", "slc_damping_1992_synchrotron"))]
    tx = [e for e in scan if e["id"].endswith("_h")]
    ty = [e for e in scan if e["id"].endswith("_v")]
    d = {"limit": {f"errors x {k:g}, common error {100 * s:g}%": over(k, s) for k, s in ((1, 0), (1.5, 0), (2, 0), (1, .03), (1, .05), (1, .1))},
         "usual settings only": over(ids=usual(A)),
         "vertical": {"all": mean(vert), "usual settings": mean(usual(vert)), "SLC": mean(ring(vert, "slc_ring")), "SLC, usual settings": mean(usual(ring(vert, "slc_ring"))),
                      "ATF": mean(ring(vert, "atf_ring")), "without the two beyond the limit": mean([e for e in usual(vert) if e["id"] not in over(ids=usual(A))]),
                      "SLC 1992, seven tunes": mean(ty)},
         "horizontal and longitudinal": {"usual settings": mean(usual(hori)), "SLC 1992 horizontal, seven tunes": mean(tx)},
         "tune scan": {"horizontal_ms": [min(e["value"] for e in tx), max(e["value"] for e in tx)], "horizontal_predicted_ms": tx[0]["prediction"],
                       "vertical_ms": [min(e["value"] for e in ty), max(e["value"] for e in ty)], "vertical_predicted_ms": ty[0]["prediction"],
                       "horizontal_beyond_limit": len(over(ids=tx)), "vertical_beyond_limit": len(over(ids=ty)), "n": len(tx)}}
    # energy: total power (heat, loss per turn) and light at one wavelength (SURF II) kept apart; entries of one place share their error; other absorption tables for the heat (Appendix C of the source, column "Biggs, new")
    def wmean(l):
        w = [x[1] ** -2 for x in l]
        return {"R": sum(a * x[0] for a, x in zip(w, l)) / sum(w), "err": sum(w) ** -0.5}
    val = lambda i: V[i]["R"]
    heat = ("als_heat_1.5GeV", "als_heat_1.9GeV", "als_heat_1.9GeV_filters")
    biggs = {"als_heat_1.5GeV": [.969, .953, .961], "als_heat_1.9GeV": [.994, .985, .985, .987, .993, .972, 1.026],
             "als_heat_1.9GeV_filters": [.939, .968, .935, .943, .939, .946, .947, .949, .972, .960, .962, .963, .999, .937, .957, .948]}
    lamps = [(val(i), math.sqrt(V[i]["R_error"] ** 2 - 0.01 ** 2)) for i in ("surf2_tungsten", "surf2_argon", "surf2_deuterium")]     # 1.0%: the ring's own share, Table 1
    surf = wmean(lamps)
    surf["err"] = math.hypot(surf["err"], 0.01)
    three = lambda h: wmean([(surf["R"], surf["err"]), (h, 0.03), (val("alba_loss_2018"), V["alba_loss_2018"]["R_error"])])
    m = lambda d: sum(d.values()) / len(d)
    d["energy"] = {"SURF II": surf, "heat, NIST tables": m({i: val(i) for i in heat}), "heat, Biggs tables": {i: sum(x) / len(x) for i, x in biggs.items()},
                   "three places, NIST tables": three(m({i: val(i) for i in heat})), "three places, Biggs tables": three(m({i: sum(x) / len(x) for i, x in biggs.items()}))}
    h3 = [(m({i: val(i) for i in heat}), 0.03), (val("alba_loss_2018"), V["alba_loss_2018"]["R_error"])]
    d["energy"]["total power, two places"] = wmean(h3)
    d["energy"]["total power, two places, Biggs tables"] = wmean([(m({i: sum(x) / len(x) for i, x in biggs.items()}), 0.03), h3[1]])
    ww = [x ** -2 for x in (surf["err"], 0.03, h3[1][1])]
    d["energy"]["weights of the two places"] = {"heat": h3[0][1] ** -2 / (h3[0][1] ** -2 + h3[1][1] ** -2), "ALBA": h3[1][1] ** -2 / (h3[0][1] ** -2 + h3[1][1] ** -2)}
    d["energy"]["highest absolute chi without ALBA"] = max(e["chi"] for e in A if e["group"] != "alba_streak")
    d["energy"]["weights of the three places"] = {n: x / sum(ww) for n, x in zip(("SURF II", "heat", "ALBA"), ww)}
    p = 2 * norm.sf(4.357)
    d["chance"] = {"n_usual": len(usual(A)), "n_all": len(A), "p_of_4.36_sigma": p, "expected_among_usual": p * len(usual(A))}
    # the loss per turn measured in the same ring fixes the vertical time: tau = 2 E T / U, U ~ E^4
    T = 35.26 / 299792458
    tau = lambda U_keV, En: 2 * En * 1e9 * T / (U_keV * 1e3 * (En / 1.21) ** 4) * 1e3
    En95 = (2 * T * 1.21**4 / (84.4e3 * V["slc_damping_1995_pv"]["prediction"] * 1e-3) * 1e9) ** (1 / 3)
    d["SLC loss per turn"] = {"tau_1.153_from_84.4": tau(84.4, 1.153), "tau_1.153_from_84.0": tau(84.0, 1.153), "energy_1995_from_prediction_GeV": En95,
                              "loss_needed_for_measured_vertical_keV": 84.4 * V["slc_damping_1995_pv"]["R"], "measured_keV": 84.0,
                              "energy_error_needed_percent": {i: 100 * (V[i]["R"] ** (1 / 3) - 1) for i in ("slc_damping_1995_pv", "atf_damping_off_vertical_first_set")}}
    rate = lambda i: (1 / V[i]["value"], V[i]["error"] / V[i]["value"] ** 2, 1 / V[i]["prediction"])
    w = {}
    for k in ("horizontal", "vertical_first_set", "vertical_second_set"):
        (m1, s1, p1), (m0, s0, p0) = rate("atf_damping_on_" + k), rate("atf_damping_off_" + k)
        w[k] = {"R": (m1 - m0) / (p1 - p0), "err": math.hypot(s1, s0) / (p1 - p0)}
    d["damping added by the wigglers, ATF"] = w

    # sum of the damping rates at the usual settings: the partition between the planes drops out (x+y+z exactly, x+y nearly)
    def combine(names):
        l = [CMP["damping_sums"][n] for n in names]
        q = [x["err"] ** -2 for x in l]
        m = sum(a * x["R"] for a, x in zip(q, l)) / sum(q)
        c = sum(a * (x["R"] - m) ** 2 for a, x in zip(q, l))
        k = max(1, math.sqrt(c / (len(l) - 1)))
        s = k * sum(q) ** -0.5
        return {"n": len(l), "R": m, "err_scaled": s, "sigma_scaled": (m - 1) / s, "chi2": c, "energy_error_that_does_it_percent": 100 * (1 - m ** (1 / 3))}
    S = CMP["damping_sums"]
    d["sum of rates"] = {"x+y+z": combine([n for n in S if n.endswith("x+y+z")]), "x+y": combine([n for n in S if n.endswith("x+y")]),
                         "x+y, SLC": combine([n for n in S if n.endswith("x+y") and n.startswith("SLC")]), "x+y, ATF": combine([n for n in S if n.endswith("x+y") and n.startswith("ATF")])}

    # ------------------------------------------------------------------ class B (S2): each question has its own predictions and its own count
    B = [r for r in CMP["rows"] if r["class"] == "B" and r["table"] == "main" and not r["id"].startswith("e144")]
    sr, fr = load("second_reading.json"), load("figure_readings.json")
    read = lambda f, names: max(abs(q["pixels_over_vector"] - 1) for r in sr if r["figure"] in f for n, q in r["ratio"].items() if n in names)
    first_, second_ = (fr[k]["readings"][0]["rows"] for k in ("tungsten_second_hand", "tungsten_second_reading"))
    READ = {"si_pos_2019": read(("na63_2019", "na63_2019_thin"), ("stochastic_beyond_LCFA", "no_reaction")), "c_el": read(("na63_2021_electrons",), ("stochastic", "LL_with_G", "no_reaction")),
            "w_": max(abs(p["value"] / p["theory"] / (q["value"] / q["theory"]) - 1) for p, q in zip(first_, second_)), "ge_": 0.0}       # germanium: errors of 4% and more, not read twice
    MT = {r["id"]: r for r in load("matched.json")["rows"]}
    rows = []
    for r in B:
        ap = r["approximations"]
        q = ap.get("4") or ap.get("3")
        if not q or not q.get("err"):      # no quantum curve (silicon 2021) or no error printed (silicon 2018)
            continue
        w = {"id": r["id"], "chi": r["chi"], "chi_power": r["chi_power"], "reading": next(v for k, v in READ.items() if r["id"].startswith(k)), "quantum": q}
        w |= {n: ap[k] for n, k in (("classical, no loss", "1"), ("classical, no loss, to E", "1 to E"), ("classical", "2"), ("classical, to E", "2 to E"), ("quantum light, no loss", "1q")) if k in ap}
        w["common_error_needed_for_2_sigma"] = math.sqrt(max(0, ((q["R"] - 1) / 2) ** 2 - q["err"] ** 2 - (w["reading"] * q["R"]) ** 2))
        rows.append(w)
    KIND = ("classical, no loss", "classical, no loss, to E", "classical", "classical, to E", "quantum light, no loss", "quantum")
    err = lambda w, k: math.hypot(w[k]["err"], w["reading"] * w[k]["R"], w[k].get("model", 0))
    z = lambda w, k, s=0, by=lambda R: 1: (w[k]["R"] - 1) / math.hypot(err(w, k), s * by(w[k]["R"]))
    for w in rows:
        w["sigma"] = {k: z(w, k) for k in KIND if k in w}
        w["sigma, printed error only"] = {k: (w[k]["R"] - 1) / w[k]["err"] for k in KIND if k in w}
    s2 = {}
    for s in (0, .05, .1, .15, .2, .3):                      # common error s of the height of the prediction; "scaled": error proportional to the measured value instead
        t = {}
        for k in KIND:
            l = [w for w in rows if k in w]
            t[k] = {"of": len(l), "beyond_3": [w["id"] for w in l if abs(z(w, k, s)) > 3], "beyond_3, scaled": [w["id"] for w in l if abs(z(w, k, s, abs)) > 3]}
        t["quantum, printed error only"] = [w["id"] for w in rows if abs((w["quantum"]["R"] - 1) / math.hypot(w["quantum"]["err"], s)) > 3]
        s2[f"{100 * s:.0f}%"] = t

    # one shared error of the height per data set: chi2 = sum((R - k)/err)^2 + ((k - 1)/s)^2, smallest over k
    SETS = {"tungsten": "w_", "germanium, pair spectrometer": "ge_pairs", "germanium, lead glass": "ge_glass", "silicon, 85 microrad beam": "85microrad", "silicon, 100 microrad beam": "100microrad", "diamond": "c_el"}
    joint = {}
    for n, f in SETS.items():
        joint[n] = {}
        for k in KIND:
            l = [w for w in rows if f in w["id"] and k in w]
            if not l:
                continue
            u = [err(w, k) ** -2 for w in l]
            free = sum(a * w[k]["R"] for a, w in zip(u, l)) / sum(u)
            c = lambda h: sum(a * (w[k]["R"] - h) ** 2 for a, w in zip(u, l))
            j = {"n": len(l), "height_if_free": free, "height_error": sum(u) ** -0.5, "chi2_if_free": c(free)}
            for s in (.1, .15, .3):
                h = (sum(a * w[k]["R"] for a, w in zip(u, l)) + s ** -2) / (sum(u) + s ** -2)
                x = c(h) + ((h - 1) / s) ** 2
                j[f"{100 * s:.0f}%"] = {"height": h, "chi2": x, "p": float(chi2.sf(x, len(l)))}
            joint[n][k] = j
    # silicon: an error of the response of the apparatus that differs from run to run (added after the second review: the entry angles differ, so a common height does not cover it)
    runs = {}
    for f in ("85microrad", "100microrad"):
        l = [w for w in rows if f in w["id"]]
        def fit(k, s):
            u = [1 / (err(w, k) ** 2 + (s * w[k]["R"]) ** 2) for w in l]          # s: a fraction of the measured value
            h = sum(a * w[k]["R"] for a, w in zip(u, l)) / sum(u)
            c = sum(a * (w[k]["R"] - h) ** 2 for a, w in zip(u, l))
            return {"height": h, "chi2": c, "dof": len(l) - 1, "p": float(chi2.sf(c, len(l) - 1))}
        runs[f] = {k: {f"{100 * s:g}%": fit(k, s) for s in (0, .02, .03, .05, .1)} for k in ("quantum light, no loss", "quantum")}
        s = 0.0
        while fit("quantum light, no loss", s)["p"] < 0.0027:
            s += 1e-4
        runs[f]["error per run at which the calculation without loss is off by 3 sigma only"] = s

    # shape of single spectra, height free in each: no error of the height and no difference between runs enters. Statistical errors as printed; the window 2 to 42 GeV is the one of the lower panel of the diamond figure
    def shape(d, m, w):
        ok = (d[:, 0] > w[0]) & (d[:, 0] < w[1]) & (d[:, 2] > 0)
        y, e, m = d[ok, 1], d[ok, 2], m[ok]
        o = {"dof": int(ok.sum()) - 1}
        for f in (0, .03, .05):                                       # f: further independent error of every point
            u = 1 / (e**2 + (f * y) ** 2)
            h = (u * m * y).sum() / (u * m * m).sum()
            o[f"chi2, {100 * f:g}% per point added"] = float((u * (y - h * m) ** 2).sum())
            if f == 0:
                o["height"] = float(h)
        return o
    cs, ss = load("case_spectrum.json"), load("silicon_spectra.json")["spectra"]
    dd = np.array(cs["data"])
    WIN = {"2 to 42 GeV": (2, 42), "all points": (.3, 100)}
    shapes = {"diamond": {n: {w: shape(dd, np.interp(dd[:, 0], *np.array(c).T), b) for w, b in WIN.items()} for n, c in cs["curves"].items()}}
    for n, q in ss.items():
        q = np.array(q)
        shapes["silicon " + n] = {k: {w: shape(q, q[:, i], b) for w, b in WIN.items()} for k, i in (("with loss", 3), ("without loss", 4))}

    # germanium: background measured once, at 120 GeV without the crystal: b = 1/1.125 of the signal of the unaligned crystal, used at all energies. Enhancement = (aligned/unaligned - b)/(1 - b)
    b0 = 1 / 1.125
    back = {"b": b0}
    for n, f in (("pair spectrometer", "ge_pairs"), ("lead glass", "ge_glass")):
        l = [w for w in rows if w["id"].startswith(f)]
        eta = {w["id"]: V[w["id"]]["value"] for w in l}
        def at(b, k):
            q = (1 - b0) / (1 - b)
            t = [((1 + (eta[w["id"]] - 1) * q) / eta[w["id"]], q) for w in l]                      # change of the value, of its error
            v = [(w[k]["R"] * a, math.hypot(w[k]["err"] * c, w[k].get("model", 0) * a)) for w, (a, c) in zip(l, t)]
            u = [e ** -2 for _, e in v]
            return {"common height": sum(a * r for a, (r, _) in zip(u, v)) / sum(u), "beyond 3": sum(abs(r - 1) > 3 * e for r, e in v)}
        back[n] = {k: {f"b {d:+.2f}": at(b0 + d, k) for d in (-.04, -.02, -.01, 0, .01, .02, .04)} for k in ("quantum", "classical")}
        for k in ("quantum", "classical"):
            g = np.arange(.5, .9985, .0002)
            back[n][k]["b that makes the common height 1"] = float(min(g, key=lambda b: abs(at(b, k)["common height"] - 1)))
    # tungsten: energies of the electrons left out of the classical spectrum or not, electrons that keep their distance from the row
    tung = {"factor_no_loss": [min(MT[i]["classical, no loss, full"] / MT[i]["quantum"] for i in MT if i[0] == "w"), max(1 / w["classical, no loss"]["R"] for w in rows if w["id"][0] == "w")],
            "R_no_loss": [f(w["classical, no loss"]["R"] for w in rows if w["id"][0] == "w") for f in (min, max)], "R_with_loss": [f(w["classical"]["R"] for w in rows if w["id"][0] == "w") for f in (min, max)],
            "R_with_loss_to_E": [f(w["classical, to E"]["R"] for w in rows if w["id"][0] == "w") for f in (min, max)],
            "old_rescaling_over_matched": [f(w["quantum"]["R"] * G(w["chi"]) / w["classical, no loss"]["R"] for w in rows if w["id"][0] == "w") for f in (min, max)],
            "smallest_sigma_with_loss": min(abs(w["sigma"]["classical"]) for w in rows if w["id"][0] == "w"),
            "own_over_printed": {n: [f(MT[i]["own_over_printed"] for i in MT if i.startswith(n) and MT[i]["E_GeV"] >= 20) for f in (min, max)] for n in ("w_", "ge_")},
            "fixed_distance_over_printed": [f(MT[i]["fixed distance"]["quantum"] / MT[i]["printed_quantum"] for i in MT if i[0] == "w") for f in (min, max)]}
    si = {w["id"]: {"quantum": w["quantum"]["R"], "loss_changes_prediction_by": 1 - w["quantum light, no loss"]["R"] / w["quantum"]["R"]} for w in rows if w["id"].startswith("si_pos_2019")}
    # pulsar models use the classical formula: what the class B entries of their regions say about it
    puls = []
    for r in CMP["rows"]:
        a = r["approximations"]
        if r["class"] == "B" and r["bin"] in ("II", "III") and ("1" in a or "1q" in a) and r["table"] == "main":
            puls.append({"id": r["id"], "bin": r["bin"], "chi": r["chi"], "no back-reaction": a.get("1"), "no back-reaction, quantum light": a.get("1q"), "Landau-Lifshitz, energy": a.get("2 computed"),
                         "no back-reaction beyond 3 sigma": bool(a.get("1", {}).get("err")) and abs(a["1"]["R"] - 1) > 3 * math.hypot(a["1"]["err"], a["1"]["model"])})
    top = {k: CMP["reach"]["A"][k][1] for k in ("chi", "gamma", "eta_lab")}
    fcc = next(r for r in U if r["name"] == "FCC-ee 175")
    over_top = {"chi": MEAN(fcc) / top["chi"], "gamma": gamma_of(fcc) / top["gamma"], "eta_lab": ETA * MEAN(fcc) * gamma_of(fcc) / top["eta_lab"],
                "chi, LEP 2": V["lep_loss_scale"]["chi"] / top["chi"], "chi, CLIC": 3.34 / top["chi"]}
    h = 1e-3
    slope = {x: 2 + (math.log(G(x * (1 + h))) - math.log(G(x * (1 - h)))) / (2 * h) for x in (0.012, 0.058, 0.482, 1.4, 2.98, 4.86)}

    out = {"base": base, "cases": cases, "O1_stability_fixed": stable, "damping": d, "class_B": {"rows": rows, "with_common_error": s2, "shared_height": joint, "tungsten_and_germanium": tung, "silicon_2019": si, "reading_error": READ, "silicon, error per run": runs, "shape of the spectra": shapes, "germanium background": back},
           "power_change_per_change_of_chi": slope, "sps_error_from_two_pressures": sps, "classical_formula_in_II_and_III": puls, "FCC-ee 175 GeV over highest absolute test": over_top,
           "quantum_correction_at": {str(x): 1 - G(x) for x in (1.9e-6, 4.7e-4, 7.4e-4)},
           "uses_gamma": {r["name"]: gamma_of(r) for r in U}, "uses_eta": {r["name"]: ETA * MEAN(r) * gamma_of(r) for r in U if gamma_of(r)}}
    (ROOT / "results" / "variations.json").write_text(json.dumps(out, indent=1) + "\n")
    print("BASE", json.dumps(base, indent=0))
    for n, c in cases.items():
        print(f"[{c['kind']}] {n}\n    lost {c['O1_lost']}\n    of these tested {c['O1_lost_because_tested']}\n    gained {c['O1_gained']}\n    grades {c['changed_grades']}\n    covered {c['covered']}")
    print("stability", stable); print("pulsars", json.dumps(puls)); print("above", over_top)
    print(json.dumps(d, indent=0)); print(json.dumps(s2, indent=0)); print(slope)
    for w in rows:
        print(w["id"], round(w["chi_power"], 3), {k: (round(w[k]["R"], 3), round(v, 2)) for k, v in w["sigma"].items()})
    print(json.dumps(joint)); print(tung); print(si); print(READ)
    for q in (runs, shapes, back):
        print(json.dumps(q, indent=0))


if __name__ == "__main__":
    main()
