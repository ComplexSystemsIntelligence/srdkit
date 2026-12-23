> Stability of the SRD order under Gaussian noise added to every value. noise is the standard deviation as a fraction of each column’s standard deviation.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.noise_robustness.html

# srdkit.diagnostics.noise_robustness

srdkit.diagnostics.noise_robustness(*X*, *reference='mean'*, *noise=0.05*, *n_rep=500*, *random_state=None*, *ties='average'*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/diagnostics.html#noise_robustness)

Stability of the SRD order under Gaussian noise added to every value.

`noise` is the standard deviation as a fraction of each column’s standard deviation. Returns the probability that each solution is the best, the mean and standard deviation of its rank among the solutions, and the distribution of its scaled SRD.
