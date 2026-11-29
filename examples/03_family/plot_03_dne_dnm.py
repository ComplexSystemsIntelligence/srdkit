"""
Leaving the ranks: DnE and DnM
==============================

Ranking discards the size of the differences. Héberger (2026) defined two
value-based relatives of SRD: the sum of Euclidean distance differences (DnE)
and the sum of absolute Manhattan distance differences (DnM), normalized by the
largest possible deviation of every row within the range of the extended matrix.
Their randomization test fills that range with uniform random numbers. They
discriminate more finely than SRD but need the columns on a common scale. Here
nine MCDM methods ranked five alternatives; the entries are rank positions.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import srdkit as sk
from srdkit import viz

# %%
# Data: rank positions given by methods (rows = alternatives)
# -----------------------------------------------------------
# A synthetic table in the spirit of the first case study of the paper: a few
# groups of methods that agree with each other.
rng = np.random.default_rng(3)
base = np.array([1, 2, 3, 4, 5], float)
cols = {}
for name, swaps in (("A1", []), ("A2", []), ("A3", [(0, 1)]), ("B1", [(2, 3)]), ("B2", [(2, 3)]),
                    ("B3", [(2, 3), (0, 1)]), ("C1", [(1, 4)]), ("C2", [(1, 4), (2, 3)]), ("D", [(0, 4), (1, 3)])):
    r = base.copy()
    for a, b in swaps:
        r[[a, b]] = r[[b, a]]
    cols[name] = r + rng.normal(0, 0.15, 5)   # small disagreements in scores
X = pd.DataFrame(cols, index=[f"alt{i + 1}" for i in range(5)])

# %%
# SRD, DnE and DnM against the row average
# ----------------------------------------
# [snippet:dne]
s = sk.srd(X, reference="mean")
e = sk.dne(X, reference="mean")
m = sk.dnm(X, reference="mean")
print(pd.DataFrame({"SRD%": s.percent, "DnE%": e.percent, "DnM%": m.percent}).round(1))
ve = sk.value_crrn(e, n_sim=100_000, random_state=0)
print(ve.table.round(4))
# [/snippet:dne]

fig, axs = plt.subplots(1, 2, figsize=(11, 3.8))
viz.plot_srd(s, s.validate(), ax=axs[0], title="SRD")
viz.plot_srd(e, ve, ax=axs[1], title="DnE")
fig.tight_layout()
fig.subplots_adjust(wspace=0.7)

# %%
# The null distributions: uniform fill versus permutation
# -------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.5, 3.2))
vm = sk.value_crrn(m, n_sim=100_000, random_state=0)
viz.plot_distribution(vm.distribution, ax=ax, cumulative=True, label="uniform on [Tmin, Tmax]")
vp = sk.value.value_null(m, "permutation", column="A1")
viz.plot_distribution(vp, ax=ax, cumulative=True, color="#D55E00", label="permutation of A1 (exact, 5! cases)")
ax.legend(frameon=False, fontsize=8)
