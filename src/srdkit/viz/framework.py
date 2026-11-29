"""Plots of the consensus framework: COVAT heatmap, mean ranks with spread, method parallel coordinates, PWR sequences."""

from __future__ import annotations

import numpy as np
import pandas as pd
from matplotlib import pyplot as plt

from ._style import BRAND, BRAND_HEAT, GRAY, INK, VERM, ax_or_new, cat_colors, despine


def plot_covat(cov, ax=None, annotate: bool = True, fmt: str = ".0f", cmap=BRAND_HEAT):
    """Heatmap of a :class:`srdkit.framework.CovatResult`, rows/columns ordered by increasing sums.

    The column sums are given in brackets after the column names; the leftmost
    column is the alternative most similar to all others.
    """
    M = cov.matrix
    k = M.shape[0]
    ax = ax_or_new(ax, (0.45 * k + 2.4, 0.45 * k + 1.6))
    im = ax.imshow(M.to_numpy(), cmap=cmap, vmin=0)
    ax.set_xticks(range(k))
    ax.set_yticks(range(k))
    ax.set_xticklabels([f"{c} ({cov.sums[c]:.0f})" for c in M.columns], rotation=90, fontsize=8)
    ax.set_yticklabels(M.index, fontsize=8)
    if annotate and k <= 22:
        vmx = np.nanmax(M.to_numpy())
        for i in range(k):
            for j in range(k):
                v = M.iat[i, j]
                ax.text(j, i, format(v, fmt), ha="center", va="center", fontsize=6.5, color="white" if v > 0.55 * vmx else INK)
    ax.set_xlabel("benchmark (each alternative once; column sum in brackets)", fontsize=8)
    plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04, label=f"{cov.measure.upper()} [%]")
    return ax


def plot_consensus(fc, ax=None, show_methods: bool = True):
    """Mean ranks of the alternatives with their spread across the methods.

    Boxes span the inter-quartile range of the method ranks, whiskers the range,
    the dot is the mean rank; significant neighbouring differences (pairwise
    table of the result) are marked by asterisks between the boxes.
    """
    R = fc.ranks.loc[fc.order]
    k, m = R.shape
    ax = ax_or_new(ax, (max(5.5, 0.55 * k + 1.5), 3.6))
    bp = ax.boxplot(R.to_numpy().T, positions=range(k), widths=0.55, whis=(0, 100), patch_artist=True,
                    medianprops={"color": INK, "lw": 1.0})
    for b in bp["boxes"]:
        b.set_facecolor("#DCE7F2")
        b.set_edgecolor(BRAND)
    if show_methods:
        cols = cat_colors(m)
        for j, c in enumerate(R.columns):
            ax.scatter(np.arange(k) + (j - (m - 1) / 2) * 0.05, R[c], s=9, color=cols[j], zorder=3, label=c)
        ax.legend(frameon=False, fontsize=7, ncol=1, loc="upper left", bbox_to_anchor=(1.01, 1.0), title="method",
                  title_fontsize=7)
    ax.plot(range(k), R.mean(axis=1), "D", color=VERM, ms=5, zorder=4)
    pw = fc.pairwise
    if len(pw) and fc.meta.get("pairs") == "neighbors":
        col = "p_adj" if "p_adj" in pw else "p"
        for i, row in pw.reset_index(drop=True).iterrows():
            p = row[col]
            star = "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else ""
            if star:
                ax.text(i + 0.5, 0.6, star, ha="center", va="bottom", fontsize=9, color=VERM)
    ax.set_xticks(range(k))
    ax.set_xticklabels(R.index, rotation=90, fontsize=8)
    ax.set_ylim(k + 0.6, 0.4)
    ax.set_ylabel("rank by the methods (1 = best)")
    f = fc.friedman
    ax.set_title(f"Friedman p = {f['p']:.2g}, Kendall W = {f['W']:.2f}", fontsize=9, loc="left")
    despine(ax)
    return ax


