r"""Tournament tables and the power–weakness ratio (PWR, sPWR, threshold sequences).

The power–weakness ratio goes back to Ramanujacharyulu (1964): in a tournament
table :math:`\mathbf T` (entry :math:`T_{ab}` = how much alternative :math:`a`
beats :math:`b`) the dominant eigenvector :math:`\mathbf l` of :math:`\mathbf T`
measures *power* and that of :math:`\mathbf T^{\mathsf T}`, :math:`\mathbf l^*`,
*weakness*. Todeschini, Grisoni and Ballabio (2019) built a data-driven ranking
method on it (DRAPE): the tournament table is obtained from the data matrix by
pairwise comparisons over the criteria,

.. math::

   T_{ab}=\sum_j w_j\,\delta_{ab,j},\qquad
   \delta_{ab,j}=\begin{cases}1 & a \text{ better than } b \text{ in criterion } j\\
   \tfrac12 & \text{equal}\\ 0 & \text{worse,}\end{cases}

and the alternatives are ranked by :math:`\mathrm{PWR}_a=(\alpha+l_a)/(\alpha+l^*_a)`
with :math:`\alpha=1/m` (Consonni et al., 2026). The smoothed PWR (sPWR) of
Consonni et al. (2026) replaces :math:`\delta` by the graded dominance
:math:`q_{ab,j}=\tfrac12[1+\omega_j(x_{ja}-x_{jb})/\Delta x_j]` (:math:`\omega_j=\pm1`
is the direction of criterion :math:`j`, :math:`\Delta x_j` its range).

PWR needs no reference and no scaling, only the direction of every criterion,
so it complements the reference-based SRD family (Héberger, 2026, uses DRAPE as
the benchmark-agnostic member of his consensus framework). DRAPE itself returns
a *sequence* of rankings; :func:`pwr_sequence` produces a sequence in the same
spirit by increasing an indifference threshold (differences below a fraction of
the criterion's range count as ties) and summarizes it by the first principal
component, as DRAPE summarizes its rankings. The DRAPE thresholding schedule and
its "retro"-regression are not reproduced here.

Orientation follows the rest of the package: rows are criteria (objects),
columns are the alternatives (solutions) to be ranked.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from ._utils import as_frame


def _directions(df: pd.DataFrame, directions) -> np.ndarray:
    n = df.shape[0]
    if directions is None:
        return np.ones(n)
    if isinstance(directions, str):
        if directions in ("max", "larger", "benefit"):
            return np.ones(n)
        if directions in ("min", "smaller", "cost"):
            return -np.ones(n)
        raise ValueError("directions must be 'max', 'min' or a vector of +1/-1")
    d = np.asarray(pd.Series(directions, index=df.index) if isinstance(directions, dict) else directions, dtype=float)
    if d.size != n:
        raise ValueError("one direction per row (criterion) is needed")
    return np.sign(d)


def tournament_table(X, directions=None, weights=None, kind: str = "pwr", threshold: float = 0.0) -> pd.DataFrame:
    r"""Tournament table of the columns of ``X`` compared row by row.

    Parameters
    ----------
    X : array-like or DataFrame
        Rows = criteria, columns = alternatives.
    directions : None, "max", "min", or sequence of +1/-1
        Preferred direction of every row (default: larger is better).
    weights : sequence, optional
        Row weights (normalized to sum 1; equal by default).
    kind : {"pwr", "spwr"}
        Crisp comparisons (1, 1/2, 0) or the graded dominance of sPWR.
    threshold : float
        For ``kind="pwr"``: differences up to ``threshold`` times the row range
        count as ties (0 = strict comparison).

    Returns
    -------
    DataFrame
        :math:`T_{ab}` with :math:`T_{ab}+T_{ba}=1` and zero diagonal.

    >>> T = tournament_table([[3, 1, 2], [2, 1, 3]])
    >>> T.round(2).values.tolist()
    [[0.0, 1.0, 0.5], [0.0, 0.0, 0.0], [0.5, 1.0, 0.0]]
    """
    df = as_frame(X)
    A = df.to_numpy(float)
    n, m = A.shape
    om = _directions(df, directions)
    w = np.ones(n) if weights is None else np.asarray(weights, float)
    w = w / w.sum()
    rng = A.max(axis=1) - A.min(axis=1)
    rng[rng == 0] = 1.0
    diff = (A[:, :, None] - A[:, None, :]) * om[:, None, None]          # rows x a x b
    if kind == "pwr":
        tol = threshold * rng[:, None, None]
        delta = np.where(diff > tol, 1.0, np.where(diff < -tol, 0.0, 0.5))
    elif kind == "spwr":
        delta = 0.5 * (1 + diff / rng[:, None, None])
    else:
        raise ValueError("kind must be 'pwr' or 'spwr'")
    T = np.tensordot(w, delta, axes=(0, 0))
    np.fill_diagonal(T, 0.0)
    return pd.DataFrame(T, index=df.columns, columns=df.columns)


def _perron(M: np.ndarray, eps: float = 1e-9) -> np.ndarray:
    m = M.shape[0]
    P = M + eps * (np.ones((m, m)) - np.eye(m))     # guarantees irreducibility
    vals, vecs = np.linalg.eig(P)
    v = np.abs(np.real(vecs[:, int(np.argmax(np.real(vals)))]))
    return v / v.sum()


def pwr(X, directions=None, weights=None, kind: str = "pwr", threshold: float = 0.0, alpha: float | None = None) -> pd.DataFrame:
    r"""Power, weakness and power–weakness ratio of the alternatives (columns).

    The eigenvectors are scaled to unit sum; ``alpha`` defaults to :math:`1/m`.
    Returns a DataFrame with ``power``, ``weakness``, ``PWR``, the row sums of the
    tournament table (``score``, Copeland-like) and ``rank`` (1 = best),
    sorted by rank.

    >>> X = [[9, 5, 1], [8, 6, 2], [7, 4, 3]]
    >>> pwr(X)["rank"].to_dict()
    {'c1': 1, 'c2': 2, 'c3': 3}
    """
    T = tournament_table(X, directions, weights, kind, threshold)
    M = T.to_numpy()
    m = M.shape[0]
    a = 1.0 / m if alpha is None else float(alpha)
    l, ls = _perron(M), _perron(M.T)
    ratio = (a + l) / (a + ls)
    out = pd.DataFrame({"power": l, "weakness": ls, "PWR": ratio, "score": M.sum(axis=1)}, index=T.index)
    out["rank"] = out["PWR"].rank(ascending=False, method="average")
    out["rank"] = out["rank"].astype(int) if np.allclose(out["rank"], out["rank"].round()) else out["rank"]
    return out.sort_values("rank", kind="stable")


def spwr(X, directions=None, weights=None, alpha: float | None = None) -> pd.DataFrame:
    """Smoothed power–weakness ratio (Consonni et al., 2026); see :func:`pwr`."""
    return pwr(X, directions, weights, kind="spwr", alpha=alpha)


def pwr_sequence(X, thresholds=(0.0, 0.05, 0.1, 0.15, 0.2, 0.3), directions=None, weights=None) -> dict:
    """A sequence of PWR rankings with growing indifference thresholds and its consensus.

    Returns a dict with ``ranks`` (alternatives x thresholds, 1 = best), ``scores``
    (PWR values) and ``consensus``: the scores on the first principal component of
    the standardized PWR scores (sign chosen to agree with the mean score) and the
    resulting rank. ``explained`` is the variance share of that component.
    """
    df = as_frame(X)
    scores, ranks = {}, {}
    for t in thresholds:
        r = pwr(df, directions, weights, threshold=float(t)).reindex(df.columns)
        scores[f"t={t:g}"] = r["PWR"]
        ranks[f"t={t:g}"] = r["PWR"].rank(ascending=False, method="average")
    S = pd.DataFrame(scores)
    Z = (S - S.mean()) / S.std(ddof=0).replace(0, 1)
    U, sv, Vt = np.linalg.svd(Z.to_numpy(), full_matrices=False)
    pc = U[:, 0] * sv[0]
    if np.corrcoef(pc, S.mean(axis=1))[0, 1] < 0:
        pc = -pc
    explained = float(sv[0] ** 2 / np.sum(sv ** 2)) if np.sum(sv ** 2) > 0 else 1.0
    cons = pd.DataFrame({"score": pc, "rank": pd.Series(pc, index=df.columns).rank(ascending=False, method="average")},
                        index=df.columns)
    return {"ranks": pd.DataFrame(ranks), "scores": S, "consensus": cons.sort_values("rank"), "explained": explained}
