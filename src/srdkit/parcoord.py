r"""SRD-based ordering of parallel coordinates.

In a parallel-coordinate plot of ranks every object is a polyline; two adjacent
axes produce one line crossing for every discordant pair of objects, so the
number of crossings between axes :math:`a` and :math:`b` is the Kendall distance
of their rankings, :math:`c=(1-\tau)N(N-1)/4` without ties. The plot is easiest
to read when similar variables are neighbours.

Ipkovich, Héberger and Abonyi (2021) order the axes by SRD: the reference sits at
position 0, every variable at the distance :math:`\mathrm{SRD}_{0j}` from it, and
the *deviation angle* of two variables seen from the reference,

.. math:: \cos\gamma_{jm}=\frac{\mathrm{SRD}_{0j}^2+\mathrm{SRD}_{0m}^2-\mathrm{SRD}_{jm}^2}{2\,\mathrm{SRD}_{0j}\mathrm{SRD}_{0m}},

decides on which side a variable is placed (:func:`angle_order`, a faithful port
of the authors' MATLAB/Octave toolbox, github.com/abonyilab/parcoord). The module
adds orderings that minimize the total distance (or the exact number of
crossings) of adjacent axes as a travelling-salesman path, solved exactly by the
Held-Karp dynamic programme for up to 13 axes and by nearest neighbour plus 2-opt
above, and the multidimensional scaling order used as a benchmark in the paper.
"""

from __future__ import annotations

import itertools

import numpy as np
import pandas as pd

from ._utils import as_frame
from .core import pairwise_srd
from .ranking import rank_matrix


def crossings(a, b) -> int:
    """Number of line crossings between two adjacent axes (discordant pairs of objects)."""
    a = np.asarray(a, float)
    b = np.asarray(b, float)
    iu = np.triu_indices(a.size, 1)
    da = (a[:, None] - a[None, :])[iu]
    db = (b[:, None] - b[None, :])[iu]
    return int(np.sum(da * db < 0))


def crossing_matrix(X, ties: str = "average") -> pd.DataFrame:
    """Crossings of every pair of variables (on ranks)."""
    R = rank_matrix(X, ties=ties)
    cols = list(R.columns)
    M = np.zeros((len(cols), len(cols)), dtype=int)
    for i, j in itertools.combinations(range(len(cols)), 2):
        M[i, j] = M[j, i] = crossings(R.iloc[:, i], R.iloc[:, j])
    return pd.DataFrame(M, index=cols, columns=cols)


def total_crossings(X, order) -> int:
    """Total number of crossings of a parallel-coordinate plot with the given axis order."""
    R = rank_matrix(as_frame(X)[list(order)])
    return int(sum(crossings(R.iloc[:, k], R.iloc[:, k + 1]) for k in range(R.shape[1] - 1)))


def kendall_crossings(a, b) -> float:
    r"""The estimate :math:`(1-\tau)N(N-1)/4` of the crossings (exact without ties)."""
    from scipy.stats import kendalltau

    a = np.asarray(a, float)
    t = kendalltau(a, b).statistic
    t = 0.0 if not np.isfinite(t) else t
    return float((1 - t) * a.size * (a.size - 1) / 4)


def deviation_angle(s0j: float, s0m: float, sjm: float) -> float:
    """Deviation angle (degrees) of two variables seen from the reference (law of cosines)."""
    if s0j <= 0 or s0m <= 0:
        return float("nan")
    c = (s0j ** 2 + s0m ** 2 - sjm ** 2) / (2 * s0j * s0m)
    return float(np.degrees(np.arccos(np.clip(c, -1, 1))))


def angle_matrix(X, reference="mean", ties: str = "average") -> pd.DataFrame:
    """Deviation angles of every pair of variables (reference = vertex)."""
    D = pairwise_srd(X, ties=ties, reference=reference)
    cols = [c for c in D.columns if c != "reference"]
    M = np.full((len(cols), len(cols)), np.nan)
    for i, j in itertools.product(range(len(cols)), repeat=2):
        if i != j:
            M[i, j] = deviation_angle(D.loc["reference", cols[i]], D.loc["reference", cols[j]], D.loc[cols[i], cols[j]])
    return pd.DataFrame(M, index=cols, columns=cols)


