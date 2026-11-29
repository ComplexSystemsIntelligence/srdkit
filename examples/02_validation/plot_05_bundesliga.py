"""
A worked example: which game statistics predict the league table?
=================================================================

The example of the rSRD package (Sziklai, Gere, Héberger and Staudacher, 2026):
seven game statistics of the 18 Bundesliga teams in the 2020/21 season, compiled
from whoscored.com, are compared with the final number of points. The points
are the natural gold standard, so SRD tells which statistic orders the teams
most like the league table, CRRN tells which statistics are better than random
and which are reversed, and cross-validation tells which statistics differ
significantly. srdkit reproduces the published SRD values exactly.
"""

import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

# %%
# SRD against the points
# ----------------------
# Larger values are not "better" for every statistic (more fouls is not a
# virtue), but SRD needs no direction: a statistic that orders the teams in the
# reverse order of the points is recognized as reversed.
# [snippet:srd]
X, pts = sk.datasets.load_bundesliga()
res = sk.srd(X, reference=pts)
val = res.validate()                    # exact null distribution for the tie pattern of the points
print(val.table.round(3))
lo, hi = val.distribution.brackets()["lower"], val.distribution.brackets()["upper"]
print(f"5% point between {lo[0]:.3f} and {lo[1]:.3f}, 95% point between {hi[0]:.3f} and {hi[1]:.3f}")
# [/snippet:srd]

# %%
# Cross-validation
# ----------------
# Eight random folds with Wilcoxon's test (the overall best choice of Sziklai,
# Baranyi and Héberger, 2025) and the stricter 5x2 test of Alpaydin.
# [snippet:cv]
cv = sk.cross_validate(X, reference=pts, scheme="random", n_folds=8, random_state=0)
print(cv.test(test="wilcoxon")[["A", "B", "p", "mark"]])
cv52 = sk.cross_validate(X, reference=pts, scheme="5x2", n_folds=5, random_state=0)
print(cv52.test(test="alpaydin")[["A", "B", "p", "mark"]])
# [/snippet:cv]

fig, axs = plt.subplots(1, 2, figsize=(11.5, 5.0), gridspec_kw={"width_ratios": [1.15, 1]})
viz.plot_srd(res, val, ax=axs[0])
viz.plot_cv(cv, ax=axs[1])
fig.tight_layout(w_pad=3.0)

# %%
# Reading the result
# ------------------
# Possession, shots and passing accuracy rank the teams like the league table
# (left of the 5% point); dribbles, offsides and cards cannot be told from
# random rankings; fouls are reversed: the weaker teams commit more fouls. The
# three similar statistics are close to each other, and cross-validation shows
# which of their differences are real.
print(res.to_frame().round(3))
