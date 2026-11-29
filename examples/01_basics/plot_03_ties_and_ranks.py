"""
Ties, rank conventions and soft ranks
=====================================

Rounded measurements produce ties. SRD gives tied values the mean of the
positions they occupy (mid-ranks; Kollár-Hunek and Héberger, 2013). Other
conventions change SRD slightly; the exact null distribution of srdkit takes the
tie pattern of every column into account. Soft ranks --- the expected ranks under a
small Gaussian measurement error --- make SRD a continuous function of the data:
equal values get half a rank each from the other, exactly the mid-rank.
"""

import matplotlib.pyplot as plt
import numpy as np

import srdkit as sk
from srdkit import viz

# %%
# Rank conventions
# ----------------
# [snippet:ties]
x = np.array([3.1, 2.0, 2.0, 5.4, 3.1, 3.1, 1.2])
for t in ("average", "min", "max", "dense", "ordinal"):
    print(f"{t:8s}", sk.ranking.rank_vector(x, ties=t))
print("tie blocks:", sk.ranking.tie_blocks(x), " tie probability:", sk.ranking.tie_probability(x))
# [/snippet:ties]

# %%
# Rounding creates ties; SRD reacts
# ---------------------------------
X, truth = sk.datasets.make_method_comparison(20, noise=(0.3, 0.3, 0.3, 0.3), decimals=(3, 1, 0, -1), random_state=3)
print(sk.diagnostics.tie_sensitivity(X, reference=truth.to_numpy()).round(3))

# %%
# The null distribution depends on the ties
# -----------------------------------------
# [snippet:tiedist]
d0 = sk.null_distribution(n=12)
xt = sk.ranking.rank_vector([1, 1, 1, 2, 2, 3, 4, 5, 5, 6, 7, 8])
d1 = sk.null_distribution(xt, None, n=12)
print("no ties:      ", {k: round(v, 3) for k, v in d0.percentiles().items()})
print("with ties:    ", {k: round(v, 3) for k, v in d1.percentiles().items()})
# [/snippet:tiedist]
fig, ax = plt.subplots(figsize=(6.5, 3.2))
viz.plot_distribution(d0, ax=ax, cumulative=True, label="no ties")
viz.plot_distribution(d1, ax=ax, cumulative=True, color="#D55E00", label="solution with ties")
ax.legend(frameon=False, fontsize=8)

# %%
# Parameter study: the soft-rank error
# ------------------------------------
# As sigma grows, close values blend; SRD becomes smooth and less sensitive to
# measurement noise. sigma -> 0 recovers SRD with mid-ranks.
for s in (1e-6, 0.02, 0.05, 0.1, 0.3):
    print(f"sigma={s:<6} soft SRD%:", sk.soft_srd(X, reference=truth.to_numpy(), sigma=s).percent.round(1).tolist())
