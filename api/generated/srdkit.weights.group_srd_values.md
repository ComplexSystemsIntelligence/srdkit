> Group SRD values along the line (1 = group of the smallest values). Exactly one rule is used, in this order: cuts (explicit boundaries, in the units of values), gap (a new group starts where consecutive sorted values differ by…

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.group_srd_values.html

# srdkit.weights.group_srd_values

srdkit.weights.group_srd_values(*values*, *cuts=None*, *k=None*, *gap=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/weights.html#group_srd_values)

Group SRD values along the line (1 = group of the smallest values).

Exactly one rule is used, in this order: `cuts` (explicit boundaries, in the units of `values`), `gap` (a new group starts where consecutive sorted values differ by more than `gap`), `k` (optimal partition into `k` groups). Default: `k=3`, as in Gere et al. (2022).

```
>>> group_srd_values([10, 12, 30, 33, 60], k=3).tolist()
[1, 1, 2, 2, 3]

```

## Examples using `srdkit.weights.group_srd_values`

!

[Weights taken from the data](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_07_data_driven_weights.html)

Weights taken from the data
