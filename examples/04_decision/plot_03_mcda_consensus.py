"""
Which MCDM method agrees with the consensus?
============================================

Different MCDM methods rank the same alternatives differently. SRD with the
mean-rank (Borda) reference measures how far each method is from the consensus
of all; the CRRN test shows whether a method is better than random, and the
transposed problem (methods as objects, alternatives as columns, row maximum as
reference) ranks the alternatives by how consistently they are on top. The SRD
consensus of eight MCDM methods was also used by Lourenço and Lebensztajn (2018).
"""

import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

# %%
# Scores of eleven methods
# ------------------------
# [snippet:mcda]
D = sk.datasets.make_decision_problem(n_alternatives=25, n_criteria=6, conflict=0.4, random_state=21)
directions = ["max", "max", "max", "min", "max", "min"]
S = sk.mcda_scores(D, directions=directions)
res = sk.srd(S, reference="borda")
val = res.validate()
print(val.table.round(3))
# [/snippet:mcda]

fig, axs = plt.subplots(1, 2, figsize=(11, 4.0))
viz.plot_srd(res, val, ax=axs[0], title="MCDM methods vs consensus")
viz.plot_heatmap(sk.pairwise_srd(S), ax=axs[1], cluster=True, annotate=False)
fig.tight_layout()

# %%
# The transposed problem: consistently best alternatives
# ------------------------------------------------------
# [snippet:transpose]
Sn = (S - S.min()) / (S.max() - S.min())
alt = sk.srd(Sn.T, reference="max")
print(alt.to_frame().head(6).round(3))
# [/snippet:transpose]
