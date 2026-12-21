#!/usr/bin/env python3
"""Create vector mathematical plots and Graphviz teaching diagrams."""
from pathlib import Path
import subprocess
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "diagrams"
D.mkdir(exist_ok=True)
PAPER = "#F7F4EE"
INK = "#202326"
MUTED = "#666A6C"
RULE = "#D9D2C7"
RUST = "#B9533F"
GOLD = "#B48B43"
GREEN = "#49645E"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.edgecolor": RULE,
    "axes.titlecolor": INK,
    "figure.facecolor": PAPER,
    "axes.facecolor": PAPER,
    "savefig.facecolor": PAPER,
})

# 1. Scatter and fitted regression line: exact data from Unit I.
x = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([2, 4, 5, 4, 5], dtype=float)
xx = np.linspace(0.7, 5.3, 200)
fig, ax = plt.subplots(figsize=(7.2, 4.2))
ax.scatter(x, y, s=64, color=GREEN, edgecolor=PAPER, linewidth=1.2, zorder=3, label="Observed data")
ax.plot(xx, 2.2 + 0.6 * xx, color=RUST, linewidth=2.4, label=r"Least-squares line: $\hat y=2.2+0.6x$")
ax.axhline(4, color=GOLD, linestyle=(0, (4, 3)), linewidth=1.0, alpha=.9)
ax.axvline(3, color=GOLD, linestyle=(0, (4, 3)), linewidth=1.0, alpha=.9)
ax.scatter([3], [4], marker="D", s=42, color=GOLD, edgecolor=PAPER, zorder=4, label=r"$(\bar x,\bar y)=(3,4)$")
ax.set(xlabel="x", ylabel="y", xlim=(0.5, 5.5), ylim=(1.4, 5.7), title="Observed pairs and the fitted linear regression")
ax.grid(True, color=RULE, linewidth=.6, alpha=.8)
ax.legend(frameon=False, loc="lower right")
fig.tight_layout()
fig.savefig(D / "regression_fit.pdf", bbox_inches="tight")
fig.savefig(D / "regression_fit.svg", bbox_inches="tight")
plt.close(fig)

# 2. Normal curve: N(70, 10^2), P(60 < X < 80).
mu, sigma = 70, 10
xv = np.linspace(38, 102, 600)
pdf = norm.pdf(xv, mu, sigma)
mask = (xv >= 60) & (xv <= 80)
fig, ax = plt.subplots(figsize=(7.2, 4.1))
ax.plot(xv, pdf, color=INK, linewidth=2.1)
ax.fill_between(xv[mask], 0, pdf[mask], color=RUST, alpha=.30, label=r"$P(60<X<80)\approx0.6827$")
for value, label, color in [(60, r"$\mu-\sigma=60$", GOLD), (70, r"$\mu=70$", GREEN), (80, r"$\mu+\sigma=80$", GOLD)]:
    ax.axvline(value, color=color, linestyle=(0, (4, 3)), linewidth=1.15)
    ax.text(value, max(pdf)*.08, label, color=color, rotation=90, ha="right", va="bottom", fontsize=8)
ax.set(xlabel="X (marks)", ylabel="Probability density", title=r"Normal distribution $X\sim N(70,10^2)$")
ax.set_ylim(bottom=0)
ax.grid(True, axis="y", color=RULE, linewidth=.6)
ax.legend(frameon=False, loc="upper right")
fig.tight_layout()
fig.savefig(D / "normal_interval.pdf", bbox_inches="tight")
fig.savefig(D / "normal_interval.svg", bbox_inches="tight")
plt.close(fig)

# 3. MODI loop diagram for the first entering cell S3-D2.
fig, ax = plt.subplots(figsize=(6.6, 4.2))
rows, cols = 3, 3
for r in range(rows):
    for c in range(cols):
        ax.add_patch(plt.Rectangle((c, rows-1-r), 1, 1, facecolor="#FFFDF9", edgecolor=RULE, linewidth=1.1))
        ax.text(c+.5, rows-1-r+.5, f"S{r+1}–D{c+1}", ha="center", va="center", color=MUTED, fontsize=8)
