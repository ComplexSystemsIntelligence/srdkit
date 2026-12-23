> SRD as a data-fusion tool: model-merit fusion, consensus outlier detection, one-class decisions.

Source: https://complexsystemsintelligence.github.io/srdkit/api/fusion.html

# Data fusion

SRD as a data-fusion tool: model-merit fusion, consensus outlier detection, one-class decisions.

## Model selection by fusing merits

Kalivas, Héberger and Andries (2015) select the tuning parameter of a calibration model (PLS latent variables, ridge parameter) by SRD without any weighting of the merits. The rows of the matrix are model merits (RMSEC, RMSECV, $R^2$, the norm of the regression vector, jaggedness, or split-wise values of a merit), the columns the candidate models; every row is scaled (to unit length by default), the target of each row is its best value (row minimum for errors, maximum for $R^2$-type merits) and the model with the smallest SRD is selected. Models whose cross-validated SRD values do not differ significantly form an equivalent set. [`merit_fusion()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.fusion.merit_fusion.html#srdkit.fusion.merit_fusion) implements the procedure.

## Consensus outlier detection

Brownfield and Kalivas (2017) evaluate many outlier measures (Hotelling’s $T^2$, Q-residuals, studentized residuals, …) across windows of tuning parameters with SRD. [`consensus_outliers()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.fusion.consensus_outliers.html#srdkit.fusion.consensus_outliers) ranks the samples by every measure and scores each sample by the sum of its rank differences from the most outlying rank (its SRD against the row-maximum profile); a null distribution that accounts for the correlation of the measures decides which samples are consistently outlying; optionally the analysis is repeated without them (a masking check).

## One-class classification

Lemos and Kalivas (2020) combine SRD with a receiver operating characteristic (ROC) curve to set the decision threshold of one-class classification; [`srd_roc()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.fusion.srd_roc.html#srdkit.fusion.srd_roc) computes the curve, its area and the threshold maximizing Youden’s index from SRD values of target and non-target samples.

Model-merit fusion, consensus outliers, SRD-ROC.

## Functions

| [`merit_fusion`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.fusion.merit_fusion.html#srdkit.fusion.merit_fusion)(merits[, directions, scaling, ...]) | Select a model (or a set of equivalent models) by SRD fusion of model merits. |
|---|---|
| [`consensus_outliers`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.fusion.consensus_outliers.html#srdkit.fusion.consensus_outliers)(measures[, alpha, ...]) | Consensus outlier detection by fusing many outlier measures with rank differences. |
| [`srd_roc`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.fusion.srd_roc.html#srdkit.fusion.srd_roc)(srd_target, srd_nontarget) | ROC curve of a one-class decision `SRD<=threshold` and the Youden-optimal threshold. |
| [`merits_from_cv`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.fusion.merits_from_cv.html#srdkit.fusion.merits_from_cv)(predictions, y[, extra]) | Build a merit table (rows = merits, columns = models) from cross-validated predictions. |
