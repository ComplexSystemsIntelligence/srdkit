> The comparison of ranks with random numbers needs the distribution of SRD for random rankings. Héberger and Kollár-Hunek (2011) enumerated all permutations up to n = 13 and used a normal approximation above;

Source: https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_01_exact_distribution.html

# The exact null distribution of SRD

The comparison of ranks with random numbers needs the distribution of SRD for random rankings. Héberger and Kollár-Hunek (2011) enumerated all permutations up to n = 13 and used a normal approximation above; the distribution is discrete, and the normal curve is only an approximation of it. srdkit computes the distribution exactly for any n and any tie pattern by a dynamic programme that sweeps a cut point along the rank axis and tracks the number of pairs crossing it. Without ties the integer counts reproduce Spearman’s footrule numbers (OEIS A062869).

```Python
import math
import time

import matplotlib.pyplot as plt
import numpy as np

import srdkit as sk
from srdkit import viz

```

## Exact counts and the enumeration they replace

```Python
d = sk.footrule_null_exact(n=6, exact=True)
print("values:", d.values.tolist())
print("counts:", d.counts, " sum =", sum(d.counts), "= 6! =", [math.factorial](https://docs.python.org/3/library/math.html#math.factorial)(6))
e = [sk.distribution.footrule_null_enumerate](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.footrule_null_enumerate.html#srdkit.distribution.footrule_null_enumerate)(n=6)
print("enumeration agrees:", d.counts == e.counts)

```

```
values: [0.0, 2.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 18.0]
counts: [1, 5, 18, 46, 93, 137, 148, 136, 100, 36]  sum = 720 = 6! = 720
enumeration agrees: True

```

## A discrete distribution: odd and even n

Without ties SRD is always even (the rank differences sum to zero), so the attainable values are 0, 2, 4, …, floor(n^2/2): the scaled values form a lattice whose step 2/floor(n^2/2) differs for odd n (floor(n^2/2) = (n^2-1)/2) and even n (n^2/2). For odd n the expected scaled value is exactly 2/3, for even n it is 2/3 (1 - 1/n^2). The exact moments (Diaconis and Graham, 1977) are E = (n^2-1)/3 and Var = (n+1)(2n^2+7)/45; a normal curve with these moments describes the centre for moderate n but misses the discreteness and the skewness, and it cannot say which attainable value is the 5% limit.

```Python
for n in (9, 10):
    ex = sk.null_distribution(n=n, method="exact")
    nm = sk.null_distribution(n=n, method="normal")
    lo = ex.brackets()["lower"]
    print(f"n={n}: max={sk.srd_max(n)}, step={200 / sk.srd_max(n):.1f}%, mean={ex.mean / ex.scale:.4f}, "
          f"5% between {100 * lo[0]:.1f}% and {100 * lo[1]:.1f}% (normal: {100 * nm.ppf(0.05, True):.1f}%)")
mc = sk.null_distribution(n=9, method="monte-carlo", n_sim=50_000, random_state=0)
print("Monte Carlo, n=9: 5% point", round(mc.percentiles()["XX1"], 4))
from scipy import stats  # noqa: E402

fig, axs = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(10.0, 3.3), sharey=True)
for ax, n in zip(axs, (9, 10)):
    ex = sk.null_distribution(n=n, method="exact")
    nm = sk.null_distribution(n=n, method="normal")
    [viz.plot_distribution](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_distribution.html#srdkit.viz.plot_distribution)(ex, ax=ax, percent=True, label="exact")
    xs = [np.linspace](https://numpy.org/doc/stable/reference/generated/numpy.linspace.html#numpy.linspace)(0, 100, 400)
    ax.plot(xs, stats.norm.pdf(xs / 100 * nm.scale, nm.mu, nm.sigma) * 2, color="#D55E00", lw=1.2,
            label="normal\n(same moments)")
    for v in ex.brackets()["lower"]:
        ax.axvline(100 * v, color="#5b6876", ls=(0, (3, 2)), lw=0.9)
    ax.set_title(f"n = {n}: max SRD = {sk.srd_max(n)}, step {200 / sk.srd_max(n):.1f}%", fontsize=9, loc="left")
axs[1].set_ylabel("")
axs[0].legend(frameon=False, fontsize=7.5, loc="upper left", borderaxespad=0.2)
fig.tight_layout()

```

![n = 9: max SRD = 40, step 5.0%, n = 10: max SRD = 50, step 4.0%](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_01_exact_distribution_001.png)

```
n=9: max=40, step=5.0%, mean=0.6667, 5% between 35.0% and 40.0% (normal: 41.5%)
n=10: max=50, step=4.0%, mean=0.6600, 5% between 36.0% and 40.0% (normal: 42.6%)
Monte Carlo, n=9: 5% point 0.375

```

## Scaling of the dynamic programme

```Python
for n in (20, 50, 100, 150):
    t0 = [time.perf_counter](https://docs.python.org/3/library/time.html#time.perf_counter)()
    dd = sk.footrule_null_exact(n=n)
    p = dd.percentiles()
    print(f"n={n:4d}: {[time.perf_counter](https://docs.python.org/3/library/time.html#time.perf_counter)() - t0:6.3f} s   5%={p['XX1']:.4f}  95%={p['XX19']:.4f}")

```

```
n=  20:  0.002 s   5%=0.4950  95%=0.8250
n=  50:  0.015 s   5%=0.5656  95%=0.7656
n= 100:  0.141 s   5%=0.5962  95%=0.7358
n= 150:  0.833 s   5%=0.6093  95%=0.7231

```

## Parameter study: ties of the reference

A reference with many ties narrows the distribution (fewer distinct rank positions), so the 5% limit moves.

```Python
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(6.5, 3.2))
for k, blocks in enumerate(([1] * 12, [2] * 6, [3] * 4, [4] * 3)):
    yref = [sk.ranking.midranks_from_blocks](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.midranks_from_blocks.html#srdkit.ranking.midranks_from_blocks)(blocks)
    dd = sk.footrule_null_exact(None, yref, n=12)
    [viz.plot_distribution](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_distribution.html#srdkit.viz.plot_distribution)(dd, ax=ax, cumulative=True, color=viz._style.CATEGORICAL[k], label=f"tie blocks of {blocks[0]}")
ax.legend(frameon=False, fontsize=8)

```

![plot 01 exact distribution](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_01_exact_distribution_002.png)

```
<matplotlib.legend.Legend object at 0x7f8140daf6b0>

```

**Total running time of the script:** (0 minutes 1.217 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
