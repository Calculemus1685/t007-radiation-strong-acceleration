"""Second reading of the crystal spectra, from pixels instead of drawing commands (METHOD.md, section 2, point 5),
and the effect of the choices made in the first reading: zero line, first and last points, sum rule.

The page is drawn at 800 dpi. The height of a point is the middle between the highest and lowest pixel of the data colour
at its photon energy; a curve is the middle of its colour in every column. The frame of the panel (data/figures.json) and
the photon energies of the points are taken from the first reading, the heights are not.
Reads the PDFs and results/figure_readings.json; writes results/second_reading.json.   Usage: python code/second_reading.py   (needs pdftoppm)
"""
import json, subprocess, tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

from read_figures import curve, error_bars, paths, scale

ROOT = Path(__file__).resolve().parents[1]
DPI = 800
K = DPI / 72


def page(fig):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-r", str(DPI), "-f", str(fig["page"]), "-l", str(fig["page"]), "-singlefile", "-png", str(ROOT / fig["pdf"]), d + "/p"], check=True)
        return np.asarray(Image.open(d + "/p.png").convert("RGB")).astype(int)


def offset(img, fig):
    """Shift (pixels) between the coordinates of the drawing commands and the page: a figure placed as a form has its own
    origin. Found from the frame of the first panel: leftmost full-height and topmost full-width dark line."""
    p = fig["panels"][0]
    h, w = abs(p["y"][0] - p["y"][2]) * K, abs(p["x"][2] - p["x"][0]) * K
    dark = img.max(2) < 110
    if fig.get("page_half") == "right":                      # another figure stands beside it
        dark = dark.copy(); dark[:, :dark.shape[1] // 2] = False

    def runs(d, need):                                     # lines that hold an unbroken dark run of at least this length
        c = np.zeros(d.shape[1], int); best = c.copy()
        for row in d:
            c = np.where(row, c + 1, 0)
            best = np.maximum(best, c)
        return np.flatnonzero(best > need)
    cols, rows = runs(dark, 0.97 * h), runs(dark.T, 0.97 * w)
    line = lambda q: (q[0] + q[q < q[0] + 12].max()) / 2 + 0.5   # middle of the first line
    return line(cols) - p["x"][0] * K, line(rows) - p["y"][2] * K


def ratio(x, y, cx, cy, rule="gradient"):
    ok = (x >= cx.min()) & (x <= cx.max())
    x, y = x[ok], y[ok]
    c = np.interp(x, cx, cy)
    if rule == "trapezoid":
        return float(np.trapezoid(y, x) / np.trapezoid(c, x))
    w = np.gradient(x)
    return float((w * y).sum() / (w * c).sum())


def task(item):
    name, fig, i = item
    panel = fig["panels"][i]
    img = page(fig)
    ox, oy = offset(img, fig) if "own_frame" in fig else (0, 0)
    img = np.roll(img, (-round(oy), -round(ox)), (0, 1))
    fx, fy = scale(panel)
    x0, x1 = panel.get("frame_left", panel["x"][0]) * K, panel["x"][2] * K
    y0, y1 = panel.get("frame_top", panel["y"][2]) * K, panel["y"][0] * K
    a, b, c, d = int(x0) + 6, int(x1) - 6, int(y0) + 6, int(y1) - 6
    im = img[c:d, a:b]

    def mask(col, tol=60):
        m = np.abs(im - np.array(col) * 2.55).sum(2) < tol
        if panel.get("legend"):
            l = panel["legend"]
            m[max(0, int(l[2] * K) - c - 8):int(l[3] * K) - c + 8, max(0, int(l[0] * K) - a - 8):int(l[1] * K) - a + 8] = False
        return m

    X = lambda p: float(fx((p + a + 0.5) / K))
    Y = lambda p: float(fy((p + c + 0.5) / K))
    # vector reading, for the comparison and for the choices
    pp = paths(ROOT / fig["pdf"], fig["page"])
    v = error_bars(pp, panel, fig["data_colour"])
    v = v[v[:, 0] > 0.3]
    # heights from pixels: all pixels of the data colour in the columns of the bar; middle between the highest and lowest
    m = mask(fig["data_colour"])
    m[:int(0.12 * m.shape[0])] = False                     # title of the panel, same colour as the data
    match = []
    for x, y, s in v:
        j = int(round((panel["x"][0] + (x - panel["x"][1]) * (panel["x"][2] - panel["x"][0]) / (panel["x"][3] - panel["x"][1])) * K)) - a
        if not 2 <= j < m.shape[1] - 2:
            continue
        q = np.flatnonzero(m[:, j - 1:j + 2].any(1))
        if len(q):
            match.append((x, y, s, (Y(q[0]) + Y(q[-1])) / 2))
    match = np.array(match)
    out = {"figure": name, "shift_pt": [ox / K, oy / K], "panel": panel["name"], "points_vector": len(v), "points_matched": len(match),
           "height_difference_rms_in_error_bars": float(np.sqrt(np.mean(((match[:, 3] - match[:, 1]) / match[:, 2]) ** 2))), "ratio": {}}
    for cn, (col, dash) in fig["curves"].items():
        cx, cy = curve(pp, panel, col, dash)
        cm = mask(col, 40)
        cols = np.flatnonzero(cm.any(0))
        qx = np.array([X(j) for j in cols]); qy = np.array([Y(np.flatnonzero(cm[:, j]).mean()) for j in cols])
        R = ratio(v[:, 0], v[:, 1], cx, cy)
        both = ratio(match[:, 0], match[:, 1], cx, cy)
        pix = ratio(match[:, 0], match[:, 3], qx, qy)
        lw = 0.25 * abs(panel["y"][3] - panel["y"][1]) / abs(panel["y"][2] - panel["y"][0])                      # a quarter point: half a thin line
        out["ratio"][cn] = {"first_reading": R, "matched_points_vector": both, "matched_points_pixels": pix, "pixels_over_vector": pix / both,
                            "trapezoid": ratio(v[:, 0], v[:, 1], cx, cy, "trapezoid"),
                            "zero_line_shifted": [ratio(v[:, 0], v[:, 1] + s, cx, cy) for s in (-lw, lw)],
                            "without_first_and_last_two": ratio(v[2:-2, 0], v[2:-2, 1], cx, cy)}
    return out


if __name__ == "__main__":
    figs = json.loads((ROOT / "data" / "figures.json").read_text())
    items = [(n, f, i) for n, f in figs.items() if f["kind"] == "spectra" and f["data"] == "bars" for i in range(len(f["panels"]))]
    with ProcessPoolExecutor(6) as ex:
        res = list(ex.map(task, items))
    (ROOT / "results" / "second_reading.json").write_text(json.dumps(res, indent=1) + "\n")
    for r in res:
        print(r["figure"], r["panel"], r["points_vector"], r["points_matched"], round(r["height_difference_rms_in_error_bars"], 3))
        for n, q in r["ratio"].items():
            print("   ", n, {k: [round(z, 3) for z in w] if isinstance(w, list) else round(w, 3) for k, w in q.items()})
