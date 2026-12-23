import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
r3 = json.load(open("results/abm3_results.json")); r2 = json.load(open("results/abm2_results.json"))
BLUE, ORANGE = "#2a78d6", "#eb6834"
fig, ax = plt.subplots(1, 3, figsize=(14, 4.5), dpi=200, gridspec_kw={"wspace": 0.3})
ds = r3["ds"]
for mode, col, lab in [("chain", BLUE, "Transmission to new generations"), ("single", ORANGE, "Same group keeps playing")]:
    ax[0].plot(ds, [r3["res"][f"additive|{mode}|{d}"][-1] for d in ds], "-o", color=col, lw=2, ms=6, mec="white", mew=1.5, label=lab)
    ax[0].plot(ds, [r3["res"][f"cell|{mode}|{d}"][-1] for d in ds], "--", color=col, lw=1.5, alpha=0.7)
ax[0].plot([], [], "--", color="#888", lw=1.5, label="(dashed: memorizers)")
ax[0].set_xlabel("Diversity: how much people's exceptions differ\n(0 = shared exceptions, 1 = fully individual)")
ax[0].set_ylabel("Cells away from nearest action-only rule")
ax[0].set_title("A. After 15 generations' worth of rounds", loc="left", fontsize=10.5)
ax[0].legend(frameon=False, fontsize=8.5, loc="lower left")
g = np.arange(1, 16)
for d, ls in [(0.0, ":"), (0.6, "--"), (1.0, "-")]:
    ax[1].plot(g, r3["res"][f"additive|chain|{d}"], color=BLUE, ls=ls, lw=2, label=f"Transmission, diversity {d:g}")
    ax[1].plot(g, r3["res"][f"additive|single|{d}"], color=ORANGE, ls=ls, lw=2, label=f"Same group, diversity {d:g}")
ax[1].set_xlabel("Generation (or block of 48 rounds)")
ax[1].set_ylabel("Cells away from nearest action-only rule")
ax[1].set_title("B. Trajectories", loc="left", fontsize=10.5)
ax[1].legend(frameon=False, fontsize=7.5, loc="upper center", ncol=2, columnspacing=1)
ax[1].set_xticks([1, 5, 10, 15]); ax[1].set_ylim(0, 6.6); ax[1].set_yticks(range(0, 6))
div = r2["div"]
for mode, col, lab in [("chain", BLUE, "Transmission"), ("single", ORANGE, "Same group")]:
    ax[2].plot(div, [r2["res"][f"additive|{mode}|{s}"][0][-1] for s in div], "-o", color=col, lw=2, ms=6, mec="white", mew=1.5, label=lab)
ax[2].axhline(4, color="#888", lw=1, ls=":")
ax[2].text(3, 4.12, "shared morality itself", ha="right", fontsize=8, color="#666")
ax[2].set_xlabel("Noise around a shared, context-sensitive morality")
ax[2].set_ylabel("Cells away from nearest action-only rule")
ax[2].set_title("C. Contrast: diversity as noise\naround shared exceptions", loc="left", fontsize=10.5)
ax[2].legend(frameon=False, fontsize=8.5, loc="lower right")
for a in ax:
    a.set_ylim(0, a.get_ylim()[1] if a is ax[1] else 6)
    for s in ("top", "right"): a.spines[s].set_visible(False)
    a.grid(axis="y", color="#e1e0d9", lw=0.8)
fig.savefig("figures/abm_transmission_x_diversity.png", bbox_inches="tight")
