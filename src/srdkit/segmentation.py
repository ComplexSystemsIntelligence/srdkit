r"""Segmentation with SRD: regimes of ranking sequences and range-dependent agreement.

Two segmentation problems arise naturally around SRD and are solved here
exactly by dynamic programming over contiguous segments (Bellman's optimal
partition, :math:`O(KT^2)` segment evaluations):

**Regimes of a ranking sequence.** When the same :math:`n` objects are ranked at
:math:`T` consecutive times (league tables, yearly indicators, process states),
the sequence splits into periods in which the ranking is stable. The cost of a
segment is the summed SRD (footrule) of its rankings from the segment's
footrule-optimal consensus; this consensus is computed exactly as an assignment
problem whose cost matrix is a difference of prefix sums, so every segment costs
one Hungarian solve. The number of segments is chosen by a permutation test on
the cost reduction (the time order is shuffled) or given by the user.
:func:`change_score` gives a quick profile: the SRD between the consensus of a
window before and after every time point.

**Range-dependent agreement.** A method may follow the reference well for small
values and fail for large ones. Sorting the objects by the reference turns the
contributions :math:`|r_{ij}-q_i|` into a signal; its optimal piecewise-constant
segmentation (:func:`displacement_segmentation`) and the sliding-window SRD
(:func:`local_srd_profile`) show *where* in the range a solution departs from
the reference.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment

from ._utils import as_frame, as_rng, srd_max
from .ranking import rank_matrix, rank_vector
from .reference import make_reference


# --------------------------------------------------------------------------- generic optimal partition
def optimal_partition(C: np.ndarray, n_segments: int, min_size: int = 1) -> tuple[list[int], float]:
    """Exact optimal partition of ``0..T`` into ``n_segments`` contiguous segments.

    ``C[a, b]`` is the cost of the segment ``[a, b)`` (``inf`` where not allowed).
    Returns the boundaries ``[0, b1, ..., T]`` and the total cost.
    """
    T = C.shape[0] - 1
    K = int(n_segments)
    F = np.full((K + 1, T + 1), np.inf)
    arg = np.zeros((K + 1, T + 1), dtype=int)
    F[0, 0] = 0.0
    for k in range(1, K + 1):
        for b in range(k * min_size, T + 1):
            a = np.arange((k - 1) * min_size, b - min_size + 1)
            if a.size == 0:
                continue
            vals = F[k - 1, a] + C[a, b]
            j = int(np.argmin(vals))
            F[k, b], arg[k, b] = vals[j], a[j]
    bounds = [T]
    for k in range(K, 0, -1):
        bounds.append(arg[k, bounds[-1]])
    return bounds[::-1], float(F[K, T])


# --------------------------------------------------------------------------- ranking sequences
def _rank_rows(seq, ascending=True) -> np.ndarray:
    A = np.asarray(seq, float)
    return np.vstack([rank_vector(row, ascending=ascending) for row in A])


def segment_costs(R: np.ndarray, consensus: str = "footrule", min_size: int = 1) -> np.ndarray:
    """Cost matrix ``C[a, b]`` = summed footrule of the rankings ``R[a:b]`` from their consensus."""
    T, n = R.shape
    pos = np.arange(1, n + 1, dtype=float)
    # prefix sums of the assignment cost |r_ti - p| and of the ranks
    D = np.abs(R[:, :, None] - pos[None, None, :])
    cum = np.concatenate([np.zeros((1, n, n)), np.cumsum(D, axis=0)])
    cumr = np.concatenate([np.zeros((1, n)), np.cumsum(R, axis=0)])
    C = np.full((T + 1, T + 1), np.inf)
    for a in range(T):
        for b in range(a + min_size, T + 1):
            M = cum[b] - cum[a]
            if consensus == "footrule":
                i, p = linear_sum_assignment(M)
                C[a, b] = M[i, p].sum()
            elif consensus == "borda":
                q = rank_vector((cumr[b] - cumr[a]) / (b - a))
                C[a, b] = np.abs(R[a:b] - q[None, :]).sum()
            else:
                raise ValueError("consensus must be 'footrule' or 'borda'")
    return C


@dataclass
class RankingSegmentation:
    """Result of :func:`segment_rankings`."""

    boundaries: list
    segments: list
    consensus: pd.DataFrame
    cost_curve: pd.Series
    within_srd: pd.Series
    n_segments: int
    meta: dict = field(default_factory=dict)

    @property
    def change_points(self) -> list:
        """Indices of the first time point of every segment after the first."""
        return list(self.boundaries[1:-1])


def segment_rankings(seq, n_segments: int | None = None, max_segments: int = 8, min_size: int = 2,
                     consensus: str = "footrule", ascending: bool = True, n_perm: int = 19, alpha: float = 0.05,
                     random_state=0, index=None, objects=None) -> RankingSegmentation:
    """Optimal segmentation of a sequence of rankings into stable regimes.

    Parameters
    ----------
    seq : array-like, shape (T, n)
        Row ``t`` holds the scores (or ranks) of the ``n`` objects at time ``t``;
        every row is ranked.
    n_segments : int, optional
        Number of segments; selected by a permutation test when ``None``: the
        largest ``K`` whose cost reduction over ``K-1`` exceeds the ``1-alpha``
        quantile of the reductions obtained after shuffling the time order.
    consensus : {"footrule", "borda"}
        Segment consensus (exact footrule median or mean-rank).
    """
    A = np.asarray(seq, float)
    T, n = A.shape
    R = _rank_rows(A, ascending)
    C = segment_costs(R, consensus, min_size)
    Kmax = max(1, min(max_segments, T // min_size))
    costs = [optimal_partition(C, k, min_size)[1] for k in range(1, Kmax + 1)]
    if n_segments is None:
        rng = as_rng(random_state)
        gains = np.zeros((n_perm, Kmax))
        for p in range(n_perm):
            Rp = R[rng.permutation(T)]
            Cp = segment_costs(Rp, consensus, min_size)
            cp = [optimal_partition(Cp, k, min_size)[1] for k in range(1, Kmax + 1)]
            gains[p, 1:] = -np.diff(cp)
        obs = np.concatenate([[0.0], -np.diff(costs)])
        thr = np.quantile(gains, 1 - alpha, axis=0)
        K = 1
        for k in range(2, Kmax + 1):
            if obs[k - 1] > thr[k - 1]:
                K = k
            else:
                break
    else:
        K = int(n_segments)
    bounds, _ = optimal_partition(C, K, min_size)
    segs = list(zip(bounds[:-1], bounds[1:]))
    pos = np.arange(1, n + 1, dtype=float)
    cons, within = {}, {}
    for a, b in segs:
        M = np.abs(R[a:b, :, None] - pos[None, None, :]).sum(axis=0)
        i, p = linear_sum_assignment(M)
        q = np.empty(n)
        q[i] = pos[p]
        cons[f"{a}-{b - 1}"] = q
        within[f"{a}-{b - 1}"] = float(np.abs(R[a:b] - q[None, :]).sum(axis=1).mean() / srd_max(n))
    obj = objects if objects is not None else [f"o{i + 1}" for i in range(n)]
    tidx = list(index) if index is not None else list(range(T))
    return RankingSegmentation(boundaries=[int(b) for b in bounds], segments=[(tidx[a], tidx[b - 1]) for a, b in segs],
                               consensus=pd.DataFrame(cons, index=obj), cost_curve=pd.Series(costs, index=range(1, Kmax + 1)),
                               within_srd=pd.Series(within), n_segments=K, meta={"ranks": R, "time": tidx})


def change_score(seq, window: int = 5, ascending: bool = True) -> pd.Series:
    """Normalized SRD between the mean-rank consensus of ``window`` rankings before and after every time point."""
    R = _rank_rows(seq, ascending)
    T, n = R.shape
    out = np.full(T, np.nan)
    for t in range(window, T - window + 1):
        left = rank_vector(R[t - window:t].mean(axis=0))
        right = rank_vector(R[t:t + window].mean(axis=0))
        out[t] = np.abs(left - right).sum() / srd_max(n)
    return pd.Series(out, name="change_score")


# --------------------------------------------------------------------------- range-dependent agreement
def local_srd_profile(X, reference="mean", window: int | None = None, step: int = 1, columns=None, ties: str = "average") -> pd.DataFrame:
    """Sliding-window SRD along the reference.

    The objects are sorted by the reference; for every window of ``window``
    consecutive objects the columns and the reference are re-ranked inside the
    window and the normalized SRD is computed. Returns a DataFrame indexed by the
    mean reference value of the windows.
    """
    df = as_frame(X)
    y = make_reference(df, reference, ties=ties)
    order = np.argsort(y, kind="stable")
    n = df.shape[0]
    w = window or max(5, n // 5)
    cols = list(df.columns) if columns is None else list(columns)
    rows, idx = [], []
    for s in range(0, n - w + 1, step):
        sel = order[s:s + w]
        q = rank_vector(y[sel], ties=ties)
        R = rank_matrix(df.iloc[sel][cols], ties=ties).to_numpy()
        rows.append(np.abs(R - q[:, None]).sum(axis=0) / srd_max(w))
        idx.append(float(np.mean(y[sel])))
    return pd.DataFrame(rows, index=pd.Index(idx, name="reference"), columns=cols)


def piecewise_constant(signal, n_segments: int, min_size: int = 2) -> tuple[list[int], np.ndarray]:
    """Least-squares optimal piecewise-constant segmentation of a 1-D signal (boundaries, segment means)."""
    s = np.asarray(signal, float)
    T = s.size
    c1 = np.concatenate([[0.0], np.cumsum(s)])
    c2 = np.concatenate([[0.0], np.cumsum(s ** 2)])
    a = np.arange(T + 1)[:, None]
    b = np.arange(T + 1)[None, :]
    L = np.where(b > a, b - a, 1)
    S1 = c1[None, :] - c1[:, None]
    S2 = c2[None, :] - c2[:, None]
    C = np.where(b - a >= min_size, S2 - S1 ** 2 / L, np.inf)
    bounds, _ = optimal_partition(C, n_segments, min_size)
    means = np.array([s[bounds[k]:bounds[k + 1]].mean() for k in range(len(bounds) - 1)])
    return bounds, means


def displacement_segmentation(X, column: str, reference="mean", n_segments: int = 3, min_size: int = 3,
                              ties: str = "average") -> pd.DataFrame:
    """Segments of the reference range with homogeneous displacement of one solution.

    The contributions ``|r_ij - q_i|`` of ``column`` are ordered by the
    reference and segmented optimally; the table gives, for every segment, the
    range of the reference, the number of objects, the mean displacement and its
    share of the SRD of the column.
    """
    from .core import srd

    res = srd(X, reference=reference, ties=ties)
    y = res.reference if res.reference.ndim == 1 else res.reference[:, 0]
    order = np.argsort(y, kind="stable")
    d = res.contributions[column].to_numpy()[order]
    bounds, means = piecewise_constant(d, n_segments, min_size)
    tot = d.sum() or 1.0
    rows = []
    for k in range(len(bounds) - 1):
        a, b = bounds[k], bounds[k + 1]
        rows.append({"segment": k + 1, "ref_min": float(y[order][a]), "ref_max": float(y[order][b - 1]), "n": b - a,
                     "mean_displacement": float(means[k]), "share_of_srd": float(d[a:b].sum() / tot)})
    return pd.DataFrame(rows).set_index("segment")
