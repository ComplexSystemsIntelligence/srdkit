# 5 SRD in decision making

> SRD was born as a fair way of comparing methods and models, and comparing alternatives over many criteria is exactly what multicriteria decision making (MCDM) does. This chapter places SRD among the MCDM methods.

Source: https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html

## Chapter 5
SRD in decision making

SRD was born as a fair way of comparing methods and models, and comparing alternatives over many criteria is exactly what multicriteria decision making (MCDM) does. This chapter places SRD among the MCDM methods. It starts with what distinguishes SRD from them — no weights, a gold standard, and two built-in statistical validations — and with the use of SRD to compare and combine classical MCDM methods. It then proves the exact link between SRD and Promethee, treats many-objective ranking with NMF — with a worked example on the indicators of the CWTS Leiden Ranking — and post-Pareto analysis, shows how SRD supplies weights that are present in the data, and presents Héberger’s consensus framework, which turns the choice among hundreds of MCDM methods into a statistically tested consensus of complementary ones. Multicriteria and multiobjective problems are treated together. The chapter closes with an outlook on data that do not fit into one table: several raters, several occasions, several matrices.

### 5.1 SRD among the MCDM methods

Operations research distinguishes multiobjective optimization, which generates the efficient (Pareto) solutions of a model, from multicriteria decision making, which chooses among given alternatives. For SRD the distinction disappears: once the alternatives are evaluated on several criteria or objectives, the data form the same table, and SRD treats it in the same way. Following Héberger [[23](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dma)], we use criteria and objectives as synonyms and do not separate the two fields; the only trace of the distinction in this chapter is that post-Pareto analysis (section [5.5]) starts from the output of an optimizer.

In MCDM terms the rows of the SRD input are criteria (or objectives, or performance measures) and the columns are alternatives (or solutions, models, methods); the transposed arrangement is also common, and only convention distinguishes them [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)]. SRD ranks the alternatives by their closeness to a gold standard. When no gold standard is known, the reference is fused from the data according to their meaning: row minima for error-like criteria, row maxima for accuracies and correlation-like criteria, a mixture of the two within one reference column when both kinds of criteria are present, and the row mean or median otherwise [[1](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2010:srd), [5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)]. Three properties set SRD apart from the classical MCDM methods [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)]:

- No weights. The weights or preference values of most MCDM methods inevitably bring subjectivity into the decision, and the many “objective” weighting schemes give different rankings, so choosing one of them is subjective again.
- No direction assumption. SRD needs no assumption that larger values are better: an alternative that ranks the objects reversely shows up as such, beyond the 95% line.
- Built-in statistical validation, twice. The randomization test tells whether an alternative can be distinguished from a random ranking at all, and cross-validation assigns uncertainties so that the differences of alternatives can be tested. In his comparison of SRD, DnE and DnM with the classical MCDM methods Héberger found no other MCDM method that offers either of the two [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)].

The last point has practical weight. Vinogradova compared Simple Additive Weighting, TOPSIS, COPRAS, MOORA and Promethee on expert assessments of five alternatives and noted that small variations of the initial data changed the ranking of the best alternatives [[56](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@vinogradova:2019:madm)]; the SRD analysis of the same table showed that none of the five alternatives ranked the criteria better than random, i.e. there was no reason to rank them, while leave-one-out uncertainties and ANOVA still revealed significant differences between some of them [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)]. Whether MCDM methods can be benchmarked at all remains an open question; Sałabun, Wątróbski and Shekhovtsov compared TOPSIS, VIKOR, COPRAS and Promethee II under several weighting and normalization schemes for up to five criteria [[57](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@salabun:2020:benchmarkable)]. Because SRD works in both directions, the transposed table can be analysed too, whenever the ranking of the criteria by the alternatives is meaningful [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne), [24](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@gere:2022:nfl)].

