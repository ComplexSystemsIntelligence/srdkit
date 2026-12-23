> Ipkovich, Héberger, Sebestyén and Abonyi (2024) interpret the transformation before SRD as a single-attribute utility function and the reference as a multi-attribute utility.

Source: https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_01_usrd_emissions.html

# Utility-based SRD on greenhouse gas emissions

Ipkovich, Héberger, Sebestyén and Abonyi (2024) interpret the transformation before SRD as a single-attribute utility function and the reference as a multi-attribute utility. We use the 2018 emission indicators of 146 countries: first, total emissions per capita are the reference and SRD reveals which sectors drive the total; then emissions get Derringer desirabilities (low emission = desirable) and GDP per capita a utility (high = desirable), and the “clean development utility” — the additive aggregate — ranks the countries.

```Python
import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

```

## Which sectors resemble total emissions?

```Python
X, total = [sk.datasets.load_co2](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.load_co2.html#srdkit.datasets.load_co2)(return_reference=True)
res = sk.srd(X, reference=total)
val = res.validate()
print(val.table.round(3).head(8))
print(val.table["verdict"].value_counts())
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(10, 5.0))
[viz.plot_srd](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_srd.html#srdkit.viz.plot_srd)(res, val, ax=ax, label_rotation=90)

```

![plot 01 usrd emissions](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_01_usrd_emissions_001.png)

```
               SRD    SRD%  p_lower  p_upper  verdict
solution
ENGeAllGHG  1278.0  11.991      0.0      1.0  similar
ENGeCO_2    1672.0  15.688      0.0      1.0  similar
TOTeCO_2    1688.0  15.838      0.0      1.0  similar
ELHeCO_2    2412.0  22.631      0.0      1.0  similar
TRPeCO_2    2546.0  23.888      0.0      1.0  similar
MANeCO_2    2682.0  25.164      0.0      1.0  similar
GDPpc       2934.0  27.529      0.0      1.0  similar
INDeAllGHG  3428.0  32.164      0.0      1.0  similar
verdict
similar     15
reversed     4
random       1
Name: count, dtype: int64

<Axes: xlabel='SRD (%)', ylabel='SRD (%)'>

```

## Clean development utility

```Python
cols = ["ENGeAllGHG", "AGReAllGHG", "INDeAllGHG", "WASeAllGHG", "LUCFeAllGHG", "GDPpc"]
D = X[cols]
utilities = {c: (lambda v: 1 - [sk.utility.derringer_percentile](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.derringer_percentile.html#srdkit.utility.derringer_percentile)(v, 10, 90)) for c in cols[:-1]}
utilities["GDPpc"] = lambda v: [sk.utility.derringer_percentile](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.derringer_percentile.html#srdkit.utility.derringer_percentile)(v, 10, 90)
u = sk.usrd(D, utilities=utilities, aggregation="additive")
print(u.validate().table.round(3))
cdu = [sk.utility.aggregate](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.aggregate.html#srdkit.utility.aggregate)(u.meta["utilities"], "additive")
best = D.index[cdu.argsort()[::-1][:8]].tolist()
print("highest clean development utility:", best)
fig, axs = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(11, 4.6))
[viz.plot_utilities](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_utilities.html#srdkit.viz.plot_utilities)(X["ENGeAllGHG"], {"Derringer (10-90 pct), reversed": lambda v: 1 - [sk.utility.derringer_percentile](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.derringer_percentile.html#srdkit.utility.derringer_percentile)(v, 10, 90),
                                       "ECDF, reversed": lambda v: 1 - [sk.utility.ecdf](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.ecdf.html#srdkit.utility.ecdf)(v),
                                       "min-max, reversed": lambda v: 1 - [sk.utility.minmax](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.minmax.html#srdkit.utility.minmax)(v)}, ax=axs[0],
                   xlabel="energy emissions (t CO2e per capita)")
[viz.plot_srd](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_srd.html#srdkit.viz.plot_srd)(u, u.validate(), ax=axs[1], title="uSRD of the utilities")
fig.tight_layout()

```

![uSRD of the utilities](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_01_usrd_emissions_002.png)

```
                SRD    SRD%  p_lower  p_upper   verdict
solution
WASeAllGHG   3898.0  36.573    0.000    1.000   similar
ENGeAllGHG   4904.0  46.012    0.000    1.000   similar
INDeAllGHG   4922.0  46.181    0.000    1.000   similar
AGReAllGHG   5996.0  56.258    0.002    0.998   similar
LUCFeAllGHG  6218.0  58.341    0.010    0.990   similar
GDPpc        8528.0  80.015    1.000    0.000  reversed
highest clean development utility: ['Sweden', 'Ghana', 'Comoros', 'Switzerland', 'Burundi', 'Haiti', 'Malawi', 'Afghanistan']

```

## Parameter study: the aggregation rule

```Python
for agg in ("additive", "multiplicative", "min", "max"):
    w = [0.15] * 5 + [0.15] if agg == "multiplicative" else None
    print(f"{agg:15s}", sk.usrd(D, utilities=utilities, aggregation=agg, weights=w).percent.round(1).tolist())

```

```
additive        [46.0, 56.3, 46.2, 36.6, 58.3, 80.0]
multiplicative  [46.2, 56.3, 46.4, 36.7, 58.3, 79.9]
min             [69.8, 63.1, 69.4, 64.4, 45.6, 57.3]
max             [60.8, 62.4, 60.2, 52.6, 62.3, 70.3]

```

**Total running time of the script:** (0 minutes 11.224 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
