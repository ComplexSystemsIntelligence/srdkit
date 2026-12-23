> Ranking discards the size of the differences. Héberger (2026) defined two value-based relatives of SRD: the sum of Euclidean distance differences (DnE) and the sum of absolute Manhattan distance differences (DnM), scaled by the…

Source: https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_03_dne_dnm.html

# Leaving the ranks: DnE and DnM

Ranking discards the size of the differences. Héberger (2026) defined two value-based relatives of SRD: the sum of Euclidean distance differences (DnE) and the sum of absolute Manhattan distance differences (DnM), scaled by the largest possible deviation of every row within the range of the extended matrix. Their randomization test fills that range with uniform random numbers. They discriminate more finely than SRD but need the columns on a common scale. Here nine MCDM methods ranked five alternatives; the entries are rank positions.

```Python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import srdkit as sk
from srdkit import viz

```

## Data: rank positions given by methods (rows = alternatives)

A synthetic table in the spirit of the first case study of the paper: a few groups of methods that agree with each other.

```Python
rng = [np.random.default_rng](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng)(3)
base = [np.array](https://numpy.org/doc/stable/reference/generated/numpy.array.html#numpy.array)([1, 2, 3, 4, 5], float)
cols = {}
for name, swaps in (("A1", ), ("A2", ), ("A3", [(0, 1)]), ("B1", [(2, 3)]), ("B2", [(2, 3)]),
                    ("B3", [(2, 3), (0, 1)]), ("C1", [(1, 4)]), ("C2", [(1, 4), (2, 3)]), ("D", [(0, 4), (1, 3)])):
    r = base.copy()
    for a, b in swaps:
        r[[a, b]] = r[[b, a]]
    cols[name] = r + rng.normal(0, 0.15, 5)   # small disagreements in scores
X = [pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)(cols, index=[f"alt{i + 1}" for i in range(5)])

```

## SRD, DnE and DnM against the row average

```Python
s = sk.srd(X, reference="mean")
e = sk.dne(X, reference="mean")
m = sk.dnm(X, reference="mean")
print([pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)({"SRD%": s.percent, "DnE%": e.percent, "DnM%": m.percent}).round(1))
ve = sk.value_crrn(e, n_sim=100_000, random_state=0)
print(ve.table.round(4))
fig, axs = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(11, 4.6))
[viz.plot_srd](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_srd.html#srdkit.viz.plot_srd)(s, s.validate(), ax=axs[0], title="SRD")
[viz.plot_srd](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_srd.html#srdkit.viz.plot_srd)(e, ve, ax=axs[1], title="DnE")
fig.tight_layout()
fig.subplots_adjust(wspace=0.7)

```

![SRD, DnE](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_03_dne_dnm_001.png)

```
     SRD%  DnE%  DnM%
A1   16.7  25.0  23.5
A2   16.7  31.9  29.5
A3   33.3  31.4  27.6
B1    0.0  22.6  20.4
B2    0.0  22.6  21.2
B3   16.7  29.1  25.5
C1   66.7  48.7  42.2
C2   50.0  46.2  39.6
D   100.0  73.6  65.9
             SRD     SRD%  p_lower  p_upper   verdict
solution
B1        1.5079  22.5968   0.0179   0.9821   similar
B2        1.5097  22.6239   0.0180   0.9820   similar
A1        1.6656  24.9599   0.0280   0.9720   similar
B3        1.9439  29.1309   0.0579   0.9421    random
A3        2.0980  31.4404   0.0817   0.9183    random
A2        2.1271  31.8765   0.0870   0.9130    random
C2        3.0847  46.2259   0.3798   0.6202    random
C1        3.2473  48.6631   0.4474   0.5526    random
D         4.9125  73.6176   0.9678   0.0322  reversed

```

## The null distributions: uniform fill versus permutation

```Python
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(6.5, 3.2))
vm = sk.value_crrn(m, n_sim=100_000, random_state=0)
[viz.plot_distribution](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_distribution.html#srdkit.viz.plot_distribution)(vm.distribution, ax=ax, cumulative=True, label="uniform on [Tmin, Tmax]")
vp = [sk.value.value_null](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.value.value_null.html#srdkit.value.value_null)(m, "permutation", column="A1")
[viz.plot_distribution](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_distribution.html#srdkit.viz.plot_distribution)(vp, ax=ax, cumulative=True, color="#D55E00", label="permutation of A1 (exact, 5! cases)")
ax.legend(frameon=False, fontsize=8)

```

![plot 03 dne dnm](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_03_dne_dnm_002.png)

```
<matplotlib.legend.Legend object at 0x7f8140cf3260>

```

**Total running time of the script:** (0 minutes 0.391 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
