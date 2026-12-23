# 2 Foundations

> This chapter defines the sum of ranking differences with all its ingredients. It starts from the data matrix and the two ways of reading it, treats the rank transformation and ties, and then the reference: the classical…

Source: https://complexsystemsintelligence.github.io/srdkit/book/02-foundations.html

## Chapter 2
Foundations

This chapter defines the sum of ranking differences with all its ingredients. It starts from the data matrix and the two ways of reading it, treats the rank transformation and ties, and then the reference: the classical data-fusion rules and the consensus and leave-one-out references added by srdkit. The definition follows with its scaling and its basic properties — the maximum, invariances, the expected value of random rankings and the relation to Spearman’s and Kendall’s statistics. The chapter ends with the SRD procedure as an algorithm and its use in code.

### 2.1 Objects and solutions

The input of SRD is a matrix X∈ℝn×m whose columns are the msolutions to be compared — methods, models, laboratories, criteria, experts — and whose rows are the nobjects on which they are evaluated — samples, compounds, alternatives, time points. The only requirement is that the values of a column can be ordered; different columns need not share a scale or a unit, because each of them is ranked on its own. A reference vector y∈ℝn completes the input (section [2.3]).

The same table can often be read in two ways. In a comparison of experts who score draft picks, the experts can be the solutions and the teams the objects, or the other way round; Gere, Szakál and Héberger [[24](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@gere:2022:nfl)] used both directions, the teams ordering the experts and the experts ordering the teams, and Ipkovich et al. [[6](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@ipkovich:2024:usrd)] emphasized that SRD is indifferent to whether the samples or the indicators are ranked. The choice is a modelling decision: the columns are what is compared, the rows are the evidence. In srdkit the transposed analysis is simply srd(X.T, …).

### 2.2 Ranks and ties

Every column is ranked in ascending order: the smallest value gets rank 1, the largest rank n. Equal values (ties) receive the mean of the positions they occupy — fractional or mid-ranks. Two tied values in positions 6 and 7 get 6.5 each; three tied values in positions 2, 3 and 4 get 3 each. Kollár-Hunek and Héberger [[2](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kollarhunek:2013:ties)] introduced this convention for SRD; it keeps the sum of the ranks equal to n(n+1)∕2 and treats the tied objects symmetrically. Formally, with Li and Ti the numbers of objects below and tied with object i (itself excluded),

| ri=Li+1+12Ti. | (2.1) |
|---|---|