loop = [(1, 1, "+", RUST), (1, 2, "-", GREEN), (2, 2, "+", RUST), (2, 1, "-", GREEN)]
coords = []
for r, c, sign, color in loop:
    x0, y0 = c + .5, rows - 1 - r + .5
    coords.append((x0, y0))
    ax.add_patch(plt.Circle((x0, y0), .21, facecolor=color, edgecolor=PAPER, linewidth=1.2, zorder=3))
    ax.text(x0, y0, sign, ha="center", va="center", color="white", fontweight="bold", fontsize=14, zorder=4)
for i in range(len(coords)):
    x1, y1 = coords[i]
    x2, y2 = coords[(i+1) % len(coords)]
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops={"arrowstyle":"->", "color":GOLD, "lw":1.7, "shrinkA":18, "shrinkB":18}, zorder=2)
ax.set_xlim(-.1, 3.1); ax.set_ylim(-.1, 3.1); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Closed MODI adjustment loop: entering cell S3–D2", pad=12)
ax.text(1.5, -.02, r"$\theta=\min(18,6)=6$; add to + cells, subtract from minus cells", ha="center", va="top", color=INK, fontsize=8.5)
fig.tight_layout()
fig.savefig(D / "modi_loop.pdf", bbox_inches="tight")
fig.savefig(D / "modi_loop.svg", bbox_inches="tight")
plt.close(fig)

