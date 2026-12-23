"""CoMPEL Part B1, Fig. 4: final-generation rule-likeness by moral diversity (Model 3, generalizers).
Reads results/abm3_results.json; writes figures/B1_fig4_abm.png and .pdf (half page width)."""
import json, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
BLUE, ORANGE, INK, MUTED, GRID = "#2a78d6", "#eb6834", "#1d2421", "#5e6a64", "#e4e2da"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
                     "axes.edgecolor": MUTED, "axes.linewidth": 0.6, "xtick.color": MUTED, "ytick.color": MUTED,
                     "axes.spines.top": False, "axes.spines.right": False})
r = json.load(open("results/abm3_results.json")); ds = r["ds"]
fig, ax = plt.subplots(figsize=(8.3 / 2.54, 2.15))
for mode, col in [("chain", BLUE), ("single", ORANGE)]:
    ax.plot(ds, [r["res"][f"additive|{mode}|{d}"][-1] for d in ds], "-o", color=col, lw=1.6, ms=4, mec="white", mew=1)
ax.text(0.30, 3.75, "same group keeps coordinating", color=ORANGE, fontsize=7)
ax.text(0.02, 0.45, "transmission to\nnew generations", color=BLUE, fontsize=7)
ax.set_xlabel("Moral diversity\n(0 = shared exceptions, 1 = fully individual)")
ax.set_ylabel("Distance from a simple rule\n(cells; lower = more rule-like)")
ax.set_ylim(0, 4.5); ax.set_xticks([0, .2, .4, .6, .8, 1]); ax.grid(axis="y", color=GRID, lw=0.6)
ax.text(1.0, 4.45, "after 15 generations", ha="right", va="top", fontsize=7, color=MUTED, style="italic")
for ext in ("png", "pdf"):
    fig.savefig(f"figures/B1_fig4_abm.{ext}", dpi=300, bbox_inches="tight", pad_inches=0.03)
