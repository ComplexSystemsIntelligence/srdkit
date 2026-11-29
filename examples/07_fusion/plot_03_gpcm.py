"""
The generalized pair-correlation method
=======================================

GPCM (Rajkó and Héberger, 2001; Héberger and Rajkó, 2002) compares predictors
pairwise against a response with a conditional exact test on the counts of
object pairs in which each predictor follows or contradicts the response. It is
a non-parametric companion of SRD; with the gold standard as response both give
an ordering of the solutions (Andri\u0107 et al., 2015). With Williams' t test of two
dependent correlations instead of the exact test, the probability-weighted
ordering is the WtpW member of Héberger's (2026) consensus framework.
"""

import numpy as np
import pandas as pd

import srdkit as sk

# [snippet:gpcm]
X, truth = sk.datasets.make_method_comparison(25, noise=(0.2, 0.4, 0.8, 1.6, 3.2), random_state=12)
g = sk.gpcm_ranking(X, truth.to_numpy())
print(g["ranking"])
print(g["decisions"].round(4).head(6))
w = sk.gpcm_ranking(X, truth.to_numpy(), test="williams")   # Williams' t test of dependent correlations
s = sk.srd(X, reference=truth)
print(pd.DataFrame({"SRD order": s.order, "CEpW order": list(g["ranking"].index),
                    "WtpW order": list(w["ranking"].index)}))
# [/snippet:gpcm]
_ = np
