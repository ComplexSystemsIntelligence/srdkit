> Five methods estimate a property of eight samples, and a reference value is known for every sample. SRD ranks every column, compares the ranks with the ranks of the reference and sums the absolute differences.

Source: https://complexsystemsintelligence.github.io/srdkit/auto_examples/01_basics/plot_01_first_srd.html

# First steps: the sum of ranking differences

Five methods estimate a property of eight samples, and a reference value is known for every sample. SRD ranks every column, compares the ranks with the ranks of the reference and sums the absolute differences. The smaller the sum, the closer the method to the reference. The values are scaled by the largest possible SRD, $\lfloor n^2/2\rfloor$, the SRD of the reversed ranking ($n^2/2$ for even and $(n^2-1)/2$ for odd $n$), and reported in percent.

The table is invented for teaching: M1 follows the reference, M2 swaps two pairs, M3 is noisy, M4 is almost random and M5 reverses the order.

```Python
import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

```

## Computing SRD

```Python
X, y = [sk.datasets.small_example](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.small_example.html#srdkit.datasets.small_example)()
res = sk.srd(X, reference=y)          # an external reference (gold standard)
print(res)
print("ranks of M2:", res.ranks["M2"].tolist())
print("reference ranks:", res.reference_ranks.tolist())
print("|differences| of M2:", res.contributions["M2"].tolist())

```

```
SRDResult(n=8, m=5, reference='reference', ties='average', distance='footrule')
           SRD  SRD_norm     SRD%
solution
M1         0.0     0.000    0.000
M2         5.0     0.156   15.625
M3         7.0     0.219   21.875
M4        24.0     0.750   75.000
M5        32.0     1.000  100.000
ranks of M2: [2.0, 1.0, 3.0, 4.5, 4.5, 6.0, 8.0, 7.0]
reference ranks: [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0]
|differences| of M2: [1.0, 1.0, 0.0, 0.5, 0.5, 0.0, 1.0, 1.0]

```

## The classical SRD plot

Every method is a line at its scaled SRD. The black curve is the cumulative distribution of SRD values of random rankings of eight objects (computed exactly). The distribution is discrete, so its 5% and 95% points (called XX1 and XX19 in the SRD literature) fall between two attainable values: each is drawn as a pair of dashed lines, the outer one still significant, the inner one no longer; the dotted line is the median. Lines at or left of the outer 5% line are better than random, lines at or right of the outer 95% line are reversed.

```Python
val = res.validate()                    # comparison of ranks with random numbers
print(val.table)
ax = [viz.plot_srd](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_srd.html#srdkit.viz.plot_srd)(res, val)

```

![plot 01 first srd](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_01_first_srd_001.png)

```
           SRD     SRD%   p_lower   p_upper   verdict
solution
M1         0.0    0.000  0.000025  1.000000   similar
M2         5.0   15.625  0.001587  0.999554   similar
M3         7.0   21.875  0.005456  0.997718   similar
M4        24.0   75.000  0.766964  0.368254    random
M5        32.0  100.000  1.000000  0.014286  reversed

```

## The contributions of the objects

The absolute rank differences show *which* samples a method misplaces.

```Python
fig, axs = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(10, 3.6))
[viz.plot_contributions](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_contributions.html#srdkit.viz.plot_contributions)(res, ax=axs[0])
[viz.plot_rank_flow](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_rank_flow.html#srdkit.viz.plot_rank_flow)(res, columns=["M2", "M3", "M4"], ax=axs[1])
fig.tight_layout()

```

![plot 01 first srd](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_01_first_srd_002.png)

## Parameter study: the number of objects

The same relative agreement is more convincing with more objects: the band between the 5% and 95% points narrows around the expected value 2/3 of random rankings. The brackets are the attainable values on both sides of each point.

```Python
for n in (5, 8, 13, 20, 50, 100):
    d = sk.null_distribution(n=n)
    p, br = d.percentiles(), d.brackets()
    lo, hi = br["lower"], br["upper"]
    print(f"n={n:3d}  5%={p['XX1']:.3f} [{lo[0]:.3f}, {lo[1]:.3f}]  Med={p['Med']:.3f}  "
          f"95%={p['XX19']:.3f} [{hi[0]:.3f}, {hi[1]:.3f}]")

```

```
n=  5  5%=0.250 [0.167, 0.333]  Med=0.583  95%=1.000 [1.000, nan]
n=  8  5%=0.344 [0.312, 0.375]  Med=0.656  95%=0.969 [0.938, 1.000]
n= 13  5%=0.440 [0.429, 0.452]  Med=0.655  95%=0.869 [0.857, 0.881]
n= 20  5%=0.495 [0.490, 0.500]  Med=0.665  95%=0.825 [0.820, 0.830]
n= 50  5%=0.566 [0.565, 0.566]  Med=0.666  95%=0.766 [0.765, 0.766]
n=100  5%=0.596 [0.596, 0.596]  Med=0.667  95%=0.736 [0.736, 0.736]

```

**Total running time of the script:** (0 minutes 0.439 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
