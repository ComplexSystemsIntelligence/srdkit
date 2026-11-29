"""
SRD maps and SRD constellations
===============================

The classical SRD plot is one-dimensional: two methods equally far from the
reference may be far from each other. The SRD map (classical multidimensional
scaling of all pairwise SRD values including the reference) and the SRD
constellation (reference at the centre, every method at its exact SRD from it,
angles from the law of cosines) show the second dimension.
"""

import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

# %%
# Two methods with the same SRD and different errors
# --------------------------------------------------
# [snippet:map]
X, truth = sk.datasets.make_method_comparison(
    30, noise=(0.2, 0.6, 0.6, 1.2, 3.0, 0.6), nonlinear=[None, None, "square", None, None, "saturate"], random_state=9)
res = sk.srd(X, reference=truth)
val = res.validate()
verdicts = val.table["verdict"].to_dict()
mp = sk.srd_map(X, reference=truth)
cs = sk.constellation(X, reference=truth)
print(mp.round(3), "stress:", round(mp.attrs["stress"], 3))
print(cs.round(3), "stress:", round(cs.attrs["stress"], 3))
# [/snippet:map]

fig, axs = plt.subplots(1, 3, figsize=(15.5, 4.6))
viz.plot_srd(res, val, ax=axs[0])
viz.plot_srd_map(mp, ax=axs[1], verdicts=verdicts)
viz.plot_constellation(cs, ax=axs[2], verdicts=verdicts, percentiles=val.percentiles)
fig.tight_layout(w_pad=3.0)
