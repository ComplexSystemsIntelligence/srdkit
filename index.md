> Sum of Ranking Differences (SRD) in Python: the complete SRD family (classic, tied, weighted, value-based DnE/DnM, utility-based uSRD, Promethee P-SRD, NMF-SRD), exact null distributions for any tie pattern, cross-validation tests, SRD-ANOVA, data-driven weights, a tested consensus of complementary MCDM methods, GPCM, fusion, segmentation, representation and visualization.

Source: https://complexsystemsintelligence.github.io/srdkit/

# srdkit: sum of ranking differences in Python

![srdkit](https://complexsystemsintelligence.github.io/srdkit/_images/banner.png)

**srdkit** compares methods, models, laboratories, experts or alternatives fairly. The sum of ranking differences (SRD), introduced by Héberger (2010), ranks every solution and a reference — a gold standard or a consensus fused from the data — and sums the absolute rank differences; a randomization test and cross-validation validate the result. The package implements the complete SRD family with exact null distributions for any number of objects and any ties, the value-based DnE and DnM, utility-based SRD, the Promethee link, NMF-based many-objective ranking, SRD-ordered parallel coordinates, weights taken from the data, and Héberger’s statistically tested consensus of complementary methods as a standard for multicriteria decision making — together with new tools for segmentation, representation, diagnostics and reporting.

SRD and references

SRD with mid-ranks for ties, every data-fusion rule, footrule and Kemeny consensus references, leave-one-out references, pairwise SRD.

[The sum of ranking differences](https://complexsystemsintelligence.github.io/srdkit/api/core.html)

Validation

Exact null distribution for any ties, exact moments, CRRN, cross-validation with Wilcoxon, Dietterich, Alpaydin and Nadeau–Bengio tests, Friedman, letter displays, SRD-ANOVA, power.

[Validation](https://complexsystemsintelligence.github.io/srdkit/api/validation.html)

The SRD family

Kendall, Cayley, Ulam, Hamming and other rank distances, weighted and top-k SRD, soft ranks, DnE and DnM, utility-based SRD.

[DnE and DnM](https://complexsystemsintelligence.github.io/srdkit/api/value.html)

Decision making

MCDM methods and their consensus, Promethee and P-SRD, NMF-SRD, post-Pareto analysis, data-driven weights, the seven-method consensus framework.

[Consensus framework](https://complexsystemsintelligence.github.io/srdkit/api/framework.html)

Visualization

SRD plots, contributions, heatmaps and dendrograms, SRD-ordered parallel coordinates, SRD maps and constellations.

[Visualization: SRD plots, parallel coordinates, maps and constellations](https://complexsystemsintelligence.github.io/srdkit/auto_examples/05_visualization/index.html)

Segmentation and fusion

Regimes of ranking sequences, range-dependent agreement, model-merit fusion, consensus outliers, ROC thresholds, GPCM.

[Segmentation](https://complexsystemsintelligence.github.io/srdkit/api/segmentation.html)

Diagnostics

Object influence, reference and tie sensitivity, noise robustness, criteria reduction and the one-call report.

[Diagnostics](https://complexsystemsintelligence.github.io/srdkit/api/diagnostics.html)

Other SRD software

Correspondence with rSRD, the Excel macro, the MATLAB codes and srdpy.

[Other SRD software](https://complexsystemsintelligence.github.io/srdkit/software.html)

The book

*Sum of Ranking Differences in Python*: methods, proofs, algorithms and every example of the gallery.

[The book](https://complexsystemsintelligence.github.io/srdkit/book.html)

## Quick start

```python
import srdkit as sk

X, y = sk.datasets.small_example()          # 8 objects, 5 solutions, a gold standard
res = sk.srd(X, reference=y)                # or reference="mean", "max", "min", ...
val = res.validate()                        # exact randomization test (CRRN)
cv = res.cross_validate(n_folds=8)          # uncertainties, Wilcoxon tests
print(cv.test())
sk.viz.plot_srd(res, val)                   # the classical SRD plot

e = sk.dne(X, reference=y)                  # beyond ranks: DnE and DnM
fc = sk.fair_comparison(X, reference=y)     # consensus of seven methods
rep = sk.analyze(X, reference=y)            # everything in one report

```
