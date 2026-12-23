> The two validation steps of SRD. CRRN (comparison of ranks with random numbers) tells whether a method is better than random, random, or reversed.

Source: https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_02_crrn_and_cv.html

# CRRN and cross-validation

The two validation steps of SRD. CRRN (comparison of ranks with random numbers) tells whether a method is better than random, random, or reversed. Cross- validation repeats the analysis on subsets of the rows and gives every SRD value an uncertainty; paired tests decide whether neighbouring methods differ. Eight random folds with the Wilcoxon test performed best overall in the study of Sziklai, Baranyi and Héberger (2025); the Dietterich and Alpaydin 5x2 tests are stricter against false positives.

```Python
import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

```

## Data: eight methods of different quality

```Python
X, truth = [sk.datasets.make_method_comparison](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.make_method_comparison.html#srdkit.datasets.make_method_comparison)(
    n_objects=18, noise=(0.15, 0.2, 0.4, 0.45, 0.9, 1.6, 3.0, 0.3), reversed_methods=(7,), random_state=11)

```

## CRRN

```Python
res = sk.srd(X, reference=truth)
val = sk.crrn(res)
print(val)

```

```
CRRNResult(n=18, kind='exact', alpha=0.05, XX1=0.4877, Med=0.6605, XX19=0.8333)
            SRD     SRD%  p_lower  p_upper   verdict
solution
M1         14.0   8.6420   0.0000   1.0000   similar
M2         24.0  14.8148   0.0000   1.0000   similar
M3         28.0  17.2840   0.0000   1.0000   similar
M4         48.0  29.6296   0.0002   0.9999   similar
M7         60.0  37.0370   0.0028   0.9981   similar
M5         84.0  51.8519   0.0907   0.9268    random
M6        102.0  62.9630   0.3849   0.6587    random
M8        154.0  95.0617   0.9995   0.0010  reversed

```

## Cross-validation and tests

```Python
cv = sk.cross_validate(X, reference=truth, scheme="random", n_folds=8, random_state=0)
print(cv.summary().round(3))
print(cv.test(test="wilcoxon"))
print("groups:", cv.groups().to_dict())
cv52 = sk.cross_validate(X, reference=truth, scheme="5x2", n_folds=5, random_state=0)
print(cv52.test(test="alpaydin")[["A", "B", "p", "mark"]])
fig, axs = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(11, 4.4))
[viz.plot_srd](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_srd.html#srdkit.viz.plot_srd)(res, val, ax=axs[0])
[viz.plot_cv](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_cv.html#srdkit.viz.plot_cv)(cv, ax=axs[1])
fig.tight_layout()

```

![plot 02 crrn and cv](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_02_crrn_and_cv_001.png)

```
           full    min    XX1     Q1  median     Q3   XX19    max   mean    std
solution
M1        0.086  0.071  0.071  0.085   0.089  0.089  0.101  0.107  0.087  0.011
M2        0.148  0.125  0.131  0.143   0.152  0.165  0.179  0.179  0.154  0.019
M3        0.173  0.143  0.143  0.156   0.179  0.214  0.226  0.232  0.183  0.034
M4        0.296  0.286  0.286  0.299   0.330  0.339  0.339  0.339  0.319  0.024
M7        0.370  0.339  0.352  0.375   0.393  0.420  0.470  0.482  0.402  0.045
M5        0.519  0.393  0.424  0.482   0.527  0.598  0.637  0.643  0.533  0.085
M6        0.630  0.554  0.554  0.554   0.598  0.616  0.654  0.661  0.596  0.042
M8        0.951  0.911  0.923  0.960   0.964  0.964  0.987  1.000  0.960  0.025
    A   B  statistic         p     p_adj  significant  mark
0  M1  M2        0.0  0.007812  0.007812         True    **
1  M2  M3        0.0  0.062500  0.062500        False     .
2  M3  M4        0.0  0.007812  0.007812         True    **
3  M4  M7        0.0  0.007812  0.007812         True    **
4  M7  M5        2.0  0.023438  0.023438         True     *
5  M5  M6        5.0  0.156250  0.156250        False  n.s.
6  M6  M8        0.0  0.007812  0.007812         True    **
groups: {'M1': 'a', 'M2': 'b', 'M3': 'b', 'M4': 'c', 'M7': 'd', 'M5': 'e', 'M6': 'e', 'M8': 'f'}
    A   B         p  mark
0  M1  M2  0.052972     .
1  M2  M3  0.721726  n.s.
2  M3  M4  0.286145  n.s.
3  M4  M7  0.667663  n.s.
4  M7  M5  0.534881  n.s.
5  M5  M6  0.617862  n.s.
6  M6  M8  0.019006     *

```

## The Friedman test and the critical difference

```Python
fr = cv.friedman()
print(f"Friedman chi2 = {fr['statistic']:.2f}, p = {fr['p']:.2g}, CD = {fr['cd']:.2f}")
[viz.plot_cd](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_cd.html#srdkit.viz.plot_cd)(fr)

```

![plot 02 crrn and cv](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_02_crrn_and_cv_002.png)

```
Friedman chi2 = 54.95, p = 1.5e-09, CD = 3.71

<Axes: >

```

## Parameter study: number of folds

More folds give smaller attainable p-values for the Wilcoxon test (2/2^k) but also stronger overlap between the folds.

```Python
for k in (5, 6, 7, 8, 10):
    t = sk.cross_validate(X, reference=truth, n_folds=k, random_state=0).test()
    print(f"k={k:2d}: significant consecutive pairs = {int(t['significant'].sum())} of {len(t)}")

```

```
k= 5: significant consecutive pairs = 0 of 7
k= 6: significant consecutive pairs = 4 of 7
k= 7: significant consecutive pairs = 5 of 7
k= 8: significant consecutive pairs = 5 of 7
k=10: significant consecutive pairs = 6 of 7

```

**Total running time of the script:** (0 minutes 0.572 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
