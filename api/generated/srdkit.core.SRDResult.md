> Outcome of an SRD computation. Raw SRD value of every solution (column order of the input). Normalizing constant (floor(n^2/2) by default). Number of objects (rows).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.SRDResult.html

# srdkit.core.SRDResult

classsrdkit.core.SRDResult(*srd*, *srd_max*, *n*, *ranks*, *reference*, *reference_ranks*, *differences*, *data*, *reference_method='mean'*, *ties='average'*, *distance='footrule'*, *meta=<factory>*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/core.html#SRDResult)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Outcome of an SRD computation.

Attributes:

**srd**[`pandas.Series`](https://pandas.pydata.org/docs/reference/api/pandas.Series.html#pandas.Series)

Raw SRD value of every solution (column order of the input).

**srd_max**[`float`](https://docs.python.org/3/builtins/functions.html#float)

Normalizing constant (`floor(n^2/2)` by default).

**n**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Number of objects (rows).

**ranks**[`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)

Ranks of the solutions, shape `(n,m)`.

**reference**[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

Reference values, shape `(n,)` (or `(n,m)` for leave-one-out references).

**reference_ranks**[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

Ranks of the reference (same shape as `reference`).

**differences**[`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)

Signed rank differences `r_ij-q_i`; their absolute values are the contributions of the objects to SRD.

**data**[`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)

The input matrix.

propertybest

The solution closest to the reference.

propertycontributions

Absolute rank differences `|r_ij-q_i|` (objects x solutions).

cross_validate(***kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/core.html#SRDResult.cross_validate)

Cross-validation of the SRD values; see `srdkit.cross_validate()`.

propertynormalized

SRD divided by `srd_max` (between 0 and 1), the *scaled* SRD.

propertyorder

Solutions sorted from the closest to the farthest from the reference.

propertypercent

Scaled SRD in percent (SRD%).

plot(*ax=None*, ***kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/core.html#SRDResult.plot)

The classical SRD plot; see [`srdkit.viz.plot_srd()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_srd.html#srdkit.viz.plot_srd).

propertyscaled

Alias of [`normalized`]: SRD scaled by its maximum (between 0 and 1).

to_frame(*sort=True*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/core.html#SRDResult.to_frame)

Table of SRD, scaled SRD and SRD% (sorted by SRD when `sort`).

validate(*method='auto'*, *alpha=0.05*, ***kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/core.html#SRDResult.validate)

Comparison of ranks with random numbers (CRRN); see `srdkit.crrn()`.