Other conventions — the minimum, the maximum, dense ranks, ordinal ranks in the order of appearance, random tie breaking — are available in ranking.rank_vector for sensitivity studies (section [9.1](https://complexsystemsintelligence.github.io/srdkit/book/09-diagnostics-simplification-and-reporting.html#x11-880009.1)). The rank transformation makes SRD invariant to every strictly increasing transformation of a column or of the reference, in particular to scaling and centring. Decreasing transformations reverse a ranking; solutions measured in opposite directions (an error and an accuracy) must therefore be oriented first (ranking.orient), or ranked with different directions (rank_matrix(X, ascending={…})).

### 2.3 The reference

SRD measures every solution against a reference y, which plays the role of the truth. Three situations occur.

Known reference. A certified value, a measured property, the true class, the final standings of a tournament, a prior measurement: when such a gold standard exists it is the natural reference and enters as an external vector.

Data fusion. When no gold standard exists, the reference is fused from the solutions themselves, row by row [[1](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2010:srd), [4](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2019:anova)]. The row average is the default: if the solutions err randomly, the errors cancel. The median is preferred when outliers or skewed values are suspected. The row minimum is the reference for errors, residuals and standard deviations, the row maximum for accuracies, correlation coefficients and similarity indices — the hypothetical solution that is best everywhere. A different rule can be used for every row ("mixed"), as in model-merit fusion, where the target of each merit is its own best value [[10](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kalivas:2015:merits)]. Weighted, trimmed and geometric means are further options; the weighted mean connects SRD with Promethee (section [5.2](https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html#x7-590005.2)), and the multi-attribute utility of uSRD generalizes all of them (section [4.5](https://complexsystemsintelligence.github.io/srdkit/book/04-the-srd-family.html#x6-550004.5)).

Rank aggregation. Since SRD works with ranks, the reference can also be a consensus ranking of the solutions. srdkit offers three. The Borda reference is the mean rank. The footrule-optimal consensus is the ranking π that minimizes ∑ ⁡j ∑i |rij−πi|, the total SRD of all solutions; Dwork et al. [[35](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@dwork:2001:rankagg)] observed that it is the optimal assignment of objects to positions with cost cip=∑ ⁡j |rij−p|, which the Hungarian algorithm [[36](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kuhn:1955:hungarian)] solves exactly in O(n3) time. The Kemeny consensus [[37](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kemeny:1959:mathematics)] minimizes the total Kendall distance instead; the problem is hard in general, and srdkit solves it exactly by dynamic programming over subsets for up to 16 objects and by local search above. By the Diaconis–Graham inequality (proposition [2.2]) the two consensus rankings are never far apart.

Self-influence and leave-one-out references (new). A reference fused with the participation of the solution being judged is pulled towards that solution. With many solutions the effect is negligible; with three or four it is not. The leave-one-out reference of solution j fuses the other m−1 solutions only ("loo-mean", "loo-median", "loo-min", "loo-max"); the result is a matrix with one reference column per solution, which every function of the package accepts. Figure [2.1] compares the references on simulated data with a known truth. With well-behaved solutions all rules order the solutions like the truth; the solution that measures a non-monotone transform of the property (M6) is the one on which the rules disagree.

![Figure 2.1](https://complexsystemsintelligence.github.io/srdkit/book/figures/01_basics/plot_02_references_1.png)

Figure 2.1. SRD of six simulated methods under the true reference and under fused references. M1–M5 have increasing noise; M6 measures the square of the property (a non-monotone transform). The fused references reproduce the order obtained with the truth; the absolute values shift because the references contain part of the noise.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/01_basics/plot_02_references.ipynb)[Example `plot_02_references.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/01_basics/plot_02_references.html)

```
refs = {"truth": truth.to_numpy(), "mean": "mean", "median": "median", "borda": "borda",
        "consensus": "consensus", "kemeny": "kemeny", "pc1": "pc1", "loo-mean": "loo-mean"}
table = pd.DataFrame({name: sk.srd(X, reference=r).percent for name, r in refs.items()})
print(table.round(1))

```

### 2.4 Definition and scaling

Definition 2.1 (Sum of ranking differences). Let rij be the rank of object i in column j of X and qi the rank of object i in the reference y. The sum of ranking differences of solution j is

| SRDj=∑i=1n\|rij−qi\|. |
|---|

Its scaled value is SRDj∕⌊n2∕2⌋, usually reported in percent (SRD%).

The signed differences dij=rij−qi are kept by srdkit (result.differences); their absolute values are the contributions of the objects to SRD and show which objects a solution misplaces (section [6.1](https://complexsystemsintelligence.github.io/srdkit/book/06-visualization.html#x8-740006.1)). Figure [2.2] illustrates the definition: every object is a line from its position in the reference to its position in the solution, and SRD is the total vertical length of the lines.

![Figure 2.2](https://complexsystemsintelligence.github.io/srdkit/book/main_web1x.svg)

Figure 2.2. SRD as the total vertical displacement of the objects between the reference ranking (left) and the ranking of a solution (right). Object D, moved by two positions, contributes most.

Proposition 2.1 (Maximum). For rankings without ties, SRD≤⌊n2∕2⌋, with equality for the reversed ranking.

Proof.∑ ⁡i |ri−qi|= ∑i max ⁡(ri,qi)−∑ ⁡i min ⁡(ri,qi). The 2n numbers r1,…,rn,q1,…,qn contain every integer 1,…,n twice; the first sum is at most the sum of the n largest of them and the second at least the sum of the n smallest. The difference of these two sums is n2∕2 for even and (n2−1)∕2 for odd n, i.e. ⌊n2∕2⌋. The reversed ranking pairs the largest values with the smallest ones and attains the bound. □

The scaled value is often called the normalized SRD in the literature, and the attribute and argument names of srdkit (normalized, normalization) keep that word. We say scaled, because normalization usually means scaling to unit length; SRD% is a fraction of the largest attainable value.

A discrete scale. Without ties SRD is always an even number: the rank differences sum to zero, and |d| has the parity of d, so ∑ ⁡i |di| has the parity of ∑ ⁡idi=0. The attainable values are 0,2,4,…,⌊n2∕2⌋, and the scaled values form a lattice with step 2∕⌊n2∕2⌋. The step depends on the parity of n: for n=9 the maximum is 40 and SRD% moves in steps of 5%, for n=10 the maximum is 50 and the step is 4%. Percentages computed for different n therefore live on different grids, and two solutions are separated only if their SRD values differ by at least one step. With mid-ranks SRD can also take values in between.

With ties the bound ⌊n2∕2⌋ may not be attainable. srdkit uses it by default, which keeps scaled values comparable across solutions; normalization="attainable" divides by the largest value reachable with the observed tie patterns (a maximum-cost assignment), and normalization="leader" by the largest SRD of the compared solutions, the “compare with leader” scaling used by Héberger [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)].

### 2.5 Properties

A distance of rankings. Only without ties is SRD Spearman’s footrule [[38](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@spearman:1906:footrule), [39](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@diaconis:1977:footrule)], a metric on the set of permutations: it is non-negative, symmetric, zero only for identical rankings and satisfies the triangle inequality. With ties SRD is the city-block distance of the mid-rank vectors: it remains a metric on these vectors, but it is no longer the footrule of two permutations, its maximum is not always attainable, and with the “compare with leader” scaling the metric properties may be lost, as Héberger [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)] pointed out. For the analysis of solutions against a fixed reference this is immaterial, and the pairwise SRD matrix of section [6.2](https://complexsystemsintelligence.github.io/srdkit/book/06-visualization.html#x8-750006.2) remains a meaningful dissimilarity. SRD is moreover more than a distance: it comes with two validation steps, which the footrule as a coefficient does not have [[8](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@abonyi:2023:nmf)].

Random rankings. For a uniformly random ranking the expected value of SRD is (n2−1)∕3 and its variance (n+1)(2n2+7)∕45 (Diaconis and Graham [[39](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@diaconis:1977:footrule)]). Scaled by ⌊n2∕2⌋ the expectation is exactly 2∕3 for odd n and 23(1−1∕n2) for even n: a solution with a scaled SRD around 67% ranks the objects no better than chance. Spearman’s footrule coefficient 1−3SRD∕(n2−1)=1−SRD∕𝔼SRD is therefore a chance-corrected measure of agreement, zero for random rankings, as Berry and Mielke showed [[40](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@berry:1997:footrule)]. The exact distribution is the subject of section [3.2](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-310003.2).

Relation to rank correlations. Spearman’s ρ=1−6∑ ⁡idi2∕(n(n2−1)) uses squared rank differences and therefore weighs large displacements more heavily than SRD. Kendall’s τ counts discordant pairs; the following inequality bounds SRD by the Kendall distance K, the number of discordant pairs, which is also the number of inversions of the relative permutation. Koziol [[27](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@koziol:2013:inversion)] described the inversion number and its distribution as a companion of SRD for method discrimination. Distances derived from the correlation coefficients are discussed in section [4.1](https://complexsystemsintelligence.github.io/srdkit/book/04-the-srd-family.html#x6-430004.1).

Proposition 2.2 (Diaconis and Graham [[39](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@diaconis:1977:footrule)]). For permutations σ,π of n objects, K(σ,π)≤SRD(σ,π)≤2K(σ,π).

Empirically, SRD has been found slightly stricter than Spearman’s and Kendall’s coefficients [[16](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2012:qsrr)] and nearly equivalent to Kendall’s τ [[17](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sipos:2018:cayley)]. Unlike the coefficients, SRD has a direct meaning — the total displacement of the objects — and is computed against a fixed reference, so that the solutions are ranked on one scale.

What SRD does not see. The rank transformation discards the size of the differences: a solution that misses every value by a constant or by a monotone distortion has SRD zero. When magnitudes matter, the value-based measures DnE and DnM (section [4.4](https://complexsystemsintelligence.github.io/srdkit/book/04-the-srd-family.html#x6-480004.4)) or Promethee preference functions with thresholds (section [5.2](https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html#x7-590005.2)) take them into account.

### 2.6 The SRD procedure

![Algorithm](https://complexsystemsintelligence.github.io/srdkit/book/main_web2x.svg)

Algorithm [2.1] summarizes the procedure [[1](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2010:srd), [2](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kollarhunek:2013:ties), [15](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2011:crrn)]. The two validation steps answer different questions. CRRN tells whether a single solution is better than random; it does not tell whether two solutions differ. Cross-validation tells whether two solutions differ; it does not tell whether either is good. A complete analysis reports both.

srd(X, reference="mean", *, ties="average", normalization="max", distance="footrule", ...)

X: array or DataFrame (objects × solutions). reference: a rule ("mean", "median", "min", "max", "mixed", "weighted", "trimmed", "geometric", "borda", "consensus", "kemeny", "pc1", "loo-*"), a callable applied to every row, or an external vector. ties: rank convention. normalization: "max", "attainable", "leader", "none". distance: another rank distance (section [4.1](https://complexsystemsintelligence.github.io/srdkit/book/04-the-srd-family.html#x6-430004.1)). soft_sigma: soft ranks (section [4.3](https://complexsystemsintelligence.github.io/srdkit/book/04-the-srd-family.html#x6-470004.3)). Returns an SRDResult with srd, normalized, percent, ranks, reference_ranks, differences, order, best, and the methods validate(), cross_validate(), plot(). The estimator SRD(...).fit(X, y) wraps the same computation.

In a nutshell: Foundations

SRD ranks every solution and the reference and sums the absolute rank differences; scaled by ⌊n2∕2⌋ it lies between 0 (identical order) and 1 (reversed order), on a lattice with step 2∕⌊n2∕2⌋ that differs for odd and even n, and random rankings give about 2/3. Ties get mid-ranks. The reference is a gold standard or is fused from the data (mean, median, minimum, maximum, a rule per row, or a consensus ranking); leave-one-out references remove the self-influence of a solution. SRD is invariant to monotone transformations of the columns, and two validation steps — CRRN and cross-validation — complete it.
