> Alternatives on criteria driven by n_groups latent factors. Criteria of the same group are positively correlated;

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.simulate.make_decision_problem.html

# srdkit.simulate.make_decision_problem

srdkit.simulate.make_decision_problem(*n_alternatives=30*, *n_criteria=8*, *n_groups=2*, *conflict=0.5*, *noise=0.3*, *random_state=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/simulate.html#make_decision_problem)

Alternatives on criteria driven by `n_groups` latent factors.

Criteria of the same group are positively correlated; with `conflict>0` the latent factors are negatively correlated (correlation `-conflict` between neighbouring factors), which makes the criteria groups partly conflicting. Values are shifted to be positive.
