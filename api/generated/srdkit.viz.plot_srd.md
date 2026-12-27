> The classical SRD plot (Héberger, 2010). Every solution is a vertical line at its scaled SRD (in %) whose height equals the same value (left axis), labelled by its name.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_srd.html

# srdkit.viz.plot_srd

srdkit.viz.plot_srd(*result*, *crrn=None*, *ax=None*, *show='cumulative'*, *label_rotation=90*, *colors=None*, *annotate=True*, *title=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/viz/basic.html#plot_srd)

The classical SRD plot (Héberger, 2010).

Every solution is a vertical line at its scaled SRD (in %) whose height equals the same value (left axis), labelled by its name. The right axis shows the null distribution of random rankings (`show="cumulative"`: cumulative relative frequency in %, `"density"`: relative frequencies, `None`: nothing). The distribution is discrete, so its 5% and 95% points (XX1 and XX19 in the SRD literature) are drawn as pairs of dashed lines at the two attainable values that bracket them (`SRDDistribution.brackets()`), labelled at their midpoint; the median is dotted. With a CRRN result the lines are coloured by the verdict (similar, random, reversed).

Labels never overlap: when the names of neighbouring solutions (or a name and a percentile label) would collide, the names move to a row above the plot and are connected to their lines by thin leaders. The layout is computed from the actual size of the axes and is redone by `ax._srdkit_relabel(scale)` when the fonts are enlarged afterwards (as the book figures are).

## Examples using `srdkit.viz.plot_srd`

!

[First steps: the sum of ranking differences](https://complexsystemsintelligence.github.io/srdkit/auto_examples/01_basics/plot_01_first_srd.html)

First steps: the sum of ranking differences

!

[CRRN and cross-validation](https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_02_crrn_and_cv.html)

CRRN and cross-validation

!

[A worked example: which game statistics predict the league table?](https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_05_bundesliga.html)

A worked example: which game statistics predict the league table?

!

[Leaving the ranks: DnE and DnM](https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_03_dne_dnm.html)

Leaving the ranks: DnE and DnM

!

[Beyond ranks: when SRD is too conservative](https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_04_beyond_ranks.html)

Beyond ranks: when SRD is too conservative

!

[Utility-based SRD on greenhouse gas emissions](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_01_usrd_emissions.html)

Utility-based SRD on greenhouse gas emissions

!

[Which MCDM method agrees with the consensus?](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_03_mcda_consensus.html)

Which MCDM method agrees with the consensus?

!

[Weights taken from the data](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_07_data_driven_weights.html)

Weights taken from the data

!

[A worked example: the indicators of the CWTS Leiden Ranking](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_08_leiden_ranking.html)

A worked example: the indicators of the CWTS Leiden Ranking

!

[SRD maps and SRD constellations](https://complexsystemsintelligence.github.io/srdkit/auto_examples/05_visualization/plot_02_maps_constellations.html)

SRD maps and SRD constellations

!

[Selecting a calibration model by fusing merits](https://complexsystemsintelligence.github.io/srdkit/auto_examples/07_fusion/plot_01_merit_fusion.html)

Selecting a calibration model by fusing merits