def srd_order(X, reference="mean", ties: str = "average") -> tuple[list[str], np.ndarray]:
    """Classical SRD order: the variables sorted by their SRD from the reference; positions = SRD values."""
    D = pairwise_srd(X, ties=ties, reference=reference)
    s = D.loc["reference"].drop("reference").sort_values(kind="stable")
    return list(s.index), s.to_numpy()


def angle_order(X, reference="mean", ties: str = "average", matlab_compatible: bool = True) -> tuple[list[str], np.ndarray]:
    """Deviation-angle ordering of Ipkovich, Héberger and Abonyi (2021).

    The reference is the left anchor and the variable closest to it the right
    anchor. The remaining variables are taken in increasing SRD; each is placed
    next to the anchor with the smaller deviation angle (an angle is taken as 0
    when the triangle inequality fails) and becomes the new anchor on that side.
    Right-hand variables are placed at ``+SRD``, left-hand ones at ``-SRD``.

    With ``matlab_compatible=True`` the behaviour of the original code is kept:
    as long as the left anchor is the reference itself, its angle is undefined and
    the variable goes to the left. With ``False`` the anchor closer in SRD wins in
    that situation.

    Returns the order (including ``"reference"``) and the axis positions.
    """
    D = pairwise_srd(X, ties=ties, reference=reference)
    s0 = D.loc["reference"].drop("reference").sort_values(kind="stable")
    names = ["reference"] + list(s0.index)
    S = D.loc[names, names].to_numpy()
    left, right = 0, 1
    seq = [0, 1]
    pos = {0: 0.0, 1: S[0, 1]}
    for i in range(2, len(names)):
        rgh = deviation_angle(S[0, i], S[0, right], S[i, right]) if S[0, i] - S[0, right] <= S[i, right] else 0.0
        if left == 0 and not matlab_compatible:
            # the angle at the reference itself is undefined: the closer anchor (in SRD) wins
            if S[i, right] <= S[i, 0]:
                seq.append(i)
                pos[i] = S[0, i]
                right = i
            else:
                seq.insert(0, i)
                pos[i] = -S[0, i]
                left = i
            continue
        if left == 0:
            lft = np.nan
        else:
            lft = deviation_angle(S[0, i], S[0, left], S[i, left]) if S[0, i] - S[0, left] <= S[i, left] else 0.0
        if np.isfinite(lft) and rgh <= lft:
            seq.append(i)
            pos[i] = S[0, i]
            right = i
        elif not np.isfinite(lft) or rgh > lft:
            seq.insert(0, i)
            pos[i] = -S[0, i]
            left = i
    order = [names[k] for k in seq]
    return order, np.array([pos[k] for k in seq])


def mds_order(X, ties: str = "average", reference="mean") -> tuple[list[str], np.ndarray]:
    """Order by the first coordinate of classical MDS of the Kendall dissimilarity ``1 - tau``."""
    from scipy.stats import kendalltau

    df = as_frame(X)
    ref = None
    if reference is not None:
        from .reference import make_reference

        ref = make_reference(df, reference)
        df = pd.concat([pd.Series(ref, index=df.index, name="reference"), df], axis=1)
    R = rank_matrix(df, ties=ties).to_numpy()
    m = R.shape[1]
    Dm = np.zeros((m, m))
    for i, j in itertools.combinations(range(m), 2):
        t = kendalltau(R[:, i], R[:, j]).statistic
        Dm[i, j] = Dm[j, i] = 1 - (t if np.isfinite(t) else 0)
    J = np.eye(m) - 1 / m
    B = -0.5 * J @ (Dm ** 2) @ J
    w, V = np.linalg.eigh(B)
    x = V[:, -1] * np.sqrt(max(w[-1], 0))
    idx = np.argsort(x, kind="stable")
    return [df.columns[k] for k in idx], x[idx]


