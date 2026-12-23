# 4 The SRD family

> SRD makes three choices: it transforms the data into ranks (mid-ranks for ties), it measures the disagreement with the reference by the sum of absolute rank differences — the city-block distance of the rank vectors, which is…

Source: https://complexsystemsintelligence.github.io/srdkit/book/04-the-srd-family.html

## Chapter 4
The SRD family

SRD makes three choices: it transforms the data into ranks (mid-ranks for ties), it measures the disagreement with the reference by the sum of absolute rank differences — the city-block distance of the rank vectors, which is Spearman’s footrule when there are no ties — and it treats every object and every rank position equally. Changing any of these choices gives a relative of SRD. This chapter goes through the family: other distances between rankings, weighted and top-k versions, soft ranks for noisy data, the value-based DnE and DnM that leave the ranks altogether, and the utility-based uSRD that makes the transformation and the reference explicit decisions. For every member the question is the same: what does it gain, what does it give up, and how is it validated?

### 4.1 Other distances between rankings

The footrule is one of several classical distances between permutations [[39](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@diaconis:1977:footrule), [50](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@mallows:1957:ranking)]. With r the ranks of a solution and q those of the reference,

- the footrule ∑ ⁡i |ri−qi| (SRD) weighs a displacement by its size;
- the Spearman distance ∑ ⁡i(ri−qi)2 penalizes large displacements more, and its square root, the Euclidean distance of the rank vectors, is a metric;
- the Kendall distance counts the discordant pairs, the inversion number of the relative permutation [[27](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@koziol:2013:inversion)]; a pair tied in exactly one of the rankings counts one half (Kemeny’s convention [[37](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kemeny:1959:mathematics)]);
- the Cayley distance is the least number of transpositions that turns one ranking into the other, n minus the number of cycles of the relative permutation;
- the Ulam distance is n minus the length of the longest increasing subsequence, the number of objects that have to be moved;
- the Hamming distance counts the misplaced objects, and the Chebyshev distance is the largest displacement.

All of them are available in srd(..., distance=...), in pairwise_srd and in crrn; distances.distance_max gives the maxima used for scaling. The distances respond to different kinds of error. In the example below one ranking has six local errors (neighbours swapped), the other a single global one (the first object moved to the end); the footrule and Kendall’s distance see them as comparable, Cayley and Hamming find the local errors much worse, Ulam the global one.

```
import numpy as np  # noqa: E402
import pandas as pd

import srdkit as sk
from srdkit import viz

n = 12
ref = np.arange(1, n + 1, dtype=float)
local = ref.copy()
for i in range(0, n - 1, 2):
    local[[i, i + 1]] = local[[i + 1, i]]
far = np.r_[ref[1:], ref[0]]               # the first object moved to the end
for name in ("footrule", "kendall", "spearman", "cayley", "ulam", "hamming"):
    f, _ = sk.distances.get_distance(name)
    m = sk.distances.distance_max(name, n)
    print(f"{name:9s} local {f(local, ref) / m:.3f}   far {f(far, ref) / m:.3f}")

```

Distances from correlation coefficients. A rank correlation coefficient c (ρ or τ) can be turned into a distance in several ways, and the choices are not equivalent [[40](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@berry:1997:footrule)]. The coefficients lie in [−1,1]; rescaled to [0,1] as (c+1)∕2, one minus the rescaled value is (1−c)∕2, and 1−c, 1− |c| and 1−c2 are also in use. Table [4.1] lists their properties. Without ties 1−ρ=6∑ ⁡idi2∕(n(n2−1)) is proportional to the squared Euclidean distance of the rank vectors, and a squared Euclidean distance violates the triangle inequality; only (1−ρ)∕2 is a metric. (1−τ)∕2 is the number of discordant pairs divided by n(n−1)∕2, the scaled Kendall distance, a metric for permutations; with ties the τb version loses the triangle inequality, while Kemeny’s half-counting distance keeps it. 1− |c| and 1−c2 measure the strength of association regardless of its sign: they give distance zero to a ranking and its reverse and are not metrics. distances.correlation_distance implements all variants, and distances.check_metric verifies the statements by brute force over all permutations (n=5) and all weak orders (n=4):

