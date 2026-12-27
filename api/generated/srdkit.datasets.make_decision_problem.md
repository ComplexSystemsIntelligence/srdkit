> Alternatives on criteria driven by n_groups latent factors. Criteria of the same group are positively correlated;

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.make_decision_problem.html

# srdkit.datasets.make_decision_problem

srdkit.datasets.make_decision_problem(*n_alternatives=30*, *n_criteria=8*, *n_groups=2*, *conflict=0.5*, *noise=0.3*, *random_state=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/simulate.html#make_decision_problem)

Alternatives on criteria driven by `n_groups` latent factors.

Criteria of the same group are positively correlated; with `conflict>0` the latent factors are negatively correlated (correlation `-conflict` between neighbouring factors), which makes the criteria groups partly conflicting. Values are shifted to be positive.

## Examples using `srdkit.datasets.make_decision_problem`

!

[Promethee, GAIA and P-SRD](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_02_promethee_psrd.html)

Promethee, GAIA and P-SRD

!

[Which MCDM method agrees with the consensus?](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_03_mcda_consensus.html)

Which MCDM method agrees with the consensus?

!

[Many-objective ranking with NMF and SRD](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_04_nmf_srd.html)

Many-objective ranking with NMF and SRD

!

[Pairwise SRD: heatmaps, dendrograms and groups](https://complexsystemsintelligence.github.io/srdkit/auto_examples/05_visualization/plot_03_heatmaps_dendrograms.html)

Pairwise SRD: heatmaps, dendrograms and groups

!

[Simplification and the one-call report](https://complexsystemsintelligence.github.io/srdkit/auto_examples/08_diagnostics/plot_02_reduction_and_report.html)

Simplification and the one-call report
