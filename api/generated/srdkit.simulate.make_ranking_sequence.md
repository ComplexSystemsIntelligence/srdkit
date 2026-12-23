> A sequence of T rankings of n objects with regime changes at change_points. Every regime has its own central ranking; the rankings of a regime are drawn from the Mallows model around it with concentration theta.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.simulate.make_ranking_sequence.html

# srdkit.simulate.make_ranking_sequence

srdkit.simulate.make_ranking_sequence(*T=60*, *n=12*, *change_points=(20,40)*, *theta=1.0*, *random_state=None*, *return_centers=False*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/simulate.html#make_ranking_sequence)

A sequence of `T` rankings of `n` objects with regime changes at `change_points`.

Every regime has its own central ranking; the rankings of a regime are drawn from the Mallows model around it with concentration `theta`.
