"""Every number meant for the paper, evaluated from results/ and data/ and compared with the value as printed
(tolerance: half a unit of the last digit).

Reads code/paper_claims.txt (id | printed value | expression), writes results/paper_numbers.json. Exit code 1 if one differs.
Usage: python code/check_numbers.py
"""
import json, math, sys

from compare import G, ROOT, load

D = lambda n: json.loads((ROOT / "data" / n).read_text())
M, CMP, VA, CR, PP, RU, SR = (load(n + ".json") for n in ("measurements", "comparison", "variations", "crystal_loss", "published_predictions", "ranges_of_use", "second_reading"))
CO, US = D("coordinates.json"), D("uses.json")
E = M["entries"]
V = {e["id"]: e for e in E}
MAIN = [e for e in E if e["table"] == "main"]
A = [e for e in MAIN if e["class"] == "A"]
AE = [e for e in A if e["R_error"]]
ROW = {r["id"]: r for r in CMP["rows"]}
AP = lambda i, k: ROW[i]["approximations"][k]
MA, DS = CMP["means_absolute"], CMP["damping_sums"]
DA, S2, JO, TU, SI = VA["damping"], *(VA["class_B"][k] for k in ("with_common_error", "shared_height", "tungsten_and_germanium", "silicon_2019"))
N3 = lambda s, k: len(S2[s][k]["beyond_3"])
HS, CB = load("heat_share.json"), VA["class_B"]
RUN, SH, BG = CB["silicon, error per run"], CB["shape of the spectra"], CB["germanium background"]
MT, SEARCH = load("matched.json")["rows"], D("search_log.json")
CASE, STAB = VA["cases"], VA["O1_stability_fixed"]
Gx = lambda x: next(g["exact"] for g in CO["G"] if abs(g["chi"] / x - 1) < 1e-6)
USE = {r["name"]: r for r in RU["ranges"]}
chi = lambda n: USE[n].get("chi_printed") or USE[n]["chi_computed"]
SCAT = US["scattering"]["own_test"]
CRY = lambda c, t, en, cut, m: next(x for x in CR["cases"] if (x["crystal"], x["thickness_mm"], x["E_GeV"], x["cut"], x["model"]) == (c, t, en, cut, m))["loss_percent"]
READ = lambda fig, names: [q["pixels_over_vector"] for r in SR if r["figure"] == fig for n, q in r["ratio"].items() if n in names]
FV = load("figure_values.json")
DIA = FV["diamond, area under the plotted spectrum, percent of the beam energy"]
PUB = [CRY(c, t, en, cut, "LL" if c == "Si" else "LLG") / q for c, t, en, cut, _, _, _, q in D("crystal_inputs.json")["published"]["rows"]]      # own over printed loss
R3 = {r["id"]: r for r in VA["class_B"]["rows"]}


def main():
    out, bad = {}, 0
    for i, line in enumerate((ROOT / "code" / "paper_claims.txt").read_text().splitlines(), 1):
        line = line.strip()
        if not line or line[0] == "#":
            continue
        k, s, e = (t.strip() for t in line.split(" | ", 2))
        assert k not in out, f"line {i}: {k} twice"
        try:
            v = float(eval(e))
        except Exception as x:
            v = None
            print(f"line {i} {k}: {type(x).__name__} {x}")
        m, _, p = s.lower().partition("e")
        tol = 0.5 * 10.0 ** (-(len(m.split(".")[1]) if "." in m else 0) + int(p or 0)) * 1.0001
        ok = v is not None and abs(v - float(s)) <= tol
        bad += not ok
        out[k] = dict(printed=s, value=v, source=e, ok=ok)
        if not ok:
            print(f"DIFFERS {k:34s} printed {s}, results give {v}")
    (ROOT / "results" / "paper_numbers.json").write_text(json.dumps(out, indent=1) + "\n")
    print(len(out), "numbers checked,", bad, "differ")
    sys.exit(bad > 0)


if __name__ == "__main__":
    main()
