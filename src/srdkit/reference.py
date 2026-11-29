r"""Reference (gold standard, benchmark) construction.

SRD measures every solution against a reference vector :math:`\mathbf{y}`. When
a known standard exists (a certified value, a measured property, the true class
of a sample) it is passed as an external vector. Otherwise the reference is
*fused* from the data row by row (Héberger, 2010; Héberger and Kollár-Hunek,
2019): the row mean (random errors cancel), the row median (robust to
outliers), the row minimum (errors, residuals, PRESS) or maximum (accuracies,
correlation coefficients), or a different rule for every row (``"mixed"``).

Beyond the classical rules this module offers

* rank aggregates: the Borda (mean-rank) reference, the footrule-optimal
  consensus ranking computed exactly as a linear assignment problem (Dwork et al.,
  2001), and the Kemeny (Kendall-optimal) consensus (exact dynamic programming over
  subsets for :math:`n\le 16` objects, local search above);
* a first-principal-component reference;
* leave-one-out (jackknife) references: the reference of solution :math:`j` is
  fused from the other solutions only, which removes the self-influence of a
  solution on a reference built with its own participation.
"""

from __future__ import annotations

import itertools

import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment

from ._utils import as_frame
from .ranking import rank_matrix

ROW_RULES = ("mean", "median", "min", "max")
REFERENCE_METHODS = ROW_RULES + ("mixed", "trimmed", "weighted", "geometric", "borda", "consensus", "footrule",
                                 "kemeny", "pc1", "loo-mean", "loo-median", "loo-min", "loo-max")


def _row_rule(a: np.ndarray, rule: str) -> np.ndarray:
    if rule == "mean":
        return a.mean(axis=1)
    if rule == "median":
        return np.median(a, axis=1)
    if rule == "min":
        return a.min(axis=1)
    if rule == "max":
        return a.max(axis=1)
    raise ValueError(f"unknown row rule {rule!r}; use one of {ROW_RULES}")


def footrule_consensus(R) -> np.ndarray:
    r"""Footrule-optimal consensus ranking of the columns of a rank matrix.

    The ranking :math:`\pi` minimizing :math:`\sum_j\sum_i |r_{ij}-\pi_i|` is the
    optimal assignment of objects to positions with cost
    :math:`c_{ip}=\sum_j |r_{ij}-p|` (Dwork, Kumar, Naor and Sivakumar, 2001); it is
    solved exactly by the Hungarian algorithm. Returns ranks ``1..n``.

    >>> footrule_consensus(np.array([[1, 1, 2], [2, 3, 1], [3, 2, 3]])).tolist()
    [1.0, 2.0, 3.0]
    """
    R = np.asarray(R, dtype=float)
    n = R.shape[0]
    pos = np.arange(1, n + 1, dtype=float)
    cost = np.abs(R[:, :, None] - pos[None, None, :]).sum(axis=1)
    rows, cols = linear_sum_assignment(cost)
    out = np.empty(n)
    out[rows] = pos[cols]
    return out


def _pairwise_preference(R: np.ndarray) -> np.ndarray:
    """P[a, b] = number of columns ranking a before b (ties count 1/2)."""
    d = R[:, None, :] - R[None, :, :]
    return (d < 0).sum(axis=2) + 0.5 * (d == 0).sum(axis=2) - 0.5 * R.shape[1] * np.eye(R.shape[0])


def kemeny_consensus(R, method: str = "auto", max_exact: int = 16) -> np.ndarray:
    r"""Kemeny (Kendall-distance optimal) consensus ranking of the columns of ``R``.

    ``method="exact"`` solves the problem by dynamic programming over subsets
    (:math:`O(2^n n^2)`), ``"local"`` starts from the Borda order and improves it
    by insertion moves until a local optimum. ``"auto"`` is exact for
    :math:`n\le` ``max_exact``. Returns ranks ``1..n`` (1 = first).
    """
    R = np.asarray(R, dtype=float)
    n = R.shape[0]
    P = _pairwise_preference(R)
    if method == "auto":
        method = "exact" if n <= max_exact else "local"
    if method == "exact":
        full = (1 << n) - 1
        best = np.full(1 << n, np.inf)
        choice = np.zeros(1 << n, dtype=int)
        best[0] = 0.0
        # cost of putting object a right after the set S: disagreements with objects not in S
        for S in range(1 << n):
            if not np.isfinite(best[S]):
                continue
            rest = [b for b in range(n) if not (S >> b) & 1]
            for a in rest:
                c = best[S] + sum(P[b, a] for b in rest if b != a)
                T = S | (1 << a)
                if c < best[T] - 1e-12:
                    best[T] = c
                    choice[T] = a
        order, S = [], full
        while S:
            a = choice[S]
            order.append(a)
            S &= ~(1 << a)
        order = order[::-1]
    elif method == "local":
        order = list(np.argsort(R.mean(axis=1), kind="stable"))

        def cost(o):
            return sum(P[o[j], o[i]] for i in range(n) for j in range(i + 1, n))

        cur = cost(order)
        improved = True
        while improved:
            improved = False
            for i, j in itertools.permutations(range(n), 2):
                o = order[:]
                a = o.pop(i)
                o.insert(j, a)
                c = cost(o)
                if c < cur - 1e-12:
                    order, cur, improved = o, c, True
                    break
    else:
        raise ValueError("method must be 'auto', 'exact' or 'local'")
    ranks = np.empty(n)
    ranks[np.asarray(order)] = np.arange(1, n + 1)
    return ranks


