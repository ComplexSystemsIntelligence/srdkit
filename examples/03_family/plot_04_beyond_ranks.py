"""
Beyond ranks: when SRD is too conservative
==========================================

SRD is deliberately conservative. Two solutions with the same SRD value cannot
be told apart, and a benchmark that cannot be ranked --- for instance a
constant gold standard such as the average of the row maxima --- makes every
SRD value equal. Héberger (2026) showed that the value-based DnE and DnM keep
the randomization test and the cross-validation of SRD while resolving such
degeneracies. The price: they are not scale-free, a value above XX19 means a
rare, outlying column rather than a reversed ranking, and DnE (and to a
smaller degree DnM) is sensitive to single outliers. This example walks
through the three situations with a simulated table of eleven performance
measures (columns) of seven learning algorithms (rows), with the row maximum
as the gold standard.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import srdkit as sk
from srdkit import viz

# %%
# A table with near-duplicate measures
# ------------------------------------
# Groups of measures that order the algorithms almost identically (accuracy-like,
# ranking-like, calibration-like), so that SRD produces ties.
rng = np.random.default_rng(11)
quality = np.array([0.92, 0.88, 0.86, 0.83, 0.80, 0.78, 0.70])         # latent quality of 7 algorithms
algorithms = ["ann", "svm", "knn", "bag", "bst", "stmp", "dt"]
# measure: (level offset, noise)
groups = {"lft": (0.06, 0.015), "auc": (0.04, 0.02), "acc": (0.0, 0.02), "apr": (0.02, 0.025), "bep": (-0.01, 0.03),
          "fsc": (-0.06, 0.05), "sar": (-0.02, 0.05), "mean": (-0.03, 0.05), "rms": (-0.10, 0.09),
          "mxe": (-0.12, 0.10), "cal": (-0.15, 0.12)}
X = pd.DataFrame({m: np.clip(quality + off + rng.normal(0, sd, 7), 0, 1) for m, (off, sd) in groups.items()},
                 index=algorithms)

# [snippet:degenerate]
s = sk.srd(X, reference="max")
e = sk.dne(X, reference="max")
m = sk.dnm(X, reference="max")
table = pd.DataFrame({"SRD%": s.percent, "DnE%": e.percent, "DnM%": m.percent}).round(1)
print(table.sort_values("SRD%"))
print("distinct values:", {k: table[k].nunique() for k in table})
# [/snippet:degenerate]

fig, axs = plt.subplots(1, 3, figsize=(13, 3.8))
viz.plot_srd(s, s.validate(), ax=axs[0], title="SRD (row maximum)")
viz.plot_srd(e, e.validate(n_sim=200_000, random_state=1), ax=axs[1], title="DnE")
viz.plot_srd(m, m.validate(n_sim=200_000, random_state=1), ax=axs[2], title="DnM")
fig.tight_layout()
fig.subplots_adjust(wspace=0.7)

# %%
# A benchmark that cannot be ranked, and a single outlier
# -------------------------------------------------------
# The average of the row maxima is constant: all reference ranks are tied and
# every SRD value is the same. DnE and DnM still order the measures. Then one
# entry is multiplied by 100: the SRD ordering of the other measures survives,
# while the DnE values collapse into a narrow band dominated by the outlier.
# [snippet:constant]
const = np.full(X.shape[0], X.max(axis=1).mean())
s_c, e_c = sk.srd(X, reference=const), sk.dne(X, reference=const)
print("SRD with constant benchmark:", s_c.srd.unique())
print(e_c.percent.sort_values().round(1).head())
Xo = X.copy()
Xo.loc["bst", "rms"] *= 100
others = [c for c in X.columns if c != "rms"]
robust = {}
for name, f in (("SRD", sk.srd), ("DnE", sk.dne), ("DnM", sk.dnm)):
    before, after = f(X, "max").percent[others], f(Xo, "max").percent[others]
    robust[name] = {"Kendall tau": before.corr(after, method="kendall"),
                    "spread ratio": np.ptp(after) / np.ptp(before)}
robust = pd.DataFrame(robust).T
print(robust.round(3))
# [/snippet:constant]

fig, axs = plt.subplots(1, 3, figsize=(13, 3.6))
viz.plot_srd(s_c, ax=axs[0], title="SRD, constant benchmark")
viz.plot_srd(e_c, e_c.validate(n_sim=100_000, random_state=2), ax=axs[1], title="DnE, constant benchmark")
xx = np.arange(len(robust))
axs[2].bar(xx - 0.18, robust["Kendall tau"], width=0.36, color="#285780", label="Kendall tau, before vs after")
axs[2].bar(xx + 0.18, robust["spread ratio"], width=0.36, color="#D55E00", label="spread after / before")
axs[2].axhline(1, color="#8A96A3", lw=0.8, ls=":")
axs[2].set_xticks(xx)
axs[2].set_xticklabels(robust.index)
axs[2].legend(frameon=False, fontsize=7.5, loc="upper right")
axs[2].set_title("one entry multiplied by 100", fontsize=9, loc="left")
fig.tight_layout()
fig.subplots_adjust(wspace=0.7)

# %%
# Uncertainties for DnE: leave-one-out cross-validation and ANOVA
# ---------------------------------------------------------------
# Leaving out the algorithms one by one gives every measure seven DnE values;
# Wilcoxon tests and a one-way ANOVA compare them, as for SRD.
# [snippet:valuecv]
cv = sk.cross_validate(X, reference="max", scheme="loo", measure="dne")
print(cv.summary()[["full", "median", "std"]].round(3).head())
long = cv.folds.melt(var_name="measure", value_name="srd")
print(sk.srd_anova(long, factors=["measure"]).round(4))
# [/snippet:valuecv]

fig, ax = plt.subplots(figsize=(8, 3.4))
viz.plot_cv(cv, ax=ax)
ax.set_title("DnE, leave-one-out", fontsize=9, loc="left")
fig.tight_layout()
