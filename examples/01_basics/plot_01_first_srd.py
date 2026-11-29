"""
First steps: the sum of ranking differences
============================================

Five methods estimate a property of eight samples, and a reference value is
known for every sample. SRD ranks every column, compares the ranks with the
ranks of the reference and sums the absolute differences. The smaller the sum,
the closer the method to the reference. The values are scaled by the largest
possible SRD, :math:`\\lfloor n^2/2\\rfloor`, the SRD of the reversed ranking
(:math:`n^2/2` for even and :math:`(n^2-1)/2` for odd :math:`n`), and reported in
percent.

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
# Every method is a line at its scaled SRD. The black curve is the
# cumulative distribution of SRD values of random rankings of eight objects
# (computed exactly). The distribution is discrete, so its 5% and 95% points
# (called XX1 and XX19 in the SRD literature) fall between two attainable values:
# each is drawn as a pair of dashed lines, the outer one still significant, the
# inner one no longer; the dotted line is the median. Lines at or left of the
# outer 5% line are better than random, lines at or right of the outer 95% line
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
# between the 5% and 95% points narrows around the expected value 2/3 of random
# rankings. The brackets are the attainable values on both sides of each point.
for n in (5, 8, 13, 20, 50, 100):
    d = sk.null_distribution(n=n)
    p, br = d.percentiles(), d.brackets()
    lo, hi = br["lower"], br["upper"]
    print(f"n={n:3d}  5%={p['XX1']:.3f} [{lo[0]:.3f}, {lo[1]:.3f}]  Med={p['Med']:.3f}  "
          f"95%={p['XX19']:.3f} [{hi[0]:.3f}, {hi[1]:.3f}]")
