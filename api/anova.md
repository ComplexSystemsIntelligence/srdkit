> SRD combined with analysis of variance (SRD-ANOVA). Cross-validation turns every SRD value into a sample;

Source: https://complexsystemsintelligence.github.io/srdkit/api/anova.html

# SRD-ANOVA

SRD combined with analysis of variance (SRD-ANOVA).

Cross-validation turns every SRD value into a sample; analysis of variance then decomposes the variation of the SRD values into the effects of the factors of a study design: the solutions themselves, the cross-validation variant and the number of folds (Héberger and Kollár-Hunek, 2019), or the levels of a multi-level comparison such as modelling method × performance metric × data split (Rácz, Bajusz and Héberger, 2015, 2019) or evaluation method × tissue × preprocessing.

[`anova()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.anova.html#srdkit.anova.anova) fits a factorial linear model with sum-to-zero (effect) coding and returns the type II table (sums of squares of each term adjusted for all terms not containing it; for balanced designs identical to the classical table). [`posthoc()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.posthoc.html#srdkit.anova.posthoc) provides Tukey’s HSD, Bonferroni- or Scheffé-adjusted pairwise comparisons of one factor, [`levene()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.levene.html#srdkit.anova.levene) the homogeneity test, and [`srd_long()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.srd_long.html#srdkit.anova.srd_long) / [`multilevel_cv()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.multilevel_cv.html#srdkit.anova.multilevel_cv) build the long table from cross-validation results.

Factorial ANOVA of cross-validated SRD values, post hoc tests, Levene’s test.

## Functions

| [`anova`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.anova.html#srdkit.anova.anova)(data[, response, factors, interactions]) | Factorial ANOVA (type II sums of squares). |
|---|---|
| [`posthoc`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.posthoc.html#srdkit.anova.posthoc)(data, factor[, response, method]) | Pairwise comparisons of the levels of one factor: `"tukey"` (HSD), `"bonferroni"` or `"scheffe"`. |
| [`levene`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.levene.html#srdkit.anova.levene)(data, factor[, response]) | Levene's test (median-centred, Brown-Forsythe) of equal variances across the levels of `factor`. |
| [`srd_long`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.srd_long.html#srdkit.anova.srd_long)(cv_results[, factor_names]) | Long table from cross-validation results. |
| [`multilevel_cv`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.multilevel_cv.html#srdkit.anova.multilevel_cv)(X[, reference, schemes, ...]) | The design of Héberger and Kollár-Hunek (2019): CV variant x number of folds x solution, as a long table. |
| [`split_factors`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.split_factors.html#srdkit.anova.split_factors)(data[, column, sep, names]) | Split composite solution names (`"PLS\|RMSE"`) into separate factor columns for a multi-level ANOVA. |
