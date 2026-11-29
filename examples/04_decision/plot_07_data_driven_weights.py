"""
Weights taken from the data
===========================

Weighted MCDM methods depend on the weights, and "objective" weighting schemes
(entropy, standard deviation, CRITIC...) disagree with each other, so choosing
one of them is a subjective step again. SRD needs no weights, yet it can supply
weights that are present in the data (Gere, Szakál and Héberger, 2022): the
columns are grouped by their SRD values and the groups get reversed-rank
weights (3/6, 2/6, 1/6 for three groups), which then define a weighted
reference. This example uses simulated grades of 24 teams (rows) by 14
experts (columns) of different reliability, with the row maximum --- the
hypothetical best expert --- as the first gold standard.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import srdkit as sk
from srdkit import viz
from srdkit.mcda import mcda_ranks, objective_weights

pd.set_option("display.width", 150)
pd.set_option("display.max_columns", 16)

# %%
# Experts of three reliability levels
# -----------------------------------
rng = np.random.default_rng(42)
true = rng.normal(3.0, 0.6, 24)
noise = np.r_[np.full(5, 0.15), np.full(6, 0.4), np.full(3, 0.9)]
X = pd.DataFrame({f"E{j + 1:02d}": np.clip(true + rng.normal(0, s, 24), 0, 4.3) for j, s in enumerate(noise)},
                 index=[f"T{i + 1:02d}" for i in range(24)])

# %%
# Group weights from the SRD analysis
# -----------------------------------
# [snippet:groupweights]
res = sk.srd(X, reference="max")
groups = sk.weights.group_srd_values(res.percent, k=3)
w = sk.srd_weights(res, scheme="group", k=3)
print(pd.DataFrame({"SRD%": res.percent.round(1), "group": groups, "weight": w.round(3)}).sort_values("SRD%"))
weighted = sk.weighted_reference_srd(X, w)
print(pd.DataFrame({"max reference": res.percent, "weighted reference": weighted.percent}).round(1).T)
# [/snippet:groupweights]

# %%
# Iterating to a fixed point
# --------------------------
# Weights -> weighted reference -> SRD -> weights ... (new). The iteration stops
# when the weights no longer change.
# [snippet:selfweight]
sw = sk.self_weighted_srd(X, reference="max", scheme="group", k=3)
print(sw)
print(sw.history.round(3))
# [/snippet:selfweight]

fig, axs = plt.subplots(1, 3, figsize=(13, 4.6), gridspec_kw={"width_ratios": [1.1, 1.1, 1]})
viz.plot_srd(res, res.validate(), ax=axs[0], title="row maximum")
viz.plot_srd(sw.result, sw.result.validate(), ax=axs[1], title="self-weighted reference")
viz.plot_weights(sw.weights, ax=axs[2], groups=sk.weights.group_srd_values(sw.result.percent, k=3))
axs[2].set_title("fixed-point weights", fontsize=9, loc="left")
fig.tight_layout()
fig.subplots_adjust(wspace=0.7)

# %%
# Criterion weights for a weighted MCDM method
# --------------------------------------------
# For TOPSIS the experts are the criteria and the teams the alternatives.
# Four classical schemes and the SRD-based weights give different TOPSIS
# rankings. In a simulation the true quality of the teams is known, so SRD can
# tell which weighting recovers it best (smaller is better).
# [snippet:criterionweights]
D = X                                    # rows = teams (alternatives), columns = experts (criteria)
schemes = {k: objective_weights(D, k) for k in ("equal", "entropy", "std", "critic")}
schemes["SRD"] = sk.criterion_weights(D, scheme="complement")
R = pd.DataFrame({k: mcda_ranks(D, weights=v, methods=["TOPSIS"])["TOPSIS"] for k, v in schemes.items()})
comp = sk.srd(-R, reference=true)        # negative ranks: larger is better
print(pd.DataFrame(schemes).round(3).T)
print(comp.percent.round(1).sort_values())
# [/snippet:criterionweights]
