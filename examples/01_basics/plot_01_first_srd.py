"""
First steps: the sum of ranking differences
============================================

Five methods estimate a property of eight samples, and a reference value is
known for every sample. SRD ranks every column, compares the ranks with the
ranks of the reference and sums the absolute differences. The smaller the sum,
the closer the method to the reference. The values are normalized by the largest
possible SRD, :math:`\\lfloor n^2/2\\rfloor`, the SRD of the reversed ranking.

The table is invented for teaching: M1 follows the reference, M2 swaps two
pairs, M3 is noisy, M4 is almost random and M5 reverses the order.
"""

import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

# %%
# Computing SRD
# -------------
# [snippet:compute]
X, y = sk.datasets.small_example()
res = sk.srd(X, reference=y)          # an external reference (gold standard)
print(res)
print("ranks of M2:", res.ranks["M2"].tolist())
print("reference ranks:", res.reference_ranks.tolist())
print("|differences| of M2:", res.contributions["M2"].tolist())
# [/snippet:compute]

# %%
# The classical SRD plot
# ----------------------
# Every method is a line at its normalized SRD. The black curve is the
# cumulative distribution of SRD values of random rankings of eight objects
# (computed exactly); the dotted lines mark its 5% (XX1), 50% (Med) and 95%
# (XX19) points. Lines left of XX1 are better than random, lines right of XX19
# are reversed.
# [snippet:plot]
val = res.validate()                    # comparison of ranks with random numbers
print(val.table)
ax = viz.plot_srd(res, val)
# [/snippet:plot]

# %%
# The contributions of the objects
# --------------------------------
# The absolute rank differences show *which* samples a method misplaces.
fig, axs = plt.subplots(1, 2, figsize=(10, 3.6))
viz.plot_contributions(res, ax=axs[0])
viz.plot_rank_flow(res, columns=["M2", "M3", "M4"], ax=axs[1])
fig.tight_layout()

# %%
# Parameter study: the number of objects
# --------------------------------------
# The same relative agreement is more convincing with more objects: the band
# between XX1 and XX19 narrows around the expected value 2/3 of random rankings.
for n in (5, 8, 13, 20, 50, 100):
    p = sk.null_distribution(n=n).percentiles()
    print(f"n={n:3d}  XX1={p['XX1']:.3f}  Med={p['Med']:.3f}  XX19={p['XX19']:.3f}")
