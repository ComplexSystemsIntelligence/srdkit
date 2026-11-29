"""
The exact null distribution of SRD
==================================

The comparison of ranks with random numbers needs the distribution of SRD for
random rankings. Héberger and Kollár-Hunek (2011) enumerated all permutations up
to n = 13 and used a normal approximation above; the distribution is discrete,
and the normal curve is only an approximation of it. srdkit computes the distribution
exactly for any n and any tie pattern by a dynamic programme that sweeps a cut
point along the rank axis and tracks the number of pairs crossing it. Without
ties the integer counts reproduce Spearman's footrule numbers (OEIS A062869).
"""

import math
import time

import matplotlib.pyplot as plt
import numpy as np

import srdkit as sk
from srdkit import viz

# %%
# Exact counts and the enumeration they replace
# ---------------------------------------------
# [snippet:exact]
d = sk.footrule_null_exact(n=6, exact=True)
print("values:", d.values.tolist())
print("counts:", d.counts, " sum =", sum(d.counts), "= 6! =", math.factorial(6))
e = sk.distribution.footrule_null_enumerate(n=6)
print("enumeration agrees:", d.counts == e.counts)
# [/snippet:exact]

# %%
# A discrete distribution: odd and even n
# ---------------------------------------
# Without ties SRD is always even (the rank differences sum to zero), so the
# attainable values are 0, 2, 4, ..., floor(n^2/2): the scaled values form a
# lattice whose step 2/floor(n^2/2) differs for odd n (floor(n^2/2) = (n^2-1)/2)
# and even n (n^2/2). For odd n the expected scaled value is exactly 2/3, for
# even n it is 2/3 (1 - 1/n^2). The exact moments (Diaconis and Graham, 1977)
# are E = (n^2-1)/3 and Var = (n+1)(2n^2+7)/45; a normal curve with these
# moments describes the centre for moderate n but misses the discreteness and
# the skewness, and it cannot say which attainable value is the 5% limit.
# [snippet:compare]
for n in (9, 10):
    ex = sk.null_distribution(n=n, method="exact")
    nm = sk.null_distribution(n=n, method="normal")
    lo = ex.brackets()["lower"]
    print(f"n={n}: max={sk.srd_max(n)}, step={200 / sk.srd_max(n):.1f}%, mean={ex.mean / ex.scale:.4f}, "
          f"5% between {100 * lo[0]:.1f}% and {100 * lo[1]:.1f}% (normal: {100 * nm.ppf(0.05, True):.1f}%)")
mc = sk.null_distribution(n=9, method="monte-carlo", n_sim=50_000, random_state=0)
print("Monte Carlo, n=9: 5% point", round(mc.percentiles()["XX1"], 4))
# [/snippet:compare]
from scipy import stats  # noqa: E402

fig, axs = plt.subplots(1, 2, figsize=(10.0, 3.3), sharey=True)
for ax, n in zip(axs, (9, 10)):
    ex = sk.null_distribution(n=n, method="exact")
    nm = sk.null_distribution(n=n, method="normal")
    viz.plot_distribution(ex, ax=ax, percent=True, label="exact")
    xs = np.linspace(0, 100, 400)
    ax.plot(xs, stats.norm.pdf(xs / 100 * nm.scale, nm.mu, nm.sigma) * 2, color="#D55E00", lw=1.2,
            label="normal\n(same moments)")
    for v in ex.brackets()["lower"]:
        ax.axvline(100 * v, color="#5b6876", ls=(0, (3, 2)), lw=0.9)
    ax.set_title(f"n = {n}: max SRD = {sk.srd_max(n)}, step {200 / sk.srd_max(n):.1f}%", fontsize=9, loc="left")
axs[1].set_ylabel("")
axs[0].legend(frameon=False, fontsize=7.5, loc="upper left", borderaxespad=0.2)
fig.tight_layout()

# %%
# Scaling of the dynamic programme
# --------------------------------
for n in (20, 50, 100, 150):
    t0 = time.perf_counter()
    dd = sk.footrule_null_exact(n=n)
    p = dd.percentiles()
    print(f"n={n:4d}: {time.perf_counter() - t0:6.3f} s   5%={p['XX1']:.4f}  95%={p['XX19']:.4f}")

# %%
# Parameter study: ties of the reference
# --------------------------------------
# A reference with many ties narrows the distribution (fewer distinct rank
# positions), so the 5% limit moves.
fig, ax = plt.subplots(figsize=(6.5, 3.2))
for k, blocks in enumerate(([1] * 12, [2] * 6, [3] * 4, [4] * 3)):
    yref = sk.ranking.midranks_from_blocks(blocks)
    dd = sk.footrule_null_exact(None, yref, n=12)
    viz.plot_distribution(dd, ax=ax, cumulative=True, color=viz._style.CATEGORICAL[k], label=f"tie blocks of {blocks[0]}")
ax.legend(frameon=False, fontsize=8)