Comparing MCDM methods with SRD. SRD is also a tool for comparing the rankings of MCDM methods. Lourenço and Lebensztajn ranked Pareto solutions with eight methods and used SRD to find which methods agree with their consensus [[13](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@lourenco:2018:postpareto)]. srdkit.mcda implements eleven classical methods compactly (simple additive weighting, weighted product, TOPSIS [[58](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@hwang:1981:madm)], VIKOR [[59](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@opricovic:2004:vikor)], MOORA, weighted Tchebycheff, the desirability index [[54](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@derringer:1980:desirability)], quality loss, Borda, Copeland and Promethee II [[60](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@brans:1985:promethee)]); mcda_scores returns an alternatives × methods table in which larger is always better, ready for SRD with the mean-rank (Borda) reference.

```
D = sk.datasets.make_decision_problem(n_alternatives=25, n_criteria=6, conflict=0.4, random_state=21)
directions = ["max", "max", "max", "min", "max", "min"]
S = sk.mcda_scores(D, directions=directions)
res = sk.srd(S, reference="borda")
val = res.validate()
print(val.table.round(3))

```

![Figure 5.1](https://complexsystemsintelligence.github.io/srdkit/book/figures/04_decision/plot_03_mcda_consensus_1.png)

Figure 5.1. Eleven MCDM methods ranking 25 simulated alternatives on six criteria. Left: SRD against the mean rank of all methods, with CRRN verdicts. Right: pairwise SRD of the methods, ordered by hierarchical clustering.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/04_decision/plot_03_mcda_consensus.ipynb)[Example `plot_03_mcda_consensus.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_03_mcda_consensus.html)

The transposed problem — methods as objects, alternatives as columns, row maximum of the scaled scores as reference — ranks the alternatives by how consistently they are at the top of the methods’ lists:

```
Sn = (S - S.min()) / (S.max() - S.min())
alt = sk.srd(Sn.T, reference="max")
print(alt.to_frame().head(6).round(3))

```

### 5.2 SRD and Promethee

Promethee [[60](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@brans:1985:promethee)] compares the alternatives pairwise on every criterion. A preference function Fk maps the difference dk(ai,aj)=gk(ai)−gk(aj) to a preference degree Pk(ai,aj)∈[0,1]; the unicriterion net flow

| ϕk(ai)=1n−1∑j≠i[Pk(ai,aj)−Pk(aj,ai)] | (5.1) |
|---|---|

summarizes how much ai outranks the others on criterion k, and Promethee II ranks by the global net flow ϕ(ai)=∑ ⁡kwkϕk(ai). The GAIA plane projects the matrix of unicriterion flows on its first two principal components. Abonyi, Czvetkó, Kosztyán and Héberger [[7](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@abonyi:2022:promethee)] showed that SRD is a special case of Promethee and defined P-SRD, the L1 distance of each criterion’s unicriterion flow from the global flow. The connection is exact:

Proposition 5.1 (SRD as Promethee). With the usual preference function (Pk=1 if dk>0, otherwise 0) the unicriterion net flow is an affine function of the mid-rank rik of ai on criterion k (rank 1 = smallest value):

| ϕk(ai)=2rik−n−1n−1. | (5.2) |
|---|---|

Consequently the footrule distance of two criteria is n−12∑ ⁡i |ϕk(ai)−ϕl(ai)|, and P-SRD with the usual criterion and equal weights is 2n−1 times the SRD of criterion k against the mean rank r¯i=1K∑ ⁡lril (without re-ranking the mean).

Proof.Let Li and Gi be the numbers of alternatives with a smaller and a larger value than ai on criterion k, and Ei the number of others tied with it. With the usual criterion, ∑ ⁡jPk(ai,aj)=Li and ∑ ⁡jPk(aj,ai)=Gi, so ϕk(ai)=(Li−Gi)∕(n−1). The mid-rank is rik=Li+(Ei+2)∕2, and Li+Gi+Ei=n−1; eliminating Ei gives Li−Gi=2rik−n−1. The other statements follow by linearity: ϕ(ai)=1K∑ ⁡lϕl(ai)=(2r¯i−n−1)∕(n−1), and |ϕk−ϕ|=2n−1 |rik−r¯i|. □

Other preference functions — V-shape, linear with indifference threshold, Gaussian — let the size of the differences count and give a family of SRD variants between the purely ordinal SRD and value-based measures such as DnM. The paper also improved the GAIA plane: principal factoring with communality analysis and the measure of sampling adequacy [[61](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kaiser:1974:msa)] removes criteria that the plane cannot represent (P-PFA), varimax rotation [[62](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kaiser:1958:varimax)] or sparse principal components [[63](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@zou:2006:spca)] make the loadings readable (P-sPCA; gaia(sparse_nonzero=...) uses the truncated power method [[64](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@yuan:2013:tpower)]), and the index of sparseness quantifies the trade-off between explained variance and readability [[7](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@abonyi:2022:promethee)].

```
D = sk.datasets.make_decision_problem(n_alternatives=40, n_criteria=10, n_groups=2, conflict=0.6, random_state=8)
print("max |phi_k - (2r - n - 1)/(n - 1)| =", sk.promethee.srd_promethee_identity(D))
p = sk.p_srd(D)                                    # usual preference function
b = sk.srd(D, reference="borda", rank_reference=False)
print("P-SRD equals SRD against the mean rank:", np.allclose(p.srd, b.srd))

```

![Figure 5.2](https://complexsystemsintelligence.github.io/srdkit/book/figures/04_decision/plot_02_promethee_psrd_1.png)

Figure 5.2. GAIA plane of ten simulated criteria in two conflicting groups (left) and the sparse GAIA plane with four non-zero loadings per component (right). Arrows are criteria; the decision stick points along the global net flow.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/04_decision/plot_02_promethee_psrd.ipynb)[Example `plot_02_promethee_psrd.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_02_promethee_psrd.html)

