> A discrete null distribution of SRD (or of another rank distance). Support in raw units (sorted). Probabilities of the support points. Normalizing constant (floor(n^2/2) for SRD).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.SRDDistribution.html

# srdkit.distribution.SRDDistribution

classsrdkit.distribution.SRDDistribution(*values*, *probs*, *n*, *scale*, *kind='exact'*, *counts=None*, *info=<factory>*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#SRDDistribution)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A discrete null distribution of SRD (or of another rank distance).

Attributes:

**values**[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

Support in raw units (sorted).

**probs**[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

Probabilities of the support points.

**n**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Number of objects.

**scale**[`float`](https://docs.python.org/3/builtins/functions.html#float)

Normalizing constant (`floor(n^2/2)` for SRD).

**kind**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

`"exact"`, `"monte-carlo"`, `"normal"` or `"enumeration"`.

brackets(*alpha=0.05*, *normalized=True*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#SRDDistribution.brackets)

Attainable values that bracket the $\alpha$ and $1-\alpha$ points.

The distribution is discrete, so a 5% point is in general not attainable: it lies between two neighbouring support values. For the lower tail the *outer* value is the largest $d$ with $P(D\le d)\le\alpha$ (certainly significant, “certainly below 5%”) and the *inner* value is the next support point (no longer significant). For the upper tail the outer value is the smallest $d$ with $P(D\ge d)\le\alpha$ and the inner value the previous support point. CRRN calls a solution similar (reversed) exactly when its value is at or beyond the outer value of the lower (upper) tail. An outer value that does not exist (very small `n`) is `nan`.

Returns `{"lower":(outer,inner),"upper":(inner,outer)}`.

cdf(*d*, *normalized=False*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#SRDDistribution.cdf)

P(D <= d).

propertynormalized_values

Support divided by `scale` (the *scaled* SRD values, between 0 and 1).

percentiles(*normalized=True*, *method='mid'*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#SRDDistribution.percentiles)

The 5%, 25%, 50%, 75% and 95% points used on SRD plots.

The keys keep the names of the SRD literature: `XX1` (5%, the first vigintile), `Q1`, `Med`, `Q3` and `XX19` (95%). Because the distribution is discrete a percentile falls between two attainable values; `method` decides which number represents it:

- `"mid"` (default): the midpoint of the two attainable values that bracket it ([`brackets()`] for the 5% and 95% points), the best single estimate of the percentile line;

- `"outer"`: the attainable value that is still significant at 5% (for `Q1`, `Med`, `Q3` the same as `"mid"`);

- `"ppf"`: the smallest attainable value with $P(D\le d)\ge q$ (the convention of srdkit 1.0).

ppf(*q*, *normalized=False*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#SRDDistribution.ppf)

Smallest support value `d` with `P(D<=d)>=q`.

pvalues(*d*, *normalized=False*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#SRDDistribution.pvalues)

Lower and upper tail probabilities (similar-to-reference and reversed).

propertyscaled_values

Alias of [`normalized_values`]: SRD scaled by its maximum (multiply by 100 for SRD%).

sf(*d*, *normalized=False*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#SRDDistribution.sf)

P(D >= d).
