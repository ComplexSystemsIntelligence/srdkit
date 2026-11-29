# srdkit — design contract

This document is the single source of truth for notation, API conventions and
code organisation. Every module, docstring, example and book chapter follows it.
The visual identity and the book conventions are shared with the sister projects
of ComplexSystemsIntelligence (`fuzzyclust`, `visibgraph`, `spmviz`, ...).

## 1. Unified notation (docstrings, Sphinx and the book)

| Symbol | Meaning | Code name |
|---|---|---|
| $\mathbf X=(x_{ij})$ | input matrix: $n$ objects (rows) × $m$ solutions (columns) | `X` |
| $\mathbf y$ | reference (gold standard or fused) | `reference`, `result.reference` |
| $r_{ij}$, $q_i$ | ranks of object $i$ in solution $j$ and in the reference (mid-ranks for ties) | `result.ranks`, `result.reference_ranks` |
| $d_{ij}=r_{ij}-q_i$ | signed rank difference | `result.differences` |
| $\mathrm{SRD}_j=\sum_i\lvert d_{ij}\rvert$ | sum of ranking differences | `result.srd` |
| $\lfloor n^2/2\rfloor$ | maximum without ties | `srd_max(n)` |
| $D$ | SRD of a random ranking | `SRDDistribution` |
| XX1, Med, XX19 | 5 %, 50 %, 95 % points of the null distribution | `percentiles()` |
| DnE, DnM | value-based relatives (Héberger 2026) | `dne`, `dnm`, `value_srd` |
| $\phi_k$, $\phi$ | unicriterion and global net flows (Promethee) | `promethee_flows` |
| $T$, $\mathbf l$, $\mathbf l^*$ | tournament table, power and weakness eigenvectors | `tournament_table`, `pwr` |
| $W$ | Kendall's coefficient of concordance | `friedman_concordance` |

## 2. API conventions

* Orientation: **objects in the rows, solutions in the columns** (as in the SRD
  literature). In MCDM terms rows are criteria and columns alternatives; the
  MCDM helpers in `srdkit.mcda` use the usual MCDM orientation (rows =
  alternatives) and say so in their docstrings.
* Inputs are NumPy arrays or pandas DataFrames; outputs carry the labels.
* `reference` is a rule name (`"mean"`, `"median"`, `"min"`, `"max"`,
  `"mixed"`, `"borda"`, `"consensus"`, `"kemeny"`, `"loo-mean"`, ...), a
  callable or an external vector.
* Ties get mid-ranks by default (`ties="average"`); other conventions exist
  for sensitivity studies.
* Results are small dataclasses (`SRDResult`, `CRRNResult`, `CVResult`,
  `FairComparison`, ...) that keep everything needed downstream and offer
  `validate()`, `cross_validate()`, `plot()` where meaningful.
* Verdicts of the randomization test are `"similar"`, `"random"`,
  `"reversed"` (for value-based measures the upper tail means an outlying
  column, not a reversal).
* Plotting functions live in `srdkit.viz`, return the matplotlib axes and accept
  `ax=`; colours: Pannon blue `#285780` for structure and "similar", gray for
  "random", vermilion `#D55E00` for "reversed", bluish green for the reference.
* Every method cites its source in the module docstring; additions of srdkit
  are marked "(new)".

## 3. Organisation

```
src/srdkit/      core, ranking, reference, distribution, validation, anova,
                 distances, weighted, value, utility, promethee, mcda, pareto,
                 nmf, weights, tournament, framework, parcoord, gpcm, fusion,
                 segmentation, representation, clustering, diagnostics, report,
                 simulate, datasets, viz/
examples/        8 gallery sections; "# [snippet:name]" markers feed the book
book/            LaTeX book (XeLaTeX); figures produced by book/build_figures.py
docs/            Sphinx (pydata theme, sphinx-gallery, numpydoc)
tests/           pytest, doctests in the modules
```

## 4. Versions and releases

Version numbers have two digits (`1.0`, `1.1`, ...). Releases to GitHub, PyPI
and Zenodo are made only after the authors' explicit approval.
