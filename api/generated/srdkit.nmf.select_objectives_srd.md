> Remove the objectives that SRD ranks randomly or reversely (iteratively). In every round SRD (with the given reference, row maximum by default) and its CRRN test are computed on the remaining objectives;

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.nmf.select_objectives_srd.html

# srdkit.nmf.select_objectives_srd

srdkit.nmf.select_objectives_srd(*X*, *reference='max'*, *alpha=0.05*, *keep='similar'*, *max_rounds=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/nmf.html#select_objectives_srd)

Remove the objectives that SRD ranks randomly or reversely (iteratively).

In every round SRD (with the given reference, row maximum by default) and its CRRN test are computed on the remaining objectives; those whose verdict is not `keep` are dropped, until all remaining ones pass. Returns the kept and removed objectives and the final SRD/CRRN results.
