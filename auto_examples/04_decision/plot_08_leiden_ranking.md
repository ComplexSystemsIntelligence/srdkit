> The CWTS Leiden Ranking 2020 describes 1176 universities with bibliometric indicators of scientific impact, collaboration, open access publishing and gender diversity (period 2015-2018).

Source: https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_08_leiden_ranking.html

# A worked example: the indicators of the CWTS Leiden Ranking

The CWTS Leiden Ranking 2020 describes 1176 universities with bibliometric indicators of scientific impact, collaboration, open access publishing and gender diversity (period 2015-2018). Abonyi, Ipkovich, Dörgő and Héberger (2023) used it to show how SRD and non-negative matrix factorization select and validate the objectives of a many-objective ranking. Here SRD answers two questions: which size-independent indicators order the universities like the consensus of all indicators, and does fractional counting of co-authored publications make the impact indicators agree better?

```Python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import srdkit as sk
from srdkit import viz

```

## Which indicators follow the consensus?

The reference is the mean rank (Borda) of the 18 size-independent indicators under fractional counting.

```Python
groups = [sk.datasets.LEIDEN_GROUPS](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.LEIDEN_GROUPS.html#srdkit.datasets.LEIDEN_GROUPS)
indicators = sum(groups.values(), )
U = [sk.datasets.load_leiden_ranking](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.load_leiden_ranking.html#srdkit.datasets.load_leiden_ranking)("fractional")
res = sk.srd(U[indicators], reference="borda")
val = res.validate()                    # n = 1176: normal approximation with exact moments
print(val.table[["SRD%", "verdict"]].round(1))
print("5% and 95% points:", {k: round(100 * v, 2) for k, v in val.percentiles.items() if k in ("XX1", "XX19")})
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(10.5, 5.4))
colors = {c: viz._style.CATEGORICAL[k] for k, (g, cols) in enumerate(groups.items()) for c in cols}
[viz.plot_srd](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_srd.html#srdkit.viz.plot_srd)(res, val, ax=ax, colors=colors)
handles = [plt.Line2D(, , color=viz._style.CATEGORICAL[k], lw=2) for k in range(len(groups))]
ax.legend(handles, list(groups), frameon=False, fontsize=8, loc="lower left", bbox_to_anchor=(0.0, 0.03))
fig.tight_layout()

```

![plot 08 leiden ranking](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_08_leiden_ranking_001.png)

```
                      SRD%   verdict
solution
PP_green_OA           24.7   similar
PP_OA                 25.1   similar
MNCS                  25.9   similar
PP_top50              26.4   similar
PP_top10              27.1   similar
PP_top5               27.1   similar
PP_top1               28.8   similar
PP_hybrid_OA          31.4   similar
PP_long_dist_collab   33.7   similar
PP_int_collab         35.2   similar
PP_collab             35.7   similar
PP_bronze_OA          36.1   similar
MCS                   36.5   similar
PP_industry_collab    40.4   similar
PA_F_MF               51.3   similar
PP_gold_OA            62.7   similar
PP_short_dist_collab  78.9  reversed
PP_OA_unknown         85.2  reversed
5% and 95% points: {'XX1': 64.64, 'XX19': 68.69}

```

With 1176 objects the band of random rankings is narrow (the 5% and 95% points are within a few percent of 2/3), so almost every indicator differs from random; what matters is how far it is from the consensus. Cross-validation gives the uncertainty of every SRD value.

```Python
cv = sk.cross_validate(U[indicators], reference="borda", scheme="random", n_folds=8, random_state=0)
print((100 * cv.summary()[["mean", "std"]]).round(2).head(8))
print(cv.test(test="wilcoxon")[["A", "B", "p", "mark"]].head(8))

```