def _held_karp_path(D: np.ndarray) -> list[int]:
    m = D.shape[0]
    full = 1 << m
    best = np.full((full, m), np.inf)
    parent = np.full((full, m), -1, dtype=int)
    for j in range(m):
        best[1 << j, j] = 0.0
    for S in range(full):
        for j in range(m):
            if not (S >> j) & 1 or not np.isfinite(best[S, j]):
                continue
            for k in range(m):
                if (S >> k) & 1:
                    continue
                T = S | (1 << k)
                c = best[S, j] + D[j, k]
                if c < best[T, k]:
                    best[T, k] = c
                    parent[T, k] = j
    end = int(np.argmin(best[full - 1]))
    path, S = [end], full - 1
    while parent[S, path[-1]] != -1:
        j = parent[S, path[-1]]
        S ^= 1 << path[-1]
        path.append(j)
    return path[::-1]


def _two_opt(path: list[int], D: np.ndarray) -> list[int]:
    improved = True
    best = path[:]

    def length(p):
        return sum(D[p[k], p[k + 1]] for k in range(len(p) - 1))

    cur = length(best)
    while improved:
        improved = False
        for i in range(0, len(best) - 1):
            for j in range(i + 2, len(best) + 1):
                cand = best[:i] + best[i:j][::-1] + best[j:]
                c = length(cand)
                if c < cur - 1e-12:
                    best, cur, improved = cand, c, True
    return best


def tsp_order(X, criterion: str = "srd", reference=None, ties: str = "average", exact_limit: int = 13) -> tuple[list[str], np.ndarray]:
    """Axis order minimizing the summed SRD (or the exact crossings) of adjacent axes.

    ``criterion="srd"`` uses the pairwise SRD matrix, ``"crossings"`` the exact
    crossing counts. With a ``reference`` it is included as an axis. Positions are
    the cumulative distances along the path.
    """
    df = as_frame(X)
    if reference is not None:
        from .reference import make_reference

        df = pd.concat([pd.Series(make_reference(df, reference), index=df.index, name="reference"), df], axis=1)
    if criterion == "crossings":
        D = crossing_matrix(df, ties=ties).to_numpy(float)
    else:
        D = pairwise_srd(df, ties=ties).to_numpy()
    m = D.shape[0]
    if m <= exact_limit:
        path = _held_karp_path(D)
    else:
        start = int(np.argmin(D.sum(axis=1)))
        path, left = [start], set(range(m)) - {start}
        while left:
            nxt = min(left, key=lambda k: D[path[-1], k])
            path.append(nxt)
            left.remove(nxt)
        path = _two_opt(path, D)
    pos = np.concatenate([[0.0], np.cumsum([D[path[k], path[k + 1]] for k in range(m - 1)])])
    return [df.columns[k] for k in path], pos


def order_axes(X, method: str = "angle", reference="mean", ties: str = "average") -> tuple[list[str], np.ndarray]:
    """Dispatch: ``"alphabetical"``, ``"srd"``, ``"angle"``, ``"mds"``, ``"tsp"``, ``"tsp-crossings"``."""
    df = as_frame(X)
    if method == "alphabetical":
        o = sorted(df.columns)
        return o, np.arange(len(o), dtype=float)
    if method == "srd":
        return srd_order(df, reference, ties)
    if method == "angle":
        return angle_order(df, reference, ties)
    if method == "mds":
        return mds_order(df, ties, reference)
    if method == "tsp":
        return tsp_order(df, "srd", reference, ties)
    if method == "tsp-crossings":
        return tsp_order(df, "crossings", reference, ties)
    raise ValueError("method must be 'alphabetical', 'srd', 'angle', 'mds', 'tsp' or 'tsp-crossings'")


def compare_orderings(X, reference="mean", methods=("alphabetical", "mds", "srd", "angle", "tsp", "tsp-crossings")) -> pd.DataFrame:
    """Total crossings of the parallel-coordinate plot for several orderings (the benchmark of the paper)."""
    from .reference import make_reference

    df = as_frame(X)
    ext = pd.concat([pd.Series(make_reference(df, reference), index=df.index, name="reference"), df], axis=1)
    rows = []
    for m in methods:
        order, _ = order_axes(df, m, reference)
        if "reference" not in order:
            order = ["reference"] + list(order)
        rows.append({"method": m, "crossings": total_crossings(ext, order), "order": " | ".join(order)})
    return pd.DataFrame(rows).set_index("method").sort_values("crossings")
