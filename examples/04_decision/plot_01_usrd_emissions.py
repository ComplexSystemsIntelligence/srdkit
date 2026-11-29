"""
Utility-based SRD on greenhouse gas emissions
=============================================

Ipkovich, Héberger, Sebestyén and Abonyi (2024) interpret the transformation
before SRD as a single-attribute utility function and the reference as a
multi-attribute utility. We use the 2018 emission indicators of 146 countries:
first, total emissions per capita are the reference and SRD reveals which
sectors drive the total; then emissions get Derringer desirabilities (low
emission = desirable) and GDP per capita a utility (high = desirable), and the
"clean development utility" --- the additive aggregate --- ranks the countries.
"""

import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

# %%
# Which sectors resemble total emissions?
# ---------------------------------------
# [snippet:sectors]
X, total = sk.datasets.load_co2(return_reference=True)
res = sk.srd(X, reference=total)
val = res.validate()
print(val.table.round(3).head(8))
print(val.table["verdict"].value_counts())
# [/snippet:sectors]
fig, ax = plt.subplots(figsize=(10, 5.0))
viz.plot_srd(res, val, ax=ax, label_rotation=90)

# %%
# Clean development utility
# -------------------------
# [snippet:usrd]
cols = ["ENGeAllGHG", "AGReAllGHG", "INDeAllGHG", "WASeAllGHG", "LUCFeAllGHG", "GDPpc"]
D = X[cols]
utilities = {c: (lambda v: 1 - sk.utility.derringer_percentile(v, 10, 90)) for c in cols[:-1]}
utilities["GDPpc"] = lambda v: sk.utility.derringer_percentile(v, 10, 90)
u = sk.usrd(D, utilities=utilities, aggregation="additive")
print(u.validate().table.round(3))
cdu = sk.utility.aggregate(u.meta["utilities"], "additive")
best = D.index[cdu.argsort()[::-1][:8]].tolist()
print("highest clean development utility:", best)
# [/snippet:usrd]

fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
viz.plot_utilities(X["ENGeAllGHG"], {"Derringer (10-90 pct), reversed": lambda v: 1 - sk.utility.derringer_percentile(v, 10, 90),
                                       "ECDF, reversed": lambda v: 1 - sk.utility.ecdf(v),
                                       "min-max, reversed": lambda v: 1 - sk.utility.minmax(v)}, ax=axs[0],
                   xlabel="energy emissions (t CO2e per capita)")
viz.plot_srd(u, u.validate(), ax=axs[1], title="uSRD of the utilities")
fig.tight_layout()

# %%
# Parameter study: the aggregation rule
# -------------------------------------
for agg in ("additive", "multiplicative", "min", "max"):
    w = [0.15] * 5 + [0.15] if agg == "multiplicative" else None
    print(f"{agg:15s}", sk.usrd(D, utilities=utilities, aggregation=agg, weights=w).percent.round(1).tolist())
