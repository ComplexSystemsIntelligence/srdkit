"""
SRD-ordered parallel coordinates
================================

In a parallel-coordinate plot of ranks two adjacent axes produce one line
crossing for every discordant pair of objects, so the order of the axes decides
how readable the plot is. Ipkovich, Héberger and Abonyi (2021) place the axes by
SRD from the reference and decide the side of every axis by the deviation angle
seen from the reference. srdkit adds travelling-salesman orders that minimize the
summed SRD --- or directly the number of crossings --- of adjacent axes. Data: the
emission indicators of 146 countries, total emissions per capita as reference.
"""

import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

# %%
# Comparing orderings by the number of crossings
# ----------------------------------------------
# [snippet:orderings]
X, total = sk.datasets.load_co2(return_reference=True)
sub = X[["ENGeAllGHG", "ELHeCO_2", "TRPeCO_2", "MANeCO_2", "INDeAllGHG", "BLDeCO_2", "AGReAllGHG",
         "WASeAllGHG", "LUCFeAllGHG", "GDPpc", "RuralPop", "UrbanGrowth"]]
tab = sk.compare_orderings(sub, reference=total)
print(tab)
# [/snippet:orderings]

fig, axs = plt.subplots(2, 1, figsize=(10, 8.5))
viz.plot_parallel(sub, reference=total, method="alphabetical", spacing="uniform", ax=axs[0])
viz.plot_parallel(sub, reference=total, method="angle", ax=axs[1])
fig.tight_layout()

# %%
# The crossing-minimal order
# --------------------------
fig, ax = plt.subplots(figsize=(10, 4.4))
viz.plot_parallel(sub, reference=total, method="tsp-crossings", spacing="uniform", ax=ax)

# %%
# Deviation angles
# ----------------
# Small angles seen from the reference mean similar deviations from it.
print(sk.parcoord.angle_matrix(sub.iloc[:, :6], reference=total).round(0))
