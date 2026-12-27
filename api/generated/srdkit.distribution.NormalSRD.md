> Normal approximation with exact first two moments (continuous). Continuous approximation: both bracketing values coincide with the percentile. The 5%, 25%, 50%, 75% and 95% points used on SRD plots.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.NormalSRD.html

# srdkit.distribution.NormalSRD

classsrdkit.distribution.NormalSRD(*values*, *probs*, *n*, *scale*, *kind='exact'*, *counts=None*, *info=<factory>*, *mu=0.0*, *sigma=1.0*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#NormalSRD)

Bases: [`SRDDistribution`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.SRDDistribution.html#srdkit.distribution.SRDDistribution)

Normal approximation with exact first two moments (continuous).

brackets(*alpha=0.05*, *normalized=True*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#NormalSRD.brackets)

Continuous approximation: both bracketing values coincide with the percentile.

cdf(*d*, *normalized=False*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#NormalSRD.cdf)

P(D <= d).

percentiles(*normalized=True*, *method='mid'*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#NormalSRD.percentiles)

The 5%, 25%, 50%, 75% and 95% points used on SRD plots.

The keys keep the names of the SRD literature: `XX1` (5%, the first vigintile), `Q1`, `Med`, `Q3` and `XX19` (95%). Because the distribution is discrete a percentile falls between two attainable values; `method` decides which number represents it:

- `"mid"` (default): the midpoint of the two attainable values that bracket it ([`brackets()`] for the 5% and 95% points), the best single estimate of the percentile line;

- `"outer"`: the attainable value that is still significant at 5% (for `Q1`, `Med`, `Q3` the same as `"mid"`);

- `"ppf"`: the smallest attainable value with $P(D\le d)\ge q$ (the convention of srdkit 1.0).

ppf(*q*, *normalized=False*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#NormalSRD.ppf)

Smallest support value `d` with `P(D<=d)>=q`.

sf(*d*, *normalized=False*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#NormalSRD.sf)

P(D >= d).
