# 1 Introduction

> This chapter explains the problem that SRD solves, shows the method at work on a small example, and follows its development from the original proposal to the extensions of the last years.

Source: https://complexsystemsintelligence.github.io/srdkit/book/01-introduction.html

## Chapter 1
Introduction

This chapter explains the problem that SRD solves, shows the method at work on a small example, and follows its development from the original proposal to the extensions of the last years. A table maps every published variant to the function of srdkit that implements it, and a second list collects the methods that are new in this book. The chapter closes with the workflow of the toolbox and the notation shared by the book and the software.

### 1.1 Comparing solutions without a model

Suppose that m analytical methods have been used to measure the same property of n samples, that m models predict the activity of n compounds, that m experts score n candidates, or that m criteria evaluate n alternatives. We call the compared items solutions and the evaluated items objects, and arrange the results in an n×m matrix X. The natural questions are which solution is the best, which solutions behave alike, and whether the differences are real or the play of chance.

The usual answers rely on a single figure of merit — a root mean squared error, a correlation coefficient, an accuracy — and therefore on its assumptions: a common scale, normally distributed errors, the absence of outliers, and a single aspect of quality. Different merits often disagree, and many practical comparisons involve solutions that are not even on the same scale (a score and a rank, a concentration and an absorbance). Héberger [[1](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2010:srd)] proposed to compare the solutions through the order they impose on the objects instead. Ranks are scale-free, robust to outliers and monotone transformations, and they turn every column into the same kind of object: a permutation (or, with ties, a weak order) of 1,…,n.

The comparison needs a yardstick. When the true values are known — reference materials, certified values, measured activities, the outcome of a tournament — they are the natural reference. When they are not, the reference is fused from the data: the row average, if the solutions err randomly around the truth; the row median, if some of them are outliers; the row minimum for errors and the row maximum for accuracies [[1](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2010:srd), [4](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2019:anova)]. The sum of ranking differences of solution j is then simply the city-block distance between its ranks and the ranks of the reference,

| SRDj=∑i=1n\|rij−qi\|, | (1.1) |
|---|---|

where rij is the rank of object i in column j and qi its rank in the reference. The smaller the sum, the closer the solution to the reference; zero means identical rankings, and the reversed ranking gives the maximum ⌊n2∕2⌋.

The value alone is not the end of the analysis. A value is informative only if it is smaller than what a random ranking would produce, and two values are different only if the difference survives a perturbation of the data. The SRD procedure therefore contains two validation steps [[2](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kollarhunek:2013:ties), [15](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2011:crrn)]: the comparison of ranks with random numbers (CRRN), a randomization test, and cross-validation, which repeats the analysis on subsets of the objects and lets paired tests decide whether two solutions differ.

### 1.2 The method at work

Figure [1.1] shows the classical SRD plot of a small, invented example: five methods estimate a property of eight samples whose reference values are known. Every method is a vertical line at its scaled SRD (in percent of ⌊n2∕2⌋=32), the height of the line repeating the value. Method M1 reproduces the order of the reference exactly; M2 swaps two neighbouring pairs; M3 is noisier; M4 is almost random; M5 reverses the order. The black curve is the cumulative distribution of SRD for random rankings of eight objects, computed exactly. The distribution is discrete — SRD takes only even values, here in steps of 2∕32 — so its 5% and 95% points (called XX1 and XX19 in the SRD literature) fall between two attainable values; each is drawn as a pair of dashed lines, and the dotted line is the median. M1, M2 and M3 lie to the left of the 5% point: they are significantly closer to the reference than a random ranking. M4 lies between the 5% and 95% points and cannot be told from a random ranking. M5 lies beyond the 95% point: its ranking is significantly reversed.

