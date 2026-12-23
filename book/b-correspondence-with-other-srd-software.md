# B Correspondence with other SRD software

> SRD has been implemented several times since 2010. This appendix lists the implementations we are aware of and maps their main functions to srdkit, so that published analyses can be reproduced and checked.

Source: https://complexsystemsintelligence.github.io/srdkit/book/b-correspondence-with-other-srd-software.html

## Appendix B
Correspondence with other SRD software

SRD has been implemented several times since 2010. This appendix lists the implementations we are aware of and maps their main functions to srdkit, so that published analyses can be reproduced and checked. The addresses were valid in November 2026.

### B.1 Implementations

Excel macro.

The original implementation by Héberger and Kollár-Hunek, a Microsoft Excel macro with the randomization test and cross-validation; available from [http://aki.ttk.hu/srd/](http://aki.ttk.hu/srd/) together with macros for DnE, DnM, PCM and GPCM [[23](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dma)]. The DnE and DnM codes are also in the supplementary material of [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)].

rSRD.

The R package of Staudacher, Sziklai and Olsson on CRAN (version 0.2.0, June 2026) [[14](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2026:rsrd)], with a C++ core for the null distributions and cross-validation.

MATLAB.

Codes by Kalivas for SRD and for one-class classification with SRD and ROC curves [[12](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@lemos:2020:oneclass)], and the MATLAB/Octave toolbox of SRD-ordered parallel coordinates, [https://github.com/abonyilab/parcoord](https://github.com/abonyilab/parcoord) [[79](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@abonyilab:parcoord)].

Python and web.

The srdpy script of Bajusz [[25](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@bajusz:srdpy)] and Gere’s Shiny application “SRD online” at
[https://attilagere.shinyapps.io/srdonline/](https://attilagere.shinyapps.io/srdonline/), both with some limitations [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)].

### B.2 rSRD and srdkit

Table [B.1] maps the exported functions of rSRD to srdkit. In srdkit the reference is always a separate argument (a rule name, a callable or a vector). The main difference is in the null distribution: calculateSRDDistribution simulates; its option "f" (the observed tie patterns of both vectors) is the permutation null that srdkit computes exactly (section [3.2](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-310003.2)), the other options are reproduced by footrule_null_monte_carlo(option=...) (section [3.3](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-340003.3)).



Table B.1: rSRD functions and their srdkit counterparts.

|  |
|---|
| rSRD | srdkit |
|  |
|  |
|  |  |
| calculateSRDValues | srd(X, reference=...); values in .srd, scaled in .normalized (alias .scaled) |
| calculateSRDDistribution | null_distribution (exact), footrule_null_monte_carlo(option="n"\|"r"\|"t"\|"p"\|"d"\|"f") |
| plotPermTest | viz.plot_srd(result, result.validate()) |
| calculateCrossValidation | cross_validate and CVResult.test(test="wilcoxon"\|"dietterich"\|"alpaydin") |
| plotCrossValidation | viz.plot_cv |
| plotHeatmapSRD | viz.plot_heatmap(pairwise_srd(X)), viz.plot_covat(covat(X)) |
| utilsCreateReference | make_reference(X, method=...) |
| utilsCalculateRank, utilsRankingMatrix | ranking.rank_vector, rank_matrix |
| utilsMaxSRD | srd_max, core.attainable_max |
| utilsTieProbability | ranking.tie_probability |
| utilsDetailedSRD | SRDResult.differences, SRDResult.contributions |
| utilsCalculateDistance | distances.footrule and the other distances of section [4.1](https://complexsystemsintelligence.github.io/srdkit/book/04-the-srd-family.html#x6-430004.1) |
| utilsPreprocessDF | ranking.orient (directions), utility.transform |
|  |
|  |
|  |
|  |
|  |
|  |

### B.3 Other implementations and srdkit

Excel macro.

The SRD sheet corresponds to srd with a row-rule reference; the macro’s random-number distribution to null_distribution (exact for any n and ties); its cross-validation sheets to cross_validate(scheme="contiguous") or "random". The DnE and DnM macros correspond to dne, dnm and value_crrn; the PCM and GPCM macros to gpcm.pcm_test and gpcm_ranking(test="ce"|"williams").

parcoord (MATLAB/Octave).

The ordering by SRD and deviation angle is parcoord.angle_order, ported faithfully from the authors’ code; the plots are viz.plot_parallel(method="angle").

Kalivas’ MATLAB codes.

Model-merit fusion is merit_fusion, one-class decisions with ROC curves srd_roc, consensus outliers consensus_outliers.

srdpy and SRD online.

Both compute SRD with the row-average or an external reference and the simulated random distribution; srd and crrn give the same values, with the exact distribution.

### B.4 Reproducing published numbers

Small differences between implementations have three sources: the tie convention (mid-ranks in all implementations listed here), the randomization distribution (simulated with a finite number of draws everywhere except in srdkit, which is exact; the reported 5% point can therefore differ by one attainable value near a discrete step; rSRD reports the inner value of the bracket of section [3.1](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-300003.1)), and the random splits of cross-validation (fix random_state to reproduce srdkit results). The test suite of srdkit checks the exact distributions against enumeration and against OEIS A062869 [[41](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@oeis:a062869)], and the moments against the formulas of Diaconis and Graham [[39](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@diaconis:1977:footrule)].
