> With more than two hundred MCDM methods and countless weighting schemes, a desired ranking can almost always be produced by some method.

Source: https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_06_fair_comparison.html

# A fair comparison: consensus of complementary methods

With more than two hundred MCDM methods and countless weighting schemes, a desired ranking can almost always be produced by some method. Héberger (2026) proposed a standard instead: a consensus of seven complementary methods — SRD, DnE and DnM against a gold standard; the generalized pair-correlation method with the conditional exact test (CEpW) and with Williams’ t test (WtpW); the heatmap of SRD values with every alternative as the benchmark once (HM); and a benchmark-agnostic power-eigenvector ranking (DRAPE, here the power-weakness ratio). Mean ranks give the consensus, standard deviations the disagreement; Wilcoxon and Friedman tests decide what is significant.

The simulated table mimics his first case study: three learning algorithms combined with three performance indicators (nine alternatives) evaluated in nine experimental settings (rows); the row maximum is the gold standard.

```Python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import srdkit as sk
from srdkit import viz

```

## Data

```Python
rng = [np.random.default_rng](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng)(2026)
algo = {"NN": 0.86, "SVM": 0.82, "NB": 0.74}
metric = {"Acc": 0.0, "Kappa": -0.18, "F1": -0.06}
settings = [f"E{e}S{s}" for e in range(1, 4) for s in range(1, 4)]
difficulty = rng.normal(0, 0.04, len(settings))
X = [pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)({f"{a}{m}": [np.clip](https://numpy.org/doc/stable/reference/generated/numpy.clip.html#numpy.clip)(q + off + difficulty + rng.normal(0, 0.035, len(settings)), 0, 1)
                  for a, q in algo.items() for m, off in metric.items()}, index=settings)

```

## The seven methods and their consensus

```Python
fc = sk.fair_comparison(X, reference="max")
print(fc.summary())
print(fc.ranks.round(1))
print(fc.consensus.round(2))
print(fc.pairwise.round(4))

```

```
9 alternatives, 7 methods; Friedman chi2=40.64 (df=8), p=2.43e-06; Kendall W=0.726, mean Spearman=0.680; best: NNAcc
          SRD  DnE  DnM   HM  CEpW  WtpW  PWR
NNAcc     1.0  1.0  1.0  1.0   2.0   1.0  1.0
NNKappa   6.0  6.0  7.0  6.0   6.0   6.0  7.0
NNF1      9.0  3.0  3.0  9.0   9.0   9.0  3.0
SVMAcc    2.0  2.0  2.0  2.0   1.0   2.0  2.0
SVMKappa  5.0  7.0  6.0  3.5   5.0   3.0  6.0
SVMF1     3.5  4.0  4.0  3.5   4.0   4.0  4.0
NBAcc     7.0  5.0  5.0  7.0   7.0   7.0  5.0
NBKappa   8.0  9.0  9.0  8.0   8.0   8.0  9.0
NBF1      3.5  8.0  8.0  5.0   3.0   5.0  8.0
          mean_rank    sd  min  max  consensus_rank
NNAcc          1.14  0.38  1.0  2.0             1.0
SVMAcc         1.86  0.38  1.0  2.0             2.0
SVMF1          3.86  0.24  3.5  4.0             3.0
SVMKappa       5.07  1.43  3.0  7.0             4.0
NBF1           5.79  2.20  3.0  8.0             5.0
NBAcc          6.14  1.07  5.0  7.0             6.0
NNKappa        6.29  0.49  6.0  7.0             7.0
NNF1           6.43  3.21  3.0  9.0             8.0
NBKappa        8.43  0.53  8.0  9.0             9.0
          A         B  mean_A  mean_B       p
0     NNAcc    SVMAcc  1.1429  1.8571  0.1250
1    SVMAcc     SVMF1  1.8571  3.8571  0.0156
2     SVMF1  SVMKappa  3.8571  5.0714  0.0938
3  SVMKappa      NBF1  5.0714  5.7857  0.3750
4      NBF1     NBAcc  5.7857  6.1429  0.7656
5     NBAcc   NNKappa  6.1429  6.2857  0.6719
6   NNKappa      NNF1  6.2857  6.4286  0.6719
7      NNF1   NBKappa  6.4286  8.4286  0.4844

```

## Which methods agree, and does any of them dominate the consensus?

```Python
print(fc.methods.round(3))
print("optimal axis order:", " - ".join(fc.adjacent[0]), f"(total {fc.adjacent[1]:.0f})")
axes = fc.plot()
[plt.gcf](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.gcf.html#matplotlib.pyplot.gcf)().tight_layout(w_pad=7.0)

```

![Friedman p = 2.4e-06, Kendall W = 0.73, summed adjacent rank differences: 25](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_06_fair_comparison_001.png)

```
      kendall_sum  lomo_footrule  lomo_kendall  mean_abs_z  share_abs_z_gt_2
HM          1.036            3.0         0.035       0.741             0.000
SRD         1.120            6.0         0.092       0.700             0.000
WtpW        1.126            3.0         0.035       0.682             0.000
DnM         1.300            2.0         0.028       0.852             0.000
PWR         1.300            2.0         0.028       0.852             0.000
CEpW        1.349            6.0         0.092       1.048             0.222
DnE         1.440            1.0         0.007       0.833             0.000
optimal axis order: CEpW - SRD - HM - WtpW - PWR - DnM - DnE (total 25)
/home/runner/work/srdkit/srdkit/docs/_gallery_src/04_decision/plot_06_fair_comparison.py:52: UserWarning: This figure includes Axes that are not compatible with tight_layout, so results might be incorrect.
  plt.gcf().tight_layout(w_pad=7.0)

```

## The heatmap member (HM): every alternative as the benchmark once

```Python
cov = sk.covat(X)
print(cov.sums.round(1))
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(6.4, 5.6))
[viz.plot_covat](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_covat.html#srdkit.viz.plot_covat)(cov, ax=ax)
fig.tight_layout()

```

![plot 06 fair comparison](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_06_fair_comparison_002.png)

```
NNAcc       280.0
SVMAcc      295.0
SVMKappa    300.0
SVMF1       300.0
NBF1        305.0
NNKappa     325.0
NBAcc       390.0
NBKappa     415.0
NNF1        480.0
Name: sum, dtype: float64

```

## Adding classical MCDM methods with care

Further rankings (here TOPSIS and VIKOR on the same table, criteria as columns) can join the consensus; more than thirteen methods are not advised.

```Python
extra = sk.mcda_ranks(X.T, methods=["TOPSIS", "VIKOR"])
fc2 = sk.fair_comparison(X, reference="max", extra=extra)
print(fc2.summary())
print([pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)({"7 methods": fc.consensus["consensus_rank"],
                    "9 methods": fc2.consensus["consensus_rank"]}).sort_values("7 methods"))

```

```
9 alternatives, 9 methods; Friedman chi2=52.06 (df=8), p=1.64e-08; Kendall W=0.723, mean Spearman=0.688; best: NNAcc
          7 methods  9 methods
NNAcc           1.0        1.0
SVMAcc          2.0        2.0
SVMF1           3.0        3.0
SVMKappa        4.0        4.0
NBF1            5.0        7.0
NBAcc           6.0        6.0
NNKappa         7.0        8.0
NNF1            8.0        5.0
NBKappa         9.0        9.0

```

**Total running time of the script:** (0 minutes 0.643 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
