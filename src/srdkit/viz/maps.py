"""SRD maps, constellations, dendrograms and SRD-ordered parallel coordinates."""

from __future__ import annotations

import numpy as np
import pandas as pd
from matplotlib import pyplot as plt

from ._style import BRAND, GRAY, INK, REFERENCE_COLOR, VERDICT_COLORS, ax_or_new, cat_colors, despine


def plot_srd_map(coords: pd.DataFrame, ax=None, verdicts=None, labels: bool = True):
    """Scatter of an :func:`srdkit.srd_map` embedding; the reference is a green star at the origin."""
    ax = ax_or_new(ax, (5.0, 4.4))
    for name, (x, y) in coords[["dim1", "dim2"]].iterrows():
        if name == "reference":
            ax.plot(x, y, marker="*", ms=14, color=REFERENCE_COLOR, zorder=3)
            continue
        col = VERDICT_COLORS.get(verdicts.get(name), BRAND) if verdicts is not None else BRAND
        ax.plot(x, y, "o", ms=6, color=col)
        if labels:
            ax.annotate(str(name), (x, y), xytext=(4, 3), textcoords="offset points", fontsize=7.5, color=INK)
    ax.set_aspect("equal", adjustable="datalim")
    st = coords.attrs.get("stress")
    ax.set_xlabel("dimension 1" + (f"   (stress = {st:.3f})" if st is not None else ""))
    ax.set_ylabel("dimension 2")
    despine(ax)
    return ax


def plot_constellation(const: pd.DataFrame, ax=None, verdicts=None, rings=(0.25, 0.5, 2 / 3, 0.75, 1.0), percentiles=None):
    """Polar SRD constellation: the reference at the centre, every solution at its exact scaled SRD.

    Rings mark scaled SRD levels (2/3 is the expected value of a random
    ranking); ``percentiles`` (a dict as returned by
    :meth:`SRDDistribution.percentiles`) adds the XX1 and XX19 circles.
    """
    ax = ax_or_new(ax, (5.0, 5.0))
    t = np.linspace(0, 2 * np.pi, 361)
    ring_texts = []
    for r in rings:
        ax.plot(r * np.cos(t), r * np.sin(t), color=GRAY, lw=0.6, ls="--" if abs(r - 2 / 3) < 1e-9 else ":")
    # ring labels on the side with the fewest solutions, stacked so that close rings do not collide
    ang = np.degrees(np.arctan2(const["y"].to_numpy(float), const["x"].to_numpy(float))) if len(const) else np.array([])
    cands = np.arange(0, 360, 15)
    side = max(cands, key=lambda a: np.min(np.abs((ang - a + 180) % 360 - 180)) if ang.size else 0)
    if percentiles is not None:
        for key in ("XX1", "XX19"):
            r = percentiles[key]
            ax.plot(r * np.cos(t), r * np.sin(t), color=VERDICT_COLORS["reversed" if key == "XX19" else "similar"],
                    lw=0.8, alpha=0.6)
    ax.plot(0, 0, marker="*", ms=14, color=REFERENCE_COLOR, zorder=3)
    for name, row in const.iterrows():
        col = VERDICT_COLORS.get(verdicts.get(name), BRAND) if verdicts is not None else BRAND
        ax.plot([0, row.x], [0, row.y], color=col, lw=0.6, alpha=0.5)
        ax.plot(row.x, row.y, "o", ms=6, color=col)
    lim = max(1.02, float(const["radius"].max()) * 1.1)
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.axis("off")
    rr = sorted(rings)
    for r in rr:
        # the ring of random rankings (2/3) is labelled apart from the regular quarter rings
        a = np.radians(side + (28 if abs(r - 2 / 3) < 1e-9 else 0))
        lab = "2/3" if abs(r - 2 / 3) < 1e-9 else f"{100 * r:.0f}%"
        ring_texts.append(ax.text(r * np.cos(a), r * np.sin(a), lab, fontsize=6.5, color=GRAY,
                                  ha="center", va="center", bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.2}))
    from ._style import place_labels

    pts = const[["x", "y"]].to_numpy(float)
    ax._srdkit_relabel = place_labels(ax, pts, list(const.index), fontsize=7.5, color=INK, origin=(0.0, 0.0),
                                      avoid=ring_texts)
    st = const.attrs.get("stress")
    if st is not None:
        ax.set_title(f"SRD constellation (stress {st:.3f})", fontsize=9, loc="left")
    return ax


def plot_dendrogram(X, ax=None, method: str = "average", kind: str = "srd", color_threshold=None):
    """Dendrogram of the solutions from pairwise SRD-type dissimilarities."""
    from scipy.cluster import hierarchy

    from ..clustering import srd_linkage

    Z, labels = srd_linkage(X, method=method, kind=kind)
    ax = ax_or_new(ax, (0.45 * len(labels) + 2, 3.4))
    hierarchy.dendrogram(Z, labels=labels, ax=ax, color_threshold=color_threshold, above_threshold_color=GRAY,
                         leaf_rotation=90, leaf_font_size=8)
    ax.set_ylabel(f"{kind} dissimilarity")
    despine(ax, ("left",))
    return ax


