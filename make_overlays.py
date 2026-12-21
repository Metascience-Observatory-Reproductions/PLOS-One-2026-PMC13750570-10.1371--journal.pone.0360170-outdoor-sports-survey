"""Draw the S1 Data risk scores on the paper's Figs 3 and 4 (kernel densities by grade group).

Fig 3 is "Kernel density distribution of sports risk perception among freshmen" and Fig 4 the
same "among upper-grade students"; both captions give "bandwidth = 0.8" and say the x axis is the
"total item score of each risk dimension (3-15 points, sum of 3 items per dimension)".

The published figures are the PMC Open Access images sources/pone.0360170.g003.webp and
g004.webp (raster). The axis calibration comes from the figures' own frame, which carries the
first and last labelled ticks (see CAL below); nothing is fitted to the data.

For each figure this script:
  * reads each published curve (by its colour) and records its highest point;
  * recomputes the Gaussian kernel density of each risk column of outdoor_sports_survey.csv for
    the same grade group (Grade 1 for Fig 3, Grades 2-4 for Fig 4), bandwidth 0.8 score points;
  * draws those curves (dashed) on the published figure, and writes overlays/figure_<N>_overlay.png
    and figure_comparison.csv.
Run after replay.py.
"""

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
SRC = HERE / "sources"
OUT = HERE / "overlays"
OUT.mkdir(exist_ok=True)

DIMS = [("Teaching_risk", "Teaching risk", "black"),
        ("Personal_risk", "Student Personal Risk", "red"),
        ("Competition_risk", "Competition risk", "blue"),
        ("Equipment_risk", "Sports equipment risk", "green")]

# Axis calibration, in image pixels, from the plot frame of each figure:
#   x: the frame's left edge is the first labelled x tick and its right edge the last one
#      (Fig 3: 5 and 45; Fig 4: 5 and 50; the tick labels 10, 20, ... sit on the same scale);
#   y: the frame's bottom edge is the tick "0.00" and its top edge the tick "0.16".
CAL = {
    3: dict(file="pone.0360170.g003.webp", group="freshmen", grades=[1],
            x_px=(137.5, 1248.5), x_val=(5, 45), y_px=(842.5, 16.5), y_val=(0.0, 0.16),
            legend=(170, 50, 670, 275)),          # legend box (x0, y0, x1, y1), skipped when reading curves
    4: dict(file="pone.0360170.g004.webp", group="upper-grade students", grades=[2, 3, 4],
            x_px=(143.5, 1307.0), x_val=(5, 50), y_px=(880.5, 16.5), y_val=(0.0, 0.16),
            legend=(145, 20, 645, 242)),
}


def to_px(c, x, y):
    (x0p, x1p), (x0v, x1v) = c["x_px"], c["x_val"]
    (y0p, y1p), (y0v, y1v) = c["y_px"], c["y_val"]
    return (x0p + (np.asarray(x) - x0v) * (x1p - x0p) / (x1v - x0v),
            y0p + (np.asarray(y) - y0v) * (y1p - y0p) / (y1v - y0v))


def to_val(c, px, py):
    (x0p, x1p), (x0v, x1v) = c["x_px"], c["x_val"]
    (y0p, y1p), (y0v, y1v) = c["y_px"], c["y_val"]
    return (x0v + (px - x0p) * (x1v - x0v) / (x1p - x0p),
            y0v + (py - y0p) * (y1v - y0v) / (y1p - y0p))


def colour_mask(a, colour):
    r, g, b = (a[..., k].astype(int) for k in range(3))
    if colour == "red":
        return (r > 180) & (g < 110) & (b < 110)
    if colour == "blue":
        return (b > 150) & (r < 90) & (g < 160) & (b - r > 80)
    if colour == "green":
        return (g > 110) & (r < 110) & (b < 140) & (g - r > 40) & (g - b > 20)
    return (r < 110) & (g < 110) & (b < 110) & (abs(r - g) < 25) & (abs(g - b) < 25)