```
cd = sk.distances.correlation_distance
candidates = {"SRD (footrule)": "footrule", "sum d^2 (Spearman)": "spearman", "(1-rho)/2": cd("spearman", "half"),
              "sqrt((1-rho)/2)": cd("spearman", "sqrt"), "1-|rho|": cd("spearman", "abs"),
              "(1-tau)/2": cd("kendall", "half"), "Kemeny (Kendall)": "kendall", "1-tau^2": cd("kendall", "square")}
rows = 
for label, dist in candidates.items():
    a = sk.distances.check_metric(dist, n=5)
    b = sk.distances.check_metric(dist, n=4, ties=True)
    rows.append({"distance": label, "metric (no ties)": a["metric"], "triangle viol.": a["triangle_violations"],
                 "zero pairs": a["zero_pairs"], "metric (ties)": b["metric"]})
print(pd.DataFrame(rows).set_index("distance"))

```

Table 4.1. Distances derived from rank correlation coefficients. “Metric”: non-negative, symmetric, zero only for identical rankings, triangle inequality; checked by check_metricfor all permutations of five and all weak orders of four objects. “Triangle”: the triangle inequality is violated; “reverse”: a ranking and its reverse are at distance zero.

| distance | range | without ties | with ties |
|---|---|---|---|
| SRD,∑ ⁡i \|di\| | [0,⌊n2∕2⌋] | metric | metric |
| ∑ ⁡idi2;1−ρ;(1−ρ)∕2 | [0,1]for (1−ρ)∕2 | triangle | triangle |
| ∑ ⁡idi2;(1−ρ)∕2 | [0,1]for the latter | metric | metric |
| (1−τ)∕2 | [0,1] | metric | triangle (τb) |
| Kemeny distance | [0,n(n−1)∕2] | metric | metric |
| 1− \|ρ\|;1−ρ2 | [0,1] | reverse, triangle | reverse, triangle |
| 1− \|τ\|;1−τ2 | [0,1] | reverse | reverse, triangle |

Diaconis and Graham proved that the footrule D and the Kendall distance I satisfy I≤D≤2I [[39](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@diaconis:1977:footrule)], which explains why SRD and Kendall’s τ usually agree [[16](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2012:qsrr), [17](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sipos:2018:cayley)]; fig. [4.1] shows the two pairwise matrices of a method comparison side by side. Sipos et al. proposed a convex combination of the Cayley distance and the footrule to capture both kinds of error [[17](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sipos:2018:cayley)] (distances.cayley_footrule).

