> SRD has been implemented several times since 2010. The table maps the functions of the R package rSRD to srdkit; appendix B of the book also covers the Excel macro, the MATLAB codes and srdpy.

Source: https://complexsystemsintelligence.github.io/srdkit/software.html

# Other SRD software

SRD has been implemented several times since 2010. The table maps the functions of the R package [rSRD](https://cran.r-project.org/package=rSRD) to `srdkit`; appendix B of the [book](https://complexsystemsintelligence.github.io/srdkit/book.html) also covers the Excel macro, the MATLAB codes and srdpy.

| rSRD | srdkit |
|---|---|
| `calculateSRDValues` | `srdkit.srd()` (values in `.srd`, normalized in `.normalized`) |
| `calculateSRDDistribution` | `srdkit.null_distribution()` (exact for any ties), [`srdkit.distribution.footrule_null_monte_carlo()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.footrule_null_monte_carlo.html#srdkit.distribution.footrule_null_monte_carlo) (options `"n"`, `"r"`, `"t"`, `"p"`, `"d"`, `"f"`) |
| `plotPermTest` | [`srdkit.viz.plot_srd()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_srd.html#srdkit.viz.plot_srd) |
| `calculateCrossValidation` | `srdkit.cross_validate()`, `srdkit.CVResult.test()` |
| `plotCrossValidation` | [`srdkit.viz.plot_cv()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_cv.html#srdkit.viz.plot_cv) |
| `plotHeatmapSRD` | [`srdkit.viz.plot_heatmap()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_heatmap.html#srdkit.viz.plot_heatmap) with `srdkit.pairwise_srd()`; [`srdkit.viz.plot_covat()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_covat.html#srdkit.viz.plot_covat) |
| `utilsCreateReference` | `srdkit.make_reference()` |
| `utilsCalculateRank`, `utilsRankingMatrix` | [`srdkit.ranking.rank_vector()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.rank_vector.html#srdkit.ranking.rank_vector), `srdkit.rank_matrix()` |
| `utilsMaxSRD` | `srdkit.srd_max()` |
| `utilsTieProbability` | [`srdkit.ranking.tie_probability()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.tie_probability.html#srdkit.ranking.tie_probability) |

## Other implementations

- The Excel macro of Héberger and Kollár-Hunek (with macros for DnE, DnM, PCM and GPCM): [http://aki.ttk.hu/srd/](http://aki.ttk.hu/srd/)

- MATLAB/Octave SRD-ordered parallel coordinates: [abonyilab/parcoord](https://github.com/abonyilab/parcoord) ([`srdkit.parcoord.angle_order()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.angle_order.html#srdkit.parcoord.angle_order))

- srdpy by D. Bajusz: [davidbajusz/srdpy](https://github.com/davidbajusz/srdpy)

- SRD online by A. Gere: [https://attilagere.shinyapps.io/srdonline/](https://attilagere.shinyapps.io/srdonline/)