def published_peak(a, c, colour):
    m = colour_mask(a, colour)
    x0, y0, x1, y1 = c["legend"]
    m[:int(y1), int(x0):int(x1)] = False            # legend box and everything above its bottom
    xl, xr = int(c["x_px"][0]) + 3, int(c["x_px"][1]) - 2
    yt, yb = int(c["y_px"][1]) + 3, int(c["y_px"][0]) - 2
    sub = m[yt:yb, xl:xr]
    ys, xs = np.nonzero(sub)
    i = np.argmin(ys)
    return to_val(c, xs[i] + xl, ys[i] + yt)


def kde(values, grid, bw=0.8):
    z = (grid[:, None] - values[None, :]) / bw
    return np.exp(-0.5 * z * z).sum(1) / (len(values) * bw * np.sqrt(2 * np.pi))


rows = list(csv.DictReader(open(HERE / "outdoor_sports_survey.csv", encoding="utf-8")))
grade = np.array([int(r["Grade"]) for r in rows])
cmp_rows = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
summary = []

for fig, c in CAL.items():
    a = np.asarray(Image.open(SRC / c["file"]).convert("RGB"))
    H, W = a.shape[:2]
    sel = np.isin(grade, c["grades"])
    grid = np.linspace(c["x_val"][0], c["x_val"][1], 2000)
    fig_obj, axes = plt.subplots(1, 2, figsize=(2 * W / 100, H / 100 + 1.6), dpi=100)
    for ax in axes:
        ax.imshow(a)
        ax.set_xlim(0, W)
        ax.set_ylim(H, 0)
        ax.axis("off")
    axes[0].set_title(f"Fig {fig} as published", fontsize=20)
    handles = []
    peaks_txt = []
    for col, label, colour in DIMS:
        v = np.array([int(r[col]) for r in rows])[sel]
        n_repr = sum(1 for r, s in zip(cmp_rows, sel) if s and r[f"{col}_diff"] == "0")
        d = kde(v.astype(float), grid)
        px, py = to_px(c, grid, d)
        h, = axes[1].plot(px, py, ls="--", lw=3.5, color=colour,
                          label=f"{label}")
        handles.append(h)
        k = int(np.argmax(d))
        pub_x, pub_y = published_peak(a, c, colour)
        summary.append({"figure": f"Fig {fig}", "group": c["group"], "dimension": col,
                        "n_file": int(sel.sum()), "file_cells_reproduced": n_repr,
                        "file_min": int(v.min()), "file_max": int(v.max()),
                        "file_peak_score": round(float(grid[k]), 1), "file_peak_density": round(float(d[k]), 3),
                        "published_peak_score": round(float(pub_x), 1),
                        "published_peak_density": round(float(pub_y), 3)})
        peaks_txt.append(f"{grid[k]:.0f} vs {pub_x:.0f}")
    lo = min(s["file_min"] for s in summary if s["figure"] == f"Fig {fig}")
    hi = max(s["file_max"] for s in summary if s["figure"] == f"Fig {fig}")
    axes[1].legend(handles=handles, loc="center right", bbox_to_anchor=(0.985, 0.56), fontsize=16,
                   framealpha=0.95, title=f"dashed: S1 Data, {c['group']}\n(n = {sel.sum()}), kernel density, bw 0.8",
                   title_fontsize=16)
    axes[1].set_title(f"Fig {fig} ({c['group']}), with the S1 Data kernel densities drawn on top\n"
                      f"S1 Data scores lie in {lo}-{hi}; published curves peak at "
                      + ", ".join(f"{s['published_peak_score']:.0f}" for s in summary if s["figure"] == f"Fig {fig}"),
                      fontsize=17)
    fig_obj.subplots_adjust(left=0.01, right=0.99, bottom=0.01, top=0.86, wspace=0.03)
    fig_obj.savefig(OUT / f"figure_{fig}_overlay.png", dpi=60)
    plt.close(fig_obj)

with open(HERE / "figure_comparison.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(summary[0]))
    w.writeheader()
    w.writerows(summary)
for s in summary:
    print(s)
