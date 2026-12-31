"""Are the numbers typed into data/ really in the sources? Searches the text of the fetched papers for each printed string.

Tables that exist only as scans cannot be searched; they are listed as 'image' with the page that was looked at.
Needs pdftotext and the PDFs from fetch_literature.py. Writes results/source_checks.json. Usage: python code/check_sources.py
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT = [  # source key, what, regular expressions that must all be found (white space is one blank)
    ("loss_als_pac2001", "94 against 92 keV per turn", [r"about 94 keV", r"92 keV"]),
    ("damping_slc_pac95", "calculated damping times, SLC 1995", [r"3\.52", r"3\.56", r"1\.79", r"standard deviation of the corresponding set"]),
    ("damping_slc_epac92", "damping times at seven tunes", [r"3\.86f0\.08", r"4\.40f0\.17", r"9\.31f0\.84", r"4\.12f0\.09", r"1 % change of particle momentum"]),
    ("damping_atf2005", "ATF, measured and calculated", [r"31\.1\+/-0\.59", r"17\.2\+/-0\.43", r"22\.2 ?\+/-0\.38", r"28\.5 ms", r"21\.1 ms", r"in good agreement with the SAD"]),
    ("iota_track2020", "IOTA", [r"2\.730\(32\)", r"1\.28\(6\)", r"7\.6% correction", r"97\.90"]),
    ("sps_ions_pac97", "SPS protons and ions", [r"741\.3", r"287\.8", r"113\.4"]),
    ("ilc_clic_beambeam", "chi of ILC 1 TeV and CLIC", [r"0\.27 3\.34", r"0\.94 10\.9"]),
    ("fcc_oide2016", "FCC-ee", [r"11\.190", r"0\.0346 7\.47"]),
    ("barklow2023", "chi of ten advanced designs", [r"15 78 867 6590 1 6 515 2 37 22466", r"58\.07 33\.53 15 1\.01 58\.07 33\.53 1\.01 50\.55 9\.77 1\.01"]),
    ("cepc_beamstr", "chi of LEP2, CEPC, ILC", [r"0\.25 4\.7 200 620"]),
    ("mami_isr2017", "radiative tail", [r"few parts per thousand"]),
    ("babar_isr2023", "BaBar", [r"0\.763 ?± ?0\.019", r"0\.96 ?± ?0\.03", r"1\.061 ± 0\.015"]),
    ("baier_2006", "field of the tungsten crystal, Table 1", [r"W 293 413 39\.7 0\.108 0\.115 7\.43 0\.76 34\.8"]),
    ("na63_2012", "field of the germanium crystal, thresholds, classical shape", [r"V0 = 110 eV", r"0\.337 ?Å, and x0 = 15\.8", r"2 GeV for LG measurements and 18 GeV for PS", r"classical formula is clearly inadequate"]),
    ("na63_2020", "beams of the silicon experiment", [r"slightly tilted", r"generally are larger", r"3/4"]),
    ("na63_verif2021", "diamond, 80 GeV", [r"80 GeV electrons traversing a 1\.5 mm thick diamond"]),
]
IMAGE = [("damping_slc_pub3690", 1, "84.0 and 84.4 keV per turn; vertical damping 3.4 against 3.45 ms; 0.95 GeV: 6.7, 4.6 against 6.4, 7.1 ms"),
         ("damping_slc_epac92", 2, "Tables 1 and 2, all values (phase 4)"),
         ("damping_atf2005", 3, "Tables 2 and 3"), ("calorimetry_osti876323", 69, "Appendix C"), ("nist_jres1998", 11, "Table 2")]


def main():
    out, bad = [], 0
    for key, what, pats in TEXT:
        pdf = ROOT / "literature" / "pdf" / key / "paper.pdf"
        both = ""
        for opt in ([], ["-layout"]):
            both += " ".join(subprocess.run(["pdftotext", *opt, str(pdf), "-"], capture_output=True, text=True, check=True).stdout.split()) + " "
        for p in pats:
            ok = bool(re.search(p, both))
            bad += not ok
            out.append({"source": key, "what": what, "pattern": p, "found": ok})
            if not ok:
                print("NOT FOUND", key, p)
    out += [{"source": k, "page": p, "what": w, "found": "read on the page image"} for k, p, w in IMAGE]
    (ROOT / "results" / "source_checks.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(len(out) - len(IMAGE), "strings searched,", bad, "not found;", len(IMAGE), "tables read on images")
    sys.exit(bad > 0)


if __name__ == "__main__":
    main()
