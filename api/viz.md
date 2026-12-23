> Static visualizations of SRD analyses (matplotlib). Every function returns the Axes (or Figure) and accepts ax=. SRD plots, distributions, heatmaps, maps, parallel coordinates and more.

Source: https://complexsystemsintelligence.github.io/srdkit/api/viz.html

# Static visualizations

Static visualizations of SRD analyses (matplotlib). Every function returns the `Axes` (or `Figure`) and accepts `ax=`.

SRD plots, distributions, heatmaps, maps, parallel coordinates and more.

## Functions

| [`plot_srd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_srd.html#srdkit.viz.plot_srd)(result[, crrn, ax, show, ...]) | The classical SRD plot (Héberger, 2010). |
|---|---|
| [`plot_distribution`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_distribution.html#srdkit.viz.plot_distribution)(dist[, values, ax, ...]) | Plot a null distribution (pmf or cdf) and optionally mark observed values. |
| [`plot_heatmap`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_heatmap.html#srdkit.viz.plot_heatmap)(D[, ax, annotate, cmap, ...]) | Heatmap of a pairwise SRD (or other dissimilarity) matrix; `cluster` reorders by optimal leaf ordering. |
| [`plot_contributions`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_contributions.html#srdkit.viz.plot_contributions)(result[, ax, ...]) | Heatmap of the absolute rank differences (objects x solutions, solutions in SRD order). |
| [`plot_rank_flow`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_rank_flow.html#srdkit.viz.plot_rank_flow)(result[, columns, ax, ...]) | Bump chart: the ranks of the objects in the reference and in the selected solutions. |
| [`plot_report`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_report.html#srdkit.viz.plot_report)(report[, figsize]) | Four-panel overview of an `srdkit.SRDReport`: SRD plot, CV boxes, heatmap, constellation. |
| [`plot_cv`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_cv.html#srdkit.viz.plot_cv)(cv[, ax, test, whiskers, alpha, percent]) | Box plots of cross-validated SRD values in the order of their medians. |
| [`plot_cd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_cd.html#srdkit.viz.plot_cd)(friedman[, ax]) | Critical difference diagram (Demšar, 2006) from `srdkit.CVResult.friedman()`. |
| [`plot_anova_means`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_anova_means.html#srdkit.viz.plot_anova_means)(data, factor[, by, ...]) | Means with 95% confidence intervals of the SRD values by `factor` (and lines by `by`). |
| [`plot_influence`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_influence.html#srdkit.viz.plot_influence)(influence[, ax, top, cmap]) | Heatmap of the leave-one-object-out changes of the scaled SRD (largest absolute effects first). |
| [`plot_power`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_power.html#srdkit.viz.plot_power)(table[, ax, target]) | Power curves of the CRRN test (rows = n, columns = correlation with the reference). |
| [`plot_srd_map`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_srd_map.html#srdkit.viz.plot_srd_map)(coords[, ax, verdicts, labels]) | Scatter of an `srdkit.srd_map()` embedding; the reference is a green star at the origin. |
| [`plot_constellation`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_constellation.html#srdkit.viz.plot_constellation)(const[, ax, verdicts, ...]) | Polar SRD constellation: the reference at the centre, every solution at its exact scaled SRD. |
| [`plot_dendrogram`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_dendrogram.html#srdkit.viz.plot_dendrogram)(X[, ax, method, kind, ...]) | Dendrogram of the solutions from pairwise SRD-type dissimilarities. |
| [`plot_parallel`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_parallel.html#srdkit.viz.plot_parallel)(X[, reference, method, ax, ...]) | Parallel coordinates of the ranks with SRD-based axis order (Ipkovich, Héberger and Abonyi, 2021). |
| [`plot_local_profile`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_local_profile.html#srdkit.viz.plot_local_profile)(profile[, ax, xxlines]) | Sliding-window SRD of the solutions along the reference (output of `srdkit.local_srd_profile()`). |
| [`plot_ranking_sequence`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_ranking_sequence.html#srdkit.viz.plot_ranking_sequence)(seg[, ax, objects, cmap]) | Ranks of the objects over time with the segment boundaries of `srdkit.segment_rankings()`. |
| [`plot_change_score`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_change_score.html#srdkit.viz.plot_change_score)(score[, ax, change_points]) | Profile of `srdkit.change_score()`. |
| [`plot_gaia`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_gaia.html#srdkit.viz.plot_gaia)(gaia[, ax, labels_alternatives, ...]) | GAIA plane: alternatives as points (coloured by the net flow), criteria as axes, the decision stick in red. |
| [`plot_pareto_layers`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_pareto_layers.html#srdkit.viz.plot_pareto_layers)(scores, layers[, ax, ...]) | Two objectives (first two columns) coloured by the non-dominated sorting layer. |
| [`plot_utilities`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_utilities.html#srdkit.viz.plot_utilities)(x, utilities[, ax, xlabel]) | Utility (transformation) functions evaluated on the values `x`. |
| [`plot_displacement`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_displacement.html#srdkit.viz.plot_displacement)(result, column[, ax, segments]) | Contributions `\|r-q\|` of one solution along the reference, with optional segment means. |
| [`plot_covat`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_covat.html#srdkit.viz.plot_covat)(cov[, ax, annotate, fmt, cmap]) | Heatmap of a [`srdkit.framework.CovatResult`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.CovatResult.html#srdkit.framework.CovatResult), rows/columns ordered by increasing sums. |
| [`plot_consensus`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_consensus.html#srdkit.viz.plot_consensus)(fc[, ax, show_methods]) | Mean ranks of the alternatives with their spread across the methods. |
| [`plot_method_parallel`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_method_parallel.html#srdkit.viz.plot_method_parallel)(fc[, ax, order, highlight]) | Parallel coordinates of the method rankings, axes in the optimal adjacent order. |
| [`plot_fair_comparison`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_fair_comparison.html#srdkit.viz.plot_fair_comparison)(fc[, axes, figsize]) | Two panels: consensus of the alternatives and the parallel coordinates of the methods. |
| [`plot_pwr_sequence`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_pwr_sequence.html#srdkit.viz.plot_pwr_sequence)(seq[, ax]) | Ranks of the alternatives along a [`srdkit.tournament.pwr_sequence()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.tournament.pwr_sequence.html#srdkit.tournament.pwr_sequence) (thresholds on the x axis). |
| [`plot_weights`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_weights.html#srdkit.viz.plot_weights)(weights[, ax, groups]) | Bar chart of data-driven weights (coloured by group when given). |