### 5.3 Many objectives: NMF and SRD

With many objectives almost every alternative is Pareto optimal and non-dominated sorting [[65](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@deb:2002:nsga2)] no longer discriminates [[66](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@petchrompo:2022:pruning)]. Abonyi, Ipkovich, Dörgő and Héberger [[8](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@abonyi:2023:nmf)] reduce the n objectives to p«n aggregated ones by non-negative matrix factorization [[67](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@lee:1999:nmf)],

| min⁡W≥0,H≥0‖X−WH‖F2+α‖W‖F2+β∑k‖hk‖22, | (5.3) |
|---|---|

whose non-negative loadings never combine negatively correlated objectives — unlike principal components — so that the Pareto front of the scores W is meaningful. The alternatives are ranked by the layers of non-dominated sorting of W, and the relative entropy of the layer sizes measures how evenly the ranking spreads them. SRD with the row-maximum reference enters twice: before the factorization it removes the objectives that rank the alternatives randomly or reversely, and afterwards it validates the result.

```
D = sk.datasets.make_decision_problem(n_alternatives=120, n_criteria=12, n_groups=3, conflict=0.5, random_state=4)
out = sk.nmf_srd_ranking(D, n_components=2)
print("objectives kept by SRD:", out["objectives"])
print(out["selection"]["removed"])
print("relative entropy of the ranking:", round(out["relative_entropy"], 3))
print("alternatives per layer:", out["rank"].value_counts().sort_index().head(8).tolist())
print(out["loadings"].round(2))

```

