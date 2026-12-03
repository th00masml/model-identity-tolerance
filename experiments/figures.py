"""Draw the figures in figures/ from the JSON files in results/.

Usage: python experiments/figures.py
"""
import json
from itertools import combinations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import NullFormatter
from matplotlib.colors import LinearSegmentedColormap, LogNorm

ROOT = Path(__file__).resolve().parent.parent
RES, OUT = ROOT / "results", ROOT / "figures"
INK, INK2, GRID = "#191919", "#666666", "#e4e4e4"
COL = {"0.5B": "#257de0", "3B": "#f47230", "7B": "#00b894"}
MARK = {"0.5B": "o", "3B": "s", "7B": "^"}
SEQ = LinearSegmentedColormap.from_list("seq", ["#eef5fe", "#84b9f3", "#257de0", "#0e3d7e"])
SETS = [("wikitext2", "tv", "WikiText-2, TV"), ("polemo2_pl", "tv", "Polish reviews, TV"),
        ("humaneval_code", "tv", "Python code, TV"), ("arc", "err", "ARC-Challenge, answer disagreement")]

plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlelocation": "left",
                     "savefig.dpi": 200, "savefig.bbox": "tight", "figure.facecolor": "white"})


def load(model, name):
    d = json.loads((RES / f"qwen2.5-{model.lower()}_{name}.json").read_text())
    return [l.upper().replace("FP16", "F16") for l in d["levels"]], d["metrics"]


def pairs(M):
    """(d(x,y), sqrt(d(x,b)^2 + d(y,b)^2)) for all non-base pairs; base is index 0."""
    M = np.asarray(M)
    idx = list(combinations(range(1, len(M)), 2))
    return (np.array([M[i, j] for i, j in idx]),
            np.array([np.hypot(M[i, 0], M[j, 0]) for i, j in idx]))


def heatmap():
    lv, m = load("7B", "wikitext2")
    M = np.array(m["tv"]["matrix"])
    fig, ax = plt.subplots(figsize=(7.4, 6.2))
    im = ax.imshow(np.where(M > 0, M, np.nan), cmap=SEQ, norm=LogNorm(M[M > 0].min(), M.max()))
    for i in range(len(lv)):
        for j in range(len(lv)):
            if i != j:
                ax.text(j, i, f"{M[i, j]:.2f}".lstrip("0"), ha="center", va="center", fontsize=6.5,
                        color="white" if M[i, j] > 0.09 else INK)
    ax.set_xticks(range(len(lv)), lv, rotation=45, ha="right")
    ax.set_yticks(range(len(lv)), lv)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title("Each row looks like the base column: distance to another file\n"
                 "is set by whichever of the two is farther from f16")
    fig.colorbar(im, ax=ax, shrink=0.8, label="mean total variation (log scale)")
    fig.text(0.12, 0.02, "Qwen2.5-7B-Instruct, WikiText-2, 4096 positions. Files ordered by bits per weight.",
             color=INK2, fontsize=8)
    fig.savefig(OUT / "heatmap_7b_wikitext2.png")
    plt.close(fig)


def pythagoras():
    fig, ax = plt.subplots(figsize=(6.4, 6))
    lo, hi = 1e9, 0
    for model in COL:
        d, p = pairs(load(model, "wikitext2")[1]["tv"]["matrix"])
        ax.scatter(p, d, s=26, marker=MARK[model], color=COL[model], edgecolor="white", linewidth=0.6,
                   label=f"{model} ({len(d)} pairs)", zorder=3)
        lo, hi = min(lo, d.min(), p.min()), max(hi, d.max(), p.max())
    x = np.array([lo * 0.85, hi * 1.15])
    ax.plot(x, x, color=INK, lw=1, zorder=2)
    ax.plot(x, x * np.sqrt(2), color=INK2, lw=1, ls="--", zorder=2)
    ax.text(x[1], x[1], " equality", va="center", fontsize=8)
    ax.text(x[1], x[1] * np.sqrt(2), " triangle\n bound at\n equal radii", va="center", fontsize=8, color=INK2)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(*x); ax.set_ylim(x[0], x[1] * 1.6)
    ax.grid(color=GRID, lw=0.6, zorder=0)
    ax.set_xlabel("sqrt(d(x, b)² + d(y, b)²)")
    ax.set_ylabel("d(x, y)")
    ax.set_title("Distance between two quantizations stays at or below\nthe Pythagorean sum of their distances to the base")
    ax.legend(frameon=False, loc="upper left", title="Qwen2.5 size")
    fig.text(0.12, -0.01, "Mean total variation on WikiText-2. Points far below the line are same-scheme pairs.",
             color=INK2, fontsize=8)
    fig.savefig(OUT / "pythagoras_wikitext2.png")
    plt.close(fig)


