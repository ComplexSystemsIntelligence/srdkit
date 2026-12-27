> Rank vector whose values enter the null distribution as they stand. A plain array passed to null_distribution() only defines a tie pattern, which is turned into average ranks.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.Ranks.html

# srdkit.distribution.Ranks

classsrdkit.distribution.Ranks(*a*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#Ranks)

Bases: [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

Rank vector whose values enter the null distribution as they stand.

A plain array passed to [`null_distribution()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.null_distribution.html#srdkit.distribution.null_distribution) only defines a tie pattern, which is turned into average ranks. Ranks of another `ties` rule (`"min"`, `"max"`, `"dense"`) have to be wrapped in this class.

```
>>> null_distribution([1, 1, 3], [1, 2, 3]).values.tolist()
[1.0, 3.0, 4.0]
>>> null_distribution(Ranks([1, 1, 3]), Ranks([1, 2, 3])).values.tolist()
[1.0, 3.0, 5.0]

```
