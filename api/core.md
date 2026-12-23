> The sum of ranking differences (SRD). Let X∈mathbbR^n× m hold m solutions (methods, models, criteria, experts) evaluated on n objects, and let y be the reference.

Source: https://complexsystemsintelligence.github.io/srdkit/api/core.html

# The sum of ranking differences

The sum of ranking differences (SRD).

Let $\mathbf{X}\in\mathbb{R}^{n\times m}$ hold $m$ solutions (methods, models, criteria, experts) evaluated on $n$ objects, and let $\mathbf{y}$ be the reference. With $r_{ij}$ the rank of object $i$ in column $j$ and $q_i$ its rank in the reference,

$$
\mathrm{SRD}_j = \sum_{i=1}^{n} \lvert r_{ij} - q_i \rvert ,
$$

the city-block ($L_1$) distance of the rank vectors (Héberger, 2010). Without ties it is Spearman’s footrule; the maximum, attained by the reversed ranking, is $\lfloor n^2/2\rfloor$ ($n^2/2$ for even and $(n^2-1)/2$ for odd $n$), so that the scaled value $\mathrm{SRD}_j/\lfloor n^2/2\rfloor$ lies in $[0,1]$ and is usually reported in percent (SRD%). In the literature it is often called the *normalized* SRD; the attribute names of srdkit keep that word. Without ties SRD is always even, so the scaled values form a lattice with step $2/\lfloor n^2/2\rfloor$, which differs for even and odd $n$. The smaller the SRD, the closer the solution to the reference.

[`srd()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.srd.html#srdkit.core.srd) computes the values together with everything that later steps need (ranks, signed rank differences, the reference); [`pairwise_srd()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.pairwise_srd.html#srdkit.core.pairwise_srd) takes every solution in turn as the reference; [`SRD`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.SRD.html#srdkit.core.SRD) wraps the computation in a scikit-learn-like estimator.

srd, the SRDResult object, pairwise SRD and the scikit-learn style estimator.

## Classes

| [`SRDResult`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.SRDResult.html#srdkit.core.SRDResult)(srd, srd_max, n, ranks, reference, ...) | Outcome of an SRD computation. |
|---|---|
| [`SRD`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.SRD.html#srdkit.core.SRD)([reference, ties, normalization, ...]) | Scikit-learn-style estimator for the sum of ranking differences. |

## Functions

| [`attainable_max`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.attainable_max.html#srdkit.core.attainable_max)(r, q) | Largest footrule distance between rearrangements of the tie patterns of `r`and `q`. |
|---|---|
| [`srd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.srd.html#srdkit.core.srd)(X[, reference, ties, normalization, ...]) | Sum of ranking differences of every column of `X` from a reference. |
| [`pairwise_srd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.pairwise_srd.html#srdkit.core.pairwise_srd)(X, *[, ties, normalize, ...]) | SRD of every pair of columns, each column taken in turn as the reference. |
