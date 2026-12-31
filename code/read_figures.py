"""Read data points and curves off published figures that are stored as vector graphics.

Coordinates come from the drawing commands in the PDF, not from pixels. The axes are calibrated
with the frame of each panel (data/figures.json). Output: results/figure_readings.json with
 - 'points' figures: value, error bar and curve at each point;
 - 'spectra' figures: the measured spectrum summed over photon energy, divided by each simulated
   curve summed at the same photon energies. The power spectrum summed over photon energy is the
   radiated energy, so this is measured over predicted energy (class B: the height of the
   simulation or of the data was set with a run on amorphous material).
Needs pdftocairo (poppler) and the PDFs from fetch_literature.py.  Usage: python code/read_figures.py
"""
import json, re, subprocess, tempfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
NUM = re.compile(r"-?\d+\.?\d*(?:e-?\d+)?")


def matrix(s):
    m = re.match(r"matrix\(([^)]*)\)", s or "")
    return tuple(float(v) for v in NUM.findall(m.group(1))) if m else (1, 0, 0, 1, 0, 0)


def paths(pdf, page):
    """All stroked or filled paths of a page: list of (stroke, fill, dashed, points)."""
    with tempfile.TemporaryDirectory() as d:
        svg = Path(d) / "p.svg"
        subprocess.run(["pdftocairo", "-svg", "-f", str(page), "-l", str(page), str(pdf), str(svg)], check=True)
        root = ET.parse(svg).getroot()
    out = []

    def walk(e, M):
        a, b, c, d, t, u = M
        A, B, C, D, T, U = matrix(e.get("transform"))
        M = (a*A + c*B, b*A + d*B, a*C + c*D, b*C + d*D, a*T + c*U + t, b*T + d*U + u)
        tag = e.tag.split("}")[1]
        if tag == "clipPath":
            return
        if tag == "path":
            n = [float(v) for v in NUM.findall(e.get("d") or "")]
            p = np.array([(M[0]*n[i] + M[2]*n[i+1] + M[4], M[1]*n[i] + M[3]*n[i+1] + M[5])
                          for i in range(0, len(n) - 1, 2)])
            if len(p):
                out.append((e.get("stroke") or "", e.get("fill") or "", bool(e.get("stroke-dasharray")), p))
        for ch in e:
            walk(ch, M)
    walk(root, (1, 0, 0, 1, 0, 0))
    return out


def rgb(s):
    v = NUM.findall(s)
    return tuple(round(float(x)) for x in v[:3]) if len(v) >= 3 else None


def scale(panel):
    (x0, X0, x1, X1), (y0, Y0, y1, Y1) = panel["x"], panel["y"]
    fx = lambda x: X0 + (np.asarray(x) - x0) * (X1 - X0) / (x1 - x0)
    fy = lambda y: Y0 + (np.asarray(y) - y0) * (Y1 - Y0) / (y1 - y0)
    return fx, fy


def error_bars(pp, panel, colour, dashed=None):
    """Vertical bars of one colour inside the panel, joined by x: x, centre, half length."""
    fx, fy = scale(panel)
    lo, hi = panel.get("frame_left", panel["x"][0]), panel["x"][2]
    top, bot = panel.get("frame_top", panel["y"][2]), panel["y"][0]
    box = panel.get("legend")
    g, bars = defaultdict(list), []
    for stroke, _, dash, p in pp:
        if rgb(stroke) != tuple(colour) or len(p) != 2 or (dashed is not None and dash != dashed):
            continue
        if abs(p[0, 0] - p[1, 0]) > 0.01 or not lo + 0.02 < p[0, 0] < hi - 0.02:
            continue
        if abs(p[:, 1].max() - bot) < 0.05 and np.ptp(p[:, 1]) < 8:      # a tick mark of the axis
            continue
        if p[:, 1].min() < top - 0.5 or p[:, 1].max() > bot + 0.5 or np.ptp(p[:, 1]) < 0.02:
            continue
        if box and box[0] < p[0, 0] < box[1] and box[2] < p[:, 1].mean() < box[3]:
            continue
        bars.append(p)
    for p in sorted(bars, key=lambda p: p[0, 0]):       # the two halves of one bar differ by some 0.001 pt in x, neighbouring points by 0.7 pt and more
        if not g or p[0, 0] - last > 0.2:
            key = round(p[0, 0], 1)
        g[key].append(p)
        last = p[0, 0]
    rows = []
    for x in sorted(g):
        ys = fy(np.concatenate(g[x])[:, 1])
        rows.append((float(fx(x)), float(ys.min() + ys.max()) / 2, float(np.ptp(ys)) / 2))
    return np.array(rows)


