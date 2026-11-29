"""
Weighted and top-k SRD
======================

When the top of a ranking matters most --- the best alternatives, the first
draft picks, the most active compounds --- displacements near the top should cost
more. The weighted footrule of Kumar and Vassilvitskii (2010) uses position
weights (here the DCG discount) and object weights; the top-k footrule of Fagin
et al. (2003) ignores everything below position k. The normalization is the
largest attainable value, found exactly as a maximum-cost assignment.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import srdkit as sk
from srdkit import viz

# %%
# Two methods with the same SRD but errors at different ends
# ----------------------------------------------------------
# [snippet:weighted]
truth = np.arange(1, 21, dtype=float)
top_err = truth.copy()
top_err[[0, 3]] = top_err[[3, 0]]
top_err[[1, 4]] = top_err[[4, 1]]
bottom_err = truth.copy()
bottom_err[[19, 16]] = bottom_err[[16, 19]]
bottom_err[[18, 15]] = bottom_err[[15, 18]]
X = pd.DataFrame({"errors at top": top_err, "errors at bottom": bottom_err})
print("classical SRD:", sk.srd(X, reference=truth).srd.tolist())
w = sk.weighted_srd(X, reference=truth, position="dcg", top="low")
print("DCG-weighted SRD (normalized):", w.normalized.round(4).tolist())
print("top-5 footrule:", sk.topk_srd(X, 5, reference=truth, top="low").srd.tolist())
# [/snippet:weighted]

# %%
# Position weights
# ----------------
fig, ax = plt.subplots(figsize=(6, 3))
for k, kind in enumerate(("uniform", "linear", "dcg", "reciprocal")):
    ax.plot(np.arange(1, 21), sk.weighted.position_weights(20, kind), marker="o", ms=3, label=kind,
            color=viz._style.CATEGORICAL[k])
ax.set_xlabel("position")
ax.set_ylabel("weight")
ax.legend(frameon=False, fontsize=8)
viz._style.despine(ax)

# %%
# Parameter study: k of the top-k footrule
# ----------------------------------------
Xm, t = sk.datasets.make_method_comparison(30, noise=(0.3, 0.8, 1.5), random_state=4)
for k in (3, 5, 10, 20, 30):
    print(f"k={k:2d}", sk.topk_srd(Xm, k, reference=t, top="high").normalized.round(3).tolist())
