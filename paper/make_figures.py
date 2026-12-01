#!/usr/bin/env python3
"""Figures for final_draft. Every number is transcribed from the saved outputs of the project
notebooks; the comment next to each block names the notebook and cell. Nothing is recomputed
from raw data here. Run:  python3 make_figures.py   (writes figures/*.pdf and *.png)
FA = notebooks/06_final_analysis/final_analysis.ipynb, FL = .../flip_accounting.ipynb,
ABL = notebooks/05_ablations/ablations.ipynb, MAIN = notebooks/01_main_experiment/main_experiment.ipynb
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(OUT, exist_ok=True)

BLUE, ORANGE, AQUA, VIOLET = "#2a78d6", "#eb6834", "#1baf7a", "#6250d6"
INK, INK2, GRID, GREY = "#0b0b0b", "#52514e", "#e4e3df", "#8a8984"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8.5, "axes.titlesize": 9, "axes.labelsize": 8.5,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 7.5,
    "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
    "text.color": INK, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
    "lines.linewidth": 1.8, "lines.markersize": 5.5, "legend.frameon": False,
    "figure.dpi": 150, "savefig.bbox": "tight", "savefig.pad_inches": 0.03, "pdf.fonttype": 42,
})


def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".pdf"))
    fig.savefig(os.path.join(OUT, name + ".png"), dpi=200)
    plt.close(fig)


def forest(ax, rows, color, marker="o", x0=0.0, labels=True, fmt="{:+.1f}"):
    """rows: list of (label, est, lo, hi). Drawn top to bottom."""
    n = len(rows)
    for i, (lab, est, lo, hi) in enumerate(rows):
        y = n - 1 - i
        c = color[i] if isinstance(color, (list, tuple)) else color
        m = marker[i] if isinstance(marker, (list, tuple)) else marker
        ax.plot([lo, hi], [y, y], color=c, lw=1.6, solid_capstyle="round")
        ax.plot([est], [y], m, color=c, ms=5.5, mec="white", mew=0.8, zorder=3)
    ax.set_yticks(range(n))
    ax.set_yticklabels([r[0] for r in rows][::-1] if labels else [])
    ax.axvline(x0, color=INK2, lw=0.8)
    ax.grid(axis="y", visible=False)
    ax.set_ylim(-0.6, n - 0.4)


# ---------------------------------------------------------------------------------------------
# Fig 1. Overview: extension estimates vs cap estimates
# ---------------------------------------------------------------------------------------------
def fig_overview():
    ext = [  # (label, estimate, lo, hi)
        ("s1-32B, 150 hard problems x 4 runs, 0->4 Waits (nested)", 0.67, -0.67, 2.00),      # FL c29 row0
        ("  ...problems from 2025 only (n=60)", -0.42, -2.92, 1.67),                          # FL c29 row1
        ("s1-32B, AIME 2024, 4 sampled runs per arm, 0->6", 0.00, -8.33, 7.50),               # FA c177
        ("6 reasoning models, 492 math problems, T=0, 0->6", 1.24, 0.62, 1.89),               # FA c110 row0
        ("  ...same, T=0.6", 1.71, 1.13, 2.30),                                               # FA c110 row2
        ("  ...same, T=0, without the two models that carry it", 0.08, -0.58, 0.78),          # FA c110 row6
        ("6 reasoning models, budget sweep at 28,672 tokens, 0->6", -1.56, -4.56, 1.33),      # FA c165 row5
        ("QwQ-32B, 130 problems x 2 runs, 0->4 (nested)", 1.15, -0.77, 3.85),                 # FA c237 row3
        ("R1-Distill-Qwen-7B, 130 problems x 2 runs, 0->4 (nested)", -2.69, -5.77, 0.39),     # FA c237 row7
        ("s1 authors' files: s1-32B, AIME 2024 (n=30), 0->4", 6.67, 0.00, 16.67),             # FA c196 row3
        ("s1 authors' files: s1-32B, MATH500 (n=500), 0->4", -0.80, -2.00, 0.20),             # FA c196 row19
        ("s1 authors' files: s1-32B, GPQA-Diamond (n=198), 0->4", 1.52, -1.52, 4.55),         # FA c196 row11
    ]
    cap = [
        ("s1-32B, same 150x4 traces: cut at 2,000 -> natural stop", 10.83, 7.33, 14.67),      # FL c40 row0
        ("  ...cut at 4,000 -> natural stop", 2.83, 1.00, 5.00),                              # FL c40 row3
        ("  ...cut at 8,000 -> natural stop", 0.00, 0.00, 0.00),                              # FL c40 row6
        ("6 reasoning models, AIME 2024: 8,192 -> 28,672", 7.22, 2.22, 13.33),                # FA c165 row0
        ("6 reasoning models, MATH500-100: 8,192 -> 28,672", -0.67, -2.83, 1.33),             # FA c165 row1
        ("s1 authors' files: s1-32B, AIME 2024, cap 1k -> 32k", 36.67, 20.00, 53.33),         # FA c194 row0
        ("s1 authors' files: cap 2k -> 32k", 20.00, 6.67, 33.33),                             # FA c194 row1
        ("s1 authors' files: cap 4k -> 32k", 6.67, 0.00, 16.67),                              # FA c194 row2
    ]
    fig, (a, b) = plt.subplots(2, 1, figsize=(7.0, 6.1), sharex=True,
                               gridspec_kw={"height_ratios": [len(ext), len(cap)], "hspace": 0.22})
    forest(a, ext, BLUE, "o")
    forest(b, cap, ORANGE, "s")
    for ax in (a, b):
        ax.axvline(6.67, color=GREY, lw=0.9, ls=(0, (3, 2)))
        ax.set_xlim(-10, 55)
    a.text(7.2, 9.0, "published gain (+6.7)", color=INK2, fontsize=7, va="center", ha="left")
    a.set_title("Extension: forced Waits past the natural stop", loc="left", fontweight="bold")
    b.set_title("Cap: giving the model more room to finish", loc="left", fontweight="bold")
    b.set_xlabel("change in accuracy (percentage points), 95% interval over problems")
    save(fig, "fig1_overview")


# ---------------------------------------------------------------------------------------------
# Fig 2. Cap vs extension on the same traces (ours) and in the authors' files
# ---------------------------------------------------------------------------------------------
def fig_cap_vs_extension():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.9), gridspec_kw={"wspace": 0.28})
    # (a) GPU follow-up, s1-32B, 150 problems x 4 runs. gpu_followup.ipynb cell 12 table.
    bx = [1999.9, 3949.9, 5605.2, 6205.5, 7291.8]; by = [17.3, 25.3, 28.2, 28.2, 28.2]
    bl = ["cap 2k", "cap 4k", "cap 8k", "cap 16k", "no cut"]
    fx = [8133.9, 8658.3, 9002.6, 9302.4]; fy = [28.8, 28.8, 29.0, 28.8]
    a.plot(bx, by, "-s", color=ORANGE, label="cap (same traces, cut + forced answer)")
    a.plot([bx[-1]] + fx, [by[-1]] + fy, "-o", color=BLUE, label="extension (1-4 forced Waits)")
    for x, y, t, off, ha in zip(bx, by, bl, [(7, -3), (7, -4), (-2, 7), (0, -12), (4, 7)], ["left", "left", "right", "center", "center"]):
        a.annotate(t, (x, y), textcoords="offset points", xytext=off, ha=ha, fontsize=7, color=INK2)
    a.annotate("+4 Waits", (fx[-1], fy[-1]), textcoords="offset points", xytext=(2, -12), ha="center", fontsize=7, color=INK2)
    a.set_xlabel("mean thinking tokens per problem"); a.set_ylabel("accuracy (%)")
    a.set_ylim(10, 32); a.set_xlim(1200, 10200)
    a.set_title("(a) Our runs: s1-32B, 150 problems x 4 runs", loc="left")
    a.legend(loc="lower right")
    # (b) s1 authors' released files, AIME 2024 (30). FA cell 192 (caps) and cell 196 (Wait levels).
    caps = ["500", "1k", "2k", "4k", "8k", "16k", "32k"]; cacc = [0.0, 13.3, 30.0, 43.3, 50.0, 50.0, 50.0]
    waits = [1, 2, 3, 4, 5, 6, 7, 8]; wacc = [53.33, 53.33, 53.33, 56.67, 53.33, 56.67, 53.33, 50.0]
    xs = list(range(len(caps)))
    b.plot(xs, cacc, "-s", color=ORANGE, label="cap (no forcing)")
    xw = [len(caps) - 1 + 0.55 * w for w in waits]
    b.plot([xs[-1]] + xw, [cacc[-1]] + wacc, "-o", color=BLUE, label="1-8 forced Waits")
    b.axhline(50, color=GREY, lw=0.8, ls=(0, (3, 2)))
    b.set_xticks(xs + [xw[3], xw[7]]); b.set_xticklabels(caps + ["4x", "8x"])
    b.set_xlabel("thinking cap (tokens)  |  number of Waits"); b.set_ylabel("accuracy (%), 30 problems")
    b.set_ylim(-3, 62)
    b.set_title("(b) s1 authors' files: s1-32B, AIME 2024", loc="left")
    b.legend(loc="lower right")
    save(fig, "fig2_cap_vs_extension")


# ---------------------------------------------------------------------------------------------
# Fig 3. s1 authors' released outputs: paired effect at every Wait level, three benchmarks
# ---------------------------------------------------------------------------------------------
def fig_s1_released():
    w = np.arange(1, 9)
    data = {  # FA cell 196: delta, lo, hi, fixed, broke
        "AIME 2024 (n=30)": ([3.33, 3.33, 3.33, 6.67, 3.33, 6.67, 3.33, 0.0], [0] * 8,
                             [10, 10, 10, 16.67, 10, 16.67, 10, 0], [1, 1, 1, 2, 1, 2, 1, 0], [0] * 8),
        "MATH500 (n=500)": ([-0.2, 0.0, -0.8, -0.8, -1.2, -1.2, -1.4, -1.2], [-1.0, -1.0, -2.2, -2.0, -2.4, -2.8, -2.8, -2.4],
                            [0.6, 1.01, 0.4, 0.2, 0.0, 0.2, -0.2, 0.2], [2, 4, 3, 2, 2, 4, 2, 3], [3, 4, 7, 6, 8, 10, 9, 9]),
        "GPQA-Diamond (n=198)": ([2.53, 2.53, 2.02, 1.52, 1.01, 1.52, 1.01, 2.02], [-1.01, -0.51, -0.51, -1.52, -2.02, -1.52, -2.02, -1.01],
                                 [6.06, 5.56, 5.05, 4.55, 4.04, 4.55, 4.04, 5.05], [9, 7, 6, 6, 6, 6, 6, 7], [4, 2, 2, 3, 4, 3, 4, 3]),
    }
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.6), gridspec_kw={"wspace": 0.32})
    for ax, (name, (d, lo, hi, fx, br)) in zip(axes, data.items()):
        d, lo, hi = map(np.array, (d, lo, hi))
        ax.errorbar(w, d, yerr=[d - lo, hi - d], fmt="o", color=BLUE, ecolor=BLUE, elinewidth=1.4, capsize=0, mec="white", mew=0.8)
        ax.axhline(0, color=INK2, lw=0.8)
        for x, y, f, b in zip(w, hi, fx, br):
            ax.annotate(f"+{f}/−{b}", (x, y), textcoords="offset points", xytext=(0, 3), ha="center", va="bottom", rotation=90, fontsize=6, color=INK2)
        ax.set_title(name, loc="left"); ax.set_xticks(w); ax.set_xlabel("forced Waits")
        ax.margins(y=0.3)
    axes[0].set_ylabel("accuracy change vs no forcing (pts)")
    save(fig, "fig3_s1_released")


# ---------------------------------------------------------------------------------------------
# Fig 4. Nested follow-up on s1-32B: dose-response and by source
# ---------------------------------------------------------------------------------------------
def fig_followup():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.7), gridspec_kw={"wspace": 0.55, "width_ratios": [1, 1.05]})
    k = np.array([1, 2, 3, 4])  # FA cell 213
    d = np.array([0.667, 0.667, 0.833, 0.667]); lo = np.array([-0.333, -0.5, -0.333, -0.667]); hi = np.array([1.833, 1.833, 2.0, 2.0])
    a.errorbar(k, d, yerr=[d - lo, hi - d], fmt="o", color=BLUE, elinewidth=1.6, mec="white", mew=0.8)
    a.axhline(0, color=INK2, lw=0.8); a.axhline(6.67, color=GREY, lw=0.9, ls=(0, (3, 2)))
    a.axhspan(-5, 5, color=BLUE, alpha=0.06, lw=0)
    a.text(4.35, 6.67, "published gain", fontsize=7, color=INK2, va="bottom", ha="right")
    a.text(4.35, -4.7, "pre-specified equivalence margin (±5)", fontsize=7, color=INK2, va="bottom", ha="right")
    for x, t in zip(k, ["+842", "+1,367", "+1,711", "+2,011"]):  # FL cell 15 extra thinking tokens
        a.annotate(t, (x, hi[x - 1]), textcoords="offset points", xytext=(0, 4), ha="center", fontsize=6.5, color=INK2)
    a.set_xticks(k); a.set_xlim(0.6, 4.4); a.set_ylim(-6, 8.5)
    a.set_xlabel("forced Waits (nested levels)"); a.set_ylabel("accuracy change vs no forcing (pts)")
    a.set_title("(a) Dose-response, 150 problems x 4 runs", loc="left")
    rows = [  # FA cell 217
        ("AIME 2022 (30)", 4.167, 0.833, 8.333), ("AIME 2023 (30)", 0, 0, 0), ("AIME 2024 (30)", 0, 0, 0),
        ("AIME 2025 (30)", -0.833, -5.0, 2.5), ("HMMT Feb 2025 (30)", 0, -3.333, 3.333), ("2025 only (60)", -0.417, -2.917, 1.667),
    ]
    forest(b, rows, BLUE)
    b.axvline(6.67, color=GREY, lw=0.9, ls=(0, (3, 2)))
    b.set_xlim(-6, 9.5); b.set_xlabel("accuracy change, 0->4 Waits (pts)")
    b.set_title("(b) By problem source", loc="left")
    save(fig, "fig4_followup")


# ---------------------------------------------------------------------------------------------
# Fig 5. Main sweep: per-model effects
# ---------------------------------------------------------------------------------------------
def fig_models():
    models = ["R1-Distill-Qwen-1.5B", "R1-Distill-Qwen-7B", "R1-Distill-Llama-8B", "R1-Distill-Qwen-14B", "QwQ-32B (AWQ)", "s1.1-32B (AWQ)"]
    t0 = [(-0.423, -1.778, 1.016), (0.051, -1.355, 1.592), (4.167, 1.965, 6.318), (0.644, -0.678, 2.016), (2.947, 1.389, 4.591), (0.051, -0.694, 0.796)]  # FA c113
    al = [(-0.313, -1.406, 0.788), (0.059, -1.000, 1.186), (4.582, 3.006, 6.157), (0.711, -0.136, 1.575), (4.395, 3.227, 5.632), (-0.601, -1.160, -0.076)]
    pooled = [("All six, T=0 (primary)", 1.239, 0.62, 1.89), ("All six, T=0.6", 1.705, 1.13, 2.30), ("Without the two, T=0", 0.080, -0.58, 0.78),
              ("3 control models, T=0", 0.034, -0.25, 0.34), ("3 control models, T=0.6", -2.371, -3.71, -1.08)]  # FA c110
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.8), gridspec_kw={"wspace": 0.75, "width_ratios": [1.15, 1]})
    n = len(models)
    for i, m in enumerate(models):
        y = n - 1 - i
        for (e, lo, hi), c, mk, dy in ((t0[i], BLUE, "o", 0.14), (al[i], AQUA, "D", -0.14)):
            a.plot([lo, hi], [y + dy, y + dy], color=c, lw=1.6, solid_capstyle="round")
            a.plot([e], [y + dy], mk, color=c, ms=5, mec="white", mew=0.8, label={0: None}.get(i, None))
    a.plot([], [], "-o", color=BLUE, label="T=0 (primary)"); a.plot([], [], "-D", color=AQUA, label="both temperatures")
    a.set_yticks(range(n)); a.set_yticklabels(models[::-1]); a.axvline(0, color=INK2, lw=0.8); a.grid(axis="y", visible=False)
    a.set_xlabel("accuracy change, 0->6 Waits (pts)"); a.set_title("(a) Per model, 492 math problems", loc="left"); a.legend(loc="lower right")
    forest(b, pooled, [BLUE, BLUE, BLUE, GREY, GREY], ["o", "o", "o", "X", "X"])
    b.set_xlabel("accuracy change, 0->6 Waits (pts)"); b.set_title("(b) Pooled, and never-forced controls", loc="left")
    save(fig, "fig5_models")


# ---------------------------------------------------------------------------------------------
# Fig 6. Scoring sensitivity
# ---------------------------------------------------------------------------------------------
def fig_scoring():
    ours = [  # FA cell 110 (T=0) and extraction_audit.ipynb (both temperatures, earlier extractor)
        ("Capped traces answer; main extractor (primary)", 1.239, 0.62, 1.89),
        ("Capped traces answer; span + symbolic scorer", 1.496, 0.87, 2.14),
        ("Capped traces scored as cut off; main extractor", -0.152, -0.86, 0.60),
        ("Capped traces scored as cut off; span scorer", -3.356, -4.12, -2.55),
    ]
    indep = [  # independent blind re-scoring of the raw generations (paper/draft7 on branch blind-draft7,
               # results/q1_pooled_delta_by_scoring.csv): own extractor, both temperatures, "Wait" only
        ("Capped trace = wrong", -17.4, -19.4, -15.5),
        ("Capped traces answer; answer region only (512-token limit bites)", 8.9, 7.3, 10.6),
        ("Last explicit answer anywhere in the text", 0.6, -0.2, 1.5),
        ("Last committed answer (limit removed, post hoc)", 1.6, 0.7, 2.5),
    ]
    fig, (a, b) = plt.subplots(2, 1, figsize=(7.0, 3.6), sharex=True, gridspec_kw={"hspace": 0.42})
    forest(a, ours, BLUE); forest(b, indep, VIOLET, "D")
    a.set_title("(a) Project scorers, six reasoning models, 492 math problems, T=0", loc="left")
    b.set_title("(b) Separate blinded re-scoring by an AI agent (own extractor, both temperatures)", loc="left")
    b.set_xlabel("measured effect of six forced Waits (pts), 95% interval"); a.set_xlim(-21, 12)
    save(fig, "fig6_scoring")


# ---------------------------------------------------------------------------------------------
# Fig 7. Forcing flips vs re-run flips
# ---------------------------------------------------------------------------------------------
def fig_flips():
    # FL cell 23: fixed %, broken % ; re-run and forcing k=1,2,4,6
    lab = ["re-run", "1", "2", "4", "6"]
    d = {"T = 0 (greedy)": ([2.36, 3.61, 3.99, 4.30, 4.33], [2.09, 2.79, 2.94, 3.14, 3.20]),
         "T = 0.6": ([5.98, 6.18, 6.46, 6.80, 7.07], [5.61, 5.44, 5.40, 5.36, 5.29])}
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.6), sharey=True, gridspec_kw={"wspace": 0.08})
    x = np.arange(5); wbar = 0.36
    for ax, (t, (fx, br)) in zip(axes, d.items()):
        ax.bar(x - wbar / 2 - 0.02, fx, wbar, color=AQUA, label="wrong -> right (fixed)")
        ax.bar(x + wbar / 2 + 0.02, br, wbar, color=ORANGE, label="right -> wrong (broken)")
        for xi, (f, b) in enumerate(zip(fx, br)):
            ax.text(xi - wbar / 2 - 0.02, f + 0.12, f"{f:.1f}", ha="center", fontsize=6.5, color=INK2)
            ax.text(xi + wbar / 2 + 0.02, b + 0.12, f"{b:.1f}", ha="center", fontsize=6.5, color=INK2)
        ax.axvline(0.5, color=GRID, lw=1.2)
        ax.set_xticks(x); ax.set_xticklabels(lab); ax.set_title(t, loc="left"); ax.grid(axis="x", visible=False)
        ax.set_xlabel("plain re-run  |  number of forced Waits")
    axes[0].set_ylabel("% of answers"); axes[0].legend(loc="upper left"); axes[0].set_ylim(0, 8.6)
    save(fig, "fig7_flips")


# ---------------------------------------------------------------------------------------------
# Fig 8. Noise floor: greedy re-runs, AIME single runs, single-study simulation
# ---------------------------------------------------------------------------------------------
def fig_noise():
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(7.0, 2.75), gridspec_kw={"wspace": 0.75, "width_ratios": [1.3, 0.75, 1.05]})
    # (a) FA cell 64: correctness flips % between two runs of the same condition, T=0
    m = ["Qwen2.5-7B*", "Qwen2.5-1.5B*", "Llama-3.1-8B*", "R1-Qwen-14B", "QwQ-32B", "R1-Qwen-1.5B", "s1.1-32B", "R1-Llama-8B", "R1-Qwen-7B"]
    v = [0.7, 1.1, 1.6, 2.7, 5.4, 5.7, 5.8, 6.3, 6.6]
    idt = [87.8, 87.5, 84.9, 57.0, 23.1, 46.1, 13.9, 49.1, 41.0]
    col = [GREY] * 3 + [BLUE] * 6
    a.barh(range(9), v, color=col, height=0.62)
    for i, (x, t) in enumerate(zip(v, idt)):
        a.text(x + 0.15, i, f"{x:.1f}%  ({t:.0f}% same text)", va="center", fontsize=6.3, color=INK2)
    a.set_yticks(range(9)); a.set_yticklabels(m); a.set_xlim(0, 13.5); a.grid(axis="y", visible=False)
    a.set_xlabel("answers whose grade flips (%)"); a.set_title("(a) Greedy request run twice", loc="left")
    # (b) FL cell 27: exact replication, AIME 2024, accuracy of each sampled run
    k0 = [36.7, 36.7, 43.3, 33.3]; k6 = [36.7, 33.3, 36.7, 43.3]
    b.plot([0] * 4, k0, "o", color=GREY, ms=6, mec="white"); b.plot([1] * 4, k6, "o", color=BLUE, ms=6, mec="white")
    b.plot([-0.22, 0.22], [37.5] * 2, color=INK, lw=1.4); b.plot([0.78, 1.22], [37.5] * 2, color=INK, lw=1.4)
    b.axhline(50, color=GREY, lw=0.9, ls=(0, (3, 2))); b.axhline(56.7, color=GREY, lw=0.9, ls=(0, (3, 2)))
    b.text(1.45, 50, "published 50.0", fontsize=6.3, color=INK2, va="bottom", ha="right")
    b.text(1.45, 56.7, "published 56.7", fontsize=6.3, color=INK2, va="bottom", ha="right")
    b.set_xticks([0, 1]); b.set_xticklabels(["none", "6 Waits"]); b.set_xlim(-0.5, 1.5); b.set_ylim(28, 60)
    b.set_ylabel("accuracy of one run (%)"); b.grid(axis="x", visible=False)
    b.set_title("(b) AIME 2024 runs", loc="left")
    # (c) FL cell 25: share of simulated 30-problem studies reporting a gain >= 6.7 (true effect +0.67)
    labs = ["P4", "Pbest", "S4", "Sbest"]
    g = [5.79, 6.92, 22.75, 26.82]; two = [6.48, 7.02, 39.84, 41.04]
    x = np.arange(4)
    c.bar(x, two, 0.62, color="#cde2fb", label="gain or loss >= 6.7")
    c.bar(x, g, 0.62, color=BLUE, label="gain >= 6.7")
    for xi, (gg, tt) in enumerate(zip(g, two)):
        c.text(xi, tt + 1, f"{gg:.0f}/{tt:.0f}", ha="center", fontsize=6.3, color=INK2)
    c.set_xticks(x); c.set_xticklabels(labs, fontsize=6.3); c.set_ylim(0, 58); c.grid(axis="x", visible=False)
    c.set_ylabel("simulated studies (%)"); c.legend(loc="upper left", fontsize=6.5)
    c.set_title("(c) Simulated studies", loc="left")
    save(fig, "fig8_noise")


# ---------------------------------------------------------------------------------------------
# Fig 9. Failure mode: R1-Distill-Qwen-7B runs into the cap
# ---------------------------------------------------------------------------------------------
def fig_looping():
    k = np.arange(5)  # ablations.ipynb cell 13 table (position phase), 130 problems x 2 runs, cap 16,384
    acc = {"R1-Distill-Qwen-7B": [84.2, 84.2, 83.1, 82.7, 81.5], "QwQ-32B": [88.1, 88.8, 88.8, 89.6, 89.2]}
    tok = {"R1-Distill-Qwen-7B": [4594, 5086, 6564, 9769, 13563], "QwQ-32B": [5158, 5392, 5595, 5798, 5991]}
    cap = {"R1-Distill-Qwen-7B": [8.8, 9.6, 16.9, 35.8, 60.0], "QwQ-32B": [9.6, 9.6, 10.0, 10.4, 10.4]}
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.45), gridspec_kw={"wspace": 0.55})
    for ax, d, yl, tt in zip(axes, (acc, tok, cap), ("accuracy (%)", "mean thinking tokens", "traces ending at the cap (%)"),
                             ("(a) Accuracy", "(b) Thinking length", "(c) Cap hits")):
        for (name, y), c, mk in zip(d.items(), (ORANGE, BLUE), ("s", "o")):
            ax.plot(k, y, "-" + mk, color=c, label=name)
        ax.set_xticks(k); ax.set_xlabel("forced Waits"); ax.set_ylabel(yl); ax.set_title(tt, loc="left")
    axes[0].legend(loc="lower left", fontsize=6.5); axes[0].set_ylim(78, 91)
    save(fig, "fig9_looping")


# ---------------------------------------------------------------------------------------------
# Fig 10. Forcing effect at each budget (forcing x budget)
# ---------------------------------------------------------------------------------------------
def fig_budget_interaction():
    # FA cell 237: k=4 - k=0 at each budget, and accuracy at k=0
    d = {"QwQ-32B (130x2)": ([2048, 4096, 8192, 16384], [69.6, 78.1, 85.0, 88.1], [-0.385, 1.154, 0.769, 1.154], [-3.077, -0.385, 0.0, -0.769], [2.308, 3.462, 2.308, 3.846]),
         "R1-Distill-Qwen-7B (130x2)": ([2048, 4096, 8192, 16384], [71.5, 76.9, 81.5, 84.2], [-0.385, 0.385, 0.385, -2.692], [-2.308, -0.769, -0.769, -5.769], [1.538, 1.923, 1.923, 0.385]),
         "s1-32B (150x4)": ([2000, 4000, 8000, 16000, 32000], [19.0, 26.0, 29.0, 29.0, 28.2], [-1.0, -0.333, 0.333, 0.333, 0.667], [-2.333, -1.0, -1.333, -1.333, -0.667], [0.0, 0.0, 2.0, 2.0, 2.0])}
    fig, axes = plt.subplots(2, 3, figsize=(7.0, 3.7), sharex="col", gridspec_kw={"wspace": 0.38, "hspace": 0.16, "height_ratios": [1, 1]})
    for j, (name, (bud, a0, dl, lo, hi)) in enumerate(d.items()):
        x = np.arange(len(bud)); dl, lo, hi = map(np.array, (dl, lo, hi))
        axes[0, j].plot(x, a0, "-s", color=ORANGE); axes[0, j].set_title(name, loc="left")
        axes[1, j].errorbar(x, dl, yerr=[dl - lo, hi - dl], fmt="o", color=BLUE, elinewidth=1.5, mec="white", mew=0.8)
        axes[1, j].axhline(0, color=INK2, lw=0.8); axes[1, j].set_ylim(-6.5, 4.5)
        axes[1, j].set_xticks(x); axes[1, j].set_xticklabels([f"{b // 1000}k" for b in bud]); axes[1, j].set_xlabel("thinking budget (tokens)")
    axes[0, 0].set_ylabel("accuracy, no forcing (%)"); axes[1, 0].set_ylabel("effect of 4 Waits (pts)")
    save(fig, "fig10_budget_interaction")


# ---------------------------------------------------------------------------------------------
# Fig 11. Alternatives: other strings, other position, voting, loop-aware stopping
# ---------------------------------------------------------------------------------------------
def fig_alternatives():
    rows = [
        ('"Hmm" - "Wait" (6 models, 0->6, T=0)', -0.33, -1.20, 0.56),                      # FA c120
        ('"Actually" - "Wait" (6 models, 0->6, T=0)', -0.98, -1.92, -0.03),
        ('"Hmm" - "Wait" (s1-32B, 1-2 insertions, one run)', -0.33, -1.67, 1.00),            # FA c221
        ('no string - "Wait" (s1-32B, 1-2 insertions, one run)', -0.33, -3.00, 2.00),
        ("every 600 tokens - at natural stop: QwQ-32B", -1.54, -4.62, 1.15),                  # FA c232
        ("every 600 tokens - at natural stop: R1-Qwen-7B", 1.15, -3.08, 5.38),
        ("every 600 tokens - at natural stop: s1-32B", -4.33, -8.67, 0.00),
        ("4 Waits - majority vote, matched tokens: QwQ-32B", 0.29, -1.91, 2.79),              # FA c255
        ("4 Waits - majority vote, matched tokens: R1-Qwen-7B", -4.27, -7.67, -1.11),
        ("4 Waits - majority vote, matched tokens: s1-32B", 0.29, -1.00, 1.63),
        ("stop forcing at first loop - plain forcing: R1-Qwen-7B", 3.85, 1.54, 6.54),         # FA c257
    ]
    cols = [BLUE] * 4 + [VIOLET] * 3 + [ORANGE] * 3 + [AQUA]
    mk = ["o"] * 4 + ["D"] * 3 + ["s"] * 3 + ["^"]
    fig, ax = plt.subplots(figsize=(7.0, 3.5))
    forest(ax, rows, cols, mk)
    for y in (0.5, 3.5, 6.5): ax.axhline(y, color=GRID, lw=1.0)
    ax.set_xlabel("difference in accuracy (pts), 95% interval. Negative = the first-named option is worse")
    ax.set_xlim(-10, 8)
    save(fig, "fig11_alternatives")


# ---------------------------------------------------------------------------------------------
# Fig 12. Difficulty terciles and predictability
# ---------------------------------------------------------------------------------------------
def fig_difficulty_predict():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.7), gridspec_kw={"wspace": 0.42})
    # FA cell 122: effect of 6 Waits by difficulty tercile (difficulty from the other seed)
    x = np.arange(3)
    for (lab, d, lo, hi), c, mk, dx in ((("T = 0.6", [2.092, 2.744, 0.279], [0.883, 1.753, -0.266], [3.336, 3.758, 0.856]), AQUA, "D", -0.09),
                                        (("T = 0", [2.913, 1.973, -1.169], [1.467, 1.025, -1.668], [4.469, 3.039, -0.716]), BLUE, "o", 0.09)):
        d, lo, hi = map(np.array, (d, lo, hi))
        a.errorbar(x + dx, d, yerr=[d - lo, hi - d], fmt=mk, color=c, elinewidth=1.5, mec="white", mew=0.8, label=lab)
    a.axhline(0, color=INK2, lw=0.8); a.set_xticks(x); a.set_xticklabels(["hard", "medium", "easy"]); a.set_xlim(-0.5, 2.5)
    a.set_ylabel("effect of 6 Waits (pts)"); a.set_xlabel("difficulty tercile (set on an independent run)")
    a.set_title("(a) Effect by problem difficulty", loc="left"); a.legend(loc="lower left")
    # FL cell 32: AUC of pre-forcing trace features
    labs = ["fixed", "broken"]; forc = [(0.764, 0.742, 0.785), (0.735, 0.712, 0.756)]; plc = [(0.814, 0.798, 0.831), (0.796, 0.780, 0.811)]
    lomo = [(0.680, 0.656, 0.705), (0.723, 0.701, 0.745)]
    for i in range(2):
        for (e, lo, hi), c, mk, dx, lb in ((forc[i], BLUE, "o", -0.2, "by forcing"), (plc[i], GREY, "X", 0.0, "by a plain re-run (placebo)"),
                                           (lomo[i], VIOLET, "D", 0.2, "by forcing, unseen model")):
            b.errorbar([i + dx], [e], yerr=[[e - lo], [hi - e]], fmt=mk, color=c, elinewidth=1.5, mec="white", mew=0.8, label=lb if i == 0 else None)
    b.axhline(0.5, color=INK2, lw=0.8); b.set_xticks([0, 1]); b.set_xticklabels(['answer "fixed"', 'answer "broken"']); b.set_xlim(-0.5, 1.5)
    b.set_ylim(0.3, 0.9); b.text(1.45, 0.505, "chance", fontsize=6.5, color=INK2, ha="right", va="bottom"); b.set_ylabel("AUC from pre-forcing trace features")
    b.set_title("(b) Predicting which answers change", loc="left"); b.legend(loc="lower center", fontsize=6.5)
    save(fig, "fig12_difficulty_predict")


# ---------------------------------------------------------------------------------------------
# Fig 13. Cost: cap hits by model and what goes wrong in broken answers
# ---------------------------------------------------------------------------------------------
def fig_cost():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.75), gridspec_kw={"wspace": 0.3})
    k = [0, 1, 2, 4, 6]  # FA cell 99 (cap share by model): % of answers that hit the 8,192-token cap, main sweep
    d = {"R1-Qwen-1.5B": [28.1, 32.8, 42.2, 70.7, 80.6], "R1-Qwen-7B": [18.3, 20.4, 29.4, 60.2, 70.5], "s1.1-32B": [19.1, 21.6, 24.7, 43.3, 70.4],
         "R1-Llama-8B": [20.4, 21.3, 24.2, 31.1, 38.1], "QwQ-32B": [18.9, 19.4, 21.1, 28.7, 37.1], "R1-Qwen-14B": [15.8, 18.7, 20.4, 22.8, 25.7]}
    dy = {"R1-Qwen-7B": 4, "s1.1-32B": -4, "R1-Llama-8B": 4, "QwQ-32B": -4}
    for name, y in d.items():
        a.plot(k, y, "-o", color=BLUE, lw=1.3, ms=3.5)
        a.annotate(name, (6, y[-1]), textcoords="offset points", xytext=(4, dy.get(name, 0)), va="center", fontsize=6.3, color=INK2)
    a.plot(k, [6.2, 5.4, 6.2, 6.1, 6.2], "-X", color=GREY, lw=1.2, ms=4)
    a.annotate("controls (max)", (6, 6.2), textcoords="offset points", xytext=(4, 0), va="center", fontsize=6.3, color=INK2)
    a.set_xticks(k); a.set_xlim(-0.3, 8.6); a.set_xlabel("forced Waits"); a.set_ylabel("answers ending at the 8,192 cap (%)")
    a.set_title("(a) Forcing pushes traces into the cap", loc="left")
    # FA cell 138: what happened in answers broken by forcing (% of broken answers)
    kk = ["1", "2", "4", "6"]
    parts = [("truncated at the cap", [35.4, 39.9, 45.7, 52.3], ORANGE), ("changed answer, finished normally", [38.8, 34.3, 30.4, 23.2], BLUE),
             ("drifted from the question", [20.4, 19.4, 15.5, 14.4], AQUA), ("looping", [5.5, 6.4, 8.4, 10.0], VIOLET)]
    bottom = np.zeros(4)
    for lab, v, c in parts:
        b.bar(kk, v, 0.62, bottom=bottom, color=c, label=lab, edgecolor="white", linewidth=1.2)
        for i, (vv, bb) in enumerate(zip(v, bottom)):
            b.text(i, bb + vv / 2, f"{vv:.0f}", ha="center", va="center", fontsize=6.5, color="white")
        bottom += np.array(v)
    b.set_xlabel("forced Waits"); b.set_ylabel("share of right -> wrong answers (%)"); b.grid(axis="x", visible=False)
    b.set_title("(b) What happened in broken answers", loc="left")
    b.legend(loc="upper center", bbox_to_anchor=(0.5, -0.24), ncol=2, fontsize=6.3)
    save(fig, "fig13_cost")


if __name__ == "__main__":
    for f in (fig_overview, fig_cap_vs_extension, fig_s1_released, fig_followup, fig_models, fig_scoring, fig_flips,
              fig_noise, fig_looping, fig_budget_interaction, fig_alternatives, fig_difficulty_predict, fig_cost):
        f(); print("ok", f.__name__)
