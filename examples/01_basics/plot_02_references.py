"""
Choosing the reference
======================

When no gold standard exists, the reference is fused from the data row by row:
the row mean (random errors cancel), the median (robust to outliers), the
minimum (for errors) or maximum (for accuracies), a different rule per row, or a
rank aggregate. Here six methods measure a latent property with increasing
noise; one of them (M6) measures a *nonlinear and non-monotone* transform. We
compare the SRD values obtained with different references with those obtained
with the truth.
"""

import matplotlib.pyplot as plt
import pandas as pd

import srdkit as sk
from srdkit import viz

# %%
# Data with a known truth
# -----------------------
# [snippet:data]
X, truth = sk.datasets.make_method_comparison(
    n_objects=25, noise=(0.1, 0.3, 0.6, 1.0, 1.5, 0.3),
    nonlinear=[None, None, None, None, None, "square"], random_state=7)
# [/snippet:data]

# %%
# SRD under several references
# ----------------------------
# [snippet:references]
refs = {"truth": truth.to_numpy(), "mean": "mean", "median": "median", "borda": "borda",
        "consensus": "consensus", "kemeny": "kemeny", "pc1": "pc1", "loo-mean": "loo-mean"}
table = pd.DataFrame({name: sk.srd(X, reference=r).percent for name, r in refs.items()})
print(table.round(1))
# [/snippet:references]

fig, ax = plt.subplots(figsize=(7.5, 3.6))
for k, col in enumerate(table.columns):
    ax.plot(table.index, table[col], marker="o", ms=4, lw=1.2 if col != "truth" else 2.5,
            color="#009E73" if col == "truth" else viz._style.CATEGORICAL[k % 8], label=col)
ax.set_ylabel("SRD (%)")
ax.legend(fontsize=7, ncol=4, frameon=False)
viz._style.despine(ax)

# %%
# Self-influence and the leave-one-out reference
# ----------------------------------------------
# A reference fused with the participation of a method is pulled towards that
# method. The leave-one-out reference of a method excludes it; the difference
# matters when few methods are compared.
for m in (3, 4, 6, 10):
    Xs, t = sk.datasets.make_method_comparison(20, noise=tuple([0.5] * m), random_state=1)
    a = sk.srd(Xs, reference="mean").percent.mean()
    b = sk.srd(Xs, reference="loo-mean").percent.mean()
    print(f"{m:2d} methods: mean SRD% with mean reference {a:5.1f}, with leave-one-out reference {b:5.1f}")
