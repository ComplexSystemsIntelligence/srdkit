> Post-Pareto selection with SRD. (optionally) keep the Pareto-optimal solutions; score them with several MCDM methods (srdkit.mcda.mcda_scores()); compare the methods by SRD against the mean-rank consensus;

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.pareto.post_pareto_srd.html

# srdkit.pareto.post_pareto_srd

srdkit.pareto.post_pareto_srd(*F*, *weights=None*, *directions=None*, *methods=None*, *pareto_only=True*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/pareto.html#post_pareto_srd)

Post-Pareto selection with SRD.

1. (optionally) keep the Pareto-optimal solutions;

2. score them with several MCDM methods ([`srdkit.mcda.mcda_scores()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.mcda_scores.html#srdkit.mcda.mcda_scores));

3. compare the methods by SRD against the mean-rank consensus;

4. transpose: methods become objects, solutions become columns, the row maximum (best score of every method) is the reference; the solution with the smallest SRD is the one most consistently at the top.

Returns a dict with the scores, the method comparison and the solution ranking.
