"""
Regimes of a ranking sequence
=============================

The same objects ranked at consecutive times --- league tables, yearly indicator
rankings, process states --- often switch between stable regimes. srdkit segments
the sequence exactly by dynamic programming; the cost of a segment is the summed
SRD of its rankings from the segment's footrule-optimal consensus, computed as an
assignment problem. A permutation test on the cost reduction selects the number
of segments. The change score --- the SRD between the consensus of the windows
before and after a time point --- is a quick profile.
"""

import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

# %%
# A sequence with two regime changes
# ----------------------------------
# [snippet:segment]
seq, centers = sk.datasets.make_ranking_sequence(T=60, n=12, change_points=(22, 41), theta=1.2, random_state=5,
                                                return_centers=True)
seg = sk.segment_rankings(seq.to_numpy(), n_perm=19, random_state=0)
print("segments:", seg.n_segments, "change points:", seg.change_points)
print("within-segment SRD:", seg.within_srd.round(3).to_dict())
print(seg.cost_curve.round(1).to_dict())
# [/snippet:segment]

fig, axs = plt.subplots(2, 1, figsize=(9, 6.2), gridspec_kw={"height_ratios": [2.2, 1]})
viz.plot_ranking_sequence(seg, ax=axs[0])
cs = sk.change_score(seq.to_numpy(), window=6)
viz.plot_change_score(cs, ax=axs[1], change_points=seg.change_points)
fig.tight_layout()

# %%
# Parameter study: concentration of the rankings
# ----------------------------------------------
# With weaker regimes (smaller theta) the rankings are noisier and the change
# points are harder to find.
for theta in (0.3, 0.6, 1.0, 2.0):
    s = sk.datasets.make_ranking_sequence(T=60, n=12, change_points=(22, 41), theta=theta, random_state=5)
    r = sk.segment_rankings(s.to_numpy(), n_perm=19, random_state=0)
    print(f"theta={theta:3.1f}: {r.n_segments} segments, change points {r.change_points}")
