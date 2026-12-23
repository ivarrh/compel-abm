# CoMPEL pilot agent-based models

Agent-based simulations of how a shared legal code emerges when members of a group coordinate on verdicts, and of how moral diversity and cultural transmission shape whether that code becomes a simple rule.

This is pilot work for the ERC Consolidator Grant proposal *CoMPEL: Coordination, Moral Pluralism and the Emergence of Law* (PI: Ivar Rodríguez Hannikainen, University of Granada). Model 3 is the result shown in Part B1, Fig. 4. Work Package 2 tests the same predictions with human groups in the laboratory.

## The models

Agents judge cases on a grid of 4 actions × 4 contexts, and each agent holds a private binary verdict (allowed/punishable) for every cell. In each round, a random case comes up. Each agent's verdict weighs its own view (weight 1 − α) against what it expects the others to do (weight α = 0.7), with logistic choice noise (τ = 0.1). Agents learn the others' choices in one of two ways. *Memorizers* track each cell separately. *Generalizers* also pool information across the actions and contexts. At the end of a generation, the group's shared code is the majority verdict in each cell. It is scored by its distance (number of cells) from the nearest action-only code, i.e. a simple rule that ignores context. Lower means more rule-like.

| Script | Question | Output |
|---|---|---|
| `abm.py` | Model 1. Does transmission across generations turn coordination into a rule, and does that depend on whether people agree about actions or about contexts? | `results/abm_results.json` |
| `abm2.py` | Model 2 (contrast). If everyone shares the same context-sensitive exceptions plus noise, does transmission still produce a rule? | `results/abm2_results.json` |
| `abm3.py` | Model 3. How does moral diversity (how individual people's exceptions are) interact with transmission? | `results/abm3_results.json` |

`abm2.py` imports from `abm.py`, and `abm3.py` imports from both.

## Main result (Model 3)

With transmission to new generations, the shared code approaches a simple rule as moral diversity rises. After 15 generations, its distance from a rule falls from 3.5 cells (shared exceptions, d = 0) to 0.1 cells (fully individual exceptions, d = 1). A group that keeps coordinating without turnover stays far from a rule at every level of diversity (2.7–3.8 cells). When diversity is only noise around shared exceptions (Model 2), transmission does not produce a rule: the code stays about 4 cells from one at every noise level.

![Model 3](figures/B1_fig4_abm.png)

## Reproducing

```
pip install -r requirements.txt
python abm.py        # about 1 min
python abm2.py       # about 1 min
python abm3.py       # about 1 min
python fig_model1.py; python fig_models2_3.py; python fig_proposal_B1_fig4.py
```

Run the scripts from the repository root. Each one is seeded (seeds 1, 3 and 5), so it reproduces the files in `results/` exactly. The figures are written to `figures/`:

| Figure | Script |
|---|---|
| `abm_rule_emergence.png` (Model 1) | `fig_model1.py` |
| `abm_transmission_x_diversity.png` (Models 2–3) | `fig_models2_3.py` |
| `B1_fig4_abm.png/.pdf` (the proposal figure) | `fig_proposal_B1_fig4.py` |

## Status

These are exploratory pilot models, written in October 2026 to check that the mechanisms proposed in CoMPEL can produce rule-like codes. They are not preregistered and have not been peer reviewed. They are shared so that the pilot claim in the proposal can be checked.

## Licence

MIT (see `LICENSE`).
