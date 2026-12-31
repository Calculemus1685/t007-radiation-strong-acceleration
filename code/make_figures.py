"""The figures of the paper -> report/figures/*.pdf; numbers drawn or quoted that are in no other result file -> results/figure_values.json.
Works from results/ and data/, without the papers. Usage: python code/make_figures.py"""
import json
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
from matplotlib.lines import Line2D
from compare import BOUNDS, G, ROOT, load

OUT = ROOT / "report/figures"; OUT.mkdir(parents=True, exist_ok=True)
BL, OR, AQ, INK, GR, SH = "#257de0", "#f47230", "#00a888", "#191919", "#666666", "#eef0f3"
plt.rcParams.update({"font.size": 9, "font.family": "serif", "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .7, "legend.frameon": False, "legend.fontsize": 7.8,
                     "xtick.direction": "in", "ytick.direction": "in", "pdf.fonttype": 42, "axes.labelcolor": INK, "text.color": INK})
save = lambda f, n: (f.savefig(OUT / (n + ".pdf"), bbox_inches="tight", metadata={"CreationDate": None}), plt.close(f))
E = [e for e in load("measurements.json")["entries"] if e["table"] == "main"]
ROW = {r["id"]: r for r in load("comparison.json")["rows"]}
USE = load("ranges_of_use.json")["ranges"]
STYLE = {"A": ("o", BL, "absolute"), "B": ("s", OR, "relative to a comparison sample"), "C": ("^", AQ, "with a fitted quantity")}
fv = {}


# ---------- 1. the map ----------
def the_map():
    f, (u, a) = plt.subplots(2, 1, figsize=(6.6, 5.3), sharex=True, gridspec_kw=dict(height_ratios=[1, 2.1], hspace=.06))
    lim = (1e-9, 1e5)
    # ranges of use
    def rng(names):
        c = [r.get("chi_printed") or r["chi_computed"] for r in USE if names(r)]
        return sorted(c)
    rows = [("storage rings (classical)", rng(lambda r: r["use"] == "storage rings")),
            ("pulsar models (classical)", rng(lambda r: r["use"] == "pulsars" and r["formula"] == "classical")),
            ("circular colliders, collisions", rng(lambda r: r["name"] in ("LEP2", "CEPC 240", "FCC-ee 365"))),
            ("linear colliders, collisions", rng(lambda r: r["name"].startswith(("ILC", "CLIC")))),
            ("plasma and advanced colliders", rng(lambda r: r["name"].startswith(("plasma", "structure", "laser"))))]
    for i, (n, c) in enumerate(rows):
        y = len(rows) - 1 - i
        u.fill_between([c[0] * .8, c[-1] * 1.25], y - .3, y + .3, color="#c9d3de", lw=0)
        u.plot(c, [y] * len(c), "|", color=INK, ms=7, mew=1)
        left = c[0] > 1e-3
        u.text(c[0] * .5 if left else c[-1] * 2, y, n, ha="right" if left else "left", va="center", fontsize=7.8, bbox=dict(fc="white", ec="none", pad=1))
    u.set(ylim=(-.6, len(rows) - .1), yticks=[]); u.spines["left"].set_visible(False)
    u.set_ylabel("where it is used", labelpad=33)
    # measurements
    for k, (m, col, lab) in STYLE.items():
        q = [e for e in E if e["class"] == k and e["chi"] and e["chi"] > lim[0]]
        w = [e for e in q if e["R_error"]]
        for e in w:
            if e["chi_max"] > 1.2 * e["chi"]:
                a.plot([e["chi"], e["chi_max"]], [e["R_error"] / e["R"]] * 2, color=col, lw=.8, zorder=2)
        a.scatter([e["chi"] for e in w], [e["R_error"] / e["R"] for e in w], marker=m, s=30, color=col, ec="white", lw=.6, zorder=3, label=lab)
        n = [e for e in q if not e["R_error"]]
        a.scatter([e["chi"] for e in n], [4.2] * len(n), marker=m, s=28, facecolor="white", ec=col, lw=1.1, zorder=3)
    d = [e for e in E if e["class"] == "D" and e["chi"] and e["chi"] > lim[0]]
    a.scatter([e["chi"] for e in d], [4.2] * len(d), marker="x", s=22, color=GR, lw=1, zorder=3, label="agreement or misfit without a number")
    a.axhspan(2.9, 6.2, color=SH, lw=0, zorder=0); a.text(7e4, 4.2, "no error given", va="center", ha="right", fontsize=7.8, color=GR)
    a.axhspan(.1, .3, color="#f6f7f9", lw=0, zorder=0)
    a.axhline(.1, color=GR, lw=.6, ls=(0, (4, 3))); a.text(7e4, .088, "10%: limit for \"tested\"", va="top", ha="right", fontsize=7.8, color=GR)
    for ax in (u, a):
        for b in BOUNDS.values():
            ax.axvline(b, color="#b9bec5", lw=.6, zorder=0)
    for n, x in zip(("I", "II", "III", "IV", "V", "VI"), (1e-6, 5.7e-3, 6.2e-2, .45, 3.2, 1e3)):
        u.text(x, len(rows) - .05, n, ha="center", va="bottom", fontsize=8, color=GR)
    a.set(xscale="log", yscale="log", xlim=lim, ylim=(4e-4, 6.2), xlabel=r"$\chi$: field in the rest frame over the critical field", ylabel="relative error of measured/predicted")
    a.set_yticks([.001, .01, .1, 1], ["0.1%", "1%", "10%", "100%"])
    a.legend(loc="lower right", bbox_to_anchor=(1, .02), handletextpad=.3)
    save(f, "map")


