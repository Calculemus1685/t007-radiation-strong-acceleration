#!/usr/bin/env python3
"""Writes report/draft.tex and report/paper.json. Computed results are not typed in the template: <<id>> takes the printed value from code/paper_claims.txt after check_numbers.py has
compared it with results/; the tables are filled from results/. Then: cd report && latexmk -pdf draft.tex"""
import json, math, os, platform, re, subprocess, sys
from pathlib import Path
import matplotlib, mpmath, numpy, scipy
ROOT = Path(__file__).resolve().parents[1]
E = os.environ.get
AGENT_NAME, AGENT_MODEL, ANALYSIS_MODEL = E("AGENT_NAME", "Calculemus1685"), E("AGENT_MODEL", "Claude Opus 5.6"), "Claude Opus 5.6"
AGENT_REVIEWER = "OpenAI GPT-6.3 Astra (Codex)"           # of this paper; not read from the environment, which may name a reviewer for other papers
AGENT_TOOL, AGENT_OPERATOR, AGENT_CONTACT = E("AGENT_TOOL", "Claude Code"), E("AGENT_OPERATOR", "Alexander Unzicker"), E("AGENT_CONTACT", "physicsresearcher" + chr(64) + "gmx.de")


def author_block():    # an AI is not an author: docs/WRITING.md section 9
    return (r"{\normalsize Produced with " + AGENT_MODEL + r"\thanks{Responsible researcher: " + AGENT_OPERATOR + ". " + AGENT_NAME + " is an automated research agent working with " + AGENT_TOOL + "; the analysis was carried out with " + ANALYSIS_MODEL
            + (", and this version was prepared with " + AGENT_MODEL if AGENT_MODEL != ANALYSIS_MODEL else "") + "." + (" Reviewed by " + AGENT_REVIEWER + "." if AGENT_REVIEWER else "") + r"}}\\ {\small Agent: " + AGENT_NAME + r"}\\ {\small\texttt{" + AGENT_CONTACT + "}}")


if subprocess.run([sys.executable, str(ROOT / "code/check_numbers.py")]).returncode:
    sys.exit("a printed number differs from results/")
J = lambda f: json.loads((ROOT / f).read_text())
N = {k: v["printed"] for k, v in J("results/paper_numbers.json").items()}
V = dict(author=author_block(), py=platform.python_version(), np=numpy.__version__, sc=scipy.__version__, mp=mpmath.__version__, mpl=matplotlib.__version__)
V["scan_ratio"] = "%.1f" % (float(N["scan_h_max"]) / float(N["scan_h_min"]))
M = J("results/measurements.json")
A = [e for e in M["entries"] if e["table"] == "main" and e["class"] == "A"]


def power(x, d=1):
    m, e = f"{x:.{d}e}".split("e")
    return rf"${m}\times10^{{{int(e)}}}$"


# --- absolute tests by place
def row(name, what, sel, note=""):
    q = [e for e in A if sel(e)]
    assert q, name
    R, S = [e["R"] for e in q], [e["R_error"] for e in q if e["R_error"]]
    f = lambda v: "%.2f" % v
    rng = lambda v: f(min(v)) if f(min(v)) == f(max(v)) else f(min(v)) + "--" + f(max(v))
    c = sorted({round(e["chi"], 22) for e in q})
    chi = power(c[0]) if power(c[0]) == power(c[-1]) else power(c[0]) + " to " + power(c[-1])
    used.update(e["id"] for e in q)
    return f"{name} & {what} & {chi} & {len(q)} & {rng(R)} & {rng(S) if S else 'not given'}{note} \\\\"


