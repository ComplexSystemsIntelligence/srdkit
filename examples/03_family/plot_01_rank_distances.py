"""
The generalized SRD family: other rank distances
================================================

SRD is the footrule (L1) distance of ranks. Replacing it by Kendall's distance
(discordant pairs), the squared differences of Spearman's rho, the Cayley,
Ulam or Hamming distance gives SRD-like measures with different sensitivities:
Kendall counts every inversion, the footrule weighs displacements by their size,
Cayley and Ulam count moves, Hamming counts misplaced objects. Exact null
distributions are available for the footrule, Kendall, Cayley and Hamming
distances; the others use permutations.
"""

# %%
# One ranking, two kinds of errors
# --------------------------------
# A local error (many adjacent swaps) and a global one (one object moved far).
# [snippet:kinds]
import numpy as np  # noqa: E402
import pandas as pd

import srdkit as sk
from srdkit import viz

n = 12
ref = np.arange(1, n + 1, dtype=float)
local = ref.copy()
for i in range(0, n - 1, 2):
    local[[i, i + 1]] = local[[i + 1, i]]
far = np.r_[ref[1:], ref[0]]               # the first object moved to the end
for name in ("footrule", "kendall", "spearman", "cayley", "ulam", "hamming"):
    f, _ = sk.distances.get_distance(name)
    m = sk.distances.distance_max(name, n)
    print(f"{name:9s} local {f(local, ref) / m:.3f}   far {f(far, ref) / m:.3f}")
# [/snippet:kinds]

# %%
# The family on a method comparison
# ---------------------------------
X, truth = sk.datasets.make_method_comparison(16, noise=(0.2, 0.5, 1.0, 2.0), random_state=2)
rows = {}
for name in ("footrule", "kendall", "spearman", "cayley", "ulam", "hamming"):
    r = sk.srd(X, reference=truth, distance=name)
    v = sk.crrn(r)
    rows[name] = [f"{p:.2f} ({vd[0]})" for p, vd in zip(r.normalized, v.table.loc[r.columns, "verdict"])]
print(pd.DataFrame(rows, index=X.columns).T)

# %%
# Which distances are metrics?
# ----------------------------
# Distances derived from correlation coefficients are not interchangeable.
# ``check_metric`` compares all permutations of five objects and all weak orders
# (rankings with ties, as mid-ranks) of four objects and counts the violated
# triangle inequalities and the pairs of different rankings at distance zero.
# [snippet:metric]
cd = sk.distances.correlation_distance
candidates = {"SRD (footrule)": "footrule", "sum d^2 (Spearman)": "spearman", "(1-rho)/2": cd("spearman", "half"),
              "sqrt((1-rho)/2)": cd("spearman", "sqrt"), "1-|rho|": cd("spearman", "abs"),
              "(1-tau)/2": cd("kendall", "half"), "Kemeny (Kendall)": "kendall", "1-tau^2": cd("kendall", "square")}
rows = []
for label, dist in candidates.items():
    a = sk.distances.check_metric(dist, n=5)
    b = sk.distances.check_metric(dist, n=4, ties=True)
    rows.append({"distance": label, "metric (no ties)": a["metric"], "triangle viol.": a["triangle_violations"],
                 "zero pairs": a["zero_pairs"], "metric (ties)": b["metric"]})
print(pd.DataFrame(rows).set_index("distance"))
# [/snippet:metric]

# %%
# Agreement of the family members
# -------------------------------
# Kendall's and the footrule distance are always within a factor of two
# (Diaconis and Graham, 1977), so their pairwise matrices look alike.
D1 = sk.pairwise_srd(X, reference=truth)
D2 = sk.pairwise_srd(X, reference=truth, distance="kendall")
import matplotlib.pyplot as plt  # noqa: E402

fig, axs = plt.subplots(1, 2, figsize=(9.5, 3.8))
viz.plot_heatmap(D1, ax=axs[0])
axs[0].set_title("footrule (SRD)", fontsize=9)
viz.plot_heatmap(D2, ax=axs[1])
axs[1].set_title("Kendall", fontsize=9)
fig.tight_layout()
