"""
Selecting a calibration model by fusing merits
==============================================

Kalivas, Héberger and Andries (2015) choose the tuning parameter of a
calibration model by SRD without weighting the merits: rows are merits (RMSEC,
split-wise RMSECV, 1 - R^2, the norm and the jaggedness of the regression
vector), columns are the candidate models; every row is scaled to unit length
and its best value is the target. Here ridge-regression models of simulated
spectra are compared along the ridge path.
"""

import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

# %%
# Merits along the ridge path
# ---------------------------
# [snippet:merits]
M = sk.datasets.calibration_merits(random_state=0)
print(M.round(3).iloc[[0, 1, 2, 3, 4, -1]])
out = sk.merit_fusion(M)
print("selected model:", out["best"])
print("equivalent models:", out["equivalent"])
# [/snippet:merits]

fig, axs = plt.subplots(1, 2, figsize=(11, 5.0))
viz.plot_srd(out["srd"], out["srd"].validate(), ax=axs[0], title="SRD of the candidate models")
viz.plot_cv(out["cv"], ax=axs[1])
fig.tight_layout()
