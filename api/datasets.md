> Bundled and generated data sets. load_co2() — greenhouse gas emissions by sector and economic indicators of 146 countries in 2018 (Climate Watch CAIT, FAO, OECD/IEA and World Bank data as compiled by Ipkovich, Héberger and…

Source: https://complexsystemsintelligence.github.io/srdkit/api/datasets.html

# Data sets

Bundled and generated data sets.

- [`load_co2()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.load_co2.html#srdkit.datasets.load_co2) — greenhouse gas emissions by sector and economic indicators of 146 countries in 2018 (Climate Watch CAIT, FAO, OECD/IEA and World Bank data as compiled by Ipkovich, Héberger and Abonyi, 2021, github.com/abonyilab/parcoord); the data of the SRD-based parallel coordinates and of the uSRD study.

- [`small_example()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.small_example.html#srdkit.datasets.small_example) — a small illustrative table (8 objects, 5 methods) used in the first chapter of the book; the numbers are invented for teaching.

- [`calibration_merits()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.calibration_merits.html#srdkit.datasets.calibration_merits) — model merits of ridge-regression calibration models along a path of the ridge parameter, computed on simulated spectra (for the merit-fusion example of Kalivas, Héberger and Andries, 2015).

- [`outlier_measures()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.outlier_measures.html#srdkit.datasets.outlier_measures) — several outlier measures of simulated multivariate samples with planted outliers (for consensus outlier detection).

- [`load_bundesliga()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.load_bundesliga.html#srdkit.datasets.load_bundesliga) — game statistics and points of the 18 Bundesliga teams in the 2020/21 season (compiled from whoscored.com and distributed with the rSRD package; Sziklai, Gere, Héberger and Staudacher, 2026).

- [`load_leiden_ranking()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.load_leiden_ranking.html#srdkit.datasets.load_leiden_ranking) — size-independent indicators of the 1176 universities of the CWTS Leiden Ranking 2020 (period 2015–2018, all sciences) under full and fractional counting (the data of Abonyi, Ipkovich, Dörgő and Héberger, 2023).

Greenhouse-gas indicators of 146 countries and small examples.

## Functions

| [`load_co2`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.load_co2.html#srdkit.datasets.load_co2)([per_capita, include_world, ...]) | Greenhouse gas emissions by sector and economic indicators of 146 countries (2018). |
|---|---|
| [`small_example`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.small_example.html#srdkit.datasets.small_example)() | An illustrative table: five methods estimate a property of eight samples; the last vector is the reference. |
| [`calibration_merits`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.calibration_merits.html#srdkit.datasets.calibration_merits)([n_samples, ...]) | Merits of ridge-regression calibration models along the ridge path (rows = merits, columns = models). |
| [`outlier_measures`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.outlier_measures.html#srdkit.datasets.outlier_measures)([n_samples, n_features, ...]) | Outlier measures (rows) of simulated samples (columns) with planted outliers. |
| [`load_bundesliga`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.load_bundesliga.html#srdkit.datasets.load_bundesliga)([return_reference]) | Game statistics of the 18 Bundesliga teams in the 2020/21 season. |
| [`load_leiden_ranking`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.load_leiden_ranking.html#srdkit.datasets.load_leiden_ranking)([counting]) | Indicators of the 1176 universities of the CWTS Leiden Ranking 2020. |
| [`make_method_comparison`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.make_method_comparison.html#srdkit.datasets.make_method_comparison)([n_objects, noise, ...]) | Methods measuring a latent property with increasing noise. |
| [`make_ranking_sequence`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.make_ranking_sequence.html#srdkit.datasets.make_ranking_sequence)([T, n, change_points, ...]) | A sequence of `T` rankings of `n` objects with regime changes at `change_points`. |
| [`make_decision_problem`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.make_decision_problem.html#srdkit.datasets.make_decision_problem)([n_alternatives, ...]) | Alternatives on criteria driven by `n_groups` latent factors. |
| [`mallows`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.mallows.html#srdkit.datasets.mallows)(n, theta[, size, center, random_state]) | Rankings from the Mallows model $P(\pi)\propto e^{-\theta d_K(\pi,\pi_0)}$ (repeated insertion model). |

## Constants

| [`LEIDEN_GROUPS`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.LEIDEN_GROUPS.html#srdkit.datasets.LEIDEN_GROUPS) |  |
|---|---|
| [`SECTORS`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.SECTORS.html#srdkit.datasets.SECTORS) |  |
