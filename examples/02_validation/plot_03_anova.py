"""
SRD and analysis of variance
============================

Cross-validated SRD values can be decomposed by analysis of variance into the
effects of the factors of a study (Héberger and Kollár-Hunek, 2019): here the
methods compared, the cross-validation variant (random resampling or contiguous
blocks) and the number of folds (5, 7, 10). A multi-level design is analysed in the
same way when the solutions carry composite names (method|metric).
"""

import srdkit as sk
from srdkit import viz

# %%
# The validation-variant design
# -----------------------------
# [snippet:anova]
X, truth = sk.datasets.make_method_comparison(24, noise=(0.2, 0.35, 0.5, 0.8, 1.2), random_state=5)
long = sk.anova.multilevel_cv(X, reference=truth.to_numpy(), schemes=("random", "contiguous"), folds=(5, 7, 10))
table = sk.srd_anova(long, factors=["solution", "cv_variant", "n_folds"], interactions=2)
print(table.round(4))
print(sk.anova.posthoc(long, "solution").round(4))
# [/snippet:anova]
viz.plot_anova_means(long, "solution", by="n_folds")

# %%
# A multi-level comparison: model x metric
# ----------------------------------------
# Every solution is a pair (model, error metric); ANOVA separates the effects.
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

rng = np.random.default_rng(0)
cols = {}
t = rng.normal(size=30)
for model, s in (("PLS", 0.3), ("RF", 0.5), ("kNN", 0.9)):
    pred = t + rng.normal(0, s, 30)
    for metric in ("abs", "sq", "rel"):
        e = np.abs(pred - t) if metric == "abs" else (pred - t) ** 2 if metric == "sq" else np.abs(pred - t) / (1 + np.abs(t))
        cols[f"{model}|{metric}"] = -e  # larger = better agreement
M = pd.DataFrame(cols)
cvm = sk.cross_validate(M, reference="max", n_folds=7, random_state=0)
lm = sk.anova.split_factors(sk.anova.srd_long({"run": cvm}), names=["model", "metric"])
print(sk.srd_anova(lm, factors=["model", "metric"]).round(4))
