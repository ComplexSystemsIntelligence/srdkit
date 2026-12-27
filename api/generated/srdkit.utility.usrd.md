> Utility function-based SRD (Ipkovich et al., 2024). The columns of X are mapped to utilities (transform()), the reference is the multi-attribute utility (aggregate()) unless an external reference is given, and SRD is computed on…

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.usrd.html

# srdkit.utility.usrd

srdkit.utility.usrd(*X*, *utilities='minmax'*, *aggregation='additive'*, *weights=None*, *directions=None*, *reference=None*, *ties='average'*, ***srd_kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/utility.html#usrd)

Utility function-based SRD (Ipkovich et al., 2024).

The columns of `X` are mapped to utilities ([`transform()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.transform.html#srdkit.utility.transform)), the reference is the multi-attribute utility ([`aggregate()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.aggregate.html#srdkit.utility.aggregate)) unless an external `reference` is given, and SRD is computed on the utilities. The utility matrix is stored in `result.meta["utilities"]`.
