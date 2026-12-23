# 3 Validation

> An SRD value is informative only if it differs from the values of random rankings, and two SRD values differ only if the difference survives perturbations of the data. This chapter treats both questions.

Source: https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html

## Chapter 3
Validation

An SRD value is informative only if it differs from the values of random rankings, and two SRD values differ only if the difference survives perturbations of the data. This chapter treats both questions. It derives the exact null distribution of SRD for any number of objects and any pattern of ties, gives its exact moments, and builds the randomization test (CRRN) on it. It then turns to cross-validation, the paired tests that compare solutions, the Friedman test and the letter display, the analysis of variance of cross-validated SRD values, and the power of the randomization test, and it ends with a worked example from the rSRD package: which game statistics order football teams like the league table.

### 3.1 Comparison of ranks with random numbers

Let D denote the SRD of a random ranking: the ranks of the solution are assigned to the objects by a uniformly random permutation π,

| D=∑i=1n\|xπ(i)−qi\|, | (3.1) |
|---|---|

where x1≤⋯≤xn is the multiset of the solution’s ranks (mid-ranks if it has ties) and qi the reference ranks. The null hypothesis of the comparison of ranks with random numbers (CRRN) [[15](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2011:crrn)] is that the observed SRD is a value of D. Héberger and Kollár-Hunek display the distribution on the SRD plot together with its 5%, 50% and 95% points: solutions below the 5% point rank the objects significantly similarly to the reference, solutions between the 5% and the 95% points cannot be told from a random ranking, solutions above the 95% point rank them significantly reversely. In the SRD literature the two limits are called XX1 and XX19, the first and the nineteenth vigintile (icosaile) of the distribution; the names are used only by SRD, and we prefer the usual 5% and 95% percentiles.