# ---------- 2. measured over predicted ----------
def ratio():
    f, (a, b) = plt.subplots(1, 2, figsize=(6.6, 3.5), gridspec_kw=dict(width_ratios=[1, 1.35], wspace=.24))
    A = [e for e in E if e["class"] == "A" and e["R_error"]]
    kinds = [("energy, heat or light", lambda e: e["quantity"] == "energy", "o", BL, True),
             ("damping, vertical", lambda e: vertical(e) and "_tune" not in e["id"], "v", OR, True),
             ("damping, other directions", lambda e: e["quantity"] == "motion" and not vertical(e) and "_tune" not in e["id"], "D", AQ, True),
             ("damping, ring tune changed", lambda e: "_tune" in e["id"], "d", GR, False)]
    for lab, sel, m, col, full in kinds:
        q = [e for e in A if sel(e)]
        rk = {}
        for e in q:                                             # entries of one ring have the same chi: spread sideways
            rk.setdefault(round(np.log10(e["chi"]), 2), []).append(e)
        xs, ys, es = [], [], []
        off = {"o": 0, "v": .03, "D": -.03, "d": .16}[m]
        for lc, g in rk.items():
            for i, e in enumerate(g):
                xs.append(10 ** (lc + off + (i - (len(g) - 1) / 2) * .016)); ys.append(e["R"]); es.append(e["R_error"])
        a.errorbar(xs, ys, es, fmt=m, ms=4.2, color=col, mfc=col if full else "white", mew=.9, lw=.8, label=lab, zorder=3 if full else 2)
    a.axhline(1, color=INK, lw=.7)
    a.set(xscale="log", xlim=(1.2e-7, 3e-6), ylim=(.15, 1.42), xlabel=r"$\chi$", ylabel="measured / predicted power", title="absolute tests")
    a.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    a.set_xticks([2e-7, 5e-7, 1e-6, 2e-6], [r"$2\!\cdot\!10^{-7}$", r"$5\!\cdot\!10^{-7}$", r"$10^{-6}$", r"$2\!\cdot\!10^{-6}$"])
    a.legend(loc="lower left", fontsize=7, handletextpad=.2, labelspacing=.3)
    omitted = 0
    for r in load("variations.json")["class_B"]["rows"]:
        if r["quantum"]["err"] / r["quantum"]["R"] > .5:
            omitted += 1; continue
        glass = r["id"].startswith("ge_glass")
        for k, m, col, mfc, dx in (("classical, no loss", "v", OR, "white", .97), ("classical", "s", OR, OR, 1), ("quantum light, no loss", "D", AQ, "white", 1), ("quantum", "o", BL, BL, 1.03)):
            if k in r:
                b.errorbar(r["chi_power"] * dx * (1.07 if glass else 1), r[k]["R"], np.hypot(r[k]["err"], r[k].get("model", 0)), fmt=m, ms=4.2, color=col, mfc=mfc, mew=.9, lw=.8, alpha=.45 if glass else 1, zorder=3)
    fv["crystal entries not drawn"] = omitted
    b.axhline(1, color=INK, lw=.7)
    b.set(xscale="log", yscale="log", xlim=(.018, 9), ylim=(.018, 3), xlabel=r"$\chi$, mean weighted with the radiated power", title="crystals, relative tests")
    b.set_yticks([.03, .1, .3, 1, 3], ["0.03", "0.1", "0.3", "1", "3"])
    b.legend(handles=[Line2D([], [], marker="o", ls="", color=BL, ms=4.2, label="quantum"),
                      Line2D([], [], marker="s", ls="", color=OR, ms=4.2, label="classical, with energy loss"),
                      Line2D([], [], marker="v", ls="", color=OR, mfc="white", ms=4.2, label="classical, without energy loss"),
                      Line2D([], [], marker="D", ls="", color=AQ, mfc="white", ms=4.2, label="quantum light, without energy loss"),
                      Line2D([], [], marker="o", ls="", color=BL, alpha=.45, ms=4.2, label="pale: lead glass detector")], loc="lower left", fontsize=7, handletextpad=.2, labelspacing=.3, bbox_to_anchor=(0, .0))
    for ax in (a, b):
        ax.title.set_fontsize(9)
    save(f, "ratio")


def vertical(e):
    i = e["id"]
    return e["quantity"] == "motion" and (i.endswith(("_v", "ev", "pv")) or "vertical" in i)


