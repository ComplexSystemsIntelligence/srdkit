> Rank transformation, tie handling and soft (probabilistic) ranks. SRD compares solutions through the ranks of the objects.

Source: https://complexsystemsintelligence.github.io/srdkit/api/ranking.html

# Ranks and ties

Rank transformation, tie handling and soft (probabilistic) ranks.

SRD compares solutions through the ranks of the objects. Every column of the input matrix is ranked separately in ascending order (1 for the smallest value, $n$ for the largest). Equal values (ties) get the mean of the positions they occupy (fractional or *mid*-ranks), as introduced for SRD by Kollár-Hunek and Héberger (2013); other conventions are available for sensitivity studies.

Soft ranks replace the step function of the rank transform by a smooth one: if every value carries a Gaussian measurement error with standard deviation $\sigma$, the expected rank of object $i$ is

$$
\mathbb{E}[r_i] = 1 + \sum_{k\neq i} \Phi\!\left(\frac{x_i-x_k}{\sigma\sqrt2}\right),
$$

which tends to the mid-rank as $\sigma\to0$ (a tie contributes $\Phi(0)=1/2$). Soft ranks make SRD continuous in the data and robust to measurement noise that is smaller than the resolution of the ranking.

Mid-ranks and other tie conventions, tie blocks, soft ranks, orientation.

## Functions

| [`rank_vector`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.rank_vector.html#srdkit.ranking.rank_vector)(x[, ties, ascending, random_state]) | Ranks of a 1-D array (1 = smallest when `ascending`). |
|---|---|
| [`rank_matrix`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.rank_matrix.html#srdkit.ranking.rank_matrix)(X[, ties, ascending, axis, ...]) | Rank every column (`axis=0`) or every row (`axis=1`) of `X`. |
| [`tie_blocks`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.tie_blocks.html#srdkit.ranking.tie_blocks)(r) | Sizes of the tie blocks of a rank (or value) vector, in increasing order of the values. |
| [`midranks_from_blocks`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.midranks_from_blocks.html#srdkit.ranking.midranks_from_blocks)(blocks) | Mid-rank values (sorted) of a tie pattern given by block sizes. |
| [`tie_probability`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.tie_probability.html#srdkit.ranking.tie_probability)(x) | Share of tied adjacent positions in the sorted vector, as in the rSRD package. |
| [`rank_normalize`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.rank_normalize.html#srdkit.ranking.rank_normalize)(x) | Rank-based normalization to $[0,1]$, $(r-1)/(\max r - 1)$. |
| [`soft_rank_vector`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.soft_rank_vector.html#srdkit.ranking.soft_rank_vector)(x, sigma) | Expected ranks of `x` under independent Gaussian errors with standard deviation `sigma`. |
| [`soft_rank_matrix`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.soft_rank_matrix.html#srdkit.ranking.soft_rank_matrix)(X[, sigma, relative]) | Soft ranks of every column. |
| [`orient`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.orient.html#srdkit.ranking.orient)(X, directions) | Flip the columns (or rows) to be minimized so that larger is better everywhere. |
