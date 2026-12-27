> Greedy backward elimination of criteria that do not change the fused reference. In every step the criterion whose removal changes the ranking of the reference least (scaled SRD between the reduced and the full reference) is…

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.reduce_criteria.html

# srdkit.diagnostics.reduce_criteria

srdkit.diagnostics.reduce_criteria(*X*, *reference='mean'*, *tolerance=0.05*, *min_keep=2*, *ties='average'*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/diagnostics.html#reduce_criteria)

Greedy backward elimination of criteria that do not change the fused reference.

In every step the criterion whose removal changes the ranking of the reference least (scaled SRD between the reduced and the full reference) is dropped, as long as that change stays below `tolerance`. Returns the kept criteria and the elimination path.
