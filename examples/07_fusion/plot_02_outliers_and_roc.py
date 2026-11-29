"""
Consensus outliers and one-class decisions
==========================================

Many outlier measures disagree. Following the idea of Brownfield and Kalivas
(2017), the measures are fused by rank differences: every measure ranks the
samples, and every sample gets the sum of its rank differences from the most
outlying rank (its SRD against the row-maximum profile). A correlation-aware
null distribution flags the consistently outlying samples. Lemos and Kalivas
(2020) set the threshold of SRD-based one-class decisions with a ROC curve.
"""

import matplotlib.pyplot as plt
import numpy as np

import srdkit as sk
from srdkit import viz

# %%
# Outlier measures of simulated samples
# -------------------------------------
# [snippet:outliers]
O, planted = sk.datasets.outlier_measures(n_samples=40, n_outliers=4, random_state=0)
out = sk.consensus_outliers(O)
print("planted:", planted, " flagged:", sorted(out["outliers"]))
print(out["table"].head(8).round(4))
# [/snippet:outliers]

# %%
# ROC of the fused score
# ----------------------
tab = out["table"]
is_out = tab.index.isin(planted)
roc = sk.srd_roc(tab["D_norm"][is_out], tab["D_norm"][~is_out])
print(f"AUC = {roc['auc']:.3f}, Youden threshold = {roc['threshold']:.3f}")
fig, axs = plt.subplots(1, 2, figsize=(10, 3.8))
axs[0].bar(np.arange(len(tab)), tab["D_norm"], color=["#D55E00" if s in planted else "#285780" for s in tab.index])
axs[0].set_xticks(np.arange(len(tab)))
axs[0].set_xticklabels(tab.index, rotation=90, fontsize=6)
axs[0].set_ylabel("normalized rank-difference sum")
viz._style.despine(axs[0])
axs[1].step(roc["fpr"], roc["tpr"], where="post", color="#285780")
axs[1].plot([0, 1], [0, 1], ":", color="#8A96A3")
axs[1].set_xlabel("false positive rate")
axs[1].set_ylabel("true positive rate")
viz._style.despine(axs[1])
fig.tight_layout()
