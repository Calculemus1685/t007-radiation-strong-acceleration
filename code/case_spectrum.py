"""The one case drawn point by point in the paper: 80 GeV electrons in diamond (NA63 2021, Fig. 3); and the five silicon spectra of 2019 (Figs. 3 and 4), for the test of their shape.

Reads the measured points and the simulated curves off the vector figure with the functions of read_figures.py.
Needs the papers (fetch_literature.py na63_verif2021 na63_2019). Writes results/case_spectrum.json and results/silicon_spectra.json. Usage: python code/case_spectrum.py
"""
import json

import numpy as np

from read_figures import ROOT, curve, error_bars, paths

FIGS = json.loads((ROOT / "data" / "figures.json").read_text())
fig = FIGS["na63_2021_electrons"]
pp, panel = paths(ROOT / fig["pdf"], fig["page"]), fig["panels"][0]
d = error_bars(pp, panel, fig["data_colour"])
d = d[d[:, 0] > 0.3]
out = {"source": fig["source"], "x": "photon energy, GeV", "y": "radiated energy per electron and per GeV of photon energy, dimensionless",
       "data": [[round(float(v), 4) for v in r] for r in d], "columns": ["x", "value", "error"], "curves": {}}
for n, (col, dash) in fig["curves"].items():
    x, y = curve(pp, panel, col, dash)
    out["curves"][n] = [[round(float(a), 3), round(float(b), 4)] for a, b in zip(x, y)]
(ROOT / "results" / "case_spectrum.json").write_text(json.dumps(out, indent=1) + "\n")
print(len(d), "points;", {n: len(c) for n, c in out["curves"].items()})

si = {"source": "na63_2019, Figs. 3 and 4; 50 GeV positrons, silicon (110)", "columns": ["photon energy, GeV", "value", "printed error", "calculated with loss (beyond constant field)", "calculated without loss"], "spectra": {}}
for k in ("na63_2019", "na63_2019_thin"):
    pp = paths(ROOT / FIGS[k]["pdf"], FIGS[k]["page"])
    for panel in FIGS[k]["panels"]:
        d = error_bars(pp, panel, FIGS[k]["data_colour"])
        d = d[d[:, 0] > 0.3]
        c = [np.interp(d[:, 0], *curve(pp, panel, *FIGS[k]["curves"][n])) for n in ("stochastic_beyond_LCFA", "no_reaction")]
        si["spectra"][panel["name"]] = [[round(float(v), 4) for v in r] for r in np.column_stack([d, *c])]
(ROOT / "results" / "silicon_spectra.json").write_text(json.dumps(si, indent=1) + "\n")
print({n: len(r) for n, r in si["spectra"].items()})