![Figure 4.1](https://complexsystemsintelligence.github.io/srdkit/book/figures/03_family/plot_01_rank_distances_1.png)

Figure 4.1. Pairwise footrule (SRD) and Kendall distances of four simulated methods and the true ranking (16 objects). The two matrices are nearly proportional, as the Diaconis–Graham inequality suggests.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/03_family/plot_01_rank_distances.ipynb)[Example `plot_01_rank_distances.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_01_rank_distances.html)

Exact null distributions. The randomization test needs the distribution of each distance for random rankings. Without ties they are classical: the Kendall distance follows the Mahonian numbers (inversions of permutations), the Cayley distance the unsigned Stirling numbers of the first kind (permutations with a given number of cycles), the Hamming distance the rencontres numbers (permutations with a given number of fixed points). distribution.kendall_null_exact, cayley_null_exact and hamming_null_exact compute them in integer arithmetic for any n; the Spearman and Ulam distances and all tied cases use permutations (distance_null_monte_carlo). The footrule with ties has its own exact algorithm (section [3.2](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-310003.2)).

### 4.2 Weighted and top-k SRD

SRD treats every rank position alike. Many problems are top-heavy: in virtual screening, in draft rankings or in the selection of the best few models, an error among the first positions costs more than one at the end. Kumar and Vassilvitskii [[51](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kumar:2010:generalized)] generalized the footrule with position weights δl and object weights wi: a displacement of object i from position a to position b costs

| wi\|P(a)−P(b)\|,P(a)=∑l≤aδl, | (4.1) |
|---|---|

and mid-ranks are interpolated linearly. weighted_srd offers uniform, linear, reciprocal and DCG position weights (the discount 1∕log ⁡2(l+1) of discounted cumulative gain) and arbitrary object weights; with unit weights it is SRD. The scaling is new: instead of an approximate bound the weighted distance is divided by its largest attainable value, which is a maximum-cost assignment of the solution’s values to the reference positions and is found exactly by the Hungarian algorithm [[36](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kuhn:1955:hungarian)]. The top-k footrule of Fagin, Kumar and Sivakumar [[52](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@fagin:2003:topk)] ignores everything below position k; objects outside the top k of one list are placed at a common location ℓ (by default k+1).

```
truth = np.arange(1, 21, dtype=float)
top_err = truth.copy()
top_err[[0, 3]] = top_err[[3, 0]]
top_err[[1, 4]] = top_err[[4, 1]]
bottom_err = truth.copy()
bottom_err[[19, 16]] = bottom_err[[16, 19]]
bottom_err[[18, 15]] = bottom_err[[15, 18]]
X = pd.DataFrame({"errors at top": top_err, "errors at bottom": bottom_err})
print("classical SRD:", sk.srd(X, reference=truth).srd.tolist())
w = sk.weighted_srd(X, reference=truth, position="dcg", top="low")
print("DCG-weighted SRD (normalized):", w.normalized.round(4).tolist())
print("top-5 footrule:", sk.topk_srd(X, 5, reference=truth, top="low").srd.tolist())

```

The two simulated methods of the example have the same SRD; the DCG weights and the top-5 footrule separate the method that errs at the top from the one that errs at the bottom. Weights are a modelling decision, and Sziklai et al. [[14](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2026:rsrd)] warn that they bring subjectivity into the comparison and reduce the power of the randomization test; the permutation null of weighted_srd(...).validate() accounts for the weights exactly but cannot restore the lost power.

![Figure 4.2](https://complexsystemsintelligence.github.io/srdkit/book/figures/03_family/plot_02_weighted_and_topk_1.png)

Figure 4.2. Position weights of the weighted footrule for 20 positions: uniform (SRD), linear, DCG and reciprocal.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/03_family/plot_02_weighted_and_topk.ipynb)[Example `plot_02_weighted_and_topk.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_02_weighted_and_topk.html)

### 4.3 Soft ranks

Ranks jump. Two solutions whose values differ by less than the measurement error still get different ranks, and a tiny perturbation can swap them. If every value xi carries an independent Gaussian error with standard deviation σ, the expected rank is

| 𝔼ri=1+∑k≠iΦ(xi−xkσ2), | (4.2) |
|---|---|

where Φ is the standard normal distribution function: Φ((xi−xk)∕(σ2)) is the probability that the noisy value of object i exceeds that of object k, because xi−xk then has standard deviation σ2. The kernel follows from the Gaussian error model; a logistic kernel, as used in differentiable sorting, would correspond to logistic errors and gives nearly the same soft ranks. The soft rank interpolates smoothly between the ordinary rank (σ→0) and the mid-rank of a complete tie (σ→∞), and SRD on soft ranks is a continuous function of the data (new). soft_rank_matrix computes eq. ([4.2]) with σ relative to the range of every column; srd(X, soft_sigma=...) and soft_srd use it. Soft SRD is useful for sensitivity studies and as a smooth objective; the null distribution is obtained by permutation.

### 4.4 Leaving the ranks: DnE and DnM

#### 4.4.1 Why leave the ranks

The rank transformation makes SRD robust, scale-free and indifferent to the direction of the variables, but it inevitably discards information [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)]. Two consequences matter in practice. First, SRD is conservative: with few objects it takes few distinct values, so several solutions often share the same SRD value and cannot be separated. Second, SRD needs a reference that can be ranked; a constant gold standard — for example the average of the row maxima of a table of accuracies — gives all objects the same reference rank, and every solution without ties gets the same SRD value.

Héberger [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)] therefore carried the SRD procedure over to the non-ranking environment, keeping its three ingredients: a fixed gold standard, pairwise comparison of each column with it, and the two validation steps (randomization test, and uncertainties from cross-validation followed by Wilcoxon tests or ANOVA).

