> Tournament tables and the power–weakness ratio (PWR, sPWR, threshold sequences). The power–weakness ratio goes back to Ramanujacharyulu (1964): in a tournament table mathbf T (entry T_ab = how much alternative a beats b) the…

Source: https://complexsystemsintelligence.github.io/srdkit/api/tournament.html

# Tournament tables

Tournament tables and the power–weakness ratio (PWR, sPWR, threshold sequences).

The power–weakness ratio goes back to Ramanujacharyulu (1964): in a tournament table $\mathbf T$ (entry $T_{ab}$ = how much alternative $a$ beats $b$) the dominant eigenvector $\mathbf l$ of $\mathbf T$ measures *power* and that of $\mathbf T^{\mathsf T}$, $\mathbf l^*$, *weakness*. Todeschini, Grisoni and Ballabio (2019) built a data-driven ranking method on it (DRAPE): the tournament table is obtained from the data matrix by pairwise comparisons over the criteria,

$$
\begin{split}T_{ab}=\sum_j w_j\,\delta_{ab,j},\qquad
\delta_{ab,j}=\begin{cases}1 & a \text{ better than } b \text{ in criterion } j\\
\tfrac12 & \text{equal}\\ 0 & \text{worse,}\end{cases}\end{split}
$$

and the alternatives are ranked by $\mathrm{PWR}_a=(\alpha+l_a)/(\alpha+l^*_a)$ with $\alpha=1/m$ (Consonni et al., 2026). The smoothed PWR (sPWR) of Consonni et al. (2026) replaces $\delta$ by the graded dominance $q_{ab,j}=\tfrac12[1+\omega_j(x_{ja}-x_{jb})/\Delta x_j]$ ($\omega_j=\pm1$ is the direction of criterion $j$, $\Delta x_j$ its range).

PWR needs no reference and no scaling, only the direction of every criterion, so it complements the reference-based SRD family (Héberger, 2026, uses DRAPE as the benchmark-agnostic member of his consensus framework). DRAPE itself returns a *sequence* of rankings; [`pwr_sequence()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.tournament.pwr_sequence.html#srdkit.tournament.pwr_sequence) produces a sequence in the same spirit by increasing an indifference threshold (differences below a fraction of the criterion’s range count as ties) and summarizes it by the first principal component, as DRAPE summarizes its rankings. The DRAPE thresholding schedule and its “retro”-regression are not reproduced here.

Orientation follows the rest of the package: rows are criteria (objects), columns are the alternatives (solutions) to be ranked.

Power-weakness ratio, smoothed PWR and threshold sequences.

## Functions

| [`tournament_table`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.tournament.tournament_table.html#srdkit.tournament.tournament_table)(X[, directions, weights, ...]) | Tournament table of the columns of `X`compared row by row. |
|---|---|
| [`pwr`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.tournament.pwr.html#srdkit.tournament.pwr)(X[, directions, weights, kind, ...]) | Power, weakness and power–weakness ratio of the alternatives (columns). |
| [`spwr`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.tournament.spwr.html#srdkit.tournament.spwr)(X[, directions, weights, alpha]) | Smoothed power–weakness ratio (Consonni et al., 2026); see [`pwr()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.tournament.pwr.html#srdkit.tournament.pwr). |
| [`pwr_sequence`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.tournament.pwr_sequence.html#srdkit.tournament.pwr_sequence)(X[, thresholds, directions, ...]) | A sequence of PWR rankings with growing indifference thresholds and its consensus. |
