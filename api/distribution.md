> Null distributions of SRD: exact, Monte Carlo and normal. The first validation step of SRD, the comparison of ranks with random numbers (CRRN;

Source: https://complexsystemsintelligence.github.io/srdkit/api/distribution.html

# Null distributions

Null distributions of SRD: exact, Monte Carlo and normal.

The first validation step of SRD, the *comparison of ranks with random numbers* (CRRN; Héberger and Kollár-Hunek, 2011), asks whether a solution is closer to the reference than a random ranking would be. Its null distribution is that of

$$
D = \sum_{i=1}^{n} \lvert x_{\pi(i)} - y_i \rvert ,
$$

where $\mathbf{y}$ are the reference ranks, $\mathbf{x}$ the (multi)set of ranks of the solution and $\pi$ a uniformly random permutation.

## Exact distribution for any tie pattern

Héberger and Kollár-Hunek enumerated all permutations up to $n=13$ and used a normal approximation above; the rSRD package simulates the distribution. Here the distribution is computed *exactly* and in polynomial time for arbitrary tie patterns of both vectors by a transfer-matrix (sweep) dynamic programme:

- write every rank as an integer in half units (mid-ranks of ties become integers) and sweep a cut point $t$ from left to right;

- $\sum_i |x_{\pi(i)}-y_i| = \int N(t)\,dt$, where $N(t)$ is the number of pairs straddling the cut, i.e. $u+v$ with $u$ the solution slots left of $t$ whose partner lies to the right and $v$ the reference positions left of $t$ whose partner lies to the right;

- $u - v$ equals the known difference of the numbers of solution and reference values left of $t$, so $u$ alone is the state;

- a block of $m$ solution values closes $a$ open reference positions in $\binom{m}{a} v^{\underline{a}}$ ways and leaves $m-a$ open; a block of reference values is handled symmetrically.

The programme runs in $O(n^2 \cdot n^2)$ time at worst and reproduces, without ties, the classical result that Spearman’s footrule takes the values $0,2,\dots,2\lfloor n^2/4\rfloor$ (OEIS A062869; Guay-Paquet and Petersen, 2014). With `exact=True` it returns integer counts that sum to $n!$.

## Exact moments for any tie pattern

By Hoeffding’s combinatorial central limit theorem (Hoeffding, 1951), with $c_{ik}=|x_k-y_i|$ and $d_{ik}$ its doubly centred version, $\mathbb{E}D = \frac1n\sum_{i,k}c_{ik}$ and $\mathrm{Var}\,D = \frac{1}{n-1}\sum_{i,k}d_{ik}^2$; without ties these are $(n^2-1)/3$ and $(n+1)(2n^2+7)/45$ (Diaconis and Graham, 1977).

Exact null distributions for any ties, exact moments, Monte Carlo and normal approximations.

## Classes

| [`SRDDistribution`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.SRDDistribution.html#srdkit.distribution.SRDDistribution)(values, probs, n, scale[, ...]) | A discrete null distribution of SRD (or of another rank distance). |
|---|---|
| [`NormalSRD`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.NormalSRD.html#srdkit.distribution.NormalSRD)(values, probs, n, scale[, kind, ...]) | Normal approximation with exact first two moments (continuous). |
| [`Ranks`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.Ranks.html#srdkit.distribution.Ranks)(a) | Rank vector whose values enter the null distribution as they stand. |

## Functions

| [`footrule_null_exact`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.footrule_null_exact.html#srdkit.distribution.footrule_null_exact)([x, y, n, exact]) | Exact null distribution of $\sum_i \|x_{\pi(i)}-y_i\|$for any tie patterns. |
|---|---|
| [`footrule_null_enumerate`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.footrule_null_enumerate.html#srdkit.distribution.footrule_null_enumerate)([x, y, n]) | Brute-force enumeration of all `n!` arrangements (reference implementation, `n<=10`). |
| [`footrule_null_moments`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.footrule_null_moments.html#srdkit.distribution.footrule_null_moments)([x, y, n]) | Exact mean and variance of the null distribution (Hoeffding, 1951), any ties. |
| [`footrule_null_normal`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.footrule_null_normal.html#srdkit.distribution.footrule_null_normal)([x, y, n]) | Normal approximation with exact moments for the given tie patterns. |
| [`random_ranking_with_ties`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.random_ranking_with_ties.html#srdkit.distribution.random_ranking_with_ties)(n[, ...]) | A random ranking of `n` objects in which adjacent positions are tied with the given probability. |
| [`footrule_null_monte_carlo`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.footrule_null_monte_carlo.html#srdkit.distribution.footrule_null_monte_carlo)([x, y, n, n_sim, ...]) | Monte Carlo null distribution with the options of the rSRD package. |
| [`kendall_null_exact`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.kendall_null_exact.html#srdkit.distribution.kendall_null_exact)(n) | Exact distribution of the number of discordant pairs (Mahonian numbers). |
| [`cayley_null_exact`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.cayley_null_exact.html#srdkit.distribution.cayley_null_exact)(n) | Exact distribution of the Cayley distance `n-#cycles` (Stirling numbers of the first kind). |
| [`hamming_null_exact`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.hamming_null_exact.html#srdkit.distribution.hamming_null_exact)(n) | Exact distribution of the Hamming distance `n-#fixedpoints` (rencontres numbers). |
| [`distance_null_monte_carlo`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.distance_null_monte_carlo.html#srdkit.distribution.distance_null_monte_carlo)(distance, r, q[, ...]) | Permutation null distribution of any rank distance (keeps both tie patterns). |
| [`null_distribution`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.null_distribution.html#srdkit.distribution.null_distribution)([x, y, n, method, ...]) | Null distribution of SRD (or of another rank distance) for the given tie patterns. |
