> Null distribution of SRD (or of another rank distance) for the given tie patterns. x and y define tie patterns with average ranks; wrap them in srdkit.distribution.Ranks to use the rank values of another tie rule.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.null_distribution.html

# srdkit.distribution.null_distribution

srdkit.distribution.null_distribution(*x=None*, *y=None*, *n=None*, *method='auto'*, *distance='footrule'*, *n_sim=100000*, *random_state=None*, *max_exact=200*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#null_distribution)

Null distribution of SRD (or of another rank distance) for the given tie patterns.

`x` and `y` define tie patterns with average ranks; wrap them in [`srdkit.distribution.Ranks`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.Ranks.html#srdkit.distribution.Ranks) to use the rank values of another tie rule.

`method`: `"exact"` (dynamic programme), `"enumerate"` (brute force, `n<=10`), `"monte-carlo"`, `"normal"` (exact moments) or `"auto"` (exact up to `max_exact` objects, normal above).
