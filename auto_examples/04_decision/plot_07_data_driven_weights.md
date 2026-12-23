> Weighted MCDM methods depend on the weights, and “objective” weighting schemes (entropy, standard deviation, CRITIC…) disagree with each other, so choosing one of them is a subjective step again.

Source: https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_07_data_driven_weights.html

# Weights taken from the data

Weighted MCDM methods depend on the weights, and “objective” weighting schemes (entropy, standard deviation, CRITIC…) disagree with each other, so choosing one of them is a subjective step again. SRD needs no weights, yet it can supply weights that are present in the data (Gere, Szakál and Héberger, 2022): the columns are grouped by their SRD values and the groups get reversed-rank weights (3/6, 2/6, 1/6 for three groups), which then define a weighted reference. This example uses simulated grades of 24 teams (rows) by 14 experts (columns) of different reliability, with the row maximum — the hypothetical best expert — as the first gold standard.

```Python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import srdkit as sk
from srdkit import viz
from srdkit.mcda import [mcda_ranks](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.mcda_ranks.html#srdkit.mcda.mcda_ranks), [objective_weights](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.objective_weights.html#srdkit.mcda.objective_weights)

[pd.set_option](https://pandas.pydata.org/docs/reference/api/pandas.set_option.html#pandas.set_option)("display.width", 150)
[pd.set_option](https://pandas.pydata.org/docs/reference/api/pandas.set_option.html#pandas.set_option)("display.max_columns", 16)

```

## Experts of three reliability levels

```Python
rng = [np.random.default_rng](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng)(42)
true = rng.normal(3.0, 0.6, 24)
noise = [np.r_](https://numpy.org/doc/stable/reference/generated/numpy.r_.html#numpy.r_)[[np.full](https://numpy.org/doc/stable/reference/generated/numpy.full.html#numpy.full)(5, 0.15), [np.full](https://numpy.org/doc/stable/reference/generated/numpy.full.html#numpy.full)(6, 0.4), [np.full](https://numpy.org/doc/stable/reference/generated/numpy.full.html#numpy.full)(3, 0.9)]
X = [pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)({f"E{j + 1:02d}": [np.clip](https://numpy.org/doc/stable/reference/generated/numpy.clip.html#numpy.clip)(true + rng.normal(0, s, 24), 0, 4.3) for j, s in enumerate(noise)},
                 index=[f"T{i + 1:02d}" for i in range(24)])

```

## Group weights from the SRD analysis

```Python
res = sk.srd(X, reference="max")
groups = [sk.weights.group_srd_values](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.group_srd_values.html#srdkit.weights.group_srd_values)(res.percent, k=3)
w = sk.srd_weights(res, scheme="group", k=3)
print([pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)({"SRD%": res.percent.round(1), "group": groups, "weight": w.round(3)}).sort_values("SRD%"))
weighted = sk.weighted_reference_srd(X, w)
print([pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)({"max reference": res.percent, "weighted reference": weighted.percent}).round(1).T)

```

```
     SRD%  group  weight
E13  28.1      1   0.091
E03  29.5      1   0.091
E07  30.2      1   0.091
E04  31.6      1   0.091
E01  31.9      1   0.091
E02  31.9      1   0.091
E05  33.0      1   0.091
E06  36.5      2   0.061
E10  38.5      2   0.061
E09  39.2      2   0.061
E08  39.9      2   0.061
E11  39.9      2   0.061
E14  46.5      3   0.030
E12  48.6      3   0.030
                     E01   E02   E03   E04   E05   E06   E07   E08   E09   E10   E11   E12   E13   E14
max reference       31.9  31.9  29.5  31.6  33.0  36.5  30.2  39.9  39.2  38.5  39.9  48.6  28.1  46.5
weighted reference  13.2  17.4  16.0  16.0  20.1  22.2  26.4  27.1  28.5  34.0  26.4  47.6  34.7  42.7

```

## Iterating to a fixed point

Weights -> weighted reference -> SRD -> weights … (new). The iteration stops when the weights no longer change.

