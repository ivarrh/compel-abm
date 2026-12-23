import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
d = json.load(open("results/abm_results.json")); agg, res = d["agg"], d["res"]
BLUE, AQUA, GRAY, ORANGE, VIOLET = "#2a78d6", "#1baf7a", "#9a9890", "#eb6834", "#6250d6"
fig, ax = plt.subplots(1, 3, figsize=(14, 4.4), dpi=200, gridspec_kw={"wspace": 0.32})
Ns = [1, 2, 3, 5, 10, 20, 50]
ax[0].plot(Ns, [agg[f"action|{n}"][0] for n in Ns], "-o", color=BLUE, lw=2, ms=6, mec="white", mew=1.5)
ax[0].set_xscale("log"); ax[0].set_xticks(Ns); ax[0].set_xticklabels(Ns)
ax[0].set_xlabel("Group size"); ax[0].set_ylabel("Cells away from nearest action-only rule")
ax[0].set_title("A. Aggregation alone:\ncell-by-cell majority of seeds", loc="left", fontsize=10.5)
g = np.arange(1, 16)
for key, col, lab, ls in [("action|3|additive|16", BLUE, "Generalizers, full transmission", "-"),
                          ("action|3|additive|6", AQUA, "Generalizers, 6 of 16 cells", "-"),
                          ("action|3|cell|16", ORANGE, "Memorizers, full transmission", "-"),
                          ("action|3|additive|0", GRAY, "No transmission", "--")]:
    ax[1].plot(g, res[key][0], color=col, lw=2, ls=ls, label=lab)
ax[1].set_xlabel("Generation"); ax[1].set_ylabel("Cells away from nearest action-only rule")
ax[1].set_title("B. Groups of 3 across generations", loc="left", fontsize=10.5)
ax[1].legend(frameon=False, fontsize=8.5, loc="upper right")
for W, ls, wl in [("action", "-", "agreement on actions"), ("context", "--", "agreement on contexts")]:
    r = res[f"{W}|3|additive|16"]
    ax[2].plot(g, r[0], color=BLUE, lw=2, ls=ls, label=f"Action-only rule, {wl}")
    ax[2].plot(g, r[1], color=VIOLET, lw=2, ls=ls, label=f"Context-only rule, {wl}")
ax[2].set_xlabel("Generation"); ax[2].set_ylabel("Cells away from nearest rule")
ax[2].set_title("C. Control: swap which dimension\npeople agree on (groups of 3)", loc="left", fontsize=10.5)
ax[2].legend(frameon=False, fontsize=8, loc="center right")
for a in ax:
    a.set_ylim(0, 8.3)
    for s in ("top", "right"): a.spines[s].set_visible(False)
    a.grid(axis="y", color="#e1e0d9", lw=0.8)
ax[1].set_xticks([1, 5, 10, 15]); ax[2].set_xticks([1, 5, 10, 15])
fig.savefig("figures/abm_rule_emergence.png", bbox_inches="tight")
