> Select a model (or a set of equivalent models) by SRD fusion of model merits. Rows = merits (or merit blocks, e.g. split-wise RMSECV values), columns = candidate models (tuning parameter values).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.fusion.merit_fusion.html

# srdkit.fusion.merit_fusion

srdkit.fusion.merit_fusion(*merits*, *directions=None*, *scaling='unit'*, *cv=True*, *n_folds=7*, *alpha=0.05*, *random_state=0*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/fusion.html#merit_fusion)

Select a model (or a set of equivalent models) by SRD fusion of model merits.

Parameters:

**merits**`DataFrame`

Rows = merits (or merit blocks, e.g. split-wise RMSECV values), columns = candidate models (tuning parameter values).

**directions**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict) or [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)

`"min"` (default; errors, norms, roughness) or `"max"` (R^2-type) per row.

**scaling**{“unit”, “range”, “auto”, [`None`](https://docs.python.org/3/builtins/constants.html#None)}

Row scaling (unit length in the original paper).

**cv**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)

Run the cross-validation and Wilcoxon tests to find the models equivalent to the best one.

Returns:

[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

`srd` (SRDResult), `best` (selected model), `equivalent` (models not significantly different from the best), `cv` (CVResult or None).