DOTS = {
"test_selection": r'''digraph G {
  graph [rankdir=TB, bgcolor="#F7F4EE", pad="0.24", nodesep="0.28", ranksep="0.38", fontname="Noto Sans", label="CHOOSE A TEST FROM THE RESPONSE VARIABLE", labelloc=t, fontsize=16, fontcolor="#202326"];
  node [shape=box, style="rounded,filled", fillcolor="#FFFDF9", color="#D9D2C7", penwidth=1.2, fontname="Noto Sans", fontsize=12.2, fontcolor="#202326", margin="0.14,0.09"];
  edge [color="#B48B43", penwidth=1.35, arrowsize=.7, fontname="Noto Sans", fontsize=10.4, fontcolor="#666A6C"];
  start [label="What kind of outcome is observed?", fillcolor="#F2EAD8", color="#B48B43"];
  mean [label="One population mean?", fillcolor="#F2DFD8", color="#B9533F"];
  sigma [label="Population σ known?", fillcolor="#F2DFD8", color="#B9533F"];
  z [label="One-sample Z test\n(mean; σ known)", fillcolor="#E6EEE9", color="#49645E"];
  t [label="One-sample t test\n(mean; σ estimated)", fillcolor="#E6EEE9", color="#49645E"];
  cats [label="Categorical counts?", fillcolor="#F2EAD8", color="#B48B43"];
  chi [label="Chi-square\nfit or independence", fillcolor="#E6EEE9", color="#49645E"];
  groups [label="Compare 3+ independent means?", fillcolor="#F2DFD8", color="#B9533F"];
  anova [label="One-way ANOVA\nF statistic", fillcolor="#E6EEE9", color="#49645E"];
  prop [label="One proportion?", fillcolor="#F2DFD8", color="#B9533F"];
  zp [label="One-proportion Z test\n(large-sample conditions)", fillcolor="#E6EEE9", color="#49645E"];
  clarify [label="Check study design / ask instructor\n(e.g. ambiguous ‘p-test’ label)", fillcolor="#F2EAD8", color="#B48B43"];
  start -> mean [label="numeric"];
  start -> cats [label="counts"];
  mean -> sigma [label="yes"];
  sigma -> z [label="yes"];
  sigma -> t [label="no"];
  mean -> prop [label="proportion"];
  prop -> zp [label="yes"];
  prop -> clarify [label="no / unclear"];
  cats -> chi [label="yes"];
  cats -> groups [label="mean comparison"];
  groups -> anova [label="3 or more"];
  groups -> clarify [label="paired / 2 groups / other"];
}''',
"transportation_flow": r'''digraph G {
  graph [rankdir=TB, bgcolor="#F7F4EE", pad="0.24", nodesep="0.26", ranksep="0.34", fontname="Noto Sans", label="TRANSPORTATION PROBLEM: FROM FEASIBLE TO OPTIMAL", labelloc=t, fontsize=16, fontcolor="#202326"];
  node [shape=box, style="rounded,filled", fillcolor="#FFFDF9", color="#D9D2C7", penwidth=1.2, fontname="Noto Sans", fontsize=12.2, fontcolor="#202326", margin="0.15,0.10"];
  edge [color="#B48B43", penwidth=1.3, arrowsize=.7, fontname="Noto Sans", fontsize=10.2, fontcolor="#666A6C"];
  input [label="Cost matrix + supplies + demands", fillcolor="#F2EAD8", color="#B48B43"];
  balance [label="Balance totals\n(dummy row / column if needed)"];
  initial [label="Initial basic feasible solution\nNWC · Least Cost · VAM", fillcolor="#F2DFD8", color="#B9533F"];
  basis [label="Check independent basic cells\n(m+n−1 for non-degenerate basis)"];
  modi [label="MODI: solve uᵢ + vⱼ = cᵢⱼ\nfor basic cells"];
  delta [label="Compute reduced costs\nΔᵢⱼ = cᵢⱼ − uᵢ − vⱼ"];
  decision [shape=diamond, label="Any Δᵢⱼ < 0?", fillcolor="#F2EAD8", color="#B48B43", width=1.8, height=.8];
  optimal [label="Optimal allocation\n(all non-basic Δ ≥ 0)", fillcolor="#E6EEE9", color="#49645E"];
  loop [label="Choose entering cell; form closed loop\n+ / − signs; θ = minimum minus allocation"];
  update [label="Update allocations and repeat", fillcolor="#F2DFD8", color="#B9533F"];
  input -> balance -> initial -> basis -> modi -> delta -> decision;
  decision -> optimal [label="no"];
  decision -> loop [label="yes"];
  loop -> update -> modi;
}''',
"hungarian_flow": r'''digraph G {
  graph [rankdir=TB, bgcolor="#F7F4EE", pad="0.24", nodesep="0.25", ranksep="0.32", fontname="Noto Sans", label="HUNGARIAN METHOD: MINIMUM-COST ASSIGNMENT", labelloc=t, fontsize=16, fontcolor="#202326"];
  node [shape=box, style="rounded,filled", fillcolor="#FFFDF9", color="#D9D2C7", penwidth=1.2, fontname="Noto Sans", fontsize=12.2, fontcolor="#202326", margin="0.15,0.10"];
  edge [color="#B48B43", penwidth=1.3, arrowsize=.7, fontname="Noto Sans", fontsize=10.2, fontcolor="#666A6C"];
  input [label="Original cost matrix", fillcolor="#F2EAD8", color="#B48B43"];
  square [label="Make square if needed\n(add dummy row / column)"];
  row [label="Row reduction"];
  col [label="Column reduction"];
  cover [label="Cover all zeros with minimum\nnumber of horizontal / vertical lines"];
  decision [shape=diamond, label="Number of lines = n?", fillcolor="#F2EAD8", color="#B48B43", width=1.8, height=.8];
  assign [label="Select n independent zeros\none per row and column", fillcolor="#E6EEE9", color="#49645E"];
  cost [label="Evaluate total using original costs", fillcolor="#E6EEE9", color="#49645E"];
  adjust [label="Find smallest uncovered k; subtract k\nfrom uncovered cells; add k at intersections"];
  input -> square -> row -> col -> cover -> decision;
  decision -> assign [label="yes"];
  assign -> cost;
  decision -> adjust [label="no"];
  adjust -> cover;
}'''
}
for name, source in DOTS.items():
    dot = D / f"{name}.dot"
    dot.write_text(source, encoding="utf-8")
    subprocess.run(["dot", "-Tpdf", str(dot), "-o", str(D / f"{name}.pdf")], check=True)
    subprocess.run(["dot", "-Tsvg", str(dot), "-o", str(D / f"{name}.svg")], check=True)