![Figure 5.3](https://complexsystemsintelligence.github.io/srdkit/book/figures/04_decision/plot_04_nmf_srd_1.png)

Figure 5.3. Non-dominated layers of 120 simulated alternatives in the plane of two NMF scores (left) and of two principal components (right) after SRD-based selection of the objectives. NMF yields a graded layer structure; the PCA components mix conflicting objectives.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/04_decision/plot_04_nmf_srd.ipynb)[Example `plot_04_nmf_srd.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_04_nmf_srd.html)

### 5.4 A worked example: the indicators of the Leiden Ranking

The CWTS Leiden Ranking 2020 [[68](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@cwts:2020:leiden)] describes 1176 universities by bibliometric indicators of scientific impact, collaboration, open access publishing and gender diversity, computed from the Web of Science publications of 2015–2018. Abonyi, Ipkovich, Dörgő and Héberger [[8](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@abonyi:2023:nmf)] ranked the universities on 46 of its variables with NMF and SRD. Among their findings: positions improve with more long-distance collaboration and with a larger share of highly cited publications, they worsen with the share of publications of unknown open access status and of short-distance collaborations, and the gender indicators barely correlate with scientific impact. datasets.load_leiden_ranking provides the 18 size-independent indicators of the 2020 edition under both counting methods; SRD against the mean-rank (Borda) consensus of all of them reads the same structure from the indicators directly:

```
groups = sk.datasets.LEIDEN_GROUPS
indicators = sum(groups.values(), )
U = sk.datasets.load_leiden_ranking("fractional")
res = sk.srd(U[indicators], reference="borda")
val = res.validate()                    # n = 1176: normal approximation with exact moments
print(val.table[["SRD%", "verdict"]].round(1))
print("5% and 95% points:", {k: round(100 * v, 2) for k, v in val.percentiles.items() if k in ("XX1", "XX19")})

```

The normalized citation impact MNCS, the shares of publications in the top 1, 5, 10 and 50% and the open access shares are closest to the consensus, between 25% and 29%, while the mean citation score MCS, which is not field-normalized, is farther (37%); the collaboration indicators follow; the share of female authorships (51%) and of gold open access (63%) are only weakly related to it; the shares of short-distance collaborations (79%) and of publications with unknown open access status (85%) are reversed (fig. [5.4]). The example also shows what large n does to the randomization test. With 1176 objects the 5% and 95% points are 64.6% and 68.7%, so nearly every indicator differs significantly from a random ranking, and the SRD value itself, with its cross-validated uncertainty, carries the information:

```
cv = sk.cross_validate(U[indicators], reference="borda", scheme="random", n_folds=8, random_state=0)
print((100 * cv.summary()[["mean", "std"]]).round(2).head(8))
print(cv.test(test="wilcoxon")[["A", "B", "p", "mark"]].head(8))

```

![Figure 5.4](https://complexsystemsintelligence.github.io/srdkit/book/figures/04_decision/plot_08_leiden_ranking_1.png)

Figure 5.4. SRD of the 18 size-independent indicators of the CWTS Leiden Ranking 2020 (1176 universities, 2015–2018, fractional counting) against the mean-rank consensus, coloured by dimension. Withn=1176the band of random rankings (5%, median, 95%) is narrow.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/04_decision/plot_08_leiden_ranking.ipynb)[Example `plot_08_leiden_ranking.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_08_leiden_ranking.html)

Full or fractional counting? Under full counting a co-authored publication counts fully for every university involved; under fractional counting it is divided among them, which the Leiden Ranking recommends for impact indicators. Only the impact indicators depend on the choice. Does fractional counting make them agree better with each other? The six impact indicators under both counting methods were compared with their common consensus, and SRD-ANOVA on eight cross-validation folds separated the indicator, the counting method and their interaction:

```
B = sk.datasets.load_leiden_ranking("both")
imp = groups["impact"]
wide = {c: B[B.counting == c].set_index("university")[imp].add_suffix(f"|{c}") for c in ("full", "fractional")}
XI = pd.concat([wide["full"], wide["fractional"].loc[wide["full"].index]], axis=1)
cvc = sk.cross_validate(XI, reference="borda", scheme="random", n_folds=8, random_state=0)
long = sk.anova.split_factors(cvc.folds.melt(var_name="solution", value_name="srd"), names=["indicator", "counting"])
print(sk.anova.anova(long, response="srd", factors=["indicator", "counting"]).round(4))
means = long.assign(srd=100 * long.srd).pivot_table(index="indicator", columns="counting", values="srd")
print(means.loc[imp].round(2))
print("mean over the indicators:", means.mean().round(2).to_dict())

```

All three terms are significant, as must be expected with 1176 objects, but the effect of counting is small and has no uniform direction (fig. [5.5]): fractional counting brings MNCS and the top-1% share closer to the consensus and moves MCS and the top-5, top-10 and top-50% shares away from it; averaged over the six indicators, full counting is slightly closer (13.5% against 14.2%). Fractional counting therefore does not make the impact indicators more consistent — Héberger reached the same conclusion with an analysis of variance of SRD values (personal communication).

