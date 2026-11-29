"""
A fair comparison: consensus of complementary methods
=====================================================

With more than two hundred MCDM methods and countless weighting schemes, a
desired ranking can almost always be produced by some method. Héberger (2026)
proposed a standard instead: a consensus of seven complementary methods ---
SRD, DnE and DnM against a gold standard; the generalized pair-correlation
method with the conditional exact test (CEpW) and with Williams' t test
(WtpW); the heatmap of SRD values with every alternative as the benchmark once
(HM); and a benchmark-agnostic power-eigenvector ranking (DRAPE, here the
power-weakness ratio). Mean ranks give the consensus, standard deviations the
disagreement; Wilcoxon and Friedman tests decide what is significant.

The simulated table mimics his first case study: three learning algorithms
combined with three performance indicators (nine alternatives) evaluated in
nine experimental settings (rows); the row maximum is the gold standard.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import srdkit as sk
from srdkit import viz

# %%
# Data
# ----
rng = np.random.default_rng(2026)
algo = {"NN": 0.86, "SVM": 0.82, "NB": 0.74}
metric = {"Acc": 0.0, "Kappa": -0.18, "F1": -0.06}
settings = [f"E{e}S{s}" for e in range(1, 4) for s in range(1, 4)]
difficulty = rng.normal(0, 0.04, len(settings))
X = pd.DataFrame({f"{a}{m}": np.clip(q + off + difficulty + rng.normal(0, 0.035, len(settings)), 0, 1)
                  for a, q in algo.items() for m, off in metric.items()}, index=settings)

# %%
# The seven methods and their consensus
# -------------------------------------
# [snippet:fair]
fc = sk.fair_comparison(X, reference="max")
print(fc.summary())
print(fc.ranks.round(1))
print(fc.consensus.round(2))
print(fc.pairwise.round(4))
# [/snippet:fair]

# %%
# Which methods agree, and does any of them dominate the consensus?
# ------------------------------------------------------------------
# [snippet:methods]
print(fc.methods.round(3))
print("optimal axis order:", " - ".join(fc.adjacent[0]), f"(total {fc.adjacent[1]:.0f})")
# [/snippet:methods]

axes = fc.plot()
plt.gcf().tight_layout(w_pad=7.0)

# %%
# The heatmap member (HM): every alternative as the benchmark once
# -----------------------------------------------------------------
# [snippet:covat]
cov = sk.covat(X)
print(cov.sums.round(1))
# [/snippet:covat]
fig, ax = plt.subplots(figsize=(6.4, 5.6))
viz.plot_covat(cov, ax=ax)
fig.tight_layout()

# %%
# Adding classical MCDM methods with care
# ---------------------------------------
# Further rankings (here TOPSIS and VIKOR on the same table, criteria as
# columns) can join the consensus; more than thirteen methods are not advised.
# [snippet:extra]
extra = sk.mcda_ranks(X.T, methods=["TOPSIS", "VIKOR"])
fc2 = sk.fair_comparison(X, reference="max", extra=extra)
print(fc2.summary())
print(pd.DataFrame({"7 methods": fc.consensus["consensus_rank"],
                    "9 methods": fc2.consensus["consensus_rank"]}).sort_values("7 methods"))
# [/snippet:extra]
