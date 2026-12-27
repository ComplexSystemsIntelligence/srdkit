> The NMF-SRD multi-objective ranking of Abonyi et al. (2023). Steps: orientation (minimized objectives are reversed), min-max scaling, SRD-based objective selection, NMF, non-dominated sorting of the scores.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.nmf.nmf_srd_ranking.html

# srdkit.nmf.nmf_srd_ranking

srdkit.nmf.nmf_srd_ranking(*X*, *n_components=2*, *directions=None*, *select=True*, *reference='max'*, *alpha_srd=0.05*, *alpha=0.0*, *beta=0.0*, *random_state=0*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/nmf.html#nmf_srd_ranking)

The NMF-SRD multi-objective ranking of Abonyi et al. (2023).

Steps: orientation (minimized objectives are reversed), min-max scaling, SRD-based objective selection, NMF, non-dominated sorting of the scores. Returns the Pareto layer of every solution (`"rank"`, 0 = first front), the scores and loadings, the relative entropy of the ranking, the hypervolume of the first front and the selection record.
