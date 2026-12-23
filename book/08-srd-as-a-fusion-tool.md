# 8 SRD as a fusion tool

> Many decisions rest on several partial measures at once: a calibration model is judged by its training error, its cross-validation error and the roughness of its coefficients; an outlier by a dozen diagnostics;

Source: https://complexsystemsintelligence.github.io/srdkit/book/08-srd-as-a-fusion-tool.html

## Chapter 8
SRD as a fusion tool

Many decisions rest on several partial measures at once: a calibration model is judged by its training error, its cross-validation error and the roughness of its coefficients; an outlier by a dozen diagnostics; a predictor by its pairwise agreement with the response. SRD fuses such measures without weights, because it only asks how the candidates are ordered. This chapter shows three fusion tasks from the literature — selecting a model by fusing merits, detecting consensus outliers and setting a one-class threshold with a ROC curve — and the generalized pair-correlation method, a non-parametric companion of SRD.

### 8.1 Selecting a model by fusing merits

Choosing the tuning parameter of a calibration model — the number of PLS latent variables, the ridge parameter — usually relies on one merit, typically the cross-validation error, although several merits are informative and they disagree. Kalivas, Héberger and Andries [[10](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kalivas:2015:merits)] fused them with SRD and no weighting: the rows of the matrix are merits (RMSEC, split-wise RMSECV values, 1−R2, the norm and the jaggedness of the regression vector), the columns the candidate models; every row is scaled to unit length, the target of each row is its best value (the row minimum for error-like merits) and the model with the smallest SRD is selected. Models whose cross-validated SRD values do not differ significantly from it form an equivalent set, from which the most parsimonious one can be taken. merit_fusion implements the procedure; merits_from_cv assembles the merit table from cross-validated predictions.

```
M = sk.datasets.calibration_merits(random_state=0)
print(M.round(3).iloc[[0, 1, 2, 3, 4, -1]])
out = sk.merit_fusion(M)
print("selected model:", out["best"])
print("equivalent models:", out["equivalent"])

```

![Figure 8.1](https://complexsystemsintelligence.github.io/srdkit/book/figures/07_fusion/plot_01_merit_fusion_1.png)

Figure 8.1. Ridge-regression models of simulated spectra along the ridge path. Left: SRD of the candidate models against the row-best target, with CRRN verdicts. Right: cross-validated SRD values and Wilcoxon tests of neighbouring models.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/07_fusion/plot_01_merit_fusion.ipynb)[Example `plot_01_merit_fusion.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/07_fusion/plot_01_merit_fusion.html)

### 8.2 Consensus outliers

Outlier diagnostics (Hotelling’s T2, Q residuals, leverages, studentized residuals) disagree, and each depends on tuning parameters. Brownfield and Kalivas [[11](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@brownfield:2017:outliers)] evaluated many measures across windows of tuning parameters and fused them with SRD, avoiding the choice of one measure and one parameter. consensus_outliers follows this idea: every measure ranks the samples (1 = least, n = most outlying) and every sample gets the sum of its rank differences from the most outlying rank,

| Ds=∑k=1K(n−rsk), | (8.1) |
|---|---|

which is the SRD of the sample’s rank profile against the row-maximum profile; small values mean consistently outlying. Under exchangeable samples every rank is uniform on 1,…,n. For independent measures the null distribution of Ds is the exact convolution of discrete uniform distributions, but outlier measures are positively correlated, which widens the distribution and would make the exact test flag too many samples; the default null is therefore a normal distribution with mean K(n−1)∕2 and variance n2−112∑ ⁡k,lρkl, where ρkl are the rank correlations of the measures (new). The test is exploratory: ranks express how consistently a sample is on top, not how far it lies.

```
O, planted = sk.datasets.outlier_measures(n_samples=40, n_outliers=4, random_state=0)
out = sk.consensus_outliers(O)
print("planted:", planted, " flagged:", sorted(out["outliers"]))
print(out["table"].head(8).round(4))

```

### 8.3 One-class decisions with a ROC curve

In one-class classification a sample is accepted as a member of the target class when its SRD from the class profile is small. Lemos and Kalivas [[12](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@lemos:2020:oneclass)] set the threshold with a receiver operating characteristic curve, which removes many subjective decisions and balances sensitivity and specificity. srd_roc computes the curve, its area and the threshold that maximizes Youden’s index from the SRD values of target and non-target samples.

![Figure 8.2](https://complexsystemsintelligence.github.io/srdkit/book/figures/07_fusion/plot_02_outliers_and_roc_1.png)

Figure 8.2. Forty simulated samples with four planted outliers evaluated by many outlier measures. Left: scaled rank-difference sums (planted outliers in vermilion). Right: ROC curve of the fused score.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/07_fusion/plot_02_outliers_and_roc.ipynb)[Example `plot_02_outliers_and_roc.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/07_fusion/plot_02_outliers_and_roc.html)

### 8.4 The generalized pair-correlation method

The pair-correlation method (PCM) of Rajkó and Héberger [[82](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@rajko:2001:pcm)] decides which of two predictors x1, x2 is more closely related to a response y without a model. For every pair of objects with yi≠yj each predictor either changes in the same direction as y or in the opposite one, and the four outcomes are counted in a 2×2 table (A: both agree, B: only x1, C: only x2, D: neither). x1 is superior when B exceeds C significantly; the conditional exact test of B against B+C decides (gpcm.pcm_test). The generalization (GPCM) [[29](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2002:gpcm)] compares all predictors pairwise; every comparison has a winner, a loser or no decision, and the predictors are ordered by wins, by wins minus losses, or by wins minus losses weighted by the probabilities of the decisions. With the gold standard as the response GPCM orders solutions as SRD does, from a different angle [[26](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@andric:2015:lipophilicity)]. Replacing the exact test by Williams’ t test of two dependent correlations (eq. ([5.4](https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html#x7-68003r4))) gives the second ordering used in the consensus framework; the two probability-weighted orderings are the CEpW and WtpW members of section [5.7](https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html#x7-670005.7).

```
X, truth = sk.datasets.make_method_comparison(25, noise=(0.2, 0.4, 0.8, 1.6, 3.2), random_state=12)
g = sk.gpcm_ranking(X, truth.to_numpy())
print(g["ranking"])
print(g["decisions"].round(4).head(6))
w = sk.gpcm_ranking(X, truth.to_numpy(), test="williams")   # Williams’ t test of dependent correlations
s = sk.srd(X, reference=truth)
print(pd.DataFrame({"SRD order": s.order, "CEpW order": list(g["ranking"].index),
                    "WtpW order": list(w["ranking"].index)}))

```

In a nutshell: SRD as a fusion tool

SRD fuses partial measures without weights. It selects calibration models from several merits with the row-best target and offers an equivalent set from cross-validation; it detects samples that are consistently outlying across many diagnostics, with a null distribution that respects their correlation; and with a ROC curve it sets one-class thresholds. GPCM decides between predictors by counting agreeing and disagreeing object pairs; with the exact test and with Williams’ t test it gives the CEpW and WtpW orderings.