#### 4.4.2 Definition

Let Tmin and Tmax be the smallest and the largest element of the input matrix extended by the reference column y, and let

| vi=max⁡(yi−Tmin,Tmax−yi) |
|---|

be the largest deviation from the reference that is possible in row i within this range. The sum of Euclidean distance differences and the sum of absolute Manhattan distance differences of column k are

| DnEk=∑i=1n(xki−yi)2∑i=1nvi2,DnMk=∑i=1n\|xki−yi\|∑i=1nvi, | (4.3) |
|---|---|

both between 0 and 1 [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)]. The columns are compared with the reference directly, so they must be on a common scale; tables of rank positions, scores, accuracies or other bounded performance measures qualify. Criteria of different units can be brought to a common scale row by row (value_srd(..., scaling="row-range") scales every row of the extended matrix together; the reference rules commute with this affine scaling). dne, dnm and the general Lp version value_srd(p=...) return the same SRDResult as srd.

#### 4.4.3 Randomization test

The permutations of the ranks have no counterpart for real values. Héberger fills the interval [Tmin,Tmax] with uniformly distributed random numbers: a random column is drawn many times, its DnE and DnM against the fixed reference are computed, and the empirical distribution takes the place of the exact SRD distribution [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)]. Half a million random columns make the error of the 5% limit negligible, and even a thousand suffice when the limit is read from the cumulative frequencies. The distributions are slightly distorted: over sixteen data sets the median of DnE was about 54% and that of DnM about 46%, against the 50% that a symmetric distribution would give, while the median of the exact SRD distribution was close to its asymptotic value of two thirds. Because only the 5% point is used for the decision, the distortion does not affect the test. value_crrn (and validate() of a value-based result) implements this test; as an addition, value_null(method="permutation") reassigns the column’s own values to the rows at random, which keeps their empirical distribution and is exact by enumeration for up to eight objects (fig. [4.4]).

The interpretation of the upper tail changes. For SRD a value above the 95% point (XX19) means a reversed ranking. For DnE and DnM it means a column that lies unusually far from the reference — a rare, outlying column — because the measures do not know the direction of the deviation [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)].

```
s = sk.srd(X, reference="mean")
e = sk.dne(X, reference="mean")
m = sk.dnm(X, reference="mean")
print(pd.DataFrame({"SRD%": s.percent, "DnE%": e.percent, "DnM%": m.percent}).round(1))
ve = sk.value_crrn(e, n_sim=100_000, random_state=0)
print(ve.table.round(4))

```

![Figure 4.3](https://complexsystemsintelligence.github.io/srdkit/book/figures/03_family/plot_03_dne_dnm_1.png)

Figure 4.3. SRD (left) and DnE (right) of nine simulated MCDM methods ranking five alternatives, reference: row average. The bars are the scaled values in percent; the curve is the cumulative null distribution with the XX1, Med and XX19 lines. DnE spreads the methods out where SRD produces ties.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/03_family/plot_03_dne_dnm.ipynb)[Example `plot_03_dne_dnm.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_03_dne_dnm.html)

![Figure 4.4](https://complexsystemsintelligence.github.io/srdkit/book/figures/03_family/plot_03_dne_dnm_2.png)

Figure 4.4. Cumulative null distributions of DnM for the data of fig. [4.3]: uniform filling of[Tmin,Tmax](Héberger’s randomization test) and the exact permutation distribution of one column’s values (new).

#### 4.4.4 What DnE and DnM gain, and what they cost

Figure [4.5] shows the gain on a simulated table of eleven performance measures of seven learning algorithms with the row maximum as the gold standard. SRD produces only four distinct values; DnE and DnM separate all eleven measures. In Héberger’s three case studies the two new measures gave the same ordering as each other but a different and finer one than SRD, and different groupings [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)].

```
s = sk.srd(X, reference="max")
e = sk.dne(X, reference="max")
m = sk.dnm(X, reference="max")
table = pd.DataFrame({"SRD%": s.percent, "DnE%": e.percent, "DnM%": m.percent}).round(1)
print(table.sort_values("SRD%"))
print("distinct values:", {k: table[k].nunique() for k in table})

```

![Figure 4.5](https://complexsystemsintelligence.github.io/srdkit/book/figures/03_family/plot_04_beyond_ranks_1.png)

Figure 4.5. Eleven simulated performance measures of seven learning algorithms against the row maximum: SRD (left) gives four distinct values, DnE (middle) and DnM (right) separate all measures.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/03_family/plot_04_beyond_ranks.ipynb)[Example `plot_04_beyond_ranks.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_04_beyond_ranks.html)

