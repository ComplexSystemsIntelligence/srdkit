> Scikit-learn-style estimator for the sum of ranking differences. Parameters are those of srd(). After fit() the attributes srd_, srd_norm_, ranks_, reference_, order_ and result_ are available;

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.SRD.html

# srdkit.core.SRD

classsrdkit.core.SRD(*reference='mean'*, *ties='average'*, *normalization='max'*, *distance='footrule'*, *rank_reference=True*, *soft_sigma=None*, ***reference_kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/core.html#SRD)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Scikit-learn-style estimator for the sum of ranking differences.

Parameters are those of [`srd()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.srd.html#srdkit.core.srd). After [`fit()`] the attributes `srd_`, `srd_norm_`, `ranks_`, `reference_`, `order_` and `result_` are available; `validate()` and `cross_validate()` run the two validation steps of the SRD procedure.

Examples

```
>>> import numpy as np
>>> X = np.array([[1, 2, 3], [2, 1, 2], [3, 3, 1], [4, 4, 4], [5, 5, 5]], dtype=float)
>>> model = SRD(reference="mean").fit(X)
>>> model.order_
['c2', 'c1', 'c3']

```

fit(*X*, *y=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/core.html#SRD.fit)

Compute SRD; `y` (optional) is an external reference that overrides `reference`.
