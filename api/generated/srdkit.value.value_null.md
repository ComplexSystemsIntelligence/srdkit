> Null distribution of a value-based SRD (normalized units, scale 1). method="uniform": every element of a random column is uniform on [T_min,T_max] (Héberger, 2026).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.value.value_null.html

# srdkit.value.value_null

srdkit.value.value_null(*result*, *method='uniform'*, *n_sim=100000*, *column=None*, *random_state=None*, *chunk=50000*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/value.html#value_null)

Null distribution of a value-based SRD (normalized units, scale 1).

`method="uniform"`: every element of a random column is uniform on $[T_{\min},T_{\max}]$ (Héberger, 2026). `method="permutation"`: the values of `column` are randomly reassigned to the rows (exact enumeration for `n<=8`, Monte Carlo above).

## Examples using `srdkit.value.value_null`

!

[Leaving the ranks: DnE and DnM](https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_03_dne_dnm.html)

Leaving the ranks: DnE and DnM