The constant benchmark and a single outlier show the two sides of leaving the ranks (fig. [4.6]). Against the average of the row maxima every SRD value is the same, while DnE still orders the measures. When one entry of the table is multiplied by a hundred, the SRD ordering of the other measures largely survives, but the DnE values collapse into a band less than a percent of their former spread: the outlier dominates the Euclidean distance, as Héberger observed, and DnM, although based on a robust distance, is affected as well [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)].

```
const = np.full(X.shape[0], X.max(axis=1).mean())
s_c, e_c = sk.srd(X, reference=const), sk.dne(X, reference=const)
print("SRD with constant benchmark:", s_c.srd.unique())
print(e_c.percent.sort_values().round(1).head())
Xo = X.copy()
Xo.loc["bst", "rms"] *= 100
others = [c for c in X.columns if c != "rms"]
robust = {}
for name, f in (("SRD", sk.srd), ("DnE", sk.dne), ("DnM", sk.dnm)):
    before, after = f(X, "max").percent[others], f(Xo, "max").percent[others]
    robust[name] = {"Kendall tau": before.corr(after, method="kendall"),
                    "spread ratio": np.ptp(after) / np.ptp(before)}
robust = pd.DataFrame(robust).T
print(robust.round(3))

```

![Figure 4.6](https://complexsystemsintelligence.github.io/srdkit/book/figures/03_family/plot_04_beyond_ranks_2.png)

Figure 4.6. Left: SRD against a constant benchmark (the average of the row maxima) is the same for every measure. Middle: DnE still orders the measures. Right: one entry multiplied by 100; Kendall’sτbetween the orderings of the ten unaffected measures before and after, and the ratio of their spreads after and before.

#### 4.4.5 Uncertainties and statistical comparison

Leaving out rows gives every column a sample of DnE or DnM values, exactly as for SRD; cross_validate(..., measure="dne") (or result.cross_validate() of a value-based result) accepts all schemes of section [3.4](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-360003.4). Héberger used leave-one-out folds followed by one-way ANOVA and post hoc tests [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)]. One caution: SRD, DnE and DnM live on different scales even after normalization, so their values cannot be pooled in one ANOVA.

```
cv = sk.cross_validate(X, reference="max", scheme="loo", measure="dne")
print(cv.summary()[["full", "median", "std"]].round(3).head())
long = cv.folds.melt(var_name="measure", value_name="srd")
print(sk.srd_anova(long, factors=["measure"]).round(4))

```

![Figure 4.7](https://complexsystemsintelligence.github.io/srdkit/book/figures/03_family/plot_04_beyond_ranks_3.png)

Figure 4.7. Leave-one-out DnE values of the eleven performance measures (box: quartiles, whiskers: range, diamond: DnE on all rows) with Wilcoxon tests of neighbours.

Table 4.2. SRD and its value-based relatives at a glance (after the comparisons in [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)], with the behaviour on the examples of this section).

|  | SRD | DnE | DnM |
|---|---|---|---|
| Data transformed to ranks | yes | no | no |
| Needs a common scale | no | yes | yes |
| Separates equal-SRD solutions | — | yes | yes |
| Works with a constant benchmark | no | yes | yes |
| Randomization test | exact | uniform fill | uniform fill |
| Above the 95% point means | reversed ranking | outlying column | outlying column |
| Robust to a single outlier | largely | no | partly |
| Cross-validation, Wilcoxon, ANOVA | yes | yes | yes |

