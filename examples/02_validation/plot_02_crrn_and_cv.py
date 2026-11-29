"""
CRRN and cross-validation
=========================

The two validation steps of SRD. CRRN (comparison of ranks with random numbers)
tells whether a method is better than random, random, or reversed. Cross-
validation repeats the analysis on subsets of the rows and gives every SRD value
an uncertainty; paired tests decide whether neighbouring methods differ. Eight
random folds with the Wilcoxon test performed best overall in the study of
Sziklai, Baranyi and Héberger (2025); the Dietterich and Alpaydin 5x2 tests are
stricter against false positives.
"""

import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

# %%
# Data: eight methods of different quality
# ----------------------------------------
X, truth = sk.datasets.make_method_comparison(
    n_objects=18, noise=(0.15, 0.2, 0.4, 0.45, 0.9, 1.6, 3.0, 0.3), reversed_methods=(7,), random_state=11)

# %%
# CRRN
# ----
# [snippet:crrn]
res = sk.srd(X, reference=truth)
val = sk.crrn(res)
print(val)
# [/snippet:crrn]

# %%
# Cross-validation and tests
# --------------------------
# [snippet:cv]
cv = sk.cross_validate(X, reference=truth, scheme="random", n_folds=8, random_state=0)
print(cv.summary().round(3))
print(cv.test(test="wilcoxon"))
print("groups:", cv.groups().to_dict())
cv52 = sk.cross_validate(X, reference=truth, scheme="5x2", n_folds=5, random_state=0)
print(cv52.test(test="alpaydin")[["A", "B", "p", "mark"]])
# [/snippet:cv]

fig, axs = plt.subplots(1, 2, figsize=(11, 3.8))
viz.plot_srd(res, val, ax=axs[0])
viz.plot_cv(cv, ax=axs[1])
fig.tight_layout()

# %%
# The Friedman test and the critical difference
# ---------------------------------------------
fr = cv.friedman()
print(f"Friedman chi2 = {fr['statistic']:.2f}, p = {fr['p']:.2g}, CD = {fr['cd']:.2f}")
viz.plot_cd(fr)

# %%
# Parameter study: number of folds
# --------------------------------
# More folds give smaller attainable p-values for the Wilcoxon test (2/2^k) but
# also stronger overlap between the folds.
for k in (5, 6, 7, 8, 10):
    t = sk.cross_validate(X, reference=truth, n_folds=k, random_state=0).test()
    print(f"k={k:2d}: significant consecutive pairs = {int(t['significant'].sum())} of {len(t)}")
