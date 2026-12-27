> Validation of SRD: randomization test (CRRN), cross-validation and statistical tests. The SRD procedure has two validation steps (Héberger and Kollár-Hunek, 2011; Kollár-Hunek and Héberger, 2013):

Source: https://complexsystemsintelligence.github.io/srdkit/api/validation.html

# Validation

Validation of SRD: randomization test (CRRN), cross-validation and statistical tests.

The SRD procedure has two validation steps (Héberger and Kollár-Hunek, 2011; Kollár-Hunek and Héberger, 2013):

1. **CRRN** (comparison of ranks with random numbers) locates every SRD value in the null distribution of random rankings. Values below the 5% point (XX1) are *better than random* (similar to the reference), values above the 95% point (XX19) are *reversed*, values between them cannot be told from a random ranking. [`crrn()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.crrn.html#srdkit.validation.crrn) uses the exact distribution of [`srdkit.distribution`](https://complexsystemsintelligence.github.io/srdkit/api/distribution.html#module-srdkit.distribution), computed for the tie pattern of every column.

2. **Cross-validation** assigns an uncertainty to every SRD value by repeating the analysis on subsets of the rows, and paired tests decide whether two solutions differ. [`cross_validate()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.cross_validate.html#srdkit.validation.cross_validate) implements random (Monte Carlo) resampling, k-fold, contiguous (stratified) blocks, leave-one-out, bootstrap and the 5x2 scheme; [`CVResult.test()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.CVResult.html#srdkit.validation.CVResult.test) provides the Wilcoxon signed-rank test (Kollár-Hunek and Héberger, 2013), the Dietterich 5x2cv *t*-test and the Alpaydin 5x2cv *F*-test as adapted to SRD by Sziklai, Baranyi and Héberger (2025), and, as additions, the sign test, an exact paired permutation test and the corrected resampled *t*-test of Nadeau and Bengio (2003). [`CVResult.friedman()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.CVResult.html#srdkit.validation.CVResult.friedman) gives the Friedman test with the Nemenyi critical difference (Demšar, 2006), and [`CVResult.groups()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.CVResult.html#srdkit.validation.CVResult.groups) a compact letter display of indistinguishable solutions.

CRRN, cross-validation schemes, paired tests, Friedman test, letter displays, bootstrap.

## Classes

| [`CRRNResult`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.CRRNResult.html#srdkit.validation.CRRNResult)(table, distribution, ...[, result]) | Outcome of the comparison of ranks with random numbers. |
|---|---|
| [`CVResult`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.CVResult.html#srdkit.validation.CVResult)(folds, scheme, n_folds, fold_rows) | Cross-validated SRD values. |

## Functions

| [`crrn`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.crrn.html#srdkit.validation.crrn)(result[, reference, method, alpha, ...]) | Comparison of ranks with random numbers (randomization test of SRD). |
|---|---|
| [`cross_validate`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.cross_validate.html#srdkit.validation.cross_validate)(X[, reference, scheme, ...]) | Cross-validated SRD values. |
| [`bootstrap_srd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.bootstrap_srd.html#srdkit.validation.bootstrap_srd)(X[, reference, n_boot, alpha, ...]) | Percentile bootstrap confidence intervals of the scaled SRD values (rows resampled). |
| [`compact_letters`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.compact_letters.html#srdkit.validation.compact_letters)(order, significant_pairs) | Compact letter display by the insert-and-absorb algorithm (Piepho, 2004). |
| [`classify`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.classify.html#srdkit.validation.classify)(srd_norm, n[, alpha]) | Verdicts (similar/random/reversed) of scaled SRD values for `n` objects without ties. |
| [`percentile_table`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.percentile_table.html#srdkit.validation.percentile_table)([n_values]) | Exact 5%, 25%, 50%, 75% and 95% points (scaled SRD) without ties for a range of `n`. |

## Constants

| [`PERCENTILES`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.PERCENTILES.html#srdkit.validation.PERCENTILES) |  |
|---|---|
| [`VERDICTS`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.VERDICTS.html#srdkit.validation.VERDICTS) | Built-in immutable sequence. |
