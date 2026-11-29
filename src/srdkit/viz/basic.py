"""The classical SRD plot, null distributions, heatmaps, contributions and rank flows."""

from __future__ import annotations

import numpy as np
import pandas as pd
from matplotlib import pyplot as plt

from ._style import BRAND, BRAND_HEAT, DIVERGING, GRAY, INK, REFERENCE_COLOR, VERDICT_COLORS, VERM, ax_or_new, despine


def plot_srd(result, crrn=None, ax=None, show: str = "cumulative", label_rotation: float = 90, colors=None,
             annotate: bool = True, title=None):
    """The classical SRD plot (Héberger, 2010).

    Every solution is a vertical line at its scaled SRD (in %) whose height
    equals the same value (left axis), labelled by its name. The right axis shows
    the null distribution of random rankings (``show="cumulative"``: cumulative
    relative frequency in %, ``"density"``: relative frequencies, ``None``: nothing).
    The distribution is discrete, so its 5% and 95% points (XX1 and XX19 in the
    SRD literature) are drawn as pairs of dashed lines at the two attainable values
    that bracket them (:meth:`SRDDistribution.brackets`), labelled at their midpoint;
    the median is dotted. With a CRRN result the lines are coloured by the verdict
    (similar, random, reversed).

    Labels never overlap: when the names of neighbouring solutions (or a name and
    a percentile label) would collide, the names move to a row above the plot and
    are connected to their lines by thin leaders. The layout is computed from the
    actual size of the axes and is redone by ``ax._srdkit_relabel(scale)`` when the
    fonts are enlarged afterwards (as the book figures are).
    """
    from ..validation import crrn as _crrn

    ax = ax_or_new(ax, (7.2, 4.0))
    if crrn is None and show is not None:
        crrn = _crrn(result)
    vals = 100 * result.normalized
    order = vals.sort_values(kind="stable")
    cols = {}
    for c, v in order.items():
        col = colors.get(c, BRAND) if isinstance(colors, dict) else (
            VERDICT_COLORS[crrn.table.loc[c, "verdict"]] if crrn is not None else BRAND)
        cols[c] = col
        ax.plot([v, v], [0, v], color=col, lw=2.0, solid_capstyle="butt", clip_on=False, zorder=3)
        ax.plot([v], [v], marker="o", ms=3.5, color=col, clip_on=False, zorder=3)
    name = str(result.distance) if result.meta.get("value_based") else "SRD"
    ax.set_xlabel(f"{name} (%)")
    ax.set_ylabel(f"{name} (%)")
    despine(ax, ("left", "bottom", "right"))
    # the room above 100 holds the labels: ticks and spines stop at 100
    ax.set_yticks(range(0, 101, 20))
    ax.spines["left"].set_bounds(0, 100)
    ax2 = None
    pct = []
    if crrn is not None and show is not None:
        d = crrn.distribution
        ax2 = ax.twinx()
        x = 100 * d.normalized_values
        if show == "cumulative":
            if d.kind == "normal" or x.size == 0:
                xs = np.linspace(0, 100, 600)
                ax2.plot(xs, 100 * np.asarray(d.cdf(xs / 100, normalized=True)), color=INK, lw=1.0)
            else:
                ax2.plot(x, 100 * np.cumsum(d.probs), color=INK, lw=1.0)
            ax2.set_ylabel("cumulative relative frequency (%)")
            ax2.set_yticks(range(0, 101, 20))
            ax2.spines["right"].set_bounds(0, 100)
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
        # the null distribution is discrete: the 5% and 95% points fall between two attainable
        # values, drawn as a pair of dashed lines (outer: still significant, inner: no longer);
        # the label sits at their midpoint, the best estimate of the percentile line
        p = d.percentiles(normalized=True)
        br = d.brackets(0.05, normalized=True)
        for pair in (br["lower"], br["upper"]):
            for v in pair:
                if np.isfinite(v):
                    ax.plot([100 * v] * 2, [0, 100], color=GRAY, ls=(0, (3, 2)), lw=0.9)
        ax.plot([100 * p["Med"]] * 2, [0, 100], color=GRAY, ls=":", lw=1.0)
        pct = [("5%", 100 * p["XX1"]), ("Med", 100 * p["Med"]), ("95%", 100 * p["XX19"])]
        ax2.spines["top"].set_visible(False)

    state = {"artists": []}
    base_fs, pct_fs = 7.5, 6.5

    def relabel(scale: float = 1.0) -> None:
        """(Re)draw the labels for fonts enlarged by ``scale``."""
        for a in state["artists"]:
            a.remove()
        state["artists"] = []
        fs, pfs = base_fs * scale, pct_fs * scale
        fig = ax.figure
        pos_ax = ax.get_position()
        w_pt = max(fig.get_size_inches()[0] * pos_ax.width * 72, 1.0)
        h_pt = max(fig.get_size_inches()[1] * pos_ax.height * 72, 1.0)
        x0, x1 = -1.0, 101.0
        xs_ = order.to_numpy(dtype=float)
        names = [str(c) for c in order.index]
        # a rotated label is about 1.15 font sizes thick and 0.6 font sizes per character long
        gap = (x1 - x0) * 1.2 * fs / w_pt
        pwidth = (x1 - x0) * 3.6 * pfs / w_pt          # width of a percentile label ("95%")
        lens = np.array([0.6 * fs * len(nm) for nm in names])
        # percentile labels: spread apart when close
        posl = [v for _, v in pct]
        for k in range(1, len(posl)):
            posl[k] = max(posl[k], posl[k - 1] + pwidth)
        if posl:
            shift = (np.array(posl) - np.array([v for _, v in pct])).mean()
            posl = [q - shift for q in posl]
            for k in range(1, len(posl)):
                posl[k] = max(posl[k], posl[k - 1] + pwidth)
        dodge = False
        if annotate and xs_.size > 1 and np.min(np.diff(xs_)) < gap:
            dodge = True
        if annotate and not dodge and posl:
            # a name rising above 100 must not cross a percentile label
            top_guess = 115.0
            for v, ln in zip(xs_, lens):
                reach = v + 1.5 + ln * top_guess / h_pt
                if reach > 100.2 and any(abs(v - q) < 0.5 * (pwidth + gap) for q in posl):
                    dodge = True
                    break
        row = 100.6 + (1.8 * pfs * 1.25 / h_pt) * 120 if posl else 102.5
        longest = float(lens.max()) if lens.size else 0.0
        if dodge:
            # top solves top = row + 1 + longest * top / h_pt
            top = (row + 1.0) / max(1.0 - (longest + 0.9 * fs) / h_pt, 0.35)
        else:
            reach = max([v + 1.5 for v in xs_], default=0)
            top = max(110.0, (reach) / max(1.0 - (longest + 6) / h_pt, 0.35)) if annotate else 100.0
            top = max(top, 103.0 + (2.2 * pfs / h_pt) * 120 if posl else top)
        pos = xs_.copy()
        if dodge:
            for k in range(1, pos.size):
                pos[k] = max(pos[k], pos[k - 1] + gap)
            shift = (pos - xs_).mean()
            pos = np.clip(pos - shift, 0.6 * gap, None)
            for k in range(1, pos.size):
                pos[k] = max(pos[k], pos[k - 1] + gap)
        if annotate:
            for k, (c, v) in enumerate(order.items()):
                if dodge:
                    ln, = ax.plot([v, v, pos[k]], [v, row - 1.5, row - 0.2], color=cols[c], lw=0.5, alpha=0.8,
                                  zorder=2, clip_on=False)
                    t = ax.text(pos[k], row, str(c), rotation=90, ha="center", va="bottom", fontsize=fs, color=INK)
                    state["artists"] += [ln, t]
                else:
                    t = ax.text(v, v + 1.5, str(c), rotation=label_rotation, ha="center", va="bottom", fontsize=fs,
                                color=INK)
                    state["artists"].append(t)
        for (lab, v), q in zip(pct, posl):
            if abs(q - v) > 0.2:
                ln, = ax.plot([v, v, q], [99.6, 100.0, 100.6], color=GRAY, lw=0.5, clip_on=False)
                state["artists"].append(ln)
            t = ax.text(q, 100.6, lab, ha="center", va="bottom", fontsize=pfs, color=GRAY, zorder=4,
                        bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.3})
            state["artists"].append(t)
        right = max(x1, (pos.max() + gap) if (dodge and pos.size) else x1)
        ax.set_xlim(x0, right)
        ax.set_ylim(0, top)
        if ax2 is not None and show == "cumulative":
            ax2.set_ylim(0, top)

    relabel(1.0)
    ax._srdkit_relabel = relabel
    if title:
        ax.set_title(title, fontsize=10, loc="left")
    return ax


def plot_distribution(dist, values=None, ax=None, cumulative: bool = False, normalized: bool = True, color=BRAND, label=None,
                      percent: bool = False):
    """Plot a null distribution (pmf or cdf) and optionally mark observed values.

    The probabilities are drawn as stems at the attainable values (the
    distribution is discrete); ``percent=True`` gives the scaled SRD in percent.
    """
    ax = ax_or_new(ax, (6.0, 3.0))
    x = dist.normalized_values if normalized else dist.values
    if percent and normalized:
        x = 100 * x
    y = np.cumsum(dist.probs) if cumulative else dist.probs
    if cumulative:
        ax.step(x, y, where="post", color=color, lw=1.2, label=label)
    else:
        ax.vlines(x, 0, y, color=color, lw=1.0, label=label)
    if values is not None:
        for k, v in dict(values).items() if isinstance(values, (dict, pd.Series)) else enumerate(np.atleast_1d(values)):
            ax.axvline(v, color=VERM, lw=1.0, ls="--")
            ax.text(v, ax.get_ylim()[1] * 0.95, str(k), rotation=90, va="top", ha="right", fontsize=7, color=VERM)
    ax.set_xlabel(("SRD (%)" if percent else "scaled SRD") if normalized else "SRD")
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
