> Exact distribution of the number of discordant pairs (Mahonian numbers). The generating function is prod_k=1^n(1+q+…+q^k-1).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.kendall_null_exact.html

# srdkit.distribution.kendall_null_exact

srdkit.distribution.kendall_null_exact(*n*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#kendall_null_exact)

Exact distribution of the number of discordant pairs (Mahonian numbers).

The generating function is $\prod_{k=1}^{n}(1+q+\dots+q^{k-1})$.

```
>>> kendall_null_exact(3).counts
[1, 2, 2, 1]

```
