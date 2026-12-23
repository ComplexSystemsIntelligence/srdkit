> Power, weakness and power–weakness ratio of the alternatives (columns). The eigenvectors are scaled to unit sum; alpha defaults to 1/m.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.tournament.pwr.html

# srdkit.tournament.pwr

srdkit.tournament.pwr(*X*, *directions=None*, *weights=None*, *kind='pwr'*, *threshold=0.0*, *alpha=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/tournament.html#pwr)

Power, weakness and power–weakness ratio of the alternatives (columns).

The eigenvectors are scaled to unit sum; `alpha` defaults to $1/m$. Returns a DataFrame with `power`, `weakness`, `PWR`, the row sums of the tournament table (`score`, Copeland-like) and `rank` (1 = best), sorted by rank.

```
>>> X = [[9, 5, 1], [8, 6, 2], [7, 4, 3]]
>>> pwr(X)["rank"].to_dict()
{'c1': 1, 'c2': 2, 'c3': 3}

```