srdkit decides with exact tail probabilities: plower=P(D≤SRD) and pupper=P(D≥SRD); the verdict is “similar” if plower≤α, “reversed” if pupper≤α and “random” otherwise. The distribution is discrete (section [2.4](https://complexsystemsintelligence.github.io/srdkit/book/02-foundations.html#x4-210002.4)), so the 5% point is in general not an attainable value: it lies between two neighbouring attainable values, the outer one with P(D≤d)≤5%, certainly significant, and the inner one with P(D≤d)>5%, certainly not; the 95% point is bracketed in the same way with P(D≥d). A single line at the 5% point is not well defined; the midpoint of the two attainable values is its best estimate. The SRD plots of srdkit therefore draw each limit as a pair of dashed lines at the two attainable values and put the label at their midpoint (SRDDistribution.brackets and percentiles). A solution is called similar exactly when its value is at or below the outer 5% line. The attainable error levels are discrete as well, especially for small n; the exact p-values make this visible instead of hiding it behind an approximation.

```
res = sk.srd(X, reference=truth)
val = sk.crrn(res)
print(val)

```

### 3.2 The exact null distribution

Without ties, D is the footrule distance of a random permutation from the identity. Its distribution was obtained by enumeration of the n! permutations up to n=13, and for larger n the original CRRN used a normal approximation [[15](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2011:crrn)]; the number of permutations with total displacement 2k is tabulated in OEIS A062869 [[41](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@oeis:a062869)], and Guay-Paquet and Petersen [[42](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@guaypaquet:2014:displacement)] derived its generating function. With ties the problem has been treated by simulation: the rSRD package offers six tie options for a Monte Carlo distribution of a million draws [[14](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2026:rsrd)]. We now give an exact algorithm for arbitrary tie patterns of both vectors (new).

The sweep. Write all ranks in half units, so that mid-ranks become integers, and sweep a cut point t along the rank axis. Every term |xπ(i)−qi| is the length of an interval, and the sum of the lengths equals the integral over t of the number N(t) of intervals that contain t:

| D=∫ N(t)dt. | (3.2) |
|---|---|

Between two consecutive rank values N(t) is constant. It counts the pairs (xπ(i),qi) that straddle the cut: u(t) solution values left of t whose partner lies to the right, plus v(t) reference values left of t whose partner lies to the right (fig. [3.1]). Let A(t) and B(t) be the numbers of solution and reference values left of t; the pairs with both members to the left are A−u=B−v, hence

| v(t)=u(t)−(A(t)−B(t)): |
|---|

u alone is the state of the sweep, and N(t)=2u(t)−A(t)+B(t).

![Figure 3.1](https://complexsystemsintelligence.github.io/srdkit/book/main_web3x.svg)

Figure 3.1.The sweep behind the exact null distribution. Every object is a segment between its reference rank and its rank in a (random) arrangement of the solution’s values; SRD is the integral of the number of segments crossing a moving cut. The numberuof open solution values determines the numbervof open reference values, souis the only state of the dynamic programme.

Transitions. Let the next rank value carry mx solution values and my reference values (more than one if tied). Each new solution value either closes one of the v open reference values or stays open; choosing which a of the mx values close and to which open reference values they are matched can be done in

| (mxa)va̲=(mxa)v(v−1)⋯(v−a+1) |
|---|

ways, after which u←u+mx−a. The reference values are handled symmetrically with (myb)ub̲ ways and u←u−b; processing the solution values before the reference values at equal ranks counts every matching exactly once. Between rank values the accumulated distance grows by the gap times N(t). A state is kept only if it can still be completed, i.e. the open values do not exceed the values still to come.

Proposition 3.1 (exact distribution, any ties). Let Pc(u,h) be the number of partial matchings of the values up to rank value c with u open solution values and accumulated half-unit distance h. Starting from P(0,0)=1 and applying the transitions above to every rank value, Pend(0,h) is the number of bijections between the solution’s value slots and the objects with ∑ ⁡i |xπ(i)−qi|=h∕2. The counts sum to n!, and the distribution of D is Pend(0,⋅)∕n!.

Sketch. A bijection is built by deciding, at every rank value, which of the new values close an open value of the other vector and which stay open; every bijection corresponds to exactly one sequence of such decisions (ties within a vector are distinguishable slots and objects), and the decisions determine u at every cut and hence the integrand of eq. ([3.2]). Counting the choices at each step gives the binomial and falling-factorial weights. □

![Algorithm](https://complexsystemsintelligence.github.io/srdkit/book/main_web4x.svg)

Algorithm [3.1] needs at most O(n) states, O(n2) distance values and O(n) rank values, i.e. O(n4) elementary operations in the worst case; the pruning of infeasible states makes it much faster in practice (about 0.01 s for n=50, 0.15 s for n=100 and 3 s for n=200 on a single core of an ordinary computer). With exact=True it runs in integer arithmetic and returns counts; the test suite checks them against brute-force enumeration for every tie pattern up to n=8 and against OEIS A062869 without ties.

```
d = sk.footrule_null_exact(n=6, exact=True)
print("values:", d.values.tolist())
print("counts:", d.counts, " sum =", sum(d.counts), "= 6! =", math.factorial(6))
e = sk.distribution.footrule_null_enumerate(n=6)
print("enumeration agrees:", d.counts == e.counts)

```

Table [3.1] lists, for n≤200 without ties, the attainable values that bracket the exact 5% and 95% points, the median, the mean and the standard deviation; it replaces the printed tables of the random-number distributions. The lattice step 2∕⌊n2∕2⌋ is the resolution of the scale: for n=9 the 5% point lies between 35% and 40%, for n=20 between 49% and 50%, for n=200 the two values agree to four decimals. Figure [3.2] shows how the distribution depends on the tie pattern of the reference: ties remove possible rank positions and narrow the distribution.

Table 3.1. Scaled SRD of random rankings without ties: lattice step, the attainable values on both sides of the exact 5% point (XX1) and of the 95% point (XX19) — outer: still significant at 5%, inner: no longer — median, mean and standard deviation. A dash: no attainable value is significant.

|  |  |  | 5% point (XX1) |  | 95% point (XX19) |  |  |
|---|---|---|---|---|---|---|---|
|  |  |  |
| n | ⌊n2∕2⌋ | step | outer | inner | Med | inner | outer | mean | s.d. |
| 3 | 4 | 0.5000 | — | 0.0000 | 0.5000 | 1.0000 | — | 0.6667 | 0.3727 |
| 4 | 8 | 0.2500 | 0.0000 | 0.2500 | 0.6250 | 1.0000 | — | 0.6250 | 0.2602 |
| 5 | 12 | 0.1667 | 0.1667 | 0.3333 | 0.5833 | 1.0000 | — | 0.6667 | 0.2297 |
| 6 | 18 | 0.1111 | 0.2222 | 0.3333 | 0.6111 | 0.8889 | 1.0000 | 0.6481 | 0.1948 |
| 7 | 24 | 0.0833 | 0.2500 | 0.3333 | 0.6250 | 0.9167 | 1.0000 | 0.6667 | 0.1800 |
| 8 | 32 | 0.0625 | 0.3125 | 0.3750 | 0.6562 | 0.9375 | 1.0000 | 0.6562 | 0.1624 |
| 9 | 40 | 0.0500 | 0.3500 | 0.4000 | 0.6250 | 0.9000 | 0.9500 | 0.6667 | 0.1532 |
| 10 | 50 | 0.0400 | 0.3600 | 0.4000 | 0.6600 | 0.8800 | 0.9200 | 0.6600 | 0.1423 |
| 11 | 60 | 0.0333 | 0.4000 | 0.4333 | 0.6500 | 0.9000 | 0.9333 | 0.6667 | 0.1358 |
| 12 | 72 | 0.0278 | 0.4167 | 0.4444 | 0.6528 | 0.8611 | 0.8889 | 0.6620 | 0.1282 |
| 13 | 84 | 0.0238 | 0.4286 | 0.4524 | 0.6548 | 0.8571 | 0.8810 | 0.6667 | 0.1233 |
| 14 | 98 | 0.0204 | 0.4490 | 0.4694 | 0.6633 | 0.8571 | 0.8776 | 0.6633 | 0.1177 |
| 15 | 112 | 0.0179 | 0.4643 | 0.4821 | 0.6518 | 0.8571 | 0.8750 | 0.6667 | 0.1138 |
| 16 | 128 | 0.0156 | 0.4688 | 0.4844 | 0.6641 | 0.8438 | 0.8594 | 0.6641 | 0.1094 |
| 17 | 144 | 0.0139 | 0.4722 | 0.4861 | 0.6597 | 0.8333 | 0.8472 | 0.6667 | 0.1062 |
| 18 | 162 | 0.0123 | 0.4815 | 0.4938 | 0.6605 | 0.8272 | 0.8395 | 0.6646 | 0.1027 |
| 19 | 180 | 0.0111 | 0.4889 | 0.5000 | 0.6611 | 0.8333 | 0.8444 | 0.6667 | 0.1000 |
| 20 | 200 | 0.0100 | 0.4900 | 0.5000 | 0.6650 | 0.8200 | 0.8300 | 0.6650 | 0.0970 |
| 25 | 312 | 0.0064 | 0.5128 | 0.5192 | 0.6635 | 0.8077 | 0.8141 | 0.6667 | 0.0864 |
| 30 | 450 | 0.0044 | 0.5289 | 0.5333 | 0.6644 | 0.7911 | 0.7956 | 0.6659 | 0.0784 |
| 40 | 800 | 0.0025 | 0.5500 | 0.5525 | 0.6663 | 0.7750 | 0.7775 | 0.6663 | 0.0676 |
| 50 | 1250 | 0.0016 | 0.5648 | 0.5664 | 0.6664 | 0.7648 | 0.7664 | 0.6664 | 0.0603 |
| 75 | 2812 | 0.0007 | 0.5846 | 0.5853 | 0.6668 | 0.7468 | 0.7475 | 0.6667 | 0.0490 |
| 100 | 5000 | 0.0004 | 0.5960 | 0.5964 | 0.6666 | 0.7356 | 0.7360 | 0.6666 | 0.0424 |
| 150 | 11250 | 0.0002 | 0.6092 | 0.6094 | 0.6668 | 0.7230 | 0.7232 | 0.6666 | 0.0345 |
| 200 | 20000 | 0.0001 | 0.6171 | 0.6172 | 0.6668 | 0.7155 | 0.7156 | 0.6666 | 0.0299 |

![Figure 3.2](https://complexsystemsintelligence.github.io/srdkit/book/figures/02_validation/plot_01_exact_distribution_2.png)

Figure 3.2. Exact cumulative null distributions of SRD for twelve objects when the reference is tied in blocks of 1, 2, 3 and 4 objects. The more ties, the fewer the distinct rank positions and the narrower the distribution; the 5% point moves accordingly.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/02_validation/plot_01_exact_distribution.ipynb)[Example `plot_01_exact_distribution.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_01_exact_distribution.html)

### 3.3 Exact moments and the normal approximation

For large n the shape of the distribution is close to normal, but it remains discrete: the normal curve is an approximation, not the distribution. Its exact moments follow from Hoeffding’s combinatorial central limit theorem [[43](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@hoeffding:1951:clt)], which treats statistics of the form ∑ ⁡ic(i,π(i)) for a random permutation π. With cik= |xk−qi| and its doubly centred version c~ik=cik−c¯i⋅−c¯⋅k+c¯⋅⋅,

| 𝔼D=1n∑i,kcik,Var⁡D=1n−1∑i,kc~ik2, | (3.3) |
|---|---|

for any tie pattern of both vectors (new for SRD). Without ties they reduce to (n2−1)∕3 and (n+1)(2n2+7)∕45 [[39](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@diaconis:1977:footrule)]. null_distribution(method="normal") uses these moments; method="auto" is exact up to 200 objects and normal above, where the lattice step is below 10−4. Figure [3.3] compares the exact distribution with the normal approximation for nine and ten objects: the approximation reproduces the centre but not the discreteness and the skewness, which matter in the tails used by the test. For n=9 the normal 5% point is 41.5%, outside the exact bracket of 35% and 40%, and for n=10 it is 42.6% against 36% and 40%: with few objects the approximation would call fewer solutions similar than the exact test.

```
for n in (9, 10):
    ex = sk.null_distribution(n=n, method="exact")
    nm = sk.null_distribution(n=n, method="normal")
    lo = ex.brackets()["lower"]
    print(f"n={n}: max={sk.srd_max(n)}, step={200 / sk.srd_max(n):.1f}%, mean={ex.mean / ex.scale:.4f}, "
          f"5% between {100 * lo[0]:.1f}% and {100 * lo[1]:.1f}% (normal: {100 * nm.ppf(0.05, True):.1f}%)")
mc = sk.null_distribution(n=9, method="monte-carlo", n_sim=50_000, random_state=0)
print("Monte Carlo, n=9: 5% point", round(mc.percentiles()["XX1"], 4))

```

![Figure 3.3](https://complexsystemsintelligence.github.io/srdkit/book/figures/02_validation/plot_01_exact_distribution_1.png)

Figure 3.3. Exact null distributions of SRD for nine (left) and ten (right) objects: probabilities of the attainable values, a lattice with step 5% forn=9and 4% for n=10, and the normal density with the exact moments, scaled to the lattice. Dashed lines: the two attainable values that bracket the 5% point.

Monte Carlo.footrule_null_monte_carlo reproduces the six options of rSRD [[14](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2026:rsrd)]: no ties with a fixed reference ("n") or with two random vectors ("r"), a fixed tie probability for both vectors ("t") or for the solution only ("p"), and the observed tie pattern of the solution ("d") or of both vectors ("f", the permutation null that algorithm [3.1] computes exactly). Monte Carlo remains useful for other distances and for weighted variants (chapter [4](https://complexsystemsintelligence.github.io/srdkit/book/04-the-srd-family.html#x6-420004)).

### 3.4 Cross-validation and paired tests

CRRN judges every solution separately. To compare two solutions, SRD values need uncertainties. Kollár-Hunek and Héberger [[2](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kollarhunek:2013:ties)] obtained them by cross-validation: the analysis is repeated on subsets of the objects, every solution gets a sample of SRD values, and Wilcoxon’s matched-pairs test decides whether two solutions differ. cross_validate implements the following schemes; an aggregated reference is recomputed on the retained rows of every fold, an external one is subset.

- "random": every fold leaves out ⌈n∕k⌉ randomly chosen rows; the folds may overlap, so that more than n folds are possible (the scheme of rSRD and of Sziklai et al. [[3](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2025:cv)]).
- "kfold" and "contiguous": a random partition, or contiguous blocks in the given order (stratified when the rows are sorted), each left out once [[4](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2019:anova)].
- "loo": leave-one-out; "bootstrap": resampling with replacement.
- "5x2": k random halvings with both halves kept, for the Dietterich and Alpaydin tests.

Tests. Let s1i and s2i be the scaled SRD values of two solutions in fold i and Δi=s1i−s2i. CVResult.test offers

- the Wilcoxon signed-rank test of the Δi [[2](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kollarhunek:2013:ties)];
- the Dietterich 5×2cvt-test [[44](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@dietterich:1998:tests)] as adapted to SRD by Sziklai et al. [[3](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2025:cv)]: with Δi, Δic the differences on the two halves of repetition i, Δ¯i=(Δi+Δic)∕2 and si2=(Δi−Δ¯i)2+(Δic−Δ¯i)2, the statistic Δ1∕k−1∑ ⁡isi2 follows approximately a t distribution with k degrees of freedom;
- the Alpaydin combined 5×2cvF-test [[45](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@alpaydin:1999:ftest)]: ∑ ⁡i(Δi2+(Δic)2)∕(2∑isi2), approximately F(2k,k);
- as additions, the sign test, an exact paired permutation test, and Nadeau and Bengio’s corrected resampled t-test [[46](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@nadeau:2003:inference)], Δ¯∕(1∕J+nout∕nin)sΔ2 with J folds, which corrects the variance for the overlap of the training sets.

By default the neighbours in the order of the medians are tested, as in rSRD; pairs="all" tests every pair, optionally with Holm or Bonferroni correction. Sziklai, Baranyi and Héberger [[3](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2025:cv)] evaluated the Wilcoxon, Dietterich and Alpaydin tests with 5 to 10 folds on artificial and real ranking problems: the Wilcoxon test with eight folds was the most effective overall although its type I error rate was poor in simulations, while the Dietterich and Alpaydin tests excelled in type I situations and performed poorly in type II ones; Alpaydin’s test with ten folds is their recommendation when false positives matter most. With k folds the smallest attainable two-sided Wilcoxon p-value is 2∕2k (0.0078 for eight folds), which limits multiple-comparison corrections.

```
cv = sk.cross_validate(X, reference=truth, scheme="random", n_folds=8, random_state=0)
print(cv.summary().round(3))
print(cv.test(test="wilcoxon"))
print("groups:", cv.groups().to_dict())
cv52 = sk.cross_validate(X, reference=truth, scheme="5x2", n_folds=5, random_state=0)
print(cv52.test(test="alpaydin")[["A", "B", "p", "mark"]])

```

![Figure 3.4](https://complexsystemsintelligence.github.io/srdkit/book/figures/02_validation/plot_02_crrn_and_cv_1.png)

Figure 3.4. Eight simulated methods of decreasing quality, one of them reversed. Left: SRD plot with the verdicts of CRRN. Right: box plots of the SRD values of eight random folds (whiskers: minimum and maximum; diamond: SRD on all objects) with the Wilcoxon tests of neighbouring methods (n.s., ., *, **, ***).

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/02_validation/plot_02_crrn_and_cv.ipynb)[Example `plot_02_crrn_and_cv.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_02_crrn_and_cv.html)

Friedman test, critical differences and letters. Comparing all solutions at once, the Friedman test of the fold-wise ranks of the solutions and the Nemenyi critical difference of their mean ranks [[47](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@demsar:2006:comparisons)] give a global picture (fig. [3.5]). CVResult.groups turns the pairwise decisions into a compact letter display by the insert-and-absorb algorithm of Piepho [[48](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@piepho:2004:letters)]: solutions sharing a letter are not significantly different.

![Figure 3.5](https://complexsystemsintelligence.github.io/srdkit/book/figures/02_validation/plot_02_crrn_and_cv_2.png)

Figure 3.5. Critical difference diagram of the eight methods of fig. [3.4]: mean ranks over the folds and the Nemenyi critical difference; methods joined by a bar are not significantly different.

### 3.5 SRD and analysis of variance

Cross-validated SRD values can be decomposed by analysis of variance [[4](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2019:anova), [18](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@racz:2015:qsar), [19](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@racz:2019:ml)]. In the design of Héberger and Kollár-Hunek [[4](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2019:anova)] the response is the SRD value of a fold and the factors are the way of cross-validation (contiguous blocks or random resampling), the number of folds (5, 7, 10) and the compared methods; main effects and interactions show whether the methods differ and whether the conclusion depends on the validation variant. In multi-level comparisons the solutions are combinations of factor levels — modelling method × performance metric, evaluation method × tissue × preprocessing — and the factors are split from the solution names (anova.split_factors). srd_anova fits a factorial linear model with effect coding and reports type II sums of squares, F tests and partial η2; anova.posthoc offers Tukey’s HSD, Bonferroni and Scheffé comparisons and anova.levene the Brown–Forsythe test of equal variances [[49](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@brown:1974:levene)].

```
X, truth = sk.datasets.make_method_comparison(24, noise=(0.2, 0.35, 0.5, 0.8, 1.2), random_state=5)
long = sk.anova.multilevel_cv(X, reference=truth.to_numpy(), schemes=("random", "contiguous"), folds=(5, 7, 10))
table = sk.srd_anova(long, factors=["solution", "cv_variant", "n_folds"], interactions=2)
print(table.round(4))
print(sk.anova.posthoc(long, "solution").round(4))

```

![Figure 3.6](https://complexsystemsintelligence.github.io/srdkit/book/figures/02_validation/plot_03_anova_1.png)

Figure 3.6. Means and 95% confidence intervals of cross-validated SRD values of five simulated methods for 5, 7 and 10 folds (pooled over random and contiguous folds). The methods differ strongly; the number of folds changes the spread more than the means.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/02_validation/plot_03_anova.ipynb)[Example `plot_03_anova.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_03_anova.html)

### 3.6 Power of the randomization test

A “random” verdict means that the evidence is insufficient, not that the solution is useless: with few objects even a good solution may fail to reach the 5% point. power_analysis estimates the probability of a “similar” verdict when the solution and the reference are bivariate normal scores with correlation ρ, using the exact critical value for every n (new). Figure [3.7] shows that a correlation of 0.6 needs about 20 objects for 80% power and a correlation of 0.4 about 50; with seven objects only very strong agreement is recognised. diagnostics.required_n inverts the curves.

![Figure 3.7](https://complexsystemsintelligence.github.io/srdkit/book/figures/02_validation/plot_04_power_1.png)

Figure 3.7. Probability that CRRN finds a solution better than random, as a function of the number of objects, for bivariate normal scores with correlationρwith the reference (exact critical values, 1500 simulations per point).

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/02_validation/plot_04_power.ipynb)[Example `plot_04_power.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_04_power.html)

### 3.7 A worked example: game statistics and the league table

The rSRD package illustrates the procedure with the game statistics of the 18 Bundesliga teams in the 2020/21 season, compiled from whoscored.com [[14](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2026:rsrd)]: shots per game, red and yellow cards, possession, passing accuracy, dribbles, offsides and fouls per game, with the final number of points as the gold standard. datasets.load_bundesliga provides the table, and srdkit reproduces the published scaled SRD values to the third decimal.

```
X, pts = sk.datasets.load_bundesliga()
res = sk.srd(X, reference=pts)
val = res.validate()                    # exact null distribution for the tie pattern of the points
print(val.table.round(3))
lo, hi = val.distribution.brackets()["lower"], val.distribution.brackets()["upper"]
print(f"5% point between {lo[0]:.3f} and {lo[1]:.3f}, 95% point between {hi[0]:.3f} and {hi[1]:.3f}")

```

Possession (31.5%), shots (34.0%) and passing accuracy (39.5%) order the teams like the league table; dribbles, offsides and cards cannot be told from random rankings; fouls (88.9%) are reversed — the weaker teams commit more fouls (fig. [3.8]). Because the points have ties, the null distribution is computed exactly for their tie pattern: the 5% point lies between the attainable values 48.8% and 49.4%, the 95% point between 82.7% and 83.3%. rSRD reports 0.494 and 0.827 from a million random draws, the inner values of the two brackets. Cross-validation separates the three similar statistics only partly:

```
cv = sk.cross_validate(X, reference=pts, scheme="random", n_folds=8, random_state=0)
print(cv.test(test="wilcoxon")[["A", "B", "p", "mark"]])
cv52 = sk.cross_validate(X, reference=pts, scheme="5x2", n_folds=5, random_state=0)
print(cv52.test(test="alpaydin")[["A", "B", "p", "mark"]])

```

With eight random folds and Wilcoxon’s test possession and shots are not significantly different (p=0.055), shots and passes are; Alpaydin’s stricter 5×2 test separates none of the neighbouring pairs at the 5% level. The order of the statistics is clear, the distances between the closest ones are not — a typical result for 18 objects.

![Figure 3.8](https://complexsystemsintelligence.github.io/srdkit/book/figures/02_validation/plot_05_bundesliga_1.png)

Figure 3.8. Seven game statistics of the 18 Bundesliga teams (2020/21) against the final points. Left: SRD plot with the verdicts of CRRN; dashed pairs: the attainable values on both sides of the 5% and 95% points. Right: SRD values of eight random cross-validation folds with Wilcoxon tests of neighbouring statistics. Data: whoscored.com, as distributed with rSRD [[14](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2026:rsrd)].

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/02_validation/plot_05_bundesliga.ipynb)[Example `plot_05_bundesliga.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_05_bundesliga.html)

In a nutshell: Validation

The null distribution of SRD is computed exactly for any n and any ties by a sweep with one state, the number of open values; exact moments give a tie-aware normal approximation. CRRN uses exact tail probabilities to call a solution similar, random or reversed. Cross-validation (random, k-fold, contiguous, leave-one-out, bootstrap, 5×2) gives SRD values uncertainties; Wilcoxon’s test with eight folds is the best overall choice, Alpaydin’s test the safest against false positives. When many solutions are compared at once, the Friedman test checks whether they differ at all, the critical-difference diagram and the letter display show which groups of them cannot be separated, and the analysis of variance of cross-validated SRD values tells how much of the variation is due to the solutions and how much to the design of the study (the validation variant, the number of folds or other factors). Power curves tell how many objects a comparison needs. The SRD scale is discrete, and the 5% and 95% points lie between two attainable values; the normal curve is only an approximation of the null distribution.
