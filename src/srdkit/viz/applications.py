"""Plots of segmentation, local profiles, Promethee-GAIA, Pareto fronts and utilities."""

from __future__ import annotations

import numpy as np
import pandas as pd
from matplotlib import pyplot as plt

from ._style import BRAND, GRAY, INK, REFERENCE_COLOR, VERM, ax_or_new, cat_colors, despine, place_labels


def plot_local_profile(profile: pd.DataFrame, ax=None, xxlines=None):
    """Sliding-window SRD of the solutions along the reference (output of :func:`srdkit.local_srd_profile`)."""
    ax = ax_or_new(ax, (6.5, 3.4))
    cols = cat_colors(profile.shape[1])
    for c, col in zip(profile.columns, cols):
        ax.plot(profile.index, 100 * profile[c], color=col, lw=1.4, label=str(c))
    ax.axhline(100 * 2 / 3, color=GRAY, ls="--", lw=0.8)
    ax.text(profile.index.min(), 100 * 2 / 3, " random (2/3)", va="bottom", fontsize=7, color=GRAY)
    if xxlines is not None:
        for v in xxlines:
            ax.axhline(100 * v, color=GRAY, ls=":", lw=0.8)
    ax.set_xlabel("reference value (window mean)")
    ax.set_ylabel("local SRD (%)")
    ax.legend(fontsize=7, frameon=False, ncol=2)
    despine(ax)
    return ax


def plot_ranking_sequence(seg, ax=None, objects=None, cmap="viridis"):
    """Ranks of the objects over time with the segment boundaries of :func:`srdkit.segment_rankings`."""
    R = seg.meta["ranks"]
    T, n = R.shape
    ax = ax_or_new(ax, (7.5, 3.8))
    cm = plt.get_cmap(cmap)
    show = range(n) if objects is None else objects
    for i in show:
        ax.plot(np.arange(T), R[:, i], color=cm(i / max(n - 1, 1)), lw=1.0, alpha=0.85)
    for b in seg.change_points:
        ax.axvline(b - 0.5, color=VERM, lw=1.5)
    ax.set_xlabel("time")
    ax.set_ylabel("rank")
    ax.invert_yaxis()
    ax.set_title(f"{seg.n_segments} regimes; within-regime SRD: " + ", ".join(f"{100 * v:.0f}%" for v in seg.within_srd),
                 fontsize=9, loc="left")
    despine(ax)
    return ax


def plot_change_score(score: pd.Series, ax=None, change_points=()):
    """Profile of :func:`srdkit.change_score`."""
    ax = ax_or_new(ax, (7.5, 2.4))
    ax.plot(score.index, 100 * score, color=BRAND, lw=1.4)
    for b in change_points:
        ax.axvline(b, color=VERM, lw=1.0, ls="--")
    ax.set_xlabel("time")
    ax.set_ylabel("change score (%)")
    despine(ax)
    return ax


def plot_gaia(gaia, ax=None, labels_alternatives: bool = False, phi=None, top: int | None = None):
    """GAIA plane: alternatives as points (coloured by the net flow), criteria as axes, the decision stick in red."""
    ax = ax_or_new(ax, (5.6, 5.0))
    S = gaia.scores.iloc[:, :2].to_numpy()
    sc = ax.scatter(S[:, 0], S[:, 1], c=None if phi is None else np.asarray(phi), cmap="viridis", s=14,
                    color=GRAY if phi is None else None, alpha=0.8)
    if phi is not None:
        plt.colorbar(sc, ax=ax, fraction=0.046, pad=0.04, label="net flow")
    if labels_alternatives:
        for name, (x, y) in zip(gaia.scores.index, S):
            ax.annotate(str(name), (x, y), fontsize=6, color=GRAY)
    L = gaia.loadings.iloc[:, :2]
    if top is not None:
        L = L.loc[(L ** 2).sum(axis=1).sort_values(ascending=False).index[:top]]
    sc_len = np.abs(S).max() / max(np.abs(L.to_numpy()).max(), 1e-12) * 0.9
    tips, names = [], []
    for name, (x, y) in L.iterrows():
        if x == 0 and y == 0:
            continue
        ax.annotate("", xy=(x * sc_len, y * sc_len), xytext=(0, 0), arrowprops={"arrowstyle": "->", "color": BRAND, "lw": 1.0})
        tips.append((x * sc_len, y * sc_len))
        names.append(name)
    st = np.asarray(gaia.decision_stick[:2]) * sc_len
    ax.annotate("", xy=(st[0], st[1]), xytext=(0, 0), arrowprops={"arrowstyle": "-|>", "color": VERM, "lw": 2.0})
    ex = gaia.explained
    ax.set_xlabel(f"PC1 ({100 * ex[0]:.0f}%)")
    ax.set_ylabel(f"PC2 ({100 * ex[1]:.0f}%)")
    ax.set_aspect("equal", adjustable="datalim")
    ax.set_title("sparse GAIA plane" if gaia.sparse else "GAIA plane", fontsize=9, loc="left")
    despine(ax)
    # criteria with (nearly) the same axis share one label; the others never overlap
    allpts = np.vstack([S, np.asarray(tips).reshape(-1, 2), np.zeros((1, 2))])
    pad = 0.12 * np.ptp(allpts, axis=0).max()
    ax.update_datalim(np.vstack([allpts.min(axis=0) - pad, allpts.max(axis=0) + pad]))
    ax.autoscale_view()
    ax._srdkit_relabel = place_labels(ax, tips, names, fontsize=7, color=BRAND)
    return ax