def plot_parallel(X, reference="mean", method: str = "angle", ax=None, color_by: str = "quantile", spacing: str = "srd",
                  show_reference: bool = True, lw: float = 0.7, alpha: float = 0.7):
    """Parallel coordinates of the ranks with SRD-based axis order (Ipkovich, Héberger and Abonyi, 2021).

    ``method``: an ordering of :func:`srdkit.parcoord.order_axes`. With
    ``spacing="srd"`` the axes are placed at their positions (SRD values or
    cumulative distances), with ``"uniform"`` equidistantly. Lines are coloured by
    the quantile class of the reference (``color_by="quantile"``) or by the
    reference rank (``"rank"``).
    """
    from .._utils import as_frame
    from ..core import srd
    from ..parcoord import order_axes, total_crossings
    from ..ranking import rank_matrix
    from ..reference import make_reference

    df = as_frame(X)
    order, pos = order_axes(df, method, reference)
    y = make_reference(df, reference)
    ext = pd.concat([pd.Series(y, index=df.index, name="reference"), df], axis=1)
    if "reference" not in order and show_reference:
        order = ["reference"] + list(order)
        pos = np.concatenate([[0.0], np.asarray(pos) + (np.min(np.diff(pos)) if len(pos) > 1 else 1.0) - np.min(pos)
                              if len(pos) else []])
    R = rank_matrix(ext[order])
    xs = np.asarray(pos, float) if spacing == "srd" else np.arange(len(order), dtype=float)
    if spacing == "srd" and np.ptp(xs) > 0:
        # keep a minimum gap so that close axes stay legible
        o = np.argsort(xs)
        gaps = np.diff(xs[o])
        min_gap = 0.015 * np.ptp(xs)
        xs[o] = xs[o][0] + np.concatenate([[0], np.cumsum(np.maximum(gaps, min_gap))])
    ax = ax_or_new(ax, (max(7.0, 0.5 * len(order) + 3), 4.2))
    qref = R["reference"].to_numpy()
    n = len(qref)
    if color_by == "quantile":
        edges = np.quantile(qref, [0.1, 0.25, 0.5, 0.75])
        cls = np.digitize(qref, edges)
        palette = ["#D55E00", "#E69F00", "#009E73", "#56B4E9", "#285780"]
        labels = ["D1", "Q1", "Q2", "Q3", "Q4"]
        cols = [palette[c] for c in cls]
    else:
        cmap = plt.get_cmap("viridis")
        cols = [cmap(v / n) for v in qref]
    idx = np.argsort(xs)
    for i in range(n):
        ax.plot(xs[idx], R.to_numpy()[i, idx], color=cols[i], lw=lw, alpha=alpha)
    for k, name in enumerate(order):
        ax.axvline(xs[k], color=REFERENCE_COLOR if name == "reference" else INK, lw=1.4 if name == "reference" else 0.8, ls=":")
    ax.set_ylim(n + 1, 0)
    ax.set_xticks([])
    names_ = [str(o) for o in order]
    state = {"artists": []}

    def relabel(scale: float = 1.0) -> None:
        """Axis names below the plot; names of axes that are too close move apart with thin leaders."""
        for a in state["artists"]:
            a.remove()
        state["artists"] = []
        fs = 7.5 * scale
        fig = ax.figure
        w_pt = max(fig.get_size_inches()[0] * ax.get_position().width * 72, 1.0)
        x0, x1 = ax.get_xlim()
        gap = (x1 - x0) * 1.45 * fs / w_pt
        srt = np.argsort(xs)
        p = np.asarray(xs, float)[srt].copy()
        orig = p.copy()
        for j in range(1, p.size):
            p[j] = max(p[j], p[j - 1] + gap)
        p -= (p - orig).mean()
        for j in range(1, p.size):
            p[j] = max(p[j], p[j - 1] + gap)
        pos = np.empty_like(p)
        pos[srt] = p
        moved = np.abs(pos - np.asarray(xs, float)) > 0.05 * gap
        ylab = n + 2 + 0.02 * n + (0.035 * n if moved.any() else 0.0)
        for k, name in enumerate(names_):
            col = REFERENCE_COLOR if name == "reference" else INK
            if moved.any():
                ln, = ax.plot([xs[k], xs[k], pos[k]], [n + 1, n + 1 + 0.015 * n, ylab - 0.012 * n], color=col, lw=0.5,
                              alpha=0.7, clip_on=False)
                state["artists"].append(ln)
            t = ax.text(pos[k], ylab, name, rotation=90, ha="center", va="top", fontsize=fs, color=col, clip_on=False)
            state["artists"].append(t)

    relabel(1.0)
    ax._srdkit_relabel = relabel
    ax.set_ylabel("rank")
    if color_by == "quantile":
        from ._style import legend_patches

        legend_patches(dict(zip(labels, palette)), ax, title="reference class", loc="upper left", bbox=(1.01, 1.0))
    tc = total_crossings(ext, [o for o in np.array(order)[idx]])
    ax.set_title(f"{method} ordering: {tc} crossings", fontsize=9, loc="left")
    despine(ax, ("left",))
    _ = (srd, cat_colors, BRAND)
    return ax


__all__ = ["plot_srd_map", "plot_constellation", "plot_dendrogram", "plot_parallel"]