```
               mean   std
solution
PP_green_OA   24.62  0.28
PP_OA         25.17  0.28
MNCS          25.91  0.19
PP_top50      26.35  0.28
PP_top5       27.11  0.28
PP_top10      27.12  0.25
PP_top1       28.79  0.40
PP_hybrid_OA  31.37  0.38
              A                    B         p  mark
0   PP_green_OA                PP_OA  0.007812    **
1         PP_OA                 MNCS  0.007812    **
2          MNCS             PP_top50  0.007812    **
3      PP_top50              PP_top5  0.007812    **
4       PP_top5             PP_top10  0.640625  n.s.
5      PP_top10              PP_top1  0.007812    **
6       PP_top1         PP_hybrid_OA  0.007812    **
7  PP_hybrid_OA  PP_long_dist_collab  0.007812    **

```

## Full or fractional counting?

Under full counting a co-authored publication counts fully for every university involved, under fractional counting it is divided among them; only the impact indicators depend on the choice. The six impact indicators under both counting methods are compared with their common consensus, and SRD-ANOVA on eight cross-validation folds separates the effect of the indicator, of the counting method and of their interaction.

```Python
B = [sk.datasets.load_leiden_ranking](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.load_leiden_ranking.html#srdkit.datasets.load_leiden_ranking)("both")
imp = groups["impact"]
wide = {c: B[B.counting == c].set_index("university")[imp].add_suffix(f"|{c}") for c in ("full", "fractional")}
XI = [pd.concat](https://pandas.pydata.org/docs/reference/api/pandas.concat.html#pandas.concat)([wide["full"], wide["fractional"].loc[wide["full"].index]], axis=1)
cvc = sk.cross_validate(XI, reference="borda", scheme="random", n_folds=8, random_state=0)
long = [sk.anova.split_factors](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.split_factors.html#srdkit.anova.split_factors)(cvc.folds.melt(var_name="solution", value_name="srd"), names=["indicator", "counting"])
print([sk.anova.anova](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.anova.html#srdkit.anova.anova)(long, response="srd", factors=["indicator", "counting"]).round(4))
means = long.assign(srd=100 * long.srd).pivot_table(index="indicator", columns="counting", values="srd")
print(means.loc[imp].round(2))
print("mean over the indicators:", means.mean().round(2).to_dict())
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(7.2, 3.4))
sd = long.assign(srd=100 * long.srd).pivot_table(index="indicator", columns="counting", values="srd", aggfunc="std")
x = [np.arange](https://numpy.org/doc/stable/reference/generated/numpy.arange.html#numpy.arange)(len(imp))
for k, (c, off) in enumerate((("full", -0.17), ("fractional", 0.17))):
    ax.errorbar(x + off, means.loc[imp, c], yerr=sd.loc[imp, c], fmt="o", ms=5, capsize=3,
                color=viz._style.CATEGORICAL[k], label=f"{c} counting")
ax.set_xticks(x)
ax.set_xticklabels(imp)
ax.set_ylabel("SRD (%) to the consensus")
ax.legend(frameon=False, fontsize=8)
viz._style.despine(ax)
fig.tight_layout()

```

![plot 08 leiden ranking](https://complexsystemsintelligence.github.io/srdkit/_images/sphx_glr_plot_08_leiden_ranking_002.png)

```
                    df      SS      MS           F    p  eta2_partial
term
indicator            5  0.1804  0.0361  14634.3538  0.0        0.9989
counting             1  0.0014  0.0014    587.3229  0.0        0.8749
indicator:counting   5  0.0274  0.0055   2224.1857  0.0        0.9925
Residual            84  0.0002  0.0000         NaN  NaN           NaN
counting   fractional   full
indicator
MCS             23.70  19.65
MNCS             9.44  14.26
PP_top1         16.40  18.97
PP_top5         11.36  10.37
PP_top10        11.12   8.03
PP_top50        13.44   9.52
mean over the indicators: {'fractional': 14.24, 'full': 13.47}

```

**Total running time of the script:** (0 minutes 0.710 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