# ---------- 3. one case: 80 GeV electrons in diamond ----------
def case():
    q = json.loads((ROOT / "results/case_spectrum.json").read_text())
    d = np.array(q["data"])
    f, (a, b) = plt.subplots(2, 1, figsize=(5.4, 4.5), sharex=True, gridspec_kw=dict(height_ratios=[2.3, 1], hspace=.08))
    lines = [("no_reaction", "no loss of energy along the path", GR, (0, (6, 2))), ("LL", "loss by the classical formula", OR, (0, (1.2, 1.2))),
             ("LL_with_G", "loss with quantum factor", BL, "-"), ("stochastic", "photon by photon", AQ, (0, (5, 1.5, 1, 1.5)))]
    for k, lab, col, ls in lines:
        c = np.array(q["curves"][k])
        a.plot(c[:, 0], c[:, 1], color=col, ls=ls, lw=1.6, label=lab)
        ok = (d[:, 0] > 2) & (d[:, 0] < 42)
        b.plot(d[ok, 0], np.interp(d[ok, 0], c[:, 0], c[:, 1]) / d[ok, 1], color=col, ls=ls, lw=1.3)
        fv.setdefault("diamond, area under the plotted spectrum, percent of the beam energy", {})[k] = float(np.trapezoid(c[:, 1], c[:, 0]) * 1.5 / 80 * 100)
    fv["diamond, area under the plotted spectrum, percent of the beam energy"]["data"] = float(np.trapezoid(d[:, 1], d[:, 0]) * 1.5 / 80 * 100)
    a.errorbar(d[:, 0], d[:, 1], d[:, 2], fmt="o", ms=3.2, color=INK, lw=.8, label="measured", zorder=4)
    b.fill_between(d[ok, 0], 1 - d[ok, 2] / d[ok, 1], 1 + d[ok, 2] / d[ok, 1], color="#d5d9de", lw=0)
    b.axhline(1, color=INK, lw=.7)
    a.set(ylabel="radiated power per photon energy\n(1/mm, as plotted by the source)", ylim=(0, 1.05)); a.legend(loc="upper right")
    b.set(xlabel="photon energy (GeV)", ylabel="calculated /\nmeasured", yscale="log", ylim=(.3, 4.5), xlim=(0, 80))
    b.set_yticks([.5, 1, 2, 4], ["1/2", "1", "2", "4"]); b.minorticks_off()
    save(f, "diamond")


# ---------- 4. damping times against the tune of the ring ----------
def tune():
    q = [e for e in E if e["id"].startswith("slc_damping_1992_tune")]
    s = [e for e in E if e["id"].startswith("slc_damping_1992_synchrotron")]
    f, a = plt.subplots(figsize=(4.6, 2.9))
    for end, m, col, lab, dx in (("_h", "D", AQ, "horizontal", -.0008), ("_v", "v", OR, "vertical", .0008)):
        g = [(float(e["id"].split("tune")[1].split("_")[0].rstrip("ab")), e) for e in q if e["id"].endswith(end)] + [(8.289, e) for e in s if e["id"].endswith(end)]
        a.errorbar([t + dx for t, _ in g], [e["value"] for _, e in g], [e["error"] for _, e in g], fmt=m, ms=4.6, color=col, lw=.9, label=lab)
    a.axhline(q[0]["prediction"], color=INK, lw=.8, ls=(0, (4, 2)))
    a.text(8.309, 3.45, "calculated", ha="right", va="top", fontsize=7.8)
    a.set(xlabel="tune (transverse oscillations per turn)", ylabel="damping time (ms)", ylim=(0, 10.8), xlim=(8.178, 8.312)); a.legend(loc="upper right")
    save(f, "tune")


the_map(); ratio(); case(); tune()
r = json.loads((ROOT / "results/figure_readings.json").read_text())["na63_2021_positrons"]["readings"][0]
fv["silicon 2021, area under the plotted Landau-Lifshitz curve, percent of the beam energy"] = r["measured_sum"] / r["ratio"]["LL"]["R"] * 6.2 / 50 * 100
t = json.loads((ROOT / "data/ring_model.json").read_text())
fv["SLC ring, loss per turn at 1.21 GeV from the soft-edge model, keV"] = t["soft_edge"]["loss_keV"] * (1.21 / t["E_GeV"]) ** 4
fv["SLC ring, loss per turn, soft over hard edge"] = t["soft_edge"]["loss_keV"] / t["hard_edge"]["loss_keV"]
fv["share of the energy of the table that the plotted curve holds"] = {"diamond": fv["diamond, area under the plotted spectrum, percent of the beam energy"]["LL_with_G"] / (.93 * 54),
    "silicon": fv["silicon 2021, area under the plotted Landau-Lifshitz curve, percent of the beam energy"] / (.84 * 20)}
(ROOT / "results/figure_values.json").write_text(json.dumps(fv, indent=1) + "\n")
print(json.dumps(fv, indent=1))
