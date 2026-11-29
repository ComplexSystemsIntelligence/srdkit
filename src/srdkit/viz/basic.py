"""The classical SRD plot, null distributions, heatmaps, contributions and rank flows."""

from __future__ import annotations

import numpy as np
import pandas as pd
from matplotlib import pyplot as plt

from ._style import BRAND, BRAND_HEAT, DIVERGING, GRAY, INK, REFERENCE_COLOR, VERDICT_COLORS, VERM, ax_or_new, despine


def plot_srd(result, crrn=None, ax=None, show: str = "cumulative", label_rotation: float = 90, colors=None,
             annotate: bool = True, title=None):
    """The classical SRD plot (Héberger, 2010).

    Every solution is a vertical line at its normalized SRD (in %) whose height
    equals the same value (left axis), labelled by its name. The right axis shows
    the null distribution of random rankings (``show="cumulative"``: cumulative
    relative frequency in %, ``"density"``: relative frequencies, ``None``: nothing)
    with the XX1 (5%), Med and XX19 (95%) points as dotted lines. With a CRRN
    result the lines are coloured by the verdict (similar, random, reversed).
    """
    from ..validation import crrn as _crrn

    ax = ax_or_new(ax, (7.2, 4.0))
    if crrn is None and show is not None:
        crrn = _crrn(result)
    vals = 100 * result.normalized
    order = vals.sort_values(kind="stable")
    xs_ = order.to_numpy(dtype=float)
    # rotated labels need about 2.2 %-units of horizontal room at the default size;
    # when neighbours are closer, the labels move to a row above the plot with leader lines
    fig_w = ax.figure.get_size_inches()[0] * ax.get_position().width
    min_gap = 102 * (8.5 / 72) / max(fig_w, 1e-3)
    dodge = annotate and xs_.size > 1 and np.min(np.diff(xs_)) < min_gap
    if dodge:
        pos = xs_.copy()
        for k in range(1, pos.size):
            pos[k] = max(pos[k], pos[k - 1] + min_gap)
        shift = (pos - xs_).mean()
        pos = np.clip(pos - shift, 0, None)
        for k in range(1, pos.size):
            pos[k] = max(pos[k], pos[k - 1] + min_gap)
    longest = max((len(str(c)) for c in order.index), default=1)
    top = 104 + 2.6 * longest if dodge else 115
    for k, (c, v) in enumerate(order.items()):
        col = colors.get(c, BRAND) if isinstance(colors, dict) else (
            VERDICT_COLORS[crrn.table.loc[c, "verdict"]] if crrn is not None else BRAND)
        ax.plot([v, v], [0, v], color=col, lw=2.0, solid_capstyle="butt", clip_on=False, zorder=3)
        ax.plot([v], [v], marker="o", ms=3.5, color=col, clip_on=False, zorder=3)
        if annotate and not dodge:
            ax.text(v, v + 1.5, str(c), rotation=label_rotation, ha="center", va="bottom", fontsize=7.5, color=INK)
        elif annotate:
            ax.plot([v, v, pos[k]], [v, 100.5, 102.5], color=col, lw=0.5, alpha=0.8, zorder=2, clip_on=False)
            ax.text(pos[k], 103.0, str(c), rotation=90, ha="center", va="bottom", fontsize=7.5, color=INK)
    ax.set_xlim(-1, max(101, (pos.max() + 1) if dodge else 101))
    ax.set_ylim(0, top if annotate else 100)
    name = str(result.distance) if result.meta.get("value_based") else "SRD"
    ax.set_xlabel(f"{name} (%)")
    ax.set_ylabel(f"{name} (%)")
    despine(ax, ("left", "bottom", "right"))
    if crrn is not None and show is not None:
        d = crrn.distribution
        ax2 = ax.twinx()
        x = 100 * d.normalized_values
        if show == "cumulative":
            ax2.plot(x, 100 * np.cumsum(d.probs), color=INK, lw=1.0)
            ax2.set_ylabel("cumulative relative frequency (%)")
            ax2.set_ylim(0, top if annotate else 100)
        else:
            if hasattr(d, "mu") and d.kind == "normal":
                xs = np.linspace(0, 100, 400)
                from scipy import stats

                pdf = stats.norm.pdf(xs / 100 * d.scale, d.mu, d.sigma) * d.scale / 100
                ax2.plot(xs, pdf, color=INK, lw=1.0)
            else:
                ax2.plot(x, d.probs, color=INK, lw=1.0, marker="^", ms=2.5, markevery=2)
            ax2.set_ylabel("relative frequency")
            ax2.set_ylim(bottom=0)
        p = d.percentiles(normalized=True)
        for key in ("XX1", "Med", "XX19"):
            ax.plot([100 * p[key]] * 2, [0, 100], color=GRAY, ls=":", lw=1.0)
            ax.text(100 * p[key], 100.5, key, ha="center", va="bottom", fontsize=6.5, color=GRAY,
                    bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.3})
        ax2.spines["top"].set_visible(False)
    if title:
        ax.set_title(title, fontsize=10, loc="left")
    return ax