def plot_method_parallel(fc, ax=None, order=None, highlight=None):
    """Parallel coordinates of the method rankings, axes in the optimal adjacent order.

    Every line is an alternative; ``order`` defaults to ``fc.adjacent[0]`` (the
    order minimizing the summed absolute rank differences of neighbouring axes).
    """
    order = list(fc.adjacent[0]) if order is None else list(order)
    R = fc.ranks[order]
    k, m = R.shape
    ax = ax_or_new(ax, (max(5.5, 0.9 * m + 2.0), 3.6))
    cons = fc.consensus["consensus_rank"].reindex(R.index)
    cmap = plt.get_cmap("viridis")
    for alt in R.index:
        lw = 2.2 if highlight is not None and alt in highlight else 1.0
        ax.plot(range(m), R.loc[alt], color=cmap((cons[alt] - 1) / max(k - 1, 1)), lw=lw, alpha=0.85)
        ax.text(m - 1 + 0.08, R.loc[alt].iloc[-1], alt, fontsize=6.5, va="center", color=INK)
    for j in range(m):
        ax.axvline(j, color=GRAY, lw=0.6, ls=":")
    ax.set_xticks(range(m))
    ax.set_xticklabels(order, rotation=90, fontsize=8)
    ax.set_xlim(-0.25, m - 1 + 1.1)
    ax.set_ylim(k + 0.5, 0.5)
    ax.set_ylabel("rank")
    ax.set_title(f"summed adjacent rank differences: {fc.adjacent[1]:.0f}", fontsize=9, loc="left")
    despine(ax, ("left",))
    return ax


def plot_fair_comparison(fc, axes=None, figsize=(12.5, 4.0)):
    """Two panels: consensus of the alternatives and the parallel coordinates of the methods."""
    if axes is None:
        fig, axes = plt.subplots(1, 2, figsize=figsize, gridspec_kw={"width_ratios": [1.3, 1], "wspace": 0.6})
    plot_consensus(fc, ax=axes[0])
    plot_method_parallel(fc, ax=axes[1])
    return axes


def plot_pwr_sequence(seq: dict, ax=None):
    """Ranks of the alternatives along a :func:`srdkit.tournament.pwr_sequence` (thresholds on the x axis)."""
    R = seq["ranks"]
    k, t = R.shape
    ax = ax_or_new(ax, (6.0, 3.4))
    cons = seq["consensus"]["rank"].reindex(R.index)
    cmap = plt.get_cmap("viridis")
    for alt in R.index:
        ax.plot(range(t), R.loc[alt], marker="o", ms=3, color=cmap((cons[alt] - 1) / max(k - 1, 1)), lw=1.0)
        ax.text(t - 1 + 0.1, R.loc[alt].iloc[-1], alt, fontsize=6.5, va="center")
    ax.set_xticks(range(t))
    ax.set_xticklabels(R.columns, fontsize=8)
    ax.set_ylim(k + 0.5, 0.5)
    ax.set_ylabel("PWR rank")
    ax.set_xlabel("indifference threshold (fraction of the criterion range)")
    despine(ax)
    return ax


def plot_weights(weights: pd.Series, ax=None, groups: pd.Series | None = None):
    """Bar chart of data-driven weights (coloured by group when given)."""
    w = weights.sort_values(ascending=False)
    ax = ax_or_new(ax, (max(4.5, 0.35 * len(w) + 1.5), 2.8))
    if groups is not None:
        g = groups.reindex(w.index)
        pal = cat_colors(int(g.max()))
        colors = [pal[int(v) - 1] for v in g]
    else:
        colors = BRAND
    ax.bar(range(len(w)), w.to_numpy(), color=colors)
    ax.set_xticks(range(len(w)))
    ax.set_xticklabels(w.index, rotation=90, fontsize=8)
    ax.set_ylabel("weight")
    despine(ax)
    return ax
