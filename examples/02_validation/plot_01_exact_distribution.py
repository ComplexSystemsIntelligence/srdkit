"""
The exact null distribution of SRD
==================================

The comparison of ranks with random numbers needs the distribution of SRD for
random rankings. Héberger and Kollár-Hunek (2011) enumerated all permutations up
to n = 13 and used a normal approximation above. srdkit computes the distribution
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
# Exact, Monte Carlo and normal
# -----------------------------
# The exact moments (Diaconis and Graham, 1977) are E = (n^2-1)/3 and
# Var = (n+1)(2n^2+7)/45; the normal curve with these moments is close for
# moderate n but misses the discreteness and the skewness for small n.
# [snippet:compare]
n = 9
ex = sk.null_distribution(n=n, method="exact")
mc = sk.null_distribution(n=n, method="monte-carlo", n_sim=50_000, random_state=0)
nm = sk.null_distribution(n=n, method="normal")
for name, dd in (("exact", ex), ("Monte Carlo", mc), ("normal", nm)):
    print(f"{name:12s} XX1={dd.ppf(0.05, normalized=True):.4f}  mean={dd.mean / dd.scale:.4f}")
# [/snippet:compare]
fig, ax = plt.subplots(figsize=(6.5, 3.2))
viz.plot_distribution(ex, ax=ax, label="exact")
xs = np.linspace(0, 1, 300)
from scipy import stats  # noqa: E402

ax.plot(xs, stats.norm.pdf(xs * nm.scale, nm.mu, nm.sigma) * 2, color="#D55E00", lw=1.2, label="normal (scaled to the lattice)")
ax.legend(frameon=False, fontsize=8)

# %%
# Scaling of the dynamic programme
# --------------------------------
for n in (20, 50, 100, 150):
    t0 = time.perf_counter()
    dd = sk.footrule_null_exact(n=n)
    print(f"n={n:4d}: {time.perf_counter() - t0:6.3f} s   XX1={dd.ppf(0.05, True):.4f}  XX19={dd.ppf(0.95, True):.4f}")

# %%
# Parameter study: ties of the reference
# --------------------------------------
# A reference with many ties narrows the distribution (fewer distinct rank
# positions), so the XX1 limit moves.
fig, ax = plt.subplots(figsize=(6.5, 3.2))
for k, blocks in enumerate(([1] * 12, [2] * 6, [3] * 4, [4] * 3)):
    yref = sk.ranking.midranks_from_blocks(blocks)
    dd = sk.footrule_null_exact(None, yref, n=12)
    viz.plot_distribution(dd, ax=ax, cumulative=True, color=viz._style.CATEGORICAL[k], label=f"tie blocks of {blocks[0]}")
ax.legend(frameon=False, fontsize=8)
