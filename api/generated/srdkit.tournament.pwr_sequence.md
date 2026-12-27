> A sequence of PWR rankings with growing indifference thresholds and its consensus.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.tournament.pwr_sequence.html

# srdkit.tournament.pwr_sequence

srdkit.tournament.pwr_sequence(*X*, *thresholds=(0.0,0.05,0.1,0.15,0.2,0.3)*, *directions=None*, *weights=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/tournament.html#pwr_sequence)

A sequence of PWR rankings with growing indifference thresholds and its consensus.

Returns a dict with `ranks` (alternatives x thresholds, 1 = best), `scores` (PWR values) and `consensus`: the scores on the first principal component of the standardized PWR scores (sign chosen to agree with the mean score) and the resulting rank. `explained` is the variance share of that component.