def plot_distribution(dist, values=None, ax=None, cumulative: bool = False, normalized: bool = True, color=BRAND, label=None):
    """Plot a null distribution (pmf or cdf) and optionally mark observed values."""
    ax = ax_or_new(ax, (6.0, 3.0))
    x = dist.normalized_values if normalized else dist.values
    y = np.cumsum(dist.probs) if cumulative else dist.probs
    if cumulative:
        ax.step(x, y, where="post", color=color, lw=1.2, label=label)
    else:
        ax.vlines(x, 0, y, color=color, lw=1.0, label=label)
    if values is not None:
        for k, v in dict(values).items() if isinstance(values, (dict, pd.Series)) else enumerate(np.atleast_1d(values)):
            ax.axvline(v, color=VERM, lw=1.0, ls="--")
            ax.text(v, ax.get_ylim()[1] * 0.95, str(k), rotation=90, va="top", ha="right", fontsize=7, color=VERM)
    ax.set_xlabel("normalized SRD" if normalized else "SRD")
    ax.set_ylabel("cumulative probability" if cumulative else "probability")
    despine(ax)
    return ax


def plot_heatmap(D, ax=None, annotate: bool = True, cmap=BRAND_HEAT, cluster: bool = False, fmt: str = ".2f", vmax=None):
    """Heatmap of a pairwise SRD (or other dissimilarity) matrix; ``cluster`` reorders by optimal leaf ordering."""
    D = D if isinstance(D, pd.DataFrame) else pd.DataFrame(D)
    if cluster and D.shape[0] > 2:
        from scipy.cluster import hierarchy
        from scipy.spatial.distance import squareform

        Z = hierarchy.linkage(squareform(D.to_numpy(), checks=False), "average", optimal_ordering=True)
        idx = hierarchy.leaves_list(Z)
        D = D.iloc[idx, idx]
    k = D.shape[0]
    ax = ax_or_new(ax, (0.42 * k + 2.2, 0.42 * k + 1.2))
    im = ax.imshow(D.to_numpy(), cmap=cmap, vmin=0, vmax=vmax)
    ax.set_xticks(range(k))
    ax.set_yticks(range(k))
    ax.set_xticklabels(D.columns, rotation=90, fontsize=8)
    ax.set_yticklabels(D.index, fontsize=8)
    if annotate and k <= 20:
        vmx = np.nanmax(D.to_numpy()) if vmax is None else vmax
        for i in range(k):
            for j in range(k):
                v = D.iat[i, j]
                ax.text(j, i, format(v, fmt), ha="center", va="center", fontsize=6.5,
                        color="white" if v > 0.55 * vmx else INK)
    plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    return ax


def plot_contributions(result, ax=None, sort_objects: bool = True, cmap=BRAND_HEAT, max_objects: int = 60):
    """Heatmap of the absolute rank differences (objects x solutions, solutions in SRD order)."""
    C = result.contributions[result.order]
    if sort_objects:
        q = result.reference_ranks if result.reference_ranks.ndim == 1 else result.reference_ranks[:, 0]
        C = C.iloc[np.argsort(q, kind="stable")]
    C = C.iloc[:max_objects]
    ax = ax_or_new(ax, (0.45 * C.shape[1] + 2.5, 0.18 * C.shape[0] + 1.5))
    im = ax.imshow(C.to_numpy(), cmap=cmap, aspect="auto")
    ax.set_xticks(range(C.shape[1]))
    ax.set_xticklabels(C.columns, rotation=90, fontsize=8)
    ax.set_yticks(range(C.shape[0]))
    ax.set_yticklabels(C.index, fontsize=6.5)
    ax.set_xlabel("solution (in SRD order)")
    ax.set_ylabel("object (in reference order)")
    plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04, label="|rank difference|")
    return ax


def plot_rank_flow(result, columns=None, ax=None, highlight=None, cmap=DIVERGING):
    """Bump chart: the ranks of the objects in the reference and in the selected solutions."""
    cols = result.order[:4] if columns is None else list(columns)
    q = result.reference_ranks if result.reference_ranks.ndim == 1 else result.reference_ranks[:, 0]
    R = result.ranks[cols].to_numpy()
    n = result.n
    ax = ax_or_new(ax, (1.6 * (len(cols) + 1) + 1.5, 4.2))
    xs = np.arange(len(cols) + 1)
    norm = plt.Normalize(1, n)
    for i, obj in enumerate(result.ranks.index):
        ys = np.concatenate([[q[i]], R[i]])
        lw, alpha = (2.2, 1.0) if highlight is not None and obj in highlight else (1.0, 0.8)
        ax.plot(xs, ys, color=cmap(norm(q[i])), lw=lw, alpha=alpha, marker="o", ms=3)
    ax.set_xticks(xs)
    ax.set_xticklabels(["reference"] + cols, fontsize=8)
    ax.set_ylabel("rank")
    ax.invert_yaxis()
    ax.get_xticklabels()[0].set_color(REFERENCE_COLOR)
    despine(ax, ("left",))
    return ax


def plot_report(report, figsize=(11.0, 7.4)):
    """Four-panel overview of an :class:`srdkit.SRDReport`: SRD plot, CV boxes, heatmap, constellation."""
    from ..core import pairwise_srd
    from ..representation import constellation
    from .maps import plot_constellation
    from .validation import plot_cv

    fig, axs = plt.subplots(2, 2, figsize=figsize)
    plot_srd(report.result, report.crrn, ax=axs[0, 0])
    if report.cv is not None:
        plot_cv(report.cv, ax=axs[0, 1])
    else:
        axs[0, 1].axis("off")
    ref = report.result.meta.get("reference_spec", "mean")
    refv = ref if isinstance(ref, str) or callable(ref) else report.result.reference
    plot_heatmap(pairwise_srd(report.result.data, reference=refv), ax=axs[1, 0], annotate=report.result.srd.size <= 10)
    plot_constellation(constellation(report.result.data, reference=refv), ax=axs[1, 1])
    fig.tight_layout()
    return fig


__all__ = ["plot_srd", "plot_distribution", "plot_heatmap", "plot_contributions", "plot_rank_flow", "plot_report"]
