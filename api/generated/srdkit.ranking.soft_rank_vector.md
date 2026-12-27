> Expected ranks of x under independent Gaussian errors with standard deviation sigma. sigma may be a scalar or one value per element. For sigma -> 0 the result tends to the mid-ranks.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.soft_rank_vector.html

# srdkit.ranking.soft_rank_vector

srdkit.ranking.soft_rank_vector(*x*, *sigma*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/ranking.html#soft_rank_vector)

Expected ranks of `x` under independent Gaussian errors with standard deviation `sigma`.

`sigma` may be a scalar or one value per element. For `sigma->0` the result tends to the mid-ranks.

```
>>> np.round(soft_rank_vector([0.0, 0.0, 10.0], 1e-9), 6).tolist()
[1.5, 1.5, 3.0]

```