![Figure 5.5](https://complexsystemsintelligence.github.io/srdkit/book/figures/04_decision/plot_08_leiden_ranking_2.png)

Figure 5.5. SRD (mean and standard deviation over eight cross-validation folds) of the six impact indicators of the Leiden Ranking under full and fractional counting, against the consensus of all twelve columns.

### 5.5 Post-Pareto analysis

A multi-objective optimizer returns a Pareto set from which one solution has to be chosen. Lourenço and Lebensztajn [[13](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@lourenco:2018:postpareto)] scored the Pareto solutions with several MCDM methods, compared the methods with their consensus by SRD, and used the transposed problem to pick the solution that is consistently at the top. post_pareto_srd runs this procedure with the methods of srdkit.mcda. Costa and Lourenço [[33](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@costa:2026:pareto)] extended the idea to the choice of a solution with desirable properties: they evaluate the Pareto solutions by low bias, prediction quality, resilience and robustness with several MCDM methods and many sets of weights for the properties, let SRD prune the Pareto set and validate the best solution statistically, and show that the most favourable solution changes when the weights of the properties change — a reminder that the weights are part of the decision.

```
rng = np.random.default_rng(2)
t = rng.uniform(0, np.pi / 2, 200)
F = pd.DataFrame({"f1": np.cos(t) + rng.normal(0, 0.06, 200), "f2": np.sin(t) + rng.normal(0, 0.06, 200),
                  "f3": rng.normal(0, 1, 200)})
F["f3"] = 0.5 * F["f1"] + 0.5 * F["f2"] + 0.2 * F["f3"]
out = sk.post_pareto_srd(F, directions=["max", "max", "max"])
print("Pareto solutions:", len(out["pareto"]))
print(out["methods"].validate().table.round(3).head(6))
print("selected solution:", out["best"], out["pareto"].loc[out["best"]].round(3).to_dict())

```

![Figure 5.6](https://complexsystemsintelligence.github.io/srdkit/book/figures/04_decision/plot_05_post_pareto_1.png)

Figure 5.6. Non-dominated layers of 200 noisy points of a bi-objective front; the marked point is the solution selected by the SRD consensus of the MCDM methods.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/04_decision/plot_05_post_pareto.ipynb)[Example `plot_05_post_pareto.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_05_post_pareto.html)

### 5.6 Weights taken from the data

SRD needs no weights, but it can supply them. Gere, Szakál and Héberger [[24](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@gere:2022:nfl)] evaluated the 2021 National Football League draft from the grades that eighteen experts gave to the 32 teams. SRD against the hypothetical best expert (the row maximum) split the experts into three groups, and the groups received reversed-rank weights — 3/6 for the first, 2/6 for the second, 1/6 for the third — that were used both for a weighted SRD reference and as the criterion weights of TOPSIS. The weights thus follow the structure of the data rather than an external choice; with them the SRD values decreased and the difference between two codings of the grades nearly disappeared [[24](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@gere:2022:nfl)].

srd_weights implements this scheme and two variants: reversed SRD ranks (wj∝m+1−rankj) and the complement of the scaled SRD (wj∝1−SRDj∕SRDmax), which keeps the distances. The groups are found by weights.group_srd_values: explicit cut points (as in the paper), the largest gaps, or the optimal partition of the SRD values into k groups by Fisher’s exact one-dimensional clustering. weighted_reference_srd uses the weights for a weighted row mean or median.

```
res = sk.srd(X, reference="max")
groups = sk.weights.group_srd_values(res.percent, k=3)
w = sk.srd_weights(res, scheme="group", k=3)
print(pd.DataFrame({"SRD%": res.percent.round(1), "group": groups, "weight": w.round(3)}).sort_values("SRD%"))
weighted = sk.weighted_reference_srd(X, w)
print(pd.DataFrame({"max reference": res.percent, "weighted reference": weighted.percent}).round(1).T)

```

A fixed point of the weighting (new). The weights depend on the reference, and the reference on the weights. self_weighted_srd iterates SRD → weights → weighted reference → SRD until the weights stop changing; with the discrete group and rank schemes the iteration either reaches a fixed point or a short cycle, which is reported. In the simulated example of fig. [5.7] the row maximum favours the noisiest experts — a maximum is easily inflated by noise — whereas the fixed point gives the largest weights to the reliable ones.

```
sw = sk.self_weighted_srd(X, reference="max", scheme="group", k=3)
print(sw)
print(sw.history.round(3))

```

![Figure 5.7](https://complexsystemsintelligence.github.io/srdkit/book/figures/04_decision/plot_07_data_driven_weights_1.png)

Figure 5.7. Grades of 24 simulated teams by 14 experts of three reliability levels. Left: SRD against the row maximum. Middle: SRD against the self-consistent weighted reference. Right: the fixed-point weights, coloured by SRD group.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/04_decision/plot_07_data_driven_weights.ipynb)[Example `plot_07_data_driven_weights.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_07_data_driven_weights.html)

Criterion weights for weighted MCDM methods.criterion_weights turns the idea around for an MCDM decision matrix: every criterion is a solution ranking the alternatives, and the criteria that agree with the consensus of the criteria get larger weights. The example compares them with the classical “objective” schemes — equal weights, entropy [[58](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@hwang:1981:madm)], standard deviation, CRITIC [[69](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@diakoulaki:1995:critic)] (mcda.objective_weights) — as TOPSIS weights. The schemes disagree, as Héberger emphasizes [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)]; in the simulation, where the truth is known, SRD tells which weighting recovers it best.

