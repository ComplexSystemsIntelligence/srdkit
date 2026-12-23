> Pair-correlation method (PCM) and its generalization (GPCM). PCM (Rajkó and Héberger, 2001) decides which of two predictors x_1, x_2 is more closely related to a response y without assuming a model.

Source: https://complexsystemsintelligence.github.io/srdkit/api/gpcm.html

# Pair-correlation method

Pair-correlation method (PCM) and its generalization (GPCM).

PCM (Rajkó and Héberger, 2001) decides which of two predictors $x_1$, $x_2$ is more closely related to a response $y$ without assuming a model. For every pair of objects with $y_i\ne y_j$ the change of each predictor either agrees with the change of $y$ (+) or disagrees (−); the four outcomes are counted in a $2\times2$ table,

|  |  |  |
|---|---|---|
| x1 + | A | B |
| x1 − | C | D |

and $x_1$ is superior when $B$ exceeds $C$ significantly. The generalization (GPCM; Héberger and Rajkó, 2002) compares all predictors pairwise; each comparison yields a winner, a loser or no decision, and the predictors are ranked by (i) the number of wins, (ii) wins minus losses or (iii) probability- weighted wins minus losses. With the gold standard as $y$, GPCM is an MCDM tool parallel to SRD (Andrić et al., 2015; Héberger, 2026).

Decisions use the conditional exact test of $B$ against $B+C$ (the exact McNemar test, default; `"ce"`), Fisher’s exact test of the whole table, or Williams’ $t$ test of two dependent correlations with $y$ (Williams, 1959, in the form given by Steiger, 1980),

$$
t = (r_{1y}-r_{2y})\sqrt{\frac{(n-1)(1+r_{12})}
    {2\frac{n-1}{n-3}\lvert\mathbf R\rvert+\bar r^{2}(1-r_{12})^{3}}},
\qquad \nu=n-3,
$$

with $\lvert\mathbf R\rvert=1-r_{1y}^2-r_{2y}^2-r_{12}^2+2r_{1y}r_{2y}r_{12}$ and $\bar r=(r_{1y}+r_{2y})/2$. The probability-weighted rankings with the two tests are the CEpW and WtpW orderings used by Héberger (2026) in the consensus framework of [`srdkit.framework`](https://complexsystemsintelligence.github.io/srdkit/api/framework.html#module-srdkit.framework). Pairs tied in a predictor are not counted in the contingency table.

PCM, GPCM, conditional exact and Williams’ tests.

## Functions

| [`pcm_table`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.gpcm.pcm_table.html#srdkit.gpcm.pcm_table)(x1, x2, y) | The PCM contingency counts A, B, C, D of two predictors against `y`. |
|---|---|
| [`williams_t`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.gpcm.williams_t.html#srdkit.gpcm.williams_t)(x1, x2, y) | Williams' t test of $r(x_1,y)=r(x_2,y)$ for dependent correlations (Steiger, 1980, Eq. |
| [`pcm_test`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.gpcm.pcm_test.html#srdkit.gpcm.pcm_test)(x1, x2, y[, test]) | PCM decision between two predictors. |
| [`gpcm`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.gpcm.gpcm.html#srdkit.gpcm.gpcm)(X, y[, test, alpha]) | Generalized pair-correlation method: pairwise decisions and three rankings. |
