> Data-driven weights of the columns from an SRD analysis. An SRD result, or the data (then srd(X, reference) is computed).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.srd_weights.html

# srdkit.weights.srd_weights

srdkit.weights.srd_weights(*result_or_X*, *reference='mean'*, *scheme='group'*, *cuts=None*, *k=3*, *gap=None*, *normalize=True*, ***srd_kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/weights.html#srd_weights)

Data-driven weights of the columns from an SRD analysis.

Parameters:

**result_or_X**`SRDResult` or [array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

An SRD result, or the data (then `srd(X,reference)` is computed).

**scheme**{“group”, “rank”, “complement”}

`"group"`: the columns are grouped by their SRD values ([`group_srd_values()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.group_srd_values.html#srdkit.weights.group_srd_values)) and group $g$ of $G$ (1 = best) gets $(G-g+1)/\sum_{h=1}^G h$ — 3/6, 2/6, 1/6 for three groups, the scheme of Gere et al. (2022). `"rank"`: reversed SRD rank, $w_j\propto m+1-\mathrm{rank}_j$. `"complement"`: $w_j\propto 1-\mathrm{SRD}_j/\mathrm{SRD}_{\max}$, which keeps the distances between the columns.

**cuts, k, gap**

Grouping rule for `scheme="group"` (`cuts` in percent of the maximum).

**normalize**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)

Scale the weights to sum 1 (for `"group"` the group weights of the paper are returned when False).

**>>> import numpy as np**

**>>> X = np.array([[1, 1, 2, 5], [2, 2, 1, 4], [3, 3, 3, 3], [4, 5, 4, 2], [5, 4, 5, 1]])**

**>>> srd_weights(X, scheme=”group”, k=2, normalize=False).round(3).tolist()**

**[0.667, 0.667, 0.667, 0.333]**