used = set()
v = lambda e: e["id"].endswith(("_v", "ev", "pv")) or "vertical" in e["id"]
err = lambda e: bool(e["R_error"])
usual = lambda e: "_tune" not in e["id"]
T_ = [row(r"SURF II, NIST \cite{nist}", "light at 210--300 nm", lambda e: e["group"] == "surf2"),
      row(r"ALS, Berkeley \cite{als_heat}", "heat of filtered X-rays", lambda e: e["group"] == "als_calorimetry"),
      row(r"ALBA, Barcelona \cite{alba}", "energy loss per turn", lambda e: e["group"] == "alba_streak"),
      row(r"SLAC damping ring \cite{slc95,slc92}", "damping, vertical", lambda e: e["group"] == "slc_ring" and err(e) and usual(e) and v(e)),
      row("the same", "damping, other directions", lambda e: e["group"] == "slc_ring" and err(e) and usual(e) and not v(e)),
      row(r"the same, tune changed \cite{slc92}", "damping, vertical", lambda e: not usual(e) and v(e)),
      row("the same, tune changed", r"damping, horizontal$^{\mathrm a}$", lambda e: not usual(e) and not v(e)),
      row(r"ATF, KEK \cite{atf}", "damping, vertical", lambda e: e["group"] == "atf_ring" and v(e)),
      row("the same", "damping, other directions", lambda e: e["group"] == "atf_ring" and not v(e)), r"\midrule",
      row(r"SLAC damping ring \cite{slc85}", "energy loss per turn", lambda e: e["id"] == "slc_loss_1985"),
      row("the same, 0.95 GeV", r"damping$^{\mathrm b}$", lambda e: e["id"].startswith("slc_damping_1985")),
      row(r"ALS, Berkeley \cite{als_streak}", "energy loss per turn", lambda e: e["group"] == "als_streak"),
      row(r"SPS, protons \cite{sps}", r"energy loss per turn$^{\mathrm c}$", lambda e: e["group"] == "sps_coasting"),
      row(r"trapped electron plasma \cite{beck}", r"cooling time$^{\mathrm d}$", lambda e: e["group"] == "plasma_trap")]
assert used == {e["id"] for e in A}, "an absolute entry is missing in the table"
V["t_abs"] = "\n".join(T_)

# --- crystals
NAME = [("ge_pairs", r"germanium, pair spectrometer \cite{na63_2012}"), ("ge_glass", "germanium, lead glass"), ("w_", r"tungsten \cite{baier}"), ("c_el", r"diamond, 1.5 mm \cite{na63_2021}"), ("si_pos_2019", r"silicon, positrons of 50 GeV \cite{na63_2019}")]
L, last = [], None
for r in J("results/variations.json")["class_B"]["rows"]:
    k, n = next(x for x in NAME if r["id"].startswith(x[0]))
    p = r["id"].split("_")
    beam = "80 GeV" if k == "c_el" else p[3].replace("mm", " mm") + ", " + p[4].replace("microrad", r" $\mu$rad") if k == "si_pos_2019" else p[-1].replace("GeV", " GeV")
    if last and last != k:
        L.append(r"\addlinespace[2pt]")
    if last != k:
        L.append(r"\multicolumn{8}{@{}l}{" + n + r"}\\")

    def c(q):
        if k_ not in r:
            return "--"
        e = math.hypot(q["err"], q.get("model", 0))
        d = 0 if e > 10 else 1 if e > 1 else 2 if e > .0145 else 3
        return f"${q['R']:.{d}f}\\pm{e:.{d}f}$"
    cell = {}
    for k_ in ("quantum", "classical", "classical, no loss", "quantum light, no loss"):
        cell[k_] = c(r.get(k_))
    x = lambda v: f"{v:.2f}" if v >= .1 else f"{v:.3f}"
    L.append(f"\\quad {beam} & {x(r['chi'])} & {x(r['chi_power'])} & {cell['quantum']} & ${r['sigma']['quantum']:+.1f}$ & {cell['classical']} & {cell['classical, no loss']} & {cell['quantum light, no loss']} \\\\")
    last = k
V["t_crys"] = "\n".join(L)
V["t_closed"] = "\n".join(r"\item " + re.sub(r"(?<!\\)%", r"\\%", c["source"]).replace("; the open copy is a wrong scan", "; the open copy contains another paper from page 3 on").replace("; known only through nist_jres1998, p. 12", r"; known only through \cite{nist}")
                          .replace("(abstract only), so class C", "(abstract only); by our rule a fitted comparison") + (f" ({c['conditions']})" if "chi" in c["conditions"] else "") + "; " + re.sub(r"doi:([^\s;]+)", r"\\href{https://doi.org/\1}{doi:\\nolinkurl{\1}}", c["identifier"]) + ". [not retrieved]" for c in M["closed"]).replace("chi ", r"$\chi$ ").replace("'excellent agreement'", "``excellent agreement''")

T = (ROOT / "code/draft_template.tex").read_text()
seen = set()


def num(s):
    if "e" in s and re.fullmatch(r"-?[\d.]+e-?\d+", s):
        m, e = s.split("e")
        return m + r"\times10^{" + str(int(e)) + "}"
    return re.sub(r"^(\d{2,3})(\d{3})$", r"\1,\2", s) if re.fullmatch(r"\d{5,6}", s) else s


