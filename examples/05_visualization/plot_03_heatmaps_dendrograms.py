"""
Pairwise SRD: heatmaps, dendrograms and groups
==============================================

Taking every solution in turn as the reference gives the matrix of pairwise SRD
values. Its heatmap (reordered by optimal leaf ordering), its dendrogram and the
statistically similar pairs (mutual SRD below the XX1 limit) show the groups of
solutions that rank the objects alike.
"""

import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

# %%
# Criteria driven by three latent factors
# ---------------------------------------
# [snippet:groups]
D = sk.datasets.make_decision_problem(n_alternatives=40, n_criteria=12, n_groups=3, conflict=0.3, random_state=3)
P = sk.pairwise_srd(D)
print(sk.srd_clusters(D, 3).sort_values().to_dict())
print(sk.representative_solutions(D, 3))
S = sk.similarity_groups(D)
print("significantly similar pairs:", int(S.to_numpy().sum() // 2))
# [/snippet:groups]

fig, axs = plt.subplots(1, 2, figsize=(11, 4.4))
viz.plot_heatmap(P, ax=axs[0], cluster=True, annotate=False)
viz.plot_dendrogram(D, ax=axs[1])
fig.tight_layout(w_pad=3.0)
