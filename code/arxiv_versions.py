"""Reads the version and date stamp on page 1 of every arXiv paper fetched (needs literature/). Writes data/arxiv_versions.json: key -> stamp.
Usage: python -I code/arxiv_versions.py"""
import csv, json, re, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
out, missing = {}, []
for r in csv.DictReader(open(ROOT / "code/sources.csv")):
    f = ROOT / "literature/pdf" / r["key"] / r["file"]
    if "arxiv.org" not in r["url"] or not f.exists():
        continue
    t = subprocess.run(["pdftotext", "-l", "1", "-raw", str(f), "-"], capture_output=True, text=True).stdout
    m = re.search(r"arXiv:\s*([\w.\-/]+v\d+)\s*\[?[^\]\n]*\]?\s*(\d{1,2} \w{3} \d{4})?", t)
    if m:
        out[r["key"]] = " ".join(x for x in m.groups() if x)
    else:
        missing.append(r["key"])
(ROOT / "data/arxiv_versions.json").write_text(json.dumps(dict(stamps=out, no_stamp_found=missing), indent=1) + "\n")
print(len(out), "stamps; none found:", missing)
