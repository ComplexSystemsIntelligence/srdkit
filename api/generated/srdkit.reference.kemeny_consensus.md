> Kemeny (Kendall-distance optimal) consensus ranking of the columns of R. method="exact" solves the problem by dynamic programming over subsets (O(2^n n^2)), "local" starts from the Borda order and improves it by insertion moves…

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.reference.kemeny_consensus.html

# srdkit.reference.kemeny_consensus

srdkit.reference.kemeny_consensus(*R*, *method='auto'*, *max_exact=16*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/reference.html#kemeny_consensus)

Kemeny (Kendall-distance optimal) consensus ranking of the columns of `R`.

`method="exact"` solves the problem by dynamic programming over subsets ($O(2^n n^2)$), `"local"` starts from the Borda order and improves it by insertion moves until a local optimum. `"auto"` is exact for $n\le$`max_exact`. Returns ranks `1..n` (1 = first).