```Python
sw = sk.self_weighted_srd(X, reference="max", scheme="group", k=3)
print(sw)
print(sw.history.round(3))
fig, axs = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 3, figsize=(13, 4.6), gridspec_kw={"width_ratios": [1.1, 1.1, 1]})
[viz.plot_srd](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_srd.html#srdkit.viz.plot_srd)(res, res.validate(), ax=axs[0], title="row maximum")
[viz.plot_srd](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_srd.html#srdkit.viz.plot_srd)(sw.result, sw.result.validate(), ax=axs[1], title="self-weighted reference")
[viz.plot_weights](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_weights.html#srdkit.viz.plot_weights)(sw.weights, ax=axs[2], groups=[sk.weights.group_srd_values](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.group_srd_values.html#srdkit.weights.group_srd_values)(sw.result.percent, k=3))
axs[2].set_title("fixed-point weights", fontsize=9, loc="left")
fig.tight_layout()
fig.subplots_adjust(wspace=0.7)

```

![row maximum, self-weighted reference, fixed-point weights](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_07_data_driven_weights_001.png)

```
SelfWeightedResult(converged=True, n_iter=4, weights={'E01': 0.107, 'E02': 0.107, 'E03': 0.107, 'E04': 0.107, 'E05': 0.071, 'E06': 0.071, 'E07': 0.071, 'E08': 0.071, 'E09': 0.071, 'E10': 0.036, 'E11': 0.071, 'E12': 0.036, 'E13': 0.036, 'E14': 0.036})
         E01    E02    E03    E04    E05    E06    E07    E08    E09    E10    E11    E12    E13    E14
iter1  0.091  0.091  0.091  0.091  0.091  0.061  0.091  0.061  0.061  0.061  0.061  0.030  0.091  0.030
iter2  0.094  0.094  0.094  0.094  0.094  0.094  0.062  0.062  0.062  0.062  0.062  0.031  0.062  0.031
iter3  0.107  0.107  0.107  0.107  0.071  0.071  0.071  0.071  0.071  0.036  0.071  0.036  0.036  0.036
iter4  0.107  0.107  0.107  0.107  0.071  0.071  0.071  0.071  0.071  0.036  0.071  0.036  0.036  0.036

```

## Criterion weights for a weighted MCDM method

For TOPSIS the experts are the criteria and the teams the alternatives. Four classical schemes and the SRD-based weights give different TOPSIS rankings. In a simulation the true quality of the teams is known, so SRD can tell which weighting recovers it best (smaller is better).

```Python
D = X                                    # rows = teams (alternatives), columns = experts (criteria)
schemes = {k: [objective_weights](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.objective_weights.html#srdkit.mcda.objective_weights)(D, k) for k in ("equal", "entropy", "std", "critic")}
schemes["SRD"] = sk.criterion_weights(D, scheme="complement")
R = [pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)({k: [mcda_ranks](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.mcda_ranks.html#srdkit.mcda.mcda_ranks)(D, weights=v, methods=["TOPSIS"])["TOPSIS"] for k, v in schemes.items()})
comp = sk.srd(-R, reference=true)        # negative ranks: larger is better
print([pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)(schemes).round(3).T)
print(comp.percent.round(1).sort_values())

```

```
           E01    E02    E03    E04    E05    E06    E07    E08    E09    E10    E11    E12    E13    E14
equal    0.071  0.071  0.071  0.071  0.071  0.071  0.071  0.071  0.071  0.071  0.071  0.071  0.071  0.071
entropy  0.059  0.043  0.051  0.053  0.069  0.137  0.064  0.100  0.068  0.063  0.067  0.035  0.148  0.041
std      0.070  0.068  0.069  0.062  0.074  0.082  0.065  0.078  0.064  0.066  0.070  0.062  0.104  0.067
critic   0.045  0.045  0.043  0.043  0.055  0.073  0.061  0.079  0.068  0.087  0.067  0.119  0.124  0.092
SRD      0.084  0.082  0.083  0.083  0.076  0.077  0.070  0.070  0.066  0.066  0.074  0.052  0.059  0.057
SRD         9.7
equal      11.8
std        16.0
entropy    18.8
critic     22.2
Name: SRD, dtype: float64

```

**Total running time of the script:** (0 minutes 0.432 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
