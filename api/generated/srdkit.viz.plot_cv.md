> Box plots of cross-validated SRD values in the order of their medians. whiskers="range" draws min/max (as rSRD), "xx" the 5% and 95% points. Consecutive pairs are tested (test) and marked: n.s.,., *, **, ***.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_cv.html

# srdkit.viz.plot_cv

srdkit.viz.plot_cv(*cv*, *ax=None*, *test='wilcoxon'*, *whiskers='range'*, *alpha=0.05*, *percent=True*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/viz/validation.html#plot_cv)

Box plots of cross-validated SRD values in the order of their medians.

`whiskers="range"` draws min/max (as rSRD), `"xx"` the 5% and 95% points. Consecutive pairs are tested (`test`) and marked: `n.s.`, `.`, `*`, `**`, `***`.

## Examples using `srdkit.viz.plot_cv`

!

[CRRN and cross-validation](https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_02_crrn_and_cv.html)

CRRN and cross-validation

!

[A worked example: which game statistics predict the league table?](https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_05_bundesliga.html)

A worked example: which game statistics predict the league table?

!

[Beyond ranks: when SRD is too conservative](https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_04_beyond_ranks.html)

Beyond ranks: when SRD is too conservative

!

[Selecting a calibration model by fusing merits](https://complexsystemsintelligence.github.io/srdkit/auto_examples/07_fusion/plot_01_merit_fusion.html)

Selecting a calibration model by fusing merits