```
D = X                                    # rows = teams (alternatives), columns = experts (criteria)
schemes = {k: objective_weights(D, k) for k in ("equal", "entropy", "std", "critic")}
schemes["SRD"] = sk.criterion_weights(D, scheme="complement")
R = pd.DataFrame({k: mcda_ranks(D, weights=v, methods=["TOPSIS"])["TOPSIS"] for k, v in schemes.items()})
comp = sk.srd(-R, reference=true)        # negative ranks: larger is better
print(pd.DataFrame(schemes).round(3).T)
print(comp.percent.round(1).sort_values())

```

### 5.7 A consensus framework for fair comparison

More than two hundred MCDM methods exist, and different data structures, disciplinary habits and weighting schemes make their rankings diverge; with enough methods and weights almost any desired ranking can be produced by one of them. Héberger [[23](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dma)] proposed to standardize instead of choosing: a consensus of a few complementary methods, selected by parsimony, the bias–variance trade-off, different theoretical foundations, statistical testing and balanced ranking behaviour. The reasoning follows proficiency testing in analytical chemistry: the systematic errors of laboratories or methods are taken to be normally distributed around zero, so that they cancel in the consensus, and laboratories are compared by z-scores.

#### 5.7.1 Seven complementary methods

The seven methods fall into four groups (fig. [5.8]) [[23](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dma)]:

A

