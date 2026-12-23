> Synthetic data for SRD studies: method comparisons, ranking models, sequences, decision problems. Every example of the book uses either bundled real data or one of these generators, so that the expected answer is known:

Source: https://complexsystemsintelligence.github.io/srdkit/api/simulate.html

# Simulated data

Synthetic data for SRD studies: method comparisons, ranking models, sequences, decision problems.

Every example of the book uses either bundled real data or one of these generators, so that the expected answer is known:

- [`make_method_comparison()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.simulate.make_method_comparison.html#srdkit.simulate.make_method_comparison) — $m$ methods measure a latent property of $n$ objects with method-specific noise, bias, nonlinearity and rounding (ties);

- [`mallows()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.simulate.mallows.html#srdkit.simulate.mallows) — rankings from the Mallows model with Kendall distance, sampled exactly by the repeated insertion model;

- [`perturb_ranking()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.simulate.perturb_ranking.html#srdkit.simulate.perturb_ranking) — the adjacent-swap perturbations used in the cross- validation study of Sziklai, Baranyi and Héberger (2025);

- [`make_ranking_sequence()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.simulate.make_ranking_sequence.html#srdkit.simulate.make_ranking_sequence) — a sequence of rankings with regime changes (for `srdkit.segment_rankings()`);

- [`make_decision_problem()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.simulate.make_decision_problem.html#srdkit.simulate.make_decision_problem) — alternatives evaluated on correlated, partly conflicting criteria (for MCDM, Promethee and NMF examples).

Generators of method comparisons, decision problems and ranking sequences.

## Functions

| [`make_method_comparison`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.simulate.make_method_comparison.html#srdkit.simulate.make_method_comparison)([n_objects, noise, ...]) | Methods measuring a latent property with increasing noise. |
|---|---|
| [`mallows`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.simulate.mallows.html#srdkit.simulate.mallows)(n, theta[, size, center, random_state]) | Rankings from the Mallows model $P(\pi)\propto e^{-\theta d_K(\pi,\pi_0)}$ (repeated insertion model). |
| [`perturb_ranking`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.simulate.perturb_ranking.html#srdkit.simulate.perturb_ranking)(n[, kind, n_swaps, random_state]) | Adjacent-swap perturbations of the identity ranking (scenarios of Sziklai et al., 2025). |
| [`make_ranking_sequence`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.simulate.make_ranking_sequence.html#srdkit.simulate.make_ranking_sequence)([T, n, change_points, ...]) | A sequence of `T` rankings of `n` objects with regime changes at `change_points`. |
| [`make_decision_problem`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.simulate.make_decision_problem.html#srdkit.simulate.make_decision_problem)([n_alternatives, ...]) | Alternatives on criteria driven by `n_groups` latent factors. |
