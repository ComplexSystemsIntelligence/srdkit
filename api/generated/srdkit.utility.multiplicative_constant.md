> Scaling constant ω of the multiplicative utility, 1+ω=prod_j(1+ω w_j). Returns 0 when the weights sum to one (additive case).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.multiplicative_constant.html

# srdkit.utility.multiplicative_constant

srdkit.utility.multiplicative_constant(*weights*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/utility.html#multiplicative_constant)

Scaling constant $\omega$ of the multiplicative utility, $1+\omega=\prod_j(1+\omega w_j)$.

Returns 0 when the weights sum to one (additive case).

```
>>> round(multiplicative_constant([0.3, 0.3]), 4)
4.4444

```
