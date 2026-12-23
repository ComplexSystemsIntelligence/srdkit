> SRD is the footrule (L1) distance of ranks. Replacing it by Kendall’s distance (discordant pairs), the squared differences of Spearman’s rho, the Cayley, Ulam or Hamming distance gives SRD-like measures with different…

Source: https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_01_rank_distances.html

# The generalized SRD family: other rank distances

SRD is the footrule (L1) distance of ranks. Replacing it by Kendall’s distance (discordant pairs), the squared differences of Spearman’s rho, the Cayley, Ulam or Hamming distance gives SRD-like measures with different sensitivities: Kendall counts every inversion, the footrule weighs displacements by their size, Cayley and Ulam count moves, Hamming counts misplaced objects. Exact null distributions are available for the footrule, Kendall, Cayley and Hamming distances; the others use permutations.

## One ranking, two kinds of errors

A local error (many adjacent swaps) and a global one (one object moved far).

```Python
import numpy as np  # noqa: E402
import pandas as pd

import srdkit as sk
from srdkit import viz

n = 12
ref = [np.arange](https://numpy.org/doc/stable/reference/generated/numpy.arange.html#numpy.arange)(1, n + 1, dtype=float)
local = ref.copy()
for i in range(0, n - 1, 2):
    local[[i, i + 1]] = local[[i + 1, i]]
far = [np.r_](https://numpy.org/doc/stable/reference/generated/numpy.r_.html#numpy.r_)[ref[1:], ref[0]]               # the first object moved to the end
for name in ("footrule", "kendall", "spearman", "cayley", "ulam", "hamming"):
    f, _ = [sk.distances.get_distance](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.get_distance.html#srdkit.distances.get_distance)(name)
    m = [sk.distances.distance_max](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.distance_max.html#srdkit.distances.distance_max)(name, n)
    print(f"{name:9s} local {f(local, ref) / m:.3f}   far {f(far, ref) / m:.3f}")

```

```
footrule  local 0.167   far 0.306
kendall   local 0.091   far 0.167
spearman  local 0.021   far 0.231
cayley    local 0.545   far 1.000
ulam      local 0.545   far 0.091
hamming   local 1.000   far 1.000

```

## The family on a method comparison

```Python
X, truth = [sk.datasets.make_method_comparison](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.make_method_comparison.html#srdkit.datasets.make_method_comparison)(16, noise=(0.2, 0.5, 1.0, 2.0), random_state=2)
rows = {}
for name in ("footrule", "kendall", "spearman", "cayley", "ulam", "hamming"):
    r = sk.srd(X, reference=truth, distance=name)
    v = sk.crrn(r)
    rows[name] = [f"{p:.2f} ({vd[0]})" for p, vd in zip(r.normalized, v.table.loc[r.columns, "verdict"])]
print([pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)(rows, index=X.columns).T)

```

```
                M1        M2        M3        M4
footrule  0.12 (s)  0.31 (s)  0.38 (s)  0.42 (s)
kendall   0.07 (s)  0.23 (s)  0.27 (s)  0.31 (s)
spearman  0.03 (s)  0.12 (s)  0.17 (s)  0.25 (s)
cayley    0.33 (s)  0.60 (s)  0.67 (r)  0.73 (r)
ulam      0.33 (s)  0.53 (r)  0.53 (r)  0.53 (r)
hamming   0.56 (s)  0.75 (s)  0.81 (r)  0.81 (r)

```

## Which distances are metrics?

Distances derived from correlation coefficients are not interchangeable. `check_metric` compares all permutations of five objects and all weak orders (rankings with ties, as mid-ranks) of four objects and counts the violated triangle inequalities and the pairs of different rankings at distance zero.

```Python
cd = [sk.distances.correlation_distance](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.correlation_distance.html#srdkit.distances.correlation_distance)
candidates = {"SRD (footrule)": "footrule", "sum d^2 (Spearman)": "spearman", "(1-rho)/2": cd("spearman", "half"),
              "sqrt((1-rho)/2)": cd("spearman", "sqrt"), "1-|rho|": cd("spearman", "abs"),
              "(1-tau)/2": cd("kendall", "half"), "Kemeny (Kendall)": "kendall", "1-tau^2": cd("kendall", "square")}
rows = 
for label, dist in candidates.items():
    a = [sk.distances.check_metric](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.check_metric.html#srdkit.distances.check_metric)(dist, n=5)
    b = [sk.distances.check_metric](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.check_metric.html#srdkit.distances.check_metric)(dist, n=4, ties=True)
    rows.append({"distance": label, "metric (no ties)": a["metric"], "triangle viol.": a["triangle_violations"],
                 "zero pairs": a["zero_pairs"], "metric (ties)": b["metric"]})
print([pd.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)(rows).set_index("distance"))

```

```
                    metric (no ties)  triangle viol.  zero pairs  metric (ties)
distance
SRD (footrule)                  True               0           0           True
sum d^2 (Spearman)             False          149040           0          False
(1-rho)/2                      False          149040           0          False
sqrt((1-rho)/2)                 True               0           0           True
1-|rho|                        False          127680          60          False
(1-tau)/2                       True               0           0          False
Kemeny (Kendall)                True               0           0           True
1-tau^2                        False               0          60          False

```

## Agreement of the family members

Kendall’s and the footrule distance are always within a factor of two (Diaconis and Graham, 1977), so their pairwise matrices look alike.

```Python
D1 = sk.pairwise_srd(X, reference=truth)
D2 = sk.pairwise_srd(X, reference=truth, distance="kendall")
import matplotlib.pyplot as plt  # noqa: E402

fig, axs = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(9.5, 3.8))
[viz.plot_heatmap](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_heatmap.html#srdkit.viz.plot_heatmap)(D1, ax=axs[0])
axs[0].set_title("footrule (SRD)", fontsize=9)
[viz.plot_heatmap](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_heatmap.html#srdkit.viz.plot_heatmap)(D2, ax=axs[1])
axs[1].set_title("Kendall", fontsize=9)
fig.tight_layout()

```

![footrule (SRD), Kendall](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_01_rank_distances_001.png)

**Total running time of the script:** (0 minutes 23.792 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
