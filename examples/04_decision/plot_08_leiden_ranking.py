"""
A worked example: the indicators of the CWTS Leiden Ranking
===========================================================

The CWTS Leiden Ranking 2020 describes 1176 universities with bibliometric
indicators of scientific impact, collaboration, open access publishing and
gender diversity (period 2015-2018). Abonyi, Ipkovich, Dörg\u0151 and Héberger
(2023) used it to show how SRD and non-negative matrix factorization select and
validate the objectives of a many-objective ranking. Here SRD answers two
questions: which size-independent indicators order the universities like the
consensus of all indicators, and does fractional counting of co-authored
publications make the impact indicators agree better?
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import srdkit as sk
from srdkit import viz

# %%
# Which indicators follow the consensus?
# --------------------------------------
# The reference is the mean rank (Borda) of the 18 size-independent indicators
# under fractional counting.
# [snippet:indicators]
groups = sk.datasets.LEIDEN_GROUPS
indicators = sum(groups.values(), [])
U = sk.datasets.load_leiden_ranking("fractional")
res = sk.srd(U[indicators], reference="borda")
val = res.validate()                    # n = 1176: normal approximation with exact moments
print(val.table[["SRD%", "verdict"]].round(1))
print("5% and 95% points:", {k: round(100 * v, 2) for k, v in val.percentiles.items() if k in ("XX1", "XX19")})
# [/snippet:indicators]

fig, ax = plt.subplots(figsize=(10.5, 5.4))
colors = {c: viz._style.CATEGORICAL[k] for k, (g, cols) in enumerate(groups.items()) for c in cols}
viz.plot_srd(res, val, ax=ax, colors=colors)
handles = [plt.Line2D([], [], color=viz._style.CATEGORICAL[k], lw=2) for k in range(len(groups))]
ax.legend(handles, list(groups), frameon=False, fontsize=8, loc="lower left", bbox_to_anchor=(0.0, 0.03))
fig.tight_layout()

# %%
# With 1176 objects the band of random rankings is narrow (the 5% and 95% points
# are within a few percent of 2/3), so almost every indicator differs from random;
# what matters is how far it is from the consensus. Cross-validation gives the
# uncertainty of every SRD value.
# [snippet:cv]
cv = sk.cross_validate(U[indicators], reference="borda", scheme="random", n_folds=8, random_state=0)
print((100 * cv.summary()[["mean", "std"]]).round(2).head(8))
print(cv.test(test="wilcoxon")[["A", "B", "p", "mark"]].head(8))
# [/snippet:cv]

# %%
# Full or fractional counting?
# ----------------------------
# Under full counting a co-authored publication counts fully for every
# university involved, under fractional counting it is divided among them; only
# the impact indicators depend on the choice. The six impact indicators under
# both counting methods are compared with their common consensus, and SRD-ANOVA
# on eight cross-validation folds separates the effect of the indicator, of the
# counting method and of their interaction.
# [snippet:counting]
B = sk.datasets.load_leiden_ranking("both")
imp = groups["impact"]
wide = {c: B[B.counting == c].set_index("university")[imp].add_suffix(f"|{c}") for c in ("full", "fractional")}
XI = pd.concat([wide["full"], wide["fractional"].loc[wide["full"].index]], axis=1)
cvc = sk.cross_validate(XI, reference="borda", scheme="random", n_folds=8, random_state=0)
long = sk.anova.split_factors(cvc.folds.melt(var_name="solution", value_name="srd"), names=["indicator", "counting"])
print(sk.anova.anova(long, response="srd", factors=["indicator", "counting"]).round(4))
means = long.assign(srd=100 * long.srd).pivot_table(index="indicator", columns="counting", values="srd")
print(means.loc[imp].round(2))
print("mean over the indicators:", means.mean().round(2).to_dict())
# [/snippet:counting]

fig, ax = plt.subplots(figsize=(7.2, 3.4))
sd = long.assign(srd=100 * long.srd).pivot_table(index="indicator", columns="counting", values="srd", aggfunc="std")
x = np.arange(len(imp))
for k, (c, off) in enumerate((("full", -0.17), ("fractional", 0.17))):
    ax.errorbar(x + off, means.loc[imp, c], yerr=sd.loc[imp, c], fmt="o", ms=5, capsize=3,
                color=viz._style.CATEGORICAL[k], label=f"{c} counting")
ax.set_xticks(x)
ax.set_xticklabels(imp)
ax.set_ylabel("SRD (%) to the consensus")
ax.legend(frameon=False, fontsize=8)
viz._style.despine(ax)
fig.tight_layout()
