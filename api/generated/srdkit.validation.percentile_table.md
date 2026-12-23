> Exact 5%, 25%, 50%, 75% and 95% points (scaled SRD) without ties for a range of n. This replaces the printed tables of the random-number distributions.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.percentile_table.html

# srdkit.validation.percentile_table

srdkit.validation.percentile_table(*n_values=range(3,41)*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/validation.html#percentile_table)

Exact 5%, 25%, 50%, 75% and 95% points (scaled SRD) without ties for a range of `n`.

This replaces the printed tables of the random-number distributions. The distribution is discrete: besides the midpoint estimates (columns `XX1`, `Q1`, `Med`, `Q3`, `XX19`, see `SRDDistribution.percentiles()`) the table gives the attainable values that bracket the 5% and 95% points (`XX1_out`/`XX1_in` and `XX19_in`/`XX19_out`, see `SRDDistribution.brackets()`), the lattice step `2/floor(n^2/2)` and the scaled mean and standard deviation.