print("Created diagrams:", ", ".join(p.name for p in sorted(D.iterdir()) if p.suffix in {'.pdf','.svg'}))


# 7. Cover motif: three compact mathematical signatures of the course.
fig, axes = plt.subplots(1, 3, figsize=(10.5, 2.35), gridspec_kw={"wspace": 0.42})
COVER_PAPER = "#F7F4EE"
COVER_MUTED = "#D8D0C5"
COVER_GOLD = "#D4AE69"
COVER_RUST = "#D97860"
COVER_GREEN = "#9AB7A8"
for ax in axes:
    ax.set_facecolor("none")
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

# Distribution: a normal density with the central interval highlighted.
ax = axes[0]
t = np.linspace(-3, 3, 300)
y = np.exp(-0.5 * t**2)
y /= y.max()
ax.plot((t + 3) / 6, 0.20 + 0.55 * y, color=COVER_PAPER, lw=2.0)
mask = np.abs(t) <= 1
ax.fill_between((t[mask] + 3) / 6, 0.20, 0.20 + 0.55 * y[mask], color=COVER_RUST, alpha=.58)
ax.plot([0.03, .97], [.20, .20], color=COVER_MUTED, lw=.7, alpha=.8)
ax.text(.5, .94, "DISTRIBUTION", ha="center", va="center", color=COVER_GOLD, fontsize=10, fontweight="bold")
ax.text(.5, .04, r"$\mu\;\pm\;\sigma$", ha="center", va="center", color=COVER_MUTED, fontsize=10)

# Regression: observed data and fitted line.
ax = axes[1]
xp = np.array([.10, .28, .46, .64, .82, .91])
yp = np.array([.28, .40, .49, .46, .69, .73])
ax.plot([.05, .95], [.25, .78], color=COVER_RUST, lw=2.1)
ax.scatter(xp, yp, s=27, color=COVER_GREEN, edgecolor=COVER_PAPER, linewidth=.8, zorder=3)
ax.plot([.05, .95], [.20, .20], color=COVER_MUTED, lw=.7, alpha=.8)
ax.text(.5, .94, "REGRESSION", ha="center", va="center", color=COVER_GOLD, fontsize=10, fontweight="bold")
ax.text(.5, .04, r"$\hat y=a+bx$", ha="center", va="center", color=COVER_MUTED, fontsize=10)

# Assignment: a 3 x 3 grid with one independent assignment in each row/column.
ax = axes[2]
xs = [.28, .50, .72]
ys = [.28, .50, .72]
for x0 in xs:
    for y0 in ys:
        ax.scatter([x0], [y0], s=36, color=COVER_PAPER, edgecolor=COVER_MUTED, linewidth=.8, zorder=3)
assignments = [(0, 1), (1, 0), (2, 2)]
for i, j in assignments:
    ax.plot([xs[i], xs[j]], [ys[2-i], ys[2-j]], color=COVER_GREEN, lw=2.0, alpha=.95, zorder=2)
ax.text(.5, .94, "ASSIGNMENT", ha="center", va="center", color=COVER_GOLD, fontsize=10, fontweight="bold")
ax.text(.5, .04, r"$\min\;\sum c_{ij}x_{ij}$", ha="center", va="center", color=COVER_MUTED, fontsize=10)

fig.patch.set_alpha(0)
fig.savefig(D / "cover_motif.pdf", transparent=True, bbox_inches="tight", pad_inches=.03)
fig.savefig(D / "cover_motif.svg", transparent=True, bbox_inches="tight", pad_inches=.03)
plt.close(fig)
print("Created cover_motif.pdf/.svg")
