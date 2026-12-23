# A API reference

> This appendix lists every public class and function of srdkit, module by module, with the first sentence of its docstring.

Source: https://complexsystemsintelligence.github.io/srdkit/book/a-api-reference.html

## Appendix A
API reference

This appendix lists every public class and function of srdkit, module by module, with the first sentence of its docstring. The lists are generated from the public names of each module by book/build_api_appendix.py, so they are complete by construction; the full signatures, parameters, and attributes are in the online documentation and in the docstrings (help(srdkit.srd)). The conventions of the API are described in section [1.5](https://complexsystemsintelligence.github.io/srdkit/book/01-introduction.html#x3-100001.5), the notation of the docstrings in table [1.2](https://complexsystemsintelligence.github.io/srdkit/book/01-introduction.html#x3-10002r2).

### A.1 srdkit: Top-level functions and classes



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| srd | function | Sum of ranking differences of every column of X from a reference |
| SRD | class | Scikit-learn-style estimator for the sum of ranking differences |
| SRDResult | class | Outcome of an SRD computation |
| pairwise_srd | function | SRD of every pair of columns, each column taken in turn as the reference |
| srd_max | function | Theoretical maximum of SRD for n objects without ties,⌊n2∕2⌋ |
| make_reference | function | Build the reference vector (or one reference per column for "loo-*") |
| rank_matrix | function | Rank every column (axis=0) or every row (axis=1) of X |
| soft_rank_matrix | function | Soft ranks of every column |
| footrule_consensus | function | Footrule-optimal consensus ranking of the columns of a rank matrix |
| kemeny_consensus | function | Kemeny (Kendall-distance optimal) consensus ranking of the columns of R |
| null_distribution | function | Null distribution of SRD (or of another rank distance) for the given tie patterns |
| footrule_null_exact | function | Exact null distribution of∑ ⁡i\|xπ(i)−yi\|for any tie patterns |
| footrule_null_moments | function | Exact mean and variance of the null distribution (Hoeffding, 1951), any ties |
| SRDDistribution | class | A discrete null distribution of SRD (or of another rank distance) |
| crrn | function | Comparison of ranks with random numbers (randomization test of SRD) |
| CRRNResult | class | Outcome of the comparison of ranks with random numbers |
| cross_validate | function | Cross-validated SRD values |
| CVResult | class | Cross-validated SRD values |
| bootstrap_srd | function | Percentile bootstrap confidence intervals of the scaled SRD values (rows resampled) |
| percentile_table | function | Exact 5%, 25%, 50%, 75% and 95% points (scaled SRD) without ties for a range of n |
| srd_anova | function | Factorial ANOVA (type II sums of squares) |
| weighted_srd | function | Weighted SRD of every column |
| topk_srd | function | SRD restricted to the top-k positions (Fagin et al. location parameter k+1) |
| dne | function | Sum of Euclidean distance differences, DnE (Héberger, 2026) |
| dnm | function | Sum of absolute Manhattan distance differences, DnM (Héberger, 2026) |
| value_srd | function | Value-based SRD (DnM for p=1, DnE for p=2, Chebyshev for p=inf) |
| value_crrn | function | Randomization test of DnE/DnM values; returns a CRRNResult |
| usrd | function | Utility function-based SRD (Ipkovich et al., 2024) |
| promethee_flows | function | Promethee I/II flows |
| p_srd | function | Promethee-based SRD (P-SRD) of every criterion against the global net flow |
| gaia | function | GAIA plane: principal components of the unicriterion net flow matrix |
| nmf_srd_ranking | function | The NMF-SRD multi-objective ranking of Abonyi et al. (2023) |
| order_axes | function | Dispatch: "alphabetical", "srd", "angle", "mds", "tsp", "tsp-crossings" |
| compare_orderings | function | Total crossings of the parallel-coordinate plot for several orderings (the benchmark of the paper) |
| gpcm_ranking | function | Generalized pair-correlation method: pairwise decisions and three rankings |
| merit_fusion | function | Select a model (or a set of equivalent models) by SRD fusion of model merits |
| consensus_outliers | function | Consensus outlier detection by fusing many outlier measures with rank differences |
| srd_roc | function | ROC curve of a one-class decision SRD <= threshold and the Youden-optimal threshold |
| mcda_scores | function | Scores of several MCDM methods (columns), larger is better for every method |
| mcda_ranks | function | Ranks (1 = best) of the alternatives by several MCDM methods |
| nondominated_layers | function | Non-dominated sorting: layer index of every solution (0 = Pareto front), maximization by default |
| post_pareto_srd | function | Post-Pareto selection with SRD |
| segment_rankings | function | Optimal segmentation of a sequence of rankings into stable regimes |
| change_score | function | Scaled SRD between the mean-rank consensus of window rankings before and after every time point |
| local_srd_profile | function | Sliding-window SRD along the reference |
| displacement_segmentation | function | Segments of the reference range with homogeneous displacement of one solution |
| srd_map | function | Classical MDS map of the solutions and the reference (columns dim1, dim2; the reference is centred) |
| constellation | function | Polar SRD constellation: radius = scaled SRD from the reference, angle = signed deviation angle |
| rank_profile | function | Long table (object, solution, rank, reference rank, difference) for bump charts and further analysis |
| soft_srd | function | SRD on soft ranks (expected ranks under Gaussian error with relative standard deviation sigma) |
| srd_linkage | function | Hierarchical clustering of the solutions; returns (linkage matrix, labels) |
| srd_clusters | function | Flat clusters (labels 1..k) of the solutions from the hierarchical tree |
| representative_solutions | function | The k most representative solutions (medoids) and the group of every solution |
| similarity_groups | function | Pairs of solutions whose mutual SRD is significantly small (better than random at level alpha) |
| object_influence | function | Leave-one-object-out influence on the scaled SRD values |
| reference_sensitivity | function | SRD of every solution under several references and the concordance of the resulting orders |
| noise_robustness | function | Stability of the SRD order under Gaussian noise added to every value |
| power_analysis | function | Probability that a solution is found better than random (below XX1) by CRRN |
| reduce_criteria | function | Greedy backward elimination of criteria that do not change the fused reference |
| analyze | function | The complete SRD procedure in one call |
| summarize | function | Summary table: SRD, SRD%, CRRN probabilities and verdict, CV median and IQR, group letters |
| SRDReport | class | Everything an SRD analysis produces (see analyze) |
| fair_comparison | function | The consensus framework of Héberger (2026b) for a fair comparison of alternatives |
| FairComparison | class | Result of fair_comparison |
| covat | function | SRD (or DnE/DnM) of every pair of columns, ordered by increasing column sums |
| method_ranks | function | Ranks (1 = best, mid-ranks for ties) of the alternatives by every method |
| pwr | function | Power, weakness and power–weakness ratio of the alternatives (columns) |
| spwr | function | Smoothed power–weakness ratio (Consonni et al., 2026); see pwr |
| pwr_sequence | function | A sequence of PWR rankings with growing indifference thresholds and its consensus |
| tournament_table | function | Tournament table of the columns of X compared row by row |
| srd_weights | function | Data-driven weights of the columns from an SRD analysis |
| self_weighted_srd | function | Iterate SRD→data-driven weights→weighted reference→SRD to a fixed point (new) |
| weighted_reference_srd | function | SRD against the weighted reference (weighted row mean, or weighted median with method="median") |
| criterion_weights | function | Criterion weights for the MCDM methods of mcda, taken from the data |
|  |
|  |
|  |
|  |
|  |
|  |

### A.2 srdkit.core: The sum of ranking differences



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| SRDResult | class | Outcome of an SRD computation |
| attainable_max | function | Largest footrule distance between rearrangements of the tie patterns of r and q |
| srd | function | Sum of ranking differences of every column of X from a reference |
| pairwise_srd | function | SRD of every pair of columns, each column taken in turn as the reference |
| SRD | class | Scikit-learn-style estimator for the sum of ranking differences |
|  |
|  |
|  |
|  |
|  |
|  |

### A.3 srdkit.ranking: Rank transformation, ties and soft ranks



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| rank_vector | function | Ranks of a 1-D array (1 = smallest when ascending) |
| rank_matrix | function | Rank every column (axis=0) or every row (axis=1) of X |
| tie_blocks | function | Sizes of the tie blocks of a rank (or value) vector, in increasing order of the values |
| midranks_from_blocks | function | Mid-rank values (sorted) of a tie pattern given by block sizes |
| tie_probability | function | Share of tied adjacent positions in the sorted vector, as in the rSRD package |
| rank_normalize | function | Rank-based normalization to[0,1],(r−1)∕(max ⁡r−1) |
| soft_rank_vector | function | Expected ranks of x under independent Gaussian errors with standard deviation sigma |
| soft_rank_matrix | function | Soft ranks of every column |
| orient | function | Flip the columns (or rows) to be minimized so that larger is better everywhere |
|  |
|  |
|  |
|  |
|  |
|  |

### A.4 srdkit.reference: References (gold standards) and consensus rankings



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| footrule_consensus | function | Footrule-optimal consensus ranking of the columns of a rank matrix |
| kemeny_consensus | function | Kemeny (Kendall-distance optimal) consensus ranking of the columns of R |
| make_reference | function | Build the reference vector (or one reference per column for "loo-*") |
| reference_name | function | A short label of a reference specification (used in tables and plots) |
|  |
|  |
|  |
|  |
|  |
|  |

### A.5 srdkit.distribution: Null distributions



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| SRDDistribution | class | A discrete null distribution of SRD (or of another rank distance) |
| NormalSRD | class | Normal approximation with exact first two moments (continuous) |
| footrule_null_exact | function | Exact null distribution of∑ ⁡i\|xπ(i)−yi\|for any tie patterns |
| footrule_null_enumerate | function | Brute-force enumeration of all n! arrangements (reference implementation, n <= 10) |
| footrule_null_moments | function | Exact mean and variance of the null distribution (Hoeffding, 1951), any ties |
| footrule_null_normal | function | Normal approximation with exact moments for the given tie patterns |
| random_ranking_with_ties | function | A random ranking of n objects in which adjacent positions are tied with the given probability |
| footrule_null_monte_carlo | function | Monte Carlo null distribution with the options of the rSRD package |
| kendall_null_exact | function | Exact distribution of the number of discordant pairs (Mahonian numbers) |
| cayley_null_exact | function | Exact distribution of the Cayley distance n - #cycles (Stirling numbers of the first kind) |
| hamming_null_exact | function | Exact distribution of the Hamming distance n - #fixed points (rencontres numbers) |
| distance_null_monte_carlo | function | Permutation null distribution of any rank distance (keeps both tie patterns) |
| null_distribution | function | Null distribution of SRD (or of another rank distance) for the given tie patterns |
|  |
|  |
|  |
|  |
|  |
|  |

### A.6 srdkit.validation: CRRN, cross-validation and tests



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| CRRNResult | class | Outcome of the comparison of ranks with random numbers |
| crrn | function | Comparison of ranks with random numbers (randomization test of SRD) |
| CVResult | class | Cross-validated SRD values |
| cross_validate | function | Cross-validated SRD values |
| bootstrap_srd | function | Percentile bootstrap confidence intervals of the scaled SRD values (rows resampled) |
| compact_letters | function | Compact letter display by the insert-and-absorb algorithm (Piepho, 2004) |
| classify | function | Verdicts (similar/random/reversed) of scaled SRD values for n objects without ties |
| percentile_table | function | Exact 5%, 25%, 50%, 75% and 95% points (scaled SRD) without ties for a range of n |
| PERCENTILES | constant | dict constant |
| VERDICTS | constant | tuple constant |
|  |
|  |
|  |
|  |
|  |
|  |

### A.7 srdkit.anova: SRD and analysis of variance



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| anova | function | Factorial ANOVA (type II sums of squares) |
| posthoc | function | Pairwise comparisons of the levels of one factor: "tukey" (HSD), "bonferroni" or "scheffe" |
| levene | function | Levene’s test (median-centred, Brown-Forsythe) of equal variances across the levels of factor |
| srd_long | function | Long table from cross-validation results |
| multilevel_cv | function | The design of Héberger and Kollár-Hunek (2019): CV variant x number of folds x solution, as a long table |
| split_factors | function | Split composite solution names ("PLS\|RMSE") into separate factor columns for a multi-level ANOVA |
|  |
|  |
|  |
|  |
|  |
|  |

### A.8 srdkit.distances: Rank distances



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| footrule | function | Spearman’s footrule (SRD): sum of absolute rank differences |
| spearman | function | Sum of squared rank differences (the numerator of Spearman’s rho) |
| euclidean | function | Euclidean (L2) rank distance, the square root of the Spearman distance (a metric) |
| kendall | function | Kendall (Kemeny) distance: discordant pairs, and 1/2 for every pair tied in exactly one ranking |
| cayley | function | Cayley distance: minimum number of transpositions turning one ranking into the other |
| ulam | function | Ulam distance: n minus the length of the longest increasing subsequence |
| hamming | function | Number of objects whose ranks differ |
| chebyshev | function | Largest absolute rank difference |
| lp_distance | function | TheLprank distance (sum \|r - q\|^p)^(1/p) as a function |
| topk_footrule | function | Footrule between two top-k lists with location parameterℓ(Fagin et al., 2003) |
| cayley_footrule | function | Convex combination of the normalized footrule and Cayley distances (between 0 and 1) |
| correlation_distance | function | A distance derived from a rank correlation coefficient, as a function f(r, q) |
| check_metric | function | Brute-force check of the metric axioms of a rank distance for small n |
| get_distance | function | Return (function, name) for a distance name or callable |
| distance_max | function | Largest value of a rank distance for n objects without ties (normalizing constant) |
| distance_matrix | function | Pairwise distance matrix between the columns of a rank matrix |
|  |
|  |
|  |
|  |
|  |
|  |

### A.9 srdkit.weighted: Weighted and top-k SRD



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| position_weights | function | Position weights delta_1..delta_n (position 1 = rank 1) |
| weighted_footrule | function | Generalized (weighted) footrule between two rank vectors |
| weighted_max | function | Largest weighted footrule over all rearrangements of r (maximum-cost assignment) |
| weighted_srd | function | Weighted SRD of every column |
| topk_srd | function | SRD restricted to the top-k positions (Fagin et al. location parameter k+1) |
| object_weight_profile | function | Share of every object in the SRD of every solution (columns sum to one) |
|  |
|  |
|  |
|  |
|  |
|  |

### A.10 srdkit.value: Value-based SRD (DnE, DnM)



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| value_srd | function | Value-based SRD (DnM for p=1, DnE for p=2, Chebyshev for p=inf) |
| dne | function | Sum of Euclidean distance differences, DnE (Héberger, 2026) |
| dnm | function | Sum of absolute Manhattan distance differences, DnM (Héberger, 2026) |
| value_null | function | Null distribution of a value-based SRD (normalized units, scale 1) |
| value_crrn | function | Randomization test of DnE/DnM values; returns a CRRNResult |
| pairwise_value_srd | function | Value-based dissimilarity of every pair of columns (each column as reference in turn) |
|  |
|  |
|  |
|  |
|  |
|  |

### A.11 srdkit.utility: Utility function-based SRD (uSRD)



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| minmax | function | Min-max scaling to [0, 1] |
| minmax_p | function | Min-max scaling in the p-norm: (x - min) / \|\|x - min\|\|_p |
| compare_with_leader | function | x / max(x) |
| level_scale | function | (x - mean) / mean |
| standardize | function | z-scores |
| pareto_scale | function | (x - mean) / sqrt(std) |
| unit_length | function | x / \|\|x\|\|_2 |
| log_center | function | log10(x) - mean(log10(x)) (positive data) |
| boxcox | function | Box-Cox transformation (positive data); lam=None estimates it by maximum likelihood |
| yeojohnson | function | Yeo-Johnson transformation; lam=None estimates it by maximum likelihood |
| logistic | function | Logistic (sigmoid) utility 1 / (1 + exp(-(x - center)/scale)) (defaults: median and IQR/2) |
| ecdf | function | Empirical cumulative distribution function value of every element (a quantile utility) |
| derringer | function | Derringer-Suich desirability |
| derringer_percentile | function | Derringer desirability with the zone limits set at percentiles of the data |
| harrington | function | Harrington’s one-sided desirability exp ⁡(−exp ⁡(−z)), with low and high mapped to the desirabilities 0.2 and 0.8 (kind="smaller" mirrors it) |
| transform | function | Apply single-attribute utilities column by column |
| is_rank_preserving | function | Eq |
| multiplicative_constant | function | Scaling constantωof the multiplicative utility,1+ω=∏ ⁡j(1+ωwj) |
| aggregate | function | Aggregate a utility matrix row by row into the reference (gold standard) |
| usrd | function | Utility function-based SRD (Ipkovich et al., 2024) |
|  |
|  |
|  |
|  |
|  |
|  |

### A.12 srdkit.promethee: Promethee, GAIA and P-SRD



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| preference | function | Preference degree of a difference (or array of differences) |
| PrometheeResult | class | Flows of Promethee: phi_plus, phi_minus, phi (net) and the unicriterion flows unicriterion |
| promethee | function | Promethee I/II flows |
| srd_promethee_identity | function | Largest deviation between the usual-criterion unicriterion flows and (2 r - n - 1)/(n - 1) |
| p_srd | function | Promethee-based SRD (P-SRD) of every criterion against the global net flow |
| GAIAResult | class | GAIAResult(scores: ’pd.DataFrame’, loadings: ’pd.DataFrame’, explained: ’np.ndarray’, decision_stick: ’np.ndarray’, sparse: ’bool’ = False) |
| gaia | function | GAIA plane: principal components of the unicriterion net flow matrix |
| sparse_pca | function | Sparse loadings by the truncated power method with deflation (exactly n_nonzero per component) |
| index_of_sparseness | function | Index of sparseness(VaVs∕Vo2)⋅(#0∕(np))of sparse loadings V |
| msa | function | Kaiser’s measure of sampling adequacy: overall value and one value per criterion |
| varimax | function | Varimax rotation of a loading matrix |
| principal_factors | function | Principal component factoring of the correlation matrix (optionally varimax rotated); loadings and communalities |
| p_pfa | function | Criteria reduction by principal factoring (P-PFA, Abonyi et al. 2022) |
|  |
|  |
|  |
|  |
|  |
|  |

### A.13 srdkit.mcda: MCDM scores



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| saw | function | Simple additive weighting on min-max normalized criteria |
| wpm | function | Weighted product model (positive data): product of (x/max)^w (benefit) and (min/x)^w (cost) |
| topsis | function | TOPSIS closeness coefficient (vector normalization, Euclidean distances) |
| vikor | function | VIKOR; the score is -Q (larger is better) |
| moora | function | MOORA ratio system: weighted vector-normalized benefits minus costs |
| tchebycheff | function | Weighted Tchebycheff distance to the ideal point on normalized criteria (score = -distance) |
| desirability_index | function | Weighted geometric mean of linear (Derringer, s = 1) desirabilities |
| quality_loss | function | Taguchi-type quadratic quality loss from the ideal (score = -loss) |
| borda | function | Weighted Borda count: weighted sum of the criterion ranks (larger = better) |
| copeland | function | Copeland score: weighted pairwise majority wins minus losses |
| promethee_ii | function | Promethee II net flow (see promethee) |
| objective_weights | function | Classical "objective" criterion weights of a decision matrix (rows = alternatives) |
| mcda_scores | function | Scores of several MCDM methods (columns), larger is better for every method |
| mcda_ranks | function | Ranks (1 = best) of the alternatives by several MCDM methods |
|  |
|  |
|  |
|  |
|  |
|  |

### A.14 srdkit.pareto: Pareto analysis



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| dominates | function | Whether a dominates b (maximization) |
| nondominated_layers | function | Non-dominated sorting: layer index of every solution (0 = Pareto front), maximization by default |
| pareto_front | function | Boolean mask of the non-dominated solutions |
| relative_entropy | function | Relative entropy of the rank (layer) frequencies, eq |
| hypervolume | function | Hypervolume dominated by the Pareto front (maximization); exact in 2-D, Monte Carlo above |
| post_pareto_srd | function | Post-Pareto selection with SRD |
|  |
|  |
|  |
|  |
|  |
|  |

### A.15 srdkit.weights: Weights taken from the data



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| group_srd_values | function | Group SRD values along the line (1 = group of the smallest values) |
| srd_weights | function | Data-driven weights of the columns from an SRD analysis |
| weighted_reference_srd | function | SRD against the weighted reference (weighted row mean, or weighted median with method="median") |
| SelfWeightedResult | class | Result of self_weighted_srd |
| self_weighted_srd | function | Iterate SRD→data-driven weights→weighted reference→SRD to a fixed point (new) |
| criterion_weights | function | Criterion weights for the MCDM methods of mcda, taken from the data |
|  |
|  |
|  |
|  |
|  |
|  |

### A.16 srdkit.tournament: Tournament tables and power-weakness ratios



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| tournament_table | function | Tournament table of the columns of X compared row by row |
| pwr | function | Power, weakness and power–weakness ratio of the alternatives (columns) |
| spwr | function | Smoothed power–weakness ratio (Consonni et al., 2026); see pwr |
| pwr_sequence | function | A sequence of PWR rankings with growing indifference thresholds and its consensus |
|  |
|  |
|  |
|  |
|  |
|  |

### A.17 srdkit.framework: Consensus framework for fair comparison



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| CovatResult | class | Every column as the benchmark of the others once (Andrić and Héberger, 2017) |
| covat | function | SRD (or DnE/DnM) of every pair of columns, ordered by increasing column sums |
| method_scores | function | Raw scores of the alternatives (columns of X) by the consensus methods |
| method_ranks | function | Ranks (1 = best, mid-ranks for ties) of the alternatives by every method |
| friedman_concordance | function | Friedman test of a rank table (alternatives x methods) and Kendall’sW |
| kendall_distance_matrix | function | Normalized Kendall distances(1−τb)∕2between the columns (methods) of a rank table |
| adjacent_order | function | Order of methods minimizing the summed absolute rank differences of neighbours |
| pairwise_alternatives | function | Pairwise tests of the alternatives on their ranks across the methods |
| FairComparison | class | Result of fair_comparison |
| fair_comparison | function | The consensus framework of Héberger (2026b) for a fair comparison of alternatives |
|  |
|  |
|  |
|  |
|  |
|  |

### A.18 srdkit.nmf: NMF-SRD multi-objective ranking



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| nmf | function | Non-negative matrix factorization X ~ W H with optional L2 penalties |
| select_objectives_srd | function | Remove the objectives that SRD ranks randomly or reversely (iteratively) |
| nmf_srd_ranking | function | The NMF-SRD multi-objective ranking of Abonyi et al. (2023) |
| pca_pareto_ranking | function | The PCA alternative used for comparison in the paper (scores may mix conflicting objectives) |
|  |
|  |
|  |
|  |
|  |
|  |

### A.19 srdkit.parcoord: SRD-ordered parallel coordinates



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| crossings | function | Number of line crossings between two adjacent axes (discordant pairs of objects) |
| crossing_matrix | function | Crossings of every pair of variables (on ranks) |
| total_crossings | function | Total number of crossings of a parallel-coordinate plot with the given axis order |
| kendall_crossings | function | The estimate(1−τ)N(N−1)∕4of the crossings (exact without ties) |
| deviation_angle | function | Deviation angle (degrees) of two variables seen from the reference (law of cosines) |
| angle_matrix | function | Deviation angles of every pair of variables (reference = vertex) |
| srd_order | function | Classical SRD order: the variables sorted by their SRD from the reference; positions = SRD values |
| angle_order | function | Deviation-angle ordering of Ipkovich, Héberger and Abonyi (2021) |
| mds_order | function | Order by the first coordinate of classical MDS of the Kendall dissimilarity 1 - tau |
| tsp_order | function | Axis order minimizing the summed SRD (or the exact crossings) of adjacent axes |
| order_axes | function | Dispatch: "alphabetical", "srd", "angle", "mds", "tsp", "tsp-crossings" |
| compare_orderings | function | Total crossings of the parallel-coordinate plot for several orderings (the benchmark of the paper) |
|  |
|  |
|  |
|  |
|  |
|  |

### A.20 srdkit.gpcm: Pair-correlation method



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| pcm_table | function | The PCM contingency counts A, B, C, D of two predictors against y |
| williams_t | function | Williams’ t test ofr(x1,y)=r(x2,y)for dependent correlations (Steiger, 1980, Eq |
| pcm_test | function | PCM decision between two predictors |
| gpcm | function | Generalized pair-correlation method: pairwise decisions and three rankings |
|  |
|  |
|  |
|  |
|  |
|  |

### A.21 srdkit.fusion: Data fusion with SRD



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| merit_fusion | function | Select a model (or a set of equivalent models) by SRD fusion of model merits |
| consensus_outliers | function | Consensus outlier detection by fusing many outlier measures with rank differences |
| srd_roc | function | ROC curve of a one-class decision SRD <= threshold and the Youden-optimal threshold |
| merits_from_cv | function | Build a merit table (rows = merits, columns = models) from cross-validated predictions |
|  |
|  |
|  |
|  |
|  |
|  |

### A.22 srdkit.segmentation: Segmentation



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| optimal_partition | function | Exact optimal partition of 0..T into n_segments contiguous segments |
| segment_costs | function | Cost matrix C[a, b] = summed footrule of the rankings R[a:b] from their consensus |
| RankingSegmentation | class | Result of segment_rankings |
| segment_rankings | function | Optimal segmentation of a sequence of rankings into stable regimes |
| change_score | function | Scaled SRD between the mean-rank consensus of window rankings before and after every time point |
| local_srd_profile | function | Sliding-window SRD along the reference |
| piecewise_constant | function | Least-squares optimal piecewise-constant segmentation of a 1-D signal (boundaries, segment means) |
| displacement_segmentation | function | Segments of the reference range with homogeneous displacement of one solution |
|  |
|  |
|  |
|  |
|  |
|  |

### A.23 srdkit.representation: Representations



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| classical_mds | function | Classical (Torgerson) MDS of a distance matrix; coordinates and eigenvalues |
| srd_map | function | Classical MDS map of the solutions and the reference (columns dim1, dim2; the reference is centred) |
| constellation | function | Polar SRD constellation: radius = scaled SRD from the reference, angle = signed deviation angle |
| rank_profile | function | Long table (object, solution, rank, reference rank, difference) for bump charts and further analysis |
| soft_srd | function | SRD on soft ranks (expected ranks under Gaussian error with relative standard deviation sigma) |
| srd_fingerprint | function | Per-object contribution profile of every solution (objects x solutions), optionally as shares of SRD |
|  |
|  |
|  |
|  |
|  |
|  |

### A.24 srdkit.clustering: Grouping of solutions



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| dissimilarity | function | Pairwise dissimilarity of the columns: "srd" (normalized footrule), "kendall", "dne", "dnm" |
| srd_linkage | function | Hierarchical clustering of the solutions; returns (linkage matrix, labels) |
| srd_clusters | function | Flat clusters (labels 1..k) of the solutions from the hierarchical tree |
| kmedoids | function | Partitioning around medoids on a dissimilarity matrix; returns medoid indices and labels |
| representative_solutions | function | The k most representative solutions (medoids) and the group of every solution |
| similarity_groups | function | Pairs of solutions whose mutual SRD is significantly small (better than random at level alpha) |
|  |
|  |
|  |
|  |
|  |
|  |

### A.25 srdkit.diagnostics: Diagnostics, power and simplification



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| kendall_w | function | Kendall’s coefficient of concordance of rankings in the columns of orders (rows = items) |
| object_influence | function | Leave-one-object-out influence on the scaled SRD values |
| reference_sensitivity | function | SRD of every solution under several references and the concordance of the resulting orders |
| tie_sensitivity | function | Scaled SRD under different tie conventions |
| noise_robustness | function | Stability of the SRD order under Gaussian noise added to every value |
| power_analysis | function | Probability that a solution is found better than random (below XX1) by CRRN |
| required_n | function | Smallest number of objects for which a solution with correlation rho is detected with the given power |
| reduce_criteria | function | Greedy backward elimination of criteria that do not change the fused reference |
|  |
|  |
|  |
|  |
|  |
|  |

### A.26 srdkit.report: Reports



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| summarize | function | Summary table: SRD, SRD%, CRRN probabilities and verdict, CV median and IQR, group letters |
| SRDReport | class | Everything an SRD analysis produces (see analyze) |
| analyze | function | The complete SRD procedure in one call |
|  |
|  |
|  |
|  |
|  |
|  |

### A.27 srdkit.simulate: Simulated data



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| make_method_comparison | function | Methods measuring a latent property with increasing noise |
| mallows | function | Rankings from the Mallows modelP(π)∝e−𝜃dK(π,π0)(repeated insertion model) |
| perturb_ranking | function | Adjacent-swap perturbations of the identity ranking (scenarios of Sziklai et al., 2025) |
| make_ranking_sequence | function | A sequence of T rankings of n objects with regime changes at change_points |
| make_decision_problem | function | Alternatives on criteria driven by n_groups latent factors |
|  |
|  |
|  |
|  |
|  |
|  |

### A.28 srdkit.datasets: Data sets



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| load_co2 | function | Greenhouse gas emissions by sector and economic indicators of 146 countries (2018) |
| small_example | function | An illustrative table: five methods estimate a property of eight samples; the last vector is the reference |
| calibration_merits | function | Merits of ridge-regression calibration models along the ridge path (rows = merits, columns = models) |
| outlier_measures | function | Outlier measures (rows) of simulated samples (columns) with planted outliers |
| load_bundesliga | function | Game statistics of the 18 Bundesliga teams in the 2020/21 season |
| load_leiden_ranking | function | Indicators of the 1176 universities of the CWTS Leiden Ranking 2020 |
| LEIDEN_GROUPS | constant | dict constant |
| make_method_comparison | function | Methods measuring a latent property with increasing noise |
| make_ranking_sequence | function | A sequence of T rankings of n objects with regime changes at change_points |
| make_decision_problem | function | Alternatives on criteria driven by n_groups latent factors |
| mallows | function | Rankings from the Mallows modelP(π)∝e−𝜃dK(π,π0)(repeated insertion model) |
| SECTORS | constant | dict constant |
|  |
|  |
|  |
|  |
|  |
|  |

### A.29 srdkit.viz: Static visualizations



|  |
|---|
| Name | Kind | Description |
|  |
|  |
|  |  |  |
| plot_srd | function | The classical SRD plot (Héberger, 2010) |
| plot_distribution | function | Plot a null distribution (pmf or cdf) and optionally mark observed values |
| plot_heatmap | function | Heatmap of a pairwise SRD (or other dissimilarity) matrix; cluster reorders by optimal leaf ordering |
| plot_contributions | function | Heatmap of the absolute rank differences (objects x solutions, solutions in SRD order) |
| plot_rank_flow | function | Bump chart: the ranks of the objects in the reference and in the selected solutions |
| plot_report | function | Four-panel overview of an SRDReport: SRD plot, CV boxes, heatmap, constellation |
| plot_cv | function | Box plots of cross-validated SRD values in the order of their medians |
| plot_cd | function | Critical difference diagram (Demšar, 2006) from friedman |
| plot_anova_means | function | Means with 95% confidence intervals of the SRD values by factor (and lines by by) |
| plot_influence | function | Heatmap of the leave-one-object-out changes of the scaled SRD (largest absolute effects first) |
| plot_power | function | Power curves of the CRRN test (rows = n, columns = correlation with the reference) |
| plot_srd_map | function | Scatter of an srd_map embedding; the reference is a green star at the origin |
| plot_constellation | function | Polar SRD constellation: the reference at the centre, every solution at its exact scaled SRD |
| plot_dendrogram | function | Dendrogram of the solutions from pairwise SRD-type dissimilarities |
| plot_parallel | function | Parallel coordinates of the ranks with SRD-based axis order (Ipkovich, Héberger and Abonyi, 2021) |
| plot_local_profile | function | Sliding-window SRD of the solutions along the reference (output of local_srd_profile) |
| plot_ranking_sequence | function | Ranks of the objects over time with the segment boundaries of segment_rankings |
| plot_change_score | function | Profile of change_score |
| plot_gaia | function | GAIA plane: alternatives as points (coloured by the net flow), criteria as axes, the decision stick in red |
| plot_pareto_layers | function | Two objectives (first two columns) coloured by the non-dominated sorting layer |
| plot_utilities | function | Utility (transformation) functions evaluated on the values x |
| plot_displacement | function | Contributions \|r - q\| of one solution along the reference, with optional segment means |
| plot_covat | function | Heatmap of a CovatResult, rows/columns ordered by increasing sums |
| plot_consensus | function | Mean ranks of the alternatives with their spread across the methods |
| plot_method_parallel | function | Parallel coordinates of the method rankings, axes in the optimal adjacent order |
| plot_fair_comparison | function | Two panels: consensus of the alternatives and the parallel coordinates of the methods |
| plot_pwr_sequence | function | Ranks of the alternatives along a pwr_sequence (thresholds on the x axis) |
| plot_weights | function | Bar chart of data-driven weights (coloured by group when given) |
|  |
|  |
|  |
|  |
|  |
|  |