def curve(pp, panel, colour, dashed=None, minlen=20):
    fx, fy = scale(panel)
    lo, hi = panel.get("frame_left", panel["x"][0]), panel["x"][2]
    if panel.get("curve_leaves_frame"):         # drawn beyond the frame and cut off there
        hi = np.inf
    top, bot = panel.get("frame_top", panel["y"][2]), panel["y"][0]
    pts = [p for s, _, dash, p in pp if rgb(s) == tuple(colour) and len(p) >= minlen
           and (dashed is None or dash == dashed)
           and p[:, 0].min() > lo - 1 and p[:, 0].max() < hi + 1 and p[:, 1].min() > top - 1 and p[:, 1].max() < bot + 1]
    if not pts:
        raise SystemExit(f"no curve of colour {colour}")
    q = np.concatenate(pts)
    x, i = np.unique(q[:, 0], return_index=True)
    return fx(x), fy(q[i, 1])


def spectra(fig):
    pp = paths(ROOT / fig["pdf"], fig["page"])
    out = []
    for panel in fig["panels"]:
        fx, fy = scale(panel)
        if fig["data"] == "bars":
            d = error_bars(pp, panel, fig["data_colour"])
        else:                                   # filled markers without error bars
            n = fig["marker_points"]
            m = np.array([(p[:, 0].min() + p[:, 0].max(), p[:, 1].min() + p[:, 1].max()) for s, f, _, p in pp
                          if len(p) == n and f and panel["x"][0] - 2 < p[:, 0].mean() < panel["x"][2] + 2
                          and panel["y"][2] - 2 < p[:, 1].mean() < panel["y"][0] + 2]) / 2
            m = m[np.argsort(m[:, 0])]
            d = np.column_stack([fx(m[:, 0]), fy(m[:, 1]), np.full(len(m), np.nan)])
        d = d[d[:, 0] > 0.3]
        w = np.gradient(d[:, 0])
        E = float((w * d[:, 1]).sum())
        res = {"panel": panel["name"], "points": len(d), "photon_energy_GeV": [float(d[0, 0]), float(d[-1, 0])],
               "measured_sum": E, "measured_stat_error": float(np.sqrt((w**2 * d[:, 2]**2).sum())), "ratio": {}}
        if np.isnan(res["measured_stat_error"]):
            res["measured_stat_error"] = None
        cut = panel.get("coherent_below_GeV")
        for name, (col, dash) in fig["curves"].items():
            cx, cy = curve(pp, panel, col, dash)
            ok = (d[:, 0] >= cx.min()) & (d[:, 0] <= cx.max())
            c = np.interp(d[ok, 0], cx, cy)
            r = {"R": float((w[ok] * d[ok, 1]).sum() / (w[ok] * c).sum())}
            if res["measured_stat_error"] is not None:
                r["stat"] = float(np.sqrt((w[ok]**2 * d[ok, 2]**2).sum()) / (w[ok] * c).sum())
            if cut:
                k = d[ok, 0] < cut
                r[f"R_below_{cut}_GeV"] = float((w[ok] * d[ok, 1])[k].sum() / (w[ok] * c)[k].sum())
            res["ratio"][name] = r
        out.append(res)
    return out


def points(fig):
    pp = paths(ROOT / fig["pdf"], fig["page"])
    out = []
    for panel in fig["panels"]:
        rows = []
        d = error_bars(pp, panel, fig["data_colour"], panel.get("data_dashed"))
        cs = {n: curve(pp, panel, c, dash, minlen=panel.get("minlen", 6)) if not isinstance(c, str) else None
              for n, (c, dash) in panel["curves"].items()}
        if panel.get("line_through_points"):    # the measured values are joined by a line: use its corners
            lx, ly = curve(pp, panel, fig["data_colour"], panel.get("data_dashed"), minlen=6)
        for x, y, s in d:
            row = {"x": x, "value": y, "error": s}
            if panel.get("line_through_points"):
                row["value"] = float(np.interp(x, lx, ly))
                row["error_up"], row["error_down"] = y + s - row["value"], row["value"] - (y - s)
                row["error_down_cut_by_axis"] = bool(abs(y - s) < 1e-3)
            for n, (cx, cy) in cs.items():
                row[n] = float(np.interp(x, cx, cy))
            rows.append(row)
        out.append({"panel": panel["name"], "x": panel["xname"], "y": panel["yname"], "rows": rows})
    return out


def run(item):
    name, fig = item
    return name, {"source": fig["source"], "readings": spectra(fig) if fig["kind"] == "spectra" else points(fig)}


if __name__ == "__main__":
    figs = json.loads((ROOT / "data" / "figures.json").read_text())
    with ProcessPoolExecutor(5) as ex:
        res = dict(ex.map(run, figs.items()))
    (ROOT / "results" / "figure_readings.json").write_text(json.dumps(res, indent=1) + "\n")
    for n, r in res.items():
        print("==", n)
        for q in r["readings"]:
            print("  ", q["panel"], json.dumps({k: v for k, v in q.items() if k != "panel"})[:1500])