![Figure 1.1](https://complexsystemsintelligence.github.io/srdkit/book/figures/01_basics/plot_01_first_srd_1.png)

Figure 1.1. The classical SRD plot of the illustrative example (eight samples, five methods, external reference). Lines are coloured by the verdict of the randomization test: better than random (blue), random (gray), reversed (vermilion). The black curve is the exact cumulative distribution of SRD for random rankings; the dashed pairs are the attainable values on both sides of its 5% and 95% points (XX1 and XX19), the dotted line its median.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/01_basics/plot_01_first_srd.ipynb)[Example `plot_01_first_srd.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/01_basics/plot_01_first_srd.html)

In srdkit the whole analysis takes three lines:

```
X, y = sk.datasets.small_example()
res = sk.srd(X, reference=y)          # an external reference (gold standard)
print(res)
print("ranks of M2:", res.ranks["M2"].tolist())
print("reference ranks:", res.reference_ranks.tolist())
print("|differences| of M2:", res.contributions["M2"].tolist())

```

and the randomization test and the plot two more:

```
val = res.validate()                    # comparison of ranks with random numbers
print(val.table)
ax = viz.plot_srd(res, val)

```

### 1.3 A short history of SRD

SRD first appeared in analytical chemistry [[1](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2010:srd)], where comparing methods via a reference is natural. The original paper defined the statistic, the data-fusion rules for the reference and the SRD plot. Héberger and Kollár-Hunek [[15](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2011:crrn)] worked out the randomization test: they obtained the distribution of SRD for random rankings by enumeration and simulation with random numbers for small numbers of objects and showed that it is approximately normal for larger ones (from about 13 objects on). Kollár-Hunek and Héberger [[2](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kollarhunek:2013:ties)] extended the procedure to repeated observations and ties by fractional (mid-)ranks and introduced cross-validation, typically sevenfold, with Wilcoxon’s matched-pairs test. Héberger and Škrbić compared SRD with Kendall’s and Spearman’s rank correlations and found it slightly stricter [[16](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2012:qsrr)]; Sipos et al. found SRD and Kendall’s τ nearly equivalent and proposed a combination with the Cayley distance [[17](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sipos:2018:cayley)].

The combination of SRD with variance analysis [[4](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2019:anova), [18](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@racz:2015:qsar), [19](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@racz:2019:ml)] turned cross-validated SRD values into the response of factorial designs: modelling method × performance metric × data split, or validation variant × number of folds × compared method. Gere et al. [[20](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@gere:2021:foodchem)] presented SRD as a general multicriteria decision-making tool for food science, Kalivas, Héberger and Andries [[10](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kalivas:2015:merits)] used it to fuse calibration merits for tuning-parameter selection, and the Kalivas group applied the same idea to consensus outlier detection [[11](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@brownfield:2017:outliers)] and to self-optimized one-class classification combined with ROC curves [[12](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@lemos:2020:oneclass)]. Lourenço and Lebensztajn [[13](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@lourenco:2018:postpareto)] used SRD to reach a consensus of eight MCDM methods in post-Pareto analysis, and Sziklai and Héberger [[21](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2020:apportionment)] compared apportionment and districting methods with it.

Our group extended SRD in four directions. Ipkovich, Héberger and Abonyi [[9](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@ipkovich:2021:parcoord)] used it to order the axes of parallel-coordinate plots, introducing the deviation angle of two variables seen from the reference. Abonyi, Czvetkó, Kosztyán and Héberger [[7](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@abonyi:2022:promethee)] showed that SRD is a special case of the Promethee method and proposed P-SRD together with factor-analytic and sparse-PCA improvements of the GAIA plane; SRD and Promethee were also combined in the Industry 4.0 readiness model of Czvetkó, Honti and Abonyi [[22](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@czvetko:2021:i40)]. Abonyi, Ipkovich, Dörgő and Héberger [[8](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@abonyi:2023:nmf)] combined non-negative matrix factorization with SRD for many-objective ranking, and Ipkovich, Héberger, Sebestyén and Abonyi [[6](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@ipkovich:2024:usrd)] generalized SRD to utility functions (uSRD).

The most recent developments concern validation and software. Sziklai, Baranyi and Héberger [[3](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2025:cv)] compared eighteen variants of cross-validation tests in ranking environments and found Wilcoxon’s test with eight folds the most effective overall, while the Dietterich and Alpaydin 5×2 tests excel at avoiding false positives. Héberger [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)] extended SRD to the non-ranking environment with two value-based measures, DnE and DnM, which keep the randomization test and the cross-validation of SRD but discriminate more finely: SRD is conservative, it cannot separate solutions with equal SRD values and it breaks down when the gold standard cannot be ranked. In the same work he compared SRD with the classical MCDM methods and found none that discriminates from random rankings or tests the differences of its rankings statistically — SRD does both. Building on this, Héberger [[23](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dma)] proposed a standard for multicriteria decision making: a consensus of seven complementary, statistically tested methods instead of the choice of one of the more than two hundred MCDM methods, whose weighting schemes can produce almost any desired ranking. Earlier, Gere, Szakál and Héberger [[24](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@gere:2022:nfl)] had shown that SRD can supply weights that are present in the data. The rSRD package [[14](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2026:rsrd)] made the procedure available in R; before it, the procedure was available as an Excel macro, as MATLAB code by Kalivas, as a Shiny application by Gere, and as a Python script by Bajusz [[25](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@bajusz:srdpy)], as surveyed in [[14](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2026:rsrd)]. An OpenAlex query for the phrase “sum of ranking differences” returned about 490 works in November 2026.

Table [1.1] maps these contributions to the functions of srdkit.



Table 1.1: Published SRD methods and their implementation in srdkit.

|  |
|---|
| Method | Source | srdkit |
|  |
|  |
|  |  |  |
| SRD, data-fusion references, SRD plot | Héberger 2010 [[1](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2010:srd)] | srd, make_reference, viz.plot_srd |
| CRRN randomization test | Héberger and Kollár-Hunek 2011 [[15](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2011:crrn)] | crrn, null_distribution |
| Ties (mid-ranks), CV with Wilcoxon test | Kollár-Hunek and Héberger 2013 [[2](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kollarhunek:2013:ties)] | rank_matrix, cross_validate, CVResult.test |
| SRD-ANOVA, validation variants | Rácz et al. 2015, 2019 [[18](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@racz:2015:qsar),[19](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@racz:2019:ml)]; Héberger and Kollár-Hunek 2019 [[4](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2019:anova)] | srd_anova, anova.multilevel_cv |
| Model-merit fusion | Kalivas, Héberger and Andries 2015 [[10](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kalivas:2015:merits)] | merit_fusion |
| SRD with GPCM | Andrić and Héberger 2015 [[26](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@andric:2015:lipophilicity)] | gpcm_ranking |
| Consensus outlier detection | Brownfield and Kalivas 2017 [[11](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@brownfield:2017:outliers)] | consensus_outliers |
| Inversion numbers (Kendall distance) for method discrimination | Koziol 2013 [[27](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@koziol:2013:inversion)] | distance="kendall", kendall_null_exact |
| Cayley–footrule combination | Sipos et al. 2018 [[17](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sipos:2018:cayley)] | distances.cayley_footrule |
| Post-Pareto analysis | Lourenço and Lebensztajn 2018 [[13](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@lourenco:2018:postpareto)] | post_pareto_srd |
| One-class decisions with ROC | Lemos and Kalivas 2020 [[12](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@lemos:2020:oneclass)] | srd_roc |
| SRD as MCDM tool, transposed problem | Gere et al. 2021, 2022 [[20](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@gere:2021:foodchem),[24](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@gere:2022:nfl)] | srd, mcda_scores |
| SRD-ordered parallel coordinates, deviation angle | Ipkovich, Héberger and Abonyi 2021 [[9](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@ipkovich:2021:parcoord)] | parcoord.angle_order, viz.plot_parallel |
| P-SRD, P-PFA, P-sPCA (Promethee–GAIA) | Abonyi et al. 2022 [[7](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@abonyi:2022:promethee)] | p_srd, promethee.p_pfa, gaia |
| NMF-SRD many-objective ranking, Leiden Ranking | Abonyi et al. 2023 [[8](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@abonyi:2023:nmf)] | nmf_srd_ranking, datasets.load_leiden_ranking |
| uSRD (utility functions) | Ipkovich et al. 2024 [[6](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@ipkovich:2024:usrd)] | usrd, utility |
| Dietterich, Alpaydin, Wilcoxon CV tests | Sziklai, Baranyi and Héberger 2025 [[3](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2025:cv)] | cross_validate(scheme="5x2"), CVResult.test |
| DnE and DnM (non-ranking SRD) | Héberger 2026 [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)] | dne, dnm, value_crrn, cross_validate(measure="dne") |
| COVAT heatmap (every solution as benchmark) | Andrić and Héberger 2017 [[28](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@andric:2017:covat)] | covat, viz.plot_covat |
| SRD-derived weights, weighted reference | Gere, Szakál and Héberger 2022 [[24](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@gere:2022:nfl)] | srd_weights, weighted_reference_srd |
| Consensus framework of seven methods | Héberger 2026 [[23](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dma)] | fair_comparison, method_ranks |
| GPCM with Williams’ttest (WtpW) | Héberger and Rajkó 2002 [[29](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2002:gpcm)]; Steiger 1980 [[30](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@steiger:1980:correlations)] | gpcm.williams_t, gpcm_ranking(test="williams") |
| Power–weakness ratio, sPWR (DRAPE core) | Todeschini et al. 2019 [[31](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@todeschini:2019:drape)]; Consonni et al. 2026 [[32](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@consonni:2026:spwr)] | pwr, spwr, pwr_sequence |
| rSRD features (tie options, heatmap, CV plots), football example | Sziklai et al. 2026 [[14](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2026:rsrd)] | distribution, pairwise_srd, viz, datasets.load_bundesliga |
| Pareto solution with desirable properties, SRD pruning | Costa and Lourenço 2026 [[33](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@costa:2026:pareto)] | post_pareto_srd, mcda |
| Sums of absolute rank differences over groups (SARD), anomaly detection | Zafari, Ekin and Ruggeri 2026 [[34](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@zafari:2026:sard)] | outlook (section [5.8](https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html#x7-720005.8)) |
|  |
|  |
|  |
|  |
|  |
|  |

### 1.4 What is new in this book

Besides implementing the published methods, the package and the book contribute the following; each item is marked as new where it is introduced.

- An exact null distribution of SRD for any nand any tie pattern of the solution and of the reference (section [3.2](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-310003.2)), computed by a transfer-matrix dynamic programme; it replaces enumeration (feasible for about a dozen objects) and simulation, and it yields integer counts that sum to n!.
- Exact moments for tied data from Hoeffding’s combinatorial central limit theorem, giving a tie-aware normal approximation (section [3.3](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-340003.3)).
- The 5% and 95% points of the discrete null distribution reported as the pairs of attainable values that bracket them, with their midpoint as the percentile estimate, both in tables and on SRD plots (section [3.1](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-300003.1)).
- A brute-force check of the metric axioms of rank distances and of the distances derived from correlation coefficients (section [4.1](https://complexsystemsintelligence.github.io/srdkit/book/04-the-srd-family.html#x6-430004.1)).
- New references: the footrule-optimal consensus computed exactly as an assignment problem, the Kemeny consensus, and leave-one-out references that remove the self-influence of a solution on a fused reference (section [2.3](https://complexsystemsintelligence.github.io/srdkit/book/02-foundations.html#x4-160002.3)).
- The exact link between SRD and Promethee stated as a proposition with proof (section [5.2](https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html#x7-590005.2)).
- Soft ranks, weighted SRD with exact scaling by a maximum-cost assignment, exact null distributions of the Kendall, Cayley and Hamming variants, a permutation null and cross-validation for DnE and DnM (chapter [4](https://complexsystemsintelligence.github.io/srdkit/book/04-the-srd-family.html#x6-420004)).
- The corrected resampled t-test, the Friedman test with the critical-difference diagram and a compact letter display for cross-validated SRD values (section [3.4](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-360003.4)); a power analysis of CRRN (section [3.6](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-400003.6)).
- The SRD map and the SRD constellation (section [6.4](https://complexsystemsintelligence.github.io/srdkit/book/06-visualization.html#x8-770006.4)); travelling-salesman orderings of parallel coordinates that minimize the summed SRD or the exact number of crossings (section [6.3](https://complexsystemsintelligence.github.io/srdkit/book/06-visualization.html#x8-760006.3)).
- Segmentation of ranking sequences into regimes and range-dependent agreement profiles (chapter [7](https://complexsystemsintelligence.github.io/srdkit/book/07-segmentation.html#x9-780007)).
- Self-consistent data-driven weights: the iteration SRD → weights → weighted reference → SRD to a fixed point, and SRD-based criterion weights for weighted MCDM methods (section [5.6](https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html#x7-640005.6)); proficiency-test z-scores and leave-one-method-out diagnostics in the consensus framework (section [5.7](https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html#x7-670005.7)).
- Diagnostics (object influence, reference and tie sensitivity, noise robustness), criteria reduction and one-call reports (chapter [9](https://complexsystemsintelligence.github.io/srdkit/book/09-diagnostics-simplification-and-reporting.html#x11-870009)).

### 1.5 The toolbox

![Figure 1.2](https://complexsystemsintelligence.github.io/srdkit/book/main_web0x.svg)

Figure 1.2. The workflow of the toolbox. A reference is chosen or fused, solutions and reference are ranked, SRD is computed and validated twice (randomization test and cross-validation); variants change the transformation, the distance or the reference, and the results feed the visualization, segmentation, fusion and diagnostic tools.

srdkit is organized as in fig. [1.2]. The core (srdkit.core, ranking, reference) computes SRD; distribution and validation implement the two validation steps and anova the variance analysis. The variants are in distances, weighted, value, utility, promethee and nmf; decision-making support in mcda, pareto, weights, tournament and framework; the new tools in segmentation, representation, clustering and diagnostics; plotting in viz. Every function takes the input matrix as a NumPy array or a pandas DataFrame with objects in the rows and solutions in the columns, and the reference as a rule name ("mean", "median", "min", "max", …), a callable, or an external vector. Results are small objects that keep everything needed for the later steps: an SRDResult holds the values, the ranks, the reference and the signed rank differences and offers validate(), cross_validate() and plot(). Plotting functions return the matplotlib axes and accept ax=.

Table 1.2. Notation of the book and of the docstrings.

| Symbol | Meaning | Code |
|---|---|---|
| X=(xij) | input matrix,nobjects (rows)×msolutions (columns) | X |
| y=(yi) | reference (gold standard, benchmark) | reference, result.reference |
| rij,qi | rank of objectiin solutionjand in the reference | result.ranks, result.reference_ranks |
| dij=rij−qi | signed rank difference; \|dij\|is a contribution | result.differences |
| SRDj | sum of ranking differences of solutionj | result.srd |
| ⌊n2∕2⌋ | maximum of SRD without ties | srd_max(n) |
| D | SRD of a random ranking (null distribution) | SRDDistribution |
| XX1, Med, XX19 | 5%, 50% and 95% points of the null distribution (XX1 and XX19: the first and nineteenth vigintile) | percentiles(), brackets() |
| ϕk,ϕ | unicriterion and global net flow of Promethee | promethee_flows |

Conventions. Ranks are ascending (1 for the smallest value) and equal values receive mid-ranks unless stated otherwise; the direction does not matter as long as the solutions and the reference are ranked the same way. Scaled SRD values are reported as fractions or in percent of ⌊n2∕2⌋. Objects are 0-indexed in the code and numbered from 1 in the book.

Installation.pip install srdkit installs the package with its dependencies (NumPy, SciPy, pandas and Matplotlib); the optional extras srdkit[excel] and srdkit[ml] add the readers of spreadsheet files and scikit-learn interoperability. The example scripts of examples/ produce every computed figure of the book and run as notebooks.