def kappa_curves():
    fig, axes = plt.subplots(2, 4, figsize=(13, 5.6), sharey=True)
    for r, model in enumerate(["3B", "7B"]):
        for c, (name, key, title) in enumerate(SETS):
            ax, m = axes[r, c], load(model, name)[1][key]
            g, k = np.array(m["grid"]), np.array(m["kappa_b"])
            lo, hi = (np.array(v) for v in m["kappa_b_ci"])
            ok = np.array(m["accepted"]) >= 3
            ax.axhline(1, color=INK, lw=0.8)
            ax.axhline(np.sqrt(2), color=INK2, lw=0.8, ls="--")
            ax.fill_between(g, np.where(ok, lo, np.nan), np.where(ok, hi, np.nan), step="post",
                            color=COL[model], alpha=0.22, lw=0)
            ax.step(g, np.where(ok, k, np.nan), where="post", color=COL[model], lw=1.6)
            ax.set_xscale("log"); ax.set_ylim(0, 2.05)
            ax.xaxis.set_minor_formatter(NullFormatter())
            ax.set_xticks([t for t in (0.01, 0.02, 0.05, 0.1, 0.2, 0.5) if g[ok].min() * 0.9 <= t <= g.max() * 1.1],
                          [str(t) for t in (0.01, 0.02, 0.05, 0.1, 0.2, 0.5) if g[ok].min() * 0.9 <= t <= g.max() * 1.1])
            ax.grid(color=GRID, lw=0.6, axis="y")
            ax.set_title(f"{model}: {title}" + (f" (n={m['units']})" if key == "err" else ""), fontsize=8.5)
            if r == 1:
                ax.set_xlabel("ε (acceptance radius around the base)")
            if c == 0:
                ax.set_ylabel("κ_b(ε) = diam(A_b(ε)) / ε")
    axes[0, 0].text(0.02, 1.03, "κ_b = 1", transform=axes[0, 0].get_yaxis_transform(), va="bottom", fontsize=7.5)
    axes[0, 0].text(0.02, np.sqrt(2) + 0.03, "√2", transform=axes[0, 0].get_yaxis_transform(), va="bottom",
                    fontsize=7.5, color=INK2)
    fig.suptitle("Files accepted within ε of the base can differ from each other by more than ε, but not by much",
                 x=0.06, ha="left", fontsize=11, fontweight="bold")
    fig.text(0.06, -0.01, "Line: point estimate. Band: 95% bootstrap interval over text chunks or items, whole matrix recomputed per replicate. "
             "Shown only where at least three files are accepted (with two, κ_b ≤ 1 trivially).", color=INK2, fontsize=8)
    fig.tight_layout(rect=(0.04, 0.01, 1, 0.95))
    fig.savefig(OUT / "kappa_b_curves.png")
    plt.close(fig)


def sizes():
    order = ["Q8_0", "Q6_K", "Q5_K_M", "Q5_0", "Q4_K_M", "Q4_0", "IQ4_XS", "Q3_K_M", "IQ3_M", "Q3_K_S", "IQ3_XS", "Q2_K", "IQ2_M"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1.7, 1]})
    for n, model in enumerate(COL):
        lv, m = load(model, "wikitext2")
        M = np.array(m["tv"]["matrix"])
        xs = [order.index(l) for l in lv[1:]]
        a.plot(xs, M[0, 1:], marker=MARK[model], ms=6, lw=1.4, color=COL[model], mec="white", mew=0.7, label=model)
        d, p = pairs(M)
        r = d / p
        rng = np.random.default_rng(0)
        b.scatter(n + rng.uniform(-0.16, 0.16, len(r)), r, s=18, marker=MARK[model], color=COL[model],
                  edgecolor="white", linewidth=0.5, alpha=0.9, zorder=3)
        b.plot([n - 0.28, n + 0.28], [np.median(r)] * 2, color=INK, lw=1.6, zorder=4)
        b.text(n + 0.31, np.median(r), f"{np.median(r):.2f}", va="center", fontsize=8)
    a.set_yscale("log"); a.grid(color=GRID, lw=0.6)
    a.set_xticks(range(len(order)), order, rotation=45, ha="right")
    a.set_ylabel("mean total variation to the base")
    a.set_title("Distance to the base by quantization level")
    a.legend(frameon=False, title="Qwen2.5 size")
    b.axhline(1, color=INK, lw=0.8)
    b.set_xticks(range(3), list(COL)); b.set_xlim(-0.5, 2.7); b.set_ylim(0.4, 1.1)
    b.grid(color=GRID, lw=0.6, axis="y")
    b.set_ylabel("d(x, y) / sqrt(d(x, b)² + d(y, b)²)")
    b.set_title("Pythagorean ratio, all non-base pairs")
    fig.text(0.06, -0.02, "WikiText-2. Bar and number: median. 0.5B uses Qwen's own files (9 levels), 3B and 7B use bartowski's (13 levels).",
             color=INK2, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "sizes_wikitext2.png")
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    heatmap(); pythagoras(); kappa_curves(); sizes()
    print("wrote", sorted(p.name for p in OUT.glob("*.png")))
