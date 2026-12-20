<p align="center"><img src="https://raw.githubusercontent.com/ComplexSystemsIntelligence/srdkit/main/docs/_static/banner.png" alt="srdkit: sum of ranking differences in Python"></p>

# srdkit: sum of ranking differences in Python

[![tests](https://github.com/ComplexSystemsIntelligence/srdkit/actions/workflows/ci.yml/badge.svg)](https://github.com/ComplexSystemsIntelligence/srdkit/actions/workflows/ci.yml)
[![docs](https://img.shields.io/badge/docs-gallery%20%2B%20API-285780)](https://complexsystemsintelligence.github.io/srdkit)
[![book](https://img.shields.io/badge/book-PDF%20%C2%B7%20EPUB%20%C2%B7%20web-D55E00)](https://complexsystemsintelligence.github.io/srdkit/book.html)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24650550.svg)](https://doi.org/10.5281/zenodo.24650550)
[![PyPI](https://img.shields.io/pypi/v/srdkit.svg)](https://pypi.org/project/srdkit/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/ComplexSystemsIntelligence/srdkit/blob/main/LICENSE)

**srdkit** compares methods, models, laboratories, experts or alternatives
fairly. The sum of ranking differences (SRD) of Héberger
([TrAC 29: 101–109, 2010](https://doi.org/10.1016/j.trac.2009.09.009)) ranks
every solution and a reference — a gold standard or a consensus fused from the
data — and sums the absolute rank differences. Two statistical validations
follow: a randomization test (comparison of ranks with random numbers, CRRN)
and cross-validation. SRD needs no weights, and the classical multicriteria
decision-making (MCDM) methods offer no such validation of their rankings
(Héberger, [Anal. Chim. Acta 1381: 344649, 2026](https://doi.org/10.1016/j.aca.2025.344649)).

How does srdkit compare with other packages for sum of ranking differences? See [choosing a package](https://complexsystemsintelligence.github.io/srdkit/choosing.html).

The package implements the published SRD methods — of Héberger and co-workers,
of the authors' group and of others — and adds new ones.

| Module | Contents |
|---|---|
| `srdkit.core`, `ranking`, `reference` | SRD with mid-ranks, every data-fusion reference (mean, median, min, max, mixed, trimmed, weighted, mean rank), footrule-optimal and Kemeny consensus, leave-one-out references, pairwise SRD, a scikit-learn style estimator |
| `srdkit.distribution`, `validation`, `anova` | **exact null distribution for any number of objects and any ties** (new), exact moments, rSRD-compatible Monte Carlo options; CRRN; cross-validation (random, k-fold, contiguous, LOO, bootstrap, 5x2) with Wilcoxon, Dietterich, Alpaydin, Nadeau–Bengio, sign and permutation tests; Friedman test, critical differences, letter displays; SRD-ANOVA |
| `srdkit.distances`, `weighted`, `value`, `utility` | Kendall, Cayley, Ulam, Hamming, Spearman, Chebyshev and Cayley–footrule distances with exact nulls; weighted and top-k SRD with exact normalization; soft ranks; **DnE and DnM** beyond the ranks with randomization test and cross-validation; utility-based SRD (uSRD) |
| `srdkit.promethee`, `mcda`, `pareto`, `nmf` | Promethee II, P-SRD, GAIA, sparse GAIA, P-PFA; eleven MCDM methods and objective weights; non-dominated sorting, post-Pareto SRD; NMF-SRD many-objective ranking |
| `srdkit.weights`, `tournament`, `framework` | SRD-derived weights and weighted references (Gere et al. 2022), self-consistent weighting (new); power–weakness ratio and sPWR; **the seven-method consensus framework of Héberger (2026)** — SRD, DnE, DnM, COVAT heatmap, CEpW, WtpW, DRAPE/PWR — with Friedman, Wilcoxon and leave-one-method-out tests |
| `srdkit.parcoord`, `representation`, `clustering`, `viz` | SRD-ordered parallel coordinates with the deviation angle (Ipkovich et al. 2021) and crossing-minimal orderings; SRD maps and constellations; heatmaps, dendrograms, similarity groups; all plots |
| `srdkit.segmentation`, `fusion`, `gpcm` | regimes of ranking sequences, range-dependent agreement; model-merit fusion, consensus outliers, SRD-ROC; PCM and GPCM with conditional exact and Williams' tests |
| `srdkit.diagnostics`, `report` | object influence, reference and tie sensitivity, noise robustness, power analysis, criteria reduction; the one-call report |

## Installation

```bash
pip install srdkit
```

Python ≥ 3.10; depends on numpy, scipy, pandas and matplotlib.

## Quick start

```python
import srdkit as sk

X, y = sk.datasets.small_example()            # 8 objects (rows), 5 solutions (columns), a gold standard
res = sk.srd(X, reference=y)                  # or reference="mean", "max", "min", "mixed", ...
val = res.validate()                          # exact randomization test: similar / random / reversed
cv = res.cross_validate(n_folds=8)            # uncertainties
print(cv.test())                              # Wilcoxon tests of neighbouring solutions
sk.viz.plot_srd(res, val)                     # the classical SRD plot

sk.dne(X, reference=y)                        # beyond ranks: sum of Euclidean distance differences
fc = sk.fair_comparison(X, reference=y)       # tested consensus of seven complementary methods
print(fc.summary())
print(sk.analyze(X, reference=y).to_markdown())   # the whole analysis as a report
```

## Documentation and book

* Documentation with the example gallery and the API: https://complexsystemsintelligence.github.io/srdkit
* The book *Sum of Ranking Differences in Python: The srdkit toolbox* (CC BY 4.0):
  [read online](https://complexsystemsintelligence.github.io/srdkit/book/) ·
  [PDF](https://complexsystemsintelligence.github.io/srdkit/srdkit-book.pdf) ·
  [EPUB](https://complexsystemsintelligence.github.io/srdkit/srdkit-book.epub).
  It is built from `book/` (PDF with XeLaTeX, web and EPUB editions with tex4ht:
  `python book/web/make_web.py`, `python book/epub/make_epub.py`);
  every computed figure comes from a script of the gallery.

## Citing

K. Héberger, Á. Ipkovich, J. Abonyi, *srdkit: sum of ranking differences in Python*, 2026,
[doi:10.5281/zenodo.24650550](https://doi.org/10.5281/zenodo.24650550) (all versions; version 1.0: [doi:10.5281/zenodo.24650551](https://doi.org/10.5281/zenodo.24650551)).
Please cite also the original publications of the methods you use; see `CITATION.cff` and the
[citing page](https://complexsystemsintelligence.github.io/srdkit/citing.html).

## Acknowledgement

Supported by the National Research, Development and Innovation Office of Hungary (NKFIH) through the
OTKA 143482 project.

## License

MIT for the software, CC BY 4.0 for the book.
