"""Plots of cross-validation, critical differences, ANOVA, influence and power."""

from __future__ import annotations

import numpy as np
import pandas as pd
from matplotlib import pyplot as plt

from ._style import BRAND, BRAND_HEAT, GRAY, INK, VERM, ax_or_new, cat_colors, despine


def plot_cv(cv, ax=None, test: str | None = "wilcoxon", whiskers: str = "range", alpha: float = 0.05, percent: bool = True):
    """Box plots of cross-validated SRD values in the order of their medians.

    ``whiskers="range"`` draws min/max (as rSRD), ``"xx"`` the 5% and 95% points.
    Consecutive pairs are tested (``test``) and marked: ``n.s.``, ``.``, ``*``, ``**``, ``***``.
    """
    s = cv.summary()
    f = cv.folds[s.index] * (100 if percent else 1)
    ax = ax_or_new(ax, (0.6 * f.shape[1] + 2.5, 3.6))
    pos = np.arange(f.shape[1])
    lo, hi = ("min", "max") if whiskers == "range" else ("XX1", "XX19")
    k = 100 if percent else 1
    for i, c in enumerate(s.index):
        q1, med, q3 = s.loc[c, "Q1"] * k, s.loc[c, "median"] * k, s.loc[c, "Q3"] * k
        ax.add_patch(plt.Rectangle((i - 0.3, q1), 0.6, max(q3 - q1, 1e-9), facecolor=BRAND, alpha=0.18, edgecolor=BRAND))
        ax.plot([i - 0.3, i + 0.3], [med, med], color=BRAND, lw=2)
        ax.plot([i, i], [s.loc[c, lo] * k, q1], color=BRAND, lw=1)
        ax.plot([i, i], [q3, s.loc[c, hi] * k], color=BRAND, lw=1)
        ax.plot(np.full(f.shape[0], i) + np.linspace(-0.12, 0.12, f.shape[0]), f[c], ".", color=INK, ms=2.5, alpha=0.6)
        if cv.full is not None:
            ax.plot([i], [cv.full[c] * k], marker="D", color=VERM, ms=4)
    ax.set_xticks(pos)
    ax.set_xticklabels(s.index, rotation=90, fontsize=8)
    ax.set_ylabel("SRD (%)" if percent else "scaled SRD")
    ax.set_xlim(-0.6, f.shape[1] - 0.4)
    if test is not None and f.shape[1] > 1:
        try:
            t = cv.test(test=test, pairs="consecutive", alpha=alpha)
            top = f.to_numpy().max()
            # with many solutions the marks alternate between two heights so that they never touch
            stagger = len(t) > 7
            for i, row in enumerate(t.itertuples()):
                y = top * (1.04 + (0.06 if (stagger and i % 2) else 0.0))
                ax.plot([i + 0.1, i + 0.9], [y, y], color=GRAY, lw=0.8)
                ax.text(i + 0.5, y, row.mark, ha="center", va="bottom", fontsize=7, color=INK)
            ax.set_ylim(top=top * (1.19 if stagger else 1.12))
        except ValueError:
            pass
    despine(ax)
    return ax


def plot_cd(friedman: dict, ax=None):
    """Critical difference diagram (Demšar, 2006) from :meth:`srdkit.CVResult.friedman`."""
    r = friedman["mean_ranks"].sort_values()
    cd = friedman["cd"]
    k = len(r)
    ax = ax_or_new(ax, (7.0, 0.32 * k + 1.4))
    lo, hi = 1, k
    ax.hlines(0, lo, hi, color=INK, lw=1)
    for t in range(lo, hi + 1):
        ax.vlines(t, -0.06, 0.06, color=INK, lw=1)
        ax.text(t, 0.12, str(t), ha="center", fontsize=8)
    half = (k + 1) // 2
    for i, (name, v) in enumerate(r.items()):
        left = i < half
        y = -0.3 - 0.25 * (i if left else k - 1 - i)
        x_end = lo - 0.3 if left else hi + 0.3
        ax.plot([v, v, x_end], [0, y, y], color=BRAND, lw=1)
        ax.text(x_end + (-0.05 if left else 0.05), y, f"{name} ({v:.2f})", ha="right" if left else "left", va="center", fontsize=8)
    # cliques: maximal groups of consecutive solutions within CD
    vals = r.to_numpy()
    cliques = []
    for i in range(k):
        j = i
        while j + 1 < k and vals[j + 1] - vals[i] <= cd:
            j += 1
        if j > i and not any(a <= i and j <= b for a, b in cliques):
            cliques.append((i, j))
    for c, (i, j) in enumerate(cliques):
        y = -0.18 - 0.07 * c
        ax.hlines(y, vals[i] - 0.03, vals[j] + 0.03, color=VERM, lw=3)
    ax.hlines(0.42, lo, lo + cd, color=INK, lw=1.5)
    ax.text(lo + cd / 2, 0.47, f"CD = {cd:.2f}", ha="center", fontsize=8)
    ax.set_xlim(lo - 2.5, hi + 2.5)
    ax.set_ylim(-0.4 - 0.25 * half, 0.6)
    ax.axis("off")
    return ax


