> Pairwise tests of the alternatives on their ranks across the methods. test: "wilcoxon" (matched pairs, the methods are the blocks; default), "mannwhitney" or "ttest" (two-sample).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.pairwise_alternatives.html

# srdkit.framework.pairwise_alternatives

srdkit.framework.pairwise_alternatives(*R*, *order=None*, *pairs='neighbors'*, *test='wilcoxon'*, *correction=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/framework.html#pairwise_alternatives)

Pairwise tests of the alternatives on their ranks across the methods.

`test`: `"wilcoxon"` (matched pairs, the methods are the blocks; default), `"mannwhitney"` or `"ttest"` (two-sample). `pairs`: neighbours in `order` (default: by mean rank) or `"all"`; `correction`: None, `"holm"` or `"bonferroni"`.