def make_reference(X, method="mean", *, weights=None, row_methods=None, trim: float = 0.1, ties: str = "average") -> np.ndarray:
    r"""Build the reference vector (or one reference per column for ``"loo-*"``).

    Parameters
    ----------
    X : array-like or DataFrame, shape (n_objects, n_solutions)
        The input matrix (without the reference column).
    method : str, callable or array-like
        ``"mean"``, ``"median"``, ``"min"``, ``"max"`` (row rules);
        ``"mixed"`` (a row rule per row given in ``row_methods``);
        ``"trimmed"`` (trimmed mean, ``trim`` fraction cut at both ends);
        ``"weighted"`` (weighted mean with ``weights``); ``"geometric"``;
        ``"borda"`` (mean rank); ``"consensus"``/``"footrule"`` (footrule-optimal
        consensus ranking); ``"kemeny"``; ``"pc1"`` (first principal component of
        the standardized columns, oriented to correlate positively with the mean);
        ``"loo-mean"``, ``"loo-median"``, ``"loo-min"``, ``"loo-max"`` (leave-one-out,
        returns an ``(n, m)`` matrix); a callable applied to every row; or an
        external vector of length ``n``.

    Returns
    -------
    numpy.ndarray of shape (n,) or (n, m)

    Examples
    --------
    >>> X = np.array([[1., 2.], [3., 5.], [2., 2.]])
    >>> make_reference(X, "mean").tolist()
    [1.5, 4.0, 2.0]
    >>> make_reference(X, "mixed", row_methods=["min", "max", "mean"]).tolist()
    [1.0, 5.0, 2.0]
    """
    df = as_frame(X)
    a = df.to_numpy(dtype=float)
    n, m = a.shape
    if callable(method):
        return np.asarray([method(row) for row in a], dtype=float)
    if not isinstance(method, str):
        ref = np.asarray(method, dtype=float).ravel()
        if ref.size != n:
            raise ValueError(f"external reference must have {n} elements, got {ref.size}")
        return ref
    method = method.lower()
    if method in ROW_RULES:
        return _row_rule(a, method)
    if method == "mixed":
        if row_methods is None or len(row_methods) != n:
            raise ValueError("'mixed' needs row_methods with one rule per row")
        return np.asarray([_row_rule(a[i:i + 1], str(r).lower())[0] for i, r in enumerate(row_methods)])
    if method == "trimmed":
        from scipy.stats import trim_mean

        return np.asarray(trim_mean(a, trim, axis=1), dtype=float)
    if method == "weighted":
        w = np.ones(m) if weights is None else np.asarray(weights, dtype=float)
        if w.size != m:
            raise ValueError("one weight per column is required")
        return a @ (w / w.sum())
    if method == "geometric":
        if (a <= 0).any():
            raise ValueError("the geometric mean needs positive data")
        return np.exp(np.log(a).mean(axis=1))
    if method in ("borda", "consensus", "footrule", "kemeny"):
        R = rank_matrix(df, ties=ties).to_numpy()
        if method == "borda":
            return R.mean(axis=1)
        if method == "kemeny":
            return kemeny_consensus(R)
        return footrule_consensus(R)
    if method == "pc1":
        z = (a - a.mean(axis=0)) / np.where(a.std(axis=0, ddof=1) > 0, a.std(axis=0, ddof=1), 1.0)
        u, s, vt = np.linalg.svd(z, full_matrices=False)
        score = u[:, 0] * s[0]
        if np.corrcoef(score, z.mean(axis=1))[0, 1] < 0:
            score = -score
        return score
    if method.startswith("loo-"):
        rule = method[4:]
        if m < 2:
            raise ValueError("leave-one-out references need at least two solutions")
        out = np.empty((n, m))
        for j in range(m):
            out[:, j] = _row_rule(np.delete(a, j, axis=1), rule)
        return out
    raise ValueError(f"unknown reference method {method!r}; available: {REFERENCE_METHODS}")


def reference_name(method) -> str:
    """A short label of a reference specification (used in tables and plots)."""
    if callable(method):
        return getattr(method, "__name__", "custom")
    if isinstance(method, str):
        return method
    if isinstance(method, pd.Series) and method.name is not None:
        return str(method.name)
    return "external"