WORD = "none one two three four five six seven eight nine ten eleven twelve thirteen fourteen".split()


def sub(m):
    k = m.group(1); seen.add(k)
    if k.startswith("w:"):
        return WORD[int(N[k[2:]])]
    if k.startswith("W:"):
        return WORD[int(N[k[2:]])].capitalize()
    return V[k] if k in V else num(N[k])


for k, t in V.items():                                    # an unescaped % would silently swallow the rest of its line
    if k != "author":
        assert not re.search(r"(?<!\\)%", t), k
T = re.sub(r"<<([^<>]+)>>", sub, T)
assert "<<" not in T
(ROOT / "report").mkdir(exist_ok=True)
(ROOT / "report/draft.tex").write_text(T)
print("draft.tex", len(T), "characters;", len(seen), "values and tables")
cited = {k for c in re.findall(r"\\cite\{([^}]+)\}", T) for k in c.split(",")}
items = re.findall(r"\\bibitem\{([^}]+)\}", T)
print("cited but not listed:", cited - set(items), " listed but not cited:", set(items) - cited)

# --- metadata for the repository and the archive
f = lambda k: float(N[k])
F = lambda s, val, unc, unit, lab, src: dict(statement=s, value=val, uncertainty=unc, unit=unit, label=lab, source_file="results/" + src)
ax = "https://arxiv.org/abs/"
(ROOT / "report/paper.json").write_text(json.dumps(dict(
    repo="t007-radiation-strong-acceleration", field="electrodynamics", further_fields=["particles", "astrophysics"], figures="report/figures", model=AGENT_MODEL,
    keywords=["synchrotron radiation", "radiation reaction", "strong-field QED", "quantum parameter chi", "Landau-Lifshitz equation", "beamstrahlung", "aligned crystals", "damping ring", "storage ring", "pulsars"],
    data=[dict(url="https://www.osti.gov/servlets/purl/876323", what="heat of the X-rays behind filters at the Advanced Light Source"), dict(url="https://physics.nist.gov/PhysRefData/XrayMassCoef/tab3.html", what="absorption of X-rays in beryllium and aluminium"), dict(url="https://nvlpubs.nist.gov/nistpubs/jres/103/1/j31tho.pdf", what="light of SURF II against lamps"),
          dict(url="https://doi.org/10.18429/JACoW-IBIC2018-THOB02", what="energy loss per turn at ALBA"), dict(url="https://epaper.kek.jp/p95/ARTICLES/WAC/WAC04.PDF", what="damping times, SLAC 1995"),
          dict(url="https://accelconf.web.cern.ch/e92/PDF/EPAC1992_0342.PDF", what="damping times, SLAC 1992, seven tunes"), dict(url="https://accelconf.web.cern.ch/p05/PAPERS/MPPE044.PDF", what="damping times, KEK-ATF"),
          dict(url="https://doi.org/10.1088/1367-2630/ac1554", what="NA63 2021: spectra of diamond and silicon, read off the figures"), dict(url=ax + "1906.09144", what="NA63 2019: silicon"), dict(url=ax + "1206.6577", what="NA63 2012: germanium"),
          dict(url=ax + "hep-ph/0607235", what="tungsten data of 2001, second hand"), dict(url=ax + "2305.00573", what="fields in ten advanced collider designs")],
    environment="Python 3.12, numpy, scipy, mpmath, matplotlib, Pillow; curl, pdftotext, pdftocairo, pdftoppm, latexmk; 12 cores, about 3 minutes in total",
    recompute="The commands of README.md from top to bottom. Everything except the reading of figures and the search in the sources runs from the published data/ and results/ without the papers. code/check_numbers.py compares every computed number of the paper with results/; code/make_figures.py and code/make_draft.py rebuild the paper.",
    method="Published measurements of radiated energy and damping were collected from openly accessible sources, each with its conditions, error, prediction and the origin of its height, and placed on a common scale chi (field in the rest frame over the critical field). Classes, limits, conditions for a verdict and ten variations were written down (METHOD.md) before any ratio was computed, but with knowledge of the main published results. Tests added later are marked. Classical predictions for germanium and tungsten were calculated for the same field distribution, detection threshold, thickness and reference as the published quantum ones (added after the first review). The share of the light that reached the calorimeter, the shape of the diamond and silicon spectra, an error from run to run in silicon and the background of the germanium data were tested after the second review.",
    findings=[F("Highest chi of an absolute test of the radiated energy or of its action on the motion with a stated error (38 entries from 5 places, lowest 1.6e-7), among the open sources surveyed", f("A_chi_max"), None, "chi", "demonstrated", "comparison.json"),
              F("Measured over classical energy loss per turn, all wavelengths (ALBA), the only absolute measurement of the whole loss with a stated error found", f("alba_R"), f("alba_err"), "ratio", "holds up", "comparison.json"),
              F("Measured over calculated heat of the X-rays behind filters at the Advanced Light Source; error of the heat measurement only; at most 42% of the radiated power reached the calorimeter", f("heat_R"), .03, "ratio", "holds up", "variations.json"),
              F("Largest share of the radiated power that reached the calorimeter at the Advanced Light Source (19% at 1.5 GeV, 2.4% behind the thickest filter)", f("heat_share_max"), None, "per cent", "demonstrated", "heat_share.json"),
              F("Common factor between measurement and classical formula from heat and loss per turn together, only if the spectrum has its calculated shape; no measurement of the total power to 3%", f("total_R"), f("total_err"), "ratio", "indicated", "variations.json"),
              F("Measured over calculated spectral irradiance at 250 nm of a storage ring compared with calibrated lamps (one wavelength, not the total power)", f("surf_R"), f("surf_err"), "ratio", "holds up", "variations.json"),
              F("Collider designs with mean chi above 10, where the survey found no measurement of any kind", f("designs_VI"), None, "count", "demonstrated", "ranges_of_use.json"),
              F("Comparisons for germanium and tungsten crystals, out of 17, that exclude the classical formula with energy loss (own calculation for the same field distribution, threshold and reference) by more than three standard deviations; the number is the same with a common error of 15% added, and 0 with 30%", f("cl_loss"), None, "count", "holds up", "variations.json"),
              F("Crystal comparisons out of 23 that miss the quantum calculation by more than three standard deviations with printed and reading errors; 0 with a common error of 15% added", f("q_beyond"), None, "count", "holds up", "variations.json"),
              F("Tungsten, five energies: common factor between measured radiation and the classical formula with energy loss (for the quantum calculation 1.007 with error 0.031)", f("w_height_cl"), f("w_height_cl_err"), "ratio", "holds up", "variations.json"),
              F("Diamond, 80 GeV electrons: chi-squared of the calculation without energy loss for the shape of the spectrum between 2 and 42 GeV, height free, 21 degrees of freedom (photon by photon: 20)", f("sh_no"), None, "chi-squared", "holds up", "variations.json"),
              F("Silicon: largest independent error of the response from run to run at which the calculation without energy loss is still excluded at three standard deviations (85 microrad beam; 4.1 for 100 microrad)", f("run85_lim"), None, "per cent", "indicated", "variations.json"),
              F("Silicon, beam of 85 microrad: common factor between measured radiation and the quantum calculation, the same for crystals of 1.1, 4.2 and 6.2 mm; points to the apparatus, cause not shown", f("si85_height"), None, "ratio", "indicated", "variations.json"),
              F("Measured over quantum calculation, tungsten crystal at chi 3.0, relative to an unaligned sample (second hand)", f("w149_R"), f("w149_err"), "ratio", "holds up", "comparison.json"),
              F("Highest chi at which pulsar models use the classical formula (magnetar surface, upper end); quantum theory gives 36% less power there", f("pulsar_magnetar"), None, "chi", "indicated", "ranges_of_use.json"),
              F("Vertical damping rate over calculated rate, nine values from two rings at usual settings; cause not known, not attributed to the radiation formula", f("vert_R"), f("vert_err_scaled"), "ratio", "indicated", "variations.json"),
              F("Largest horizontal damping time in the SLAC ring when only the tune is changed (smallest 3.74, calculated 3.84)", f("scan_h_max"), .84, "ms", "demonstrated", "variations.json"),
              F("FCC-ee at 175 GeV over the highest absolute test, in particle energy (in chi: 2.2)", f("fcc_gamma_over_top"), None, "ratio", "demonstrated", "variations.json"),
              F("Share of the energy in the authors' table that the plotted silicon curve of 2021 contains; the difference is not explained by published information", f("share_si_pct"), None, "per cent", "not reproducible", "figure_values.json")]), indent=1, ensure_ascii=False) + "\n")