def plot_anova_means(data: pd.DataFrame, factor: str, by: str | None = None, response: str = "srd", ax=None, percent: bool = True):
    """Means with 95% confidence intervals of the SRD values by ``factor`` (and lines by ``by``)."""
    ax = ax_or_new(ax, (6.5, 3.4))
    k = 100 if percent else 1
    groups = [None] if by is None else list(pd.unique(data[by]))
    cols = cat_colors(len(groups))
    levels = list(pd.unique(data[factor]))
    x = np.arange(len(levels))
    for gi, g in enumerate(groups):
        sub = data if g is None else data[data[by] == g]
        st = sub.groupby(factor, sort=False)[response].agg(["mean", "std", "count"]).reindex(levels)
        ci = 1.96 * st["std"] / np.sqrt(st["count"])
        off = (gi - (len(groups) - 1) / 2) * 0.08
        ax.errorbar(x + off, k * st["mean"], yerr=k * ci, marker="o", ms=4, capsize=3, color=cols[gi], lw=1.2,
                    label=None if g is None else str(g))
    ax.set_xticks(x)
    ax.set_xticklabels(levels, rotation=90, fontsize=8)
    ax.set_ylabel("SRD (%)" if percent else "scaled SRD")
    if by is not None:
        ax.legend(title=by, fontsize=7, title_fontsize=7, frameon=False)
    despine(ax)
    return ax


def plot_influence(influence: dict, ax=None, top: int = 25, cmap=BRAND_HEAT):
    """Heatmap of the leave-one-object-out changes of the scaled SRD (largest absolute effects first)."""
    D = influence["delta"]
    score = D.abs().max(axis=1).sort_values(ascending=False)
    D = D.loc[score.index[:top]]
    ax = ax_or_new(ax, (0.5 * D.shape[1] + 2.8, 0.22 * D.shape[0] + 1.5))
    v = np.abs(D.to_numpy()).max() or 1.0
    from ._style import DIVERGING

    im = ax.imshow(100 * D.to_numpy(), cmap=DIVERGING, vmin=-100 * v, vmax=100 * v, aspect="auto")
    ax.set_xticks(range(D.shape[1]))
    ax.set_xticklabels(D.columns, rotation=90, fontsize=8)
    ax.set_yticks(range(D.shape[0]))
    ax.set_yticklabels([f"{o} ({int(influence['order_changes'][o])})" for o in D.index], fontsize=7)
    ax.set_ylabel("removed object (order changes)")
    plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04, label="change of SRD (%-points)")
    _ = cmap
    return ax


def plot_power(table: pd.DataFrame, ax=None, target: float = 0.8):
    """Power curves of the CRRN test (rows = n, columns = correlation with the reference)."""
    ax = ax_or_new(ax, (6.0, 3.4))
    cols = cat_colors(table.shape[1])
    for c, col in zip(table.columns, cols):
        ax.plot(table.index, table[c], marker="o", ms=3.5, color=col, label=f"rho = {c}")
    ax.axhline(target, color=GRAY, ls=":", lw=1)
    ax.set_xlabel("number of objects n")
    ax.set_ylabel("probability of 'better than random'")
    ax.set_ylim(0, 1.02)
    ax.legend(fontsize=7, frameon=False)
    despine(ax)
    return ax


__all__ = ["plot_cv", "plot_cd", "plot_anova_means", "plot_influence", "plot_power"]