def plot_pareto_layers(scores: pd.DataFrame, layers, ax=None, max_layers: int = 6, annotate=None):
    """Two objectives (first two columns) coloured by the non-dominated sorting layer."""
    ax = ax_or_new(ax, (5.4, 4.4))
    S = scores.iloc[:, :2].to_numpy()
    L = np.asarray(layers)
    cols = cat_colors(max_layers)
    for k in range(min(L.max() + 1, max_layers)):
        sel = L == k
        pts = S[sel]
        o = np.argsort(pts[:, 0])
        ax.plot(pts[o, 0], pts[o, 1], "-o", ms=4, lw=0.8, color=cols[k], label=f"layer {k + 1}")
    rest = L >= max_layers
    if rest.any():
        ax.plot(S[rest, 0], S[rest, 1], ".", color=GRAY, ms=3, label=f"layer > {max_layers}")
    if annotate is not None:
        for name in annotate:
            i = list(scores.index).index(name)
            ax.annotate(str(name), S[i], xytext=(4, 3), textcoords="offset points", fontsize=7, color=INK)
    ax.set_xlabel(scores.columns[0])
    ax.set_ylabel(scores.columns[1])
    ax.legend(fontsize=7, frameon=False)
    despine(ax)
    return ax


def plot_utilities(x, utilities: dict, ax=None, xlabel: str = "value"):
    """Utility (transformation) functions evaluated on the values ``x``."""
    ax = ax_or_new(ax, (6.0, 3.4))
    xs = np.sort(np.asarray(x, float))
    cols = cat_colors(len(utilities))
    for (name, f), col in zip(utilities.items(), cols):
        u = np.asarray(f(xs), float)
        if u.min() < 0 or u.max() > 1:
            u = (u - u.min()) / (np.ptp(u) or 1.0)
        ax.plot(xs, u, color=col, lw=1.5, label=name)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("utility (scaled to [0, 1])")
    ax.legend(fontsize=7, frameon=False)
    despine(ax)
    return ax


def plot_displacement(result, column: str, ax=None, segments: pd.DataFrame | None = None):
    """Contributions ``|r - q|`` of one solution along the reference, with optional segment means."""
    q = result.reference_ranks if result.reference_ranks.ndim == 1 else result.reference_ranks[:, 0]
    y = result.reference if result.reference.ndim == 1 else result.reference[:, 0]
    o = np.argsort(y, kind="stable")
    d = result.contributions[column].to_numpy()[o]
    ax = ax_or_new(ax, (6.5, 3.0))
    ax.bar(np.arange(d.size), d, color=BRAND, alpha=0.6, width=0.85)
    if segments is not None:
        start = 0
        for _, row in segments.iterrows():
            ax.plot([start - 0.4, start + row.n - 0.6], [row.mean_displacement] * 2, color=VERM, lw=2)
            start += int(row.n)
    ax.set_xlabel("objects in reference order")
    ax.set_ylabel(f"|rank difference| of {column}")
    despine(ax)
    _ = (q, REFERENCE_COLOR)
    return ax


__all__ = ["plot_local_profile", "plot_ranking_sequence", "plot_change_score", "plot_gaia", "plot_pareto_layers",
           "plot_utilities", "plot_displacement"]