Which one to use? There is no general rule [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)]: SRD is the conservative choice, DnE or DnM the discriminating one, and the two value-based measures usually agree with each other so that one of them suffices in a ranking task. If the three patterns agree, the conclusion can be trusted; if they disagree, the data deserve a closer look. The consensus framework of section [5.7](https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html#x7-670005.7) uses all three side by side.

### 4.5 Utility-based SRD

Every SRD analysis contains two decisions that are rarely made explicit: how the data are transformed before ranking, and how the reference is fused from the columns. Ipkovich, Héberger, Sebestyén and Abonyi [[6](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@ipkovich:2024:usrd)] recognised them as the single-attribute utility functions uj and the multi-attribute utility function of decision analysis [[53](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@keeney:1993:decisions)]. The utility-based SRD of indicator j is

| uSRDj=∑i=1n\|rank⁡(uj(xij))−rank⁡(ρi)\|, | (4.4) |
|---|---|

with the reference ρi aggregating the utilities of row i: additively, ρi=∑ ⁡jwjuj(xij); multiplicatively, 1+ωρi=∏ ⁡j(1+ωwjuj(xij)) with ω solving 1+ω=∏ ⁡j(1+ωwj) (mutual utility independence; ω=0 is the additive case); preferentially, ρi= max ⁡jwjuj(xij); or by the minimum or maximum. A strictly increasing utility leaves the ranks of its own indicator unchanged and acts only through the reference, whereas non-monotone utilities such as target-is-best desirabilities change the ranks themselves (utility.is_rank_preserving). srdkit.utility provides the transformation catalogue of the paper (min–max and p-norm scaling, compare with leader, level and Pareto scaling, standardization, unit length, rank normalization, logarithm, Box–Cox, Yeo–Johnson, logistic), empirical-distribution utilities, and the Derringer–Suich [[54](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@derringer:1980:desirability)] and Harrington [[55](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@harrington:1965:desirability)] desirabilities.

The paper analysed greenhouse-gas emission indicators of countries. The example repeats the two steps with the 2018 data of 146 countries shipped with the package: SRD against total emissions per capita shows which sectors drive the total (fig. [4.8]), and a “clean development utility” — Derringer desirabilities that reward low emissions and high GDP per capita, aggregated additively — ranks the countries and is examined by uSRD (fig. [4.9]).

```
cols = ["ENGeAllGHG", "AGReAllGHG", "INDeAllGHG", "WASeAllGHG", "LUCFeAllGHG", "GDPpc"]
D = X[cols]
utilities = {c: (lambda v: 1 - sk.utility.derringer_percentile(v, 10, 90)) for c in cols[:-1]}
utilities["GDPpc"] = lambda v: sk.utility.derringer_percentile(v, 10, 90)
u = sk.usrd(D, utilities=utilities, aggregation="additive")
print(u.validate().table.round(3))
cdu = sk.utility.aggregate(u.meta["utilities"], "additive")
best = D.index[cdu.argsort()[::-1][:8]].tolist()
print("highest clean development utility:", best)

```

![Figure 4.8](https://complexsystemsintelligence.github.io/srdkit/book/figures/04_decision/plot_01_usrd_emissions_1.png)

Figure 4.8. SRD of the sectoral emission indicators of 146 countries (2018) against total emissions per capita, with CRRN verdicts.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/04_decision/plot_01_usrd_emissions.ipynb)[Example `plot_01_usrd_emissions.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_01_usrd_emissions.html)

![Figure 4.9](https://complexsystemsintelligence.github.io/srdkit/book/figures/04_decision/plot_01_usrd_emissions_2.png)

Figure 4.9. Left: three utilities of energy emissions (reversed, so that low emission is desirable). Right: uSRD of the six utilities against their additive aggregate, the clean development utility.

In a nutshell: The SRD family

Other rank distances (Spearman, Kendall, Cayley, Ulam, Hamming, Chebyshev) respond to different kinds of error and have exact null distributions where classical combinatorics provides them. Weighted and top-k footrules emphasize the top of the ranking at the price of subjectivity and power; their exact scaling comes from a maximum-cost assignment. Soft ranks make SRD continuous under measurement error. DnE and DnM keep the randomization test and the cross-validation of SRD while discriminating more finely and working with unrankable benchmarks, but they need a common scale, read the upper tail as outliers rather than reversals, and are sensitive to single outliers. uSRD makes the transformation and the reference explicit utility functions.
