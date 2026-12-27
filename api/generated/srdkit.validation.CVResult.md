> Cross-validated SRD values. folds is a DataFrame (folds x solutions) of scaled SRD values computed on the retained rows of every fold. For the 5x2 scheme complement holds the values on the complementary halves.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.CVResult.html

# srdkit.validation.CVResult

classsrdkit.validation.CVResult(*folds*, *scheme*, *n_folds*, *fold_rows*, *complement=None*, *complement_rows=None*, *full=None*, *n=0*, *meta=<factory>*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/validation.html#CVResult)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Cross-validated SRD values.

`folds` is a DataFrame (folds x solutions) of scaled SRD values computed on the retained rows of every fold. For the 5x2 scheme `complement` holds the values on the complementary halves.

friedman(*alpha=0.05*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/validation.html#CVResult.friedman)

Friedman test over the folds and the Nemenyi critical difference of the mean ranks.

groups(*test='wilcoxon'*, *alpha=0.05*, *correction=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/validation.html#CVResult.groups)

Compact letter display: solutions sharing a letter are not significantly different.

All pairs are tested; without `correction` (the SRD practice) the letters agree with the consecutive tests, with `"holm"` they control the family-wise error rate (with seven or eight folds the smallest attainable Wilcoxon p-value is 2/2^k, so a correction may leave no pair significant).

summary()[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/validation.html#CVResult.summary)

Box-plot statistics of every solution, ordered by the median.

test(*test='wilcoxon'*, *pairs='consecutive'*, *alpha=0.05*, *correction=None*, *random_state=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/validation.html#CVResult.test)

Paired tests between solutions.

Parameters:

**test**{“wilcoxon”, “dietterich”, “alpaydin”, “nadeau-bengio”, “sign”, “permutation”}

`"dietterich"` and `"alpaydin"` need `scheme="5x2"`.

**pairs**{“consecutive”, “all”} `or`[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of``pairs`

`"consecutive"` tests the neighbours in the order of the medians (as the rSRD package does), `"all"` every pair.

**correction**{[`None`](https://docs.python.org/3/builtins/constants.html#None), “holm”, “bonferroni”}

Multiple-testing correction of the p-values.