SRD, DnE and DnM against a gold standard (chapter [2](https://complexsystemsintelligence.github.io/srdkit/book/02-foundations.html#x4-130002) and section [4.4](https://complexsystemsintelligence.github.io/srdkit/book/04-the-srd-family.html#x6-480004.4)); DnE and DnM usually agree closely, which stabilizes the consensus.

B

The generalized pair-correlation method [[29](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2002:gpcm)] with the gold standard as the response, once with the conditional exact test of the pair counts (CEpW) and once with Williams’ t test of two dependent correlations (WtpW), both with probability-weighted ordering (wins minus losses, each weighted by one minus its p-value). Williams’ statistic, in the form given by Steiger [[30](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@steiger:1980:correlations)], is

| t=(r1y−r2y)(n−1)(1+r12)2n−1n−3\|R\|+r¯2(1−r12)3,ν=n−3, | (5.4) |
|---|---|

with |R|=1−r1y2−r2y2−r122+2r1yr2yr12 and r¯=(r1y+r2y)∕2 (gpcm.williams_t). These methods explain rather than predict and rest on a different way of thinking from SRD.

C

The heatmap (HM): every alternative serves as the benchmark of the others once and only once, as in the COVAT procedure of Andrić and Héberger [[28](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@andric:2017:covat)], and the alternatives are ordered by the sums of the symmetric SRD matrix. HM uses many benchmarks and brings variance into the ensemble (covat, fig. [5.10]).

D

Deep Ranking Analysis by Power Eigenvectors (DRAPE) [[31](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@todeschini:2019:drape)], which needs no benchmark: a tournament table counts how often each alternative beats each other over the criteria, and the dominant eigenvectors of the table and of its transpose measure power and weakness [[70](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@ramanujacharyulu:1964:pwr)].

For group D srdkit implements the power–weakness ratio on which DRAPE is built. With directions ωj=±1 and weights wj of the criteria (rows),

| Tab=∑jwjδab,j,δab,j={1ωj(xja−xjb)>012=0,PWRa=1∕m+la1∕m+la∗, | (5.5) |
|---|---|

where l and l∗ are the unit-sum Perron eigenvectors of T and TT [[32](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@consonni:2026:spwr)]. pwr computes it, spwr the smoothed version of Consonni et al. that replaces δ by the graded dominance 12[1+ωj(xja−xjb)∕Δxj] [[32](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@consonni:2026:spwr)], and pwr_sequence a sequence of rankings with growing indifference thresholds summarized by its first principal component, in the spirit of DRAPE’s sequential rankings and PCA consensus (the DRAPE thresholding schedule itself is not reproduced).

![Figure 5.8](https://complexsystemsintelligence.github.io/srdkit/book/main_web5x.svg)

Figure 5.8. Héberger’s consensus framework [[23](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dma)]. Seven methods from four groups with different foundations rank the alternatives; after unifying the directions their mean ranks give the consensus, statistical tests decide which differences are real, and three procedures characterize the methods themselves.

#### 5.7.2 Consensus and statistical testing

The rankings are put in the same direction — SRD, DnE, DnM and HM are smaller-is-better, CEpW, WtpW and DRAPE larger-is-better — and collected in a rank table R (alternatives × methods). The mean ranks give the consensus ordering and their standard deviations the variation across methods. Pairwise differences of the alternatives are tested by Wilcoxon’s matched-pairs test with the methods as blocks (two-sample t and Mann–Whitney tests are offered as well), and all alternatives at once by Friedman’s test [[71](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@friedman:1937:ranks)]. With k alternatives and m methods, Kendall’s coefficient of concordance [[72](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kendall:1939:mrankings)]

| W=12∑a(Ra−m(k+1)∕2)2m2(k3−k)−m∑T,χ2=m(k−1)W,r¯s=mW−1m−1, | (5.6) |
|---|---|

with Ra the rank sum of alternative a and T the tie corrections ∑ ⁡(t3−t) of the methods, gives the Friedman statistic with k−1 degrees of freedom and the mean Spearman correlation of the methods. In Héberger’s first case study, nine alternatives (three learning algorithms combined with three performance indicators) ranked by the seven methods gave χ2=31.3 with eight degrees of freedom, W=0.560 and r¯s=0.486; the consensus identified the best alternative unambiguously, while the pairwise tests found only one significant difference [[23](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dma)]. fair_comparison returns all of these quantities.

```
fc = sk.fair_comparison(X, reference="max")
print(fc.summary())
print(fc.ranks.round(1))
print(fc.consensus.round(2))
print(fc.pairwise.round(4))

```

#### 5.7.3 Characterizing the methods

The methods themselves are ranked in three ways [[23](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dma)]: by the sum of their Kendall distances (1−τb)∕2 from the other methods; by the order of axes in a parallel-coordinate plot that minimizes the summed absolute rank differences of neighbouring methods over all alternatives (the reverse order is equally good; srdkit finds it exactly by the Held–Karp algorithm [[73](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@held:1962:tsp)] for up to thirteen methods, as for the SRD-ordered parallel coordinates of section [6.3](https://complexsystemsintelligence.github.io/srdkit/book/06-visualization.html#x8-760006.3)); and by leave-one-method-out validation, i.e. by how far the consensus moves when a method is left out. In all three of Héberger’s case studies the three procedures gave very different orderings of the methods and no method was consistently a candidate for exclusion — a reassuring sign that the ensemble is balanced [[23](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dma)]. As an addition, srdkit reports the proficiency-test z-scores zam=(Ram−R¯a)∕sa of every method and alternative, the mean absolute z of each method and the share of |z|>2, the usual warning level of round-robin tests.

```
print(fc.methods.round(3))
print("optimal axis order:", " - ".join(fc.adjacent[0]), f"(total {fc.adjacent[1]:.0f})")

```

![Figure 5.9](https://complexsystemsintelligence.github.io/srdkit/book/figures/04_decision/plot_06_fair_comparison_1.png)

Figure 5.9. The consensus framework on nine simulated alternatives (three algorithms×three performance indicators, nine experimental settings, row maximum as gold standard). Left: ranks given by the seven methods (dots), their range and quartiles, and the mean rank (diamond); asterisks mark significant Wilcoxon tests of neighbours. Right: the method rankings as parallel coordinates in the order that minimizes the summed absolute rank differences of neighbouring axes.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/04_decision/plot_06_fair_comparison.ipynb)[Example `plot_06_fair_comparison.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_06_fair_comparison.html)

![Figure 5.10](https://complexsystemsintelligence.github.io/srdkit/book/figures/04_decision/plot_06_fair_comparison_2.png)

Figure 5.10. The HM member of the framework: SRD (in percent) of every pair of alternatives, each serving as the benchmark once, ordered by increasing column sums (written below the columns).

#### 5.7.4 Adding methods with care

TOPSIS, VIKOR, AHP and other methods may join the consensus cautiously, provided the guiding principles are kept; more than thirteen methods are not recommended because the mean ranks degenerate [[23](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dma)] (fair_comparison warns). Extra rankings are passed as a rank table:

```
extra = sk.mcda_ranks(X.T, methods=["TOPSIS", "VIKOR"])
fc2 = sk.fair_comparison(X, reference="max", extra=extra)
print(fc2.summary())
print(pd.DataFrame({"7 methods": fc.consensus["consensus_rank"],
                    "9 methods": fc2.consensus["consensus_rank"]}).sort_values("7 methods"))

```

Although Héberger’s framework concentrates on ranking, it can support clustering, sorting, resilience assessment and choice as well [[23](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dma)].

### 5.8 Outlook: more than one table

Every method of this chapter starts from one matrix of alternatives and criteria. Many decision problems do not fit into one matrix. Hotels evaluated on several criteria by many guests form a three-way array — hotels × criteria × raters — and not one table: there are as many matrices as raters. Chemometrics calls such data multi-way data and analyses them with multi-way models such as PARAFAC and Tucker3 [[74](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@smilde:2004:multiway), [75](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@bro:1997:parafac), [76](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@tucker:1966:threemode)]. A three-way array can also be unfolded (matricized) into a matrix, and as SRD can analyse a table and its transpose, several unfoldings are meaningful: raters as solutions with the (hotel, criterion) pairs as objects asks which guests judge like the consensus; criteria as solutions with the (hotel, rater) pairs as objects asks which criteria the guests use consistently; hotels as solutions with the (criterion, rater) pairs as objects ranks the hotels by how consistently they are rated at the top. Four-way and higher arrays — the same evaluations repeated over time, for instance — add further unfoldings.

The functions of srdkit accept any unfolding, so these analyses can be carried out today. What is missing is the theory that makes them a multi-way SRD: the reference of an unfolded array, the randomization test that respects its structure (permuting within raters, not across them) and cross-validation that leaves out whole slices. A first step in this direction is the rank-based anomaly detection of Zafari, Ekin and Ruggeri [[34](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@zafari:2026:sard)], who use sums of absolute rank differences (SARD) over several attributes and several groups and demonstrate the method on healthcare billing and hotel review data. Multi-way SRD is a subject for research articles first; once its validation is settled, it can join the book as an extension.

In a nutshell: SRD in decision making

SRD needs no weights and no direction assumption, and unlike the classical MCDM methods it validates its rankings statistically twice. It compares and combines MCDM methods, is exactly the usual-criterion case of Promethee (proposition [5.1]), selects objectives for NMF-based many-objective ranking — on the Leiden Ranking it separates the indicators that follow the consensus from the reversed ones and shows that fractional counting does not make the impact indicators more consistent — and picks solutions in post-Pareto analysis. Multicriteria and multiobjective problems are treated alike. It can also supply weights that are present in the data, and iterating this weighting gives a self-consistent reference. Héberger’s framework replaces the choice of one MCDM method by a tested consensus of seven complementary ones: SRD, DnE, DnM, CEpW, WtpW, HM and DRAPE. Data with several raters or occasions form multi-way arrays; their unfoldings can be analysed with SRD now, a multi-way SRD with its own validation is open research.
