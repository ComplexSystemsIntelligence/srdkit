r"""Weights taken from the data: SRD-based weighting.

Most MCDM methods need criterion weights, and the choice of a weighting scheme
is itself a subjective decision: the many "objective" schemes (entropy,
standard deviation, CRITIC, ...) give different rankings, so choosing among them
is subjective again (Héberger, 2026). SRD needs no weights, but it can supply
them from the structure of the data (Gere, Szakál and Héberger, 2022): the
columns are ranked and grouped by SRD, the groups get reversed-rank weights
(with three groups 3/6, 2/6 and 1/6, best group first), and the weights are used
to build a weighted reference --- or handed to another MCDM method as its
criterion weights.

The functions below implement this idea in several variants:

* :func:`srd_weights` --- weights of the columns from their SRD ranking or SRD
  grouping (reversed group rank as in the paper, reversed rank, or the
  complement of the normalized SRD);
* :func:`group_srd_values` --- one-dimensional grouping of SRD values by
  explicit cut points, by the largest gaps or by the optimal partition into
  ``k`` groups (Fisher's exact 1-D clustering);
* :func:`weighted_reference_srd` --- SRD against the weighted reference;
* :func:`self_weighted_srd` --- the iteration *SRD → weights → weighted
  reference → SRD* until the weights stop changing (new: a fixed point of the
  data-driven weighting);
* :func:`criterion_weights` --- weights of the criteria of an MCDM decision
  matrix from an SRD analysis of the criteria, for the weighted MCDM methods.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from ._utils import as_frame
from .core import SRDResult, srd


def _fisher_partition(v: np.ndarray, k: int) -> np.ndarray:
    """Optimal partition of sorted values into k contiguous groups (minimum within-group SS)."""
    n = v.size
    k = max(1, min(k, n))
    cs = np.concatenate([[0], np.cumsum(v)])
    cs2 = np.concatenate([[0], np.cumsum(v ** 2)])

    def ss(i, j):  # values i..j-1
        s, s2, c = cs[j] - cs[i], cs2[j] - cs2[i], j - i
        return s2 - s * s / c

    cost = np.full((k + 1, n + 1), np.inf)
    arg = np.zeros((k + 1, n + 1), int)
    cost[0, 0] = 0.0
    for g in range(1, k + 1):
        for j in range(g, n + 1):
            best, bi = np.inf, g - 1
            for i in range(g - 1, j):
                c = cost[g - 1, i] + ss(i, j)
                if c < best:
                    best, bi = c, i
            cost[g, j], arg[g, j] = best, bi
    labels = np.zeros(n, int)
    j = n
    for g in range(k, 0, -1):
        i = arg[g, j]
        labels[i:j] = g
        j = i
    return labels


def group_srd_values(values, cuts=None, k: int | None = None, gap: float | None = None) -> pd.Series:
    """Group SRD values along the line (1 = group of the smallest values).

    Exactly one rule is used, in this order: ``cuts`` (explicit boundaries, in the
    units of ``values``), ``gap`` (a new group starts where consecutive sorted
    values differ by more than ``gap``), ``k`` (optimal partition into ``k``
    groups). Default: ``k=3``, as in Gere et al. (2022).

    >>> group_srd_values([10, 12, 30, 33, 60], k=3).tolist()
    [1, 1, 2, 2, 3]
    """
    s = pd.Series(values, dtype=float)
    order = np.argsort(s.to_numpy(), kind="stable")
    v = s.to_numpy()[order]
    if cuts is not None:
        lab_sorted = np.searchsorted(np.sort(np.asarray(cuts, float)), v, side="right") + 1
        # renumber so that empty groups do not leave holes
        _, lab_sorted = np.unique(lab_sorted, return_inverse=True)
        lab_sorted = lab_sorted + 1
    elif gap is not None:
        lab_sorted = np.concatenate([[1], 1 + np.cumsum(np.diff(v) > gap)])
    else:
        lab_sorted = _fisher_partition(v, 3 if k is None else int(k))
    lab = np.empty_like(lab_sorted)
    lab[order] = lab_sorted
    return pd.Series(lab, index=s.index, name="group")


def srd_weights(result_or_X, reference="mean", scheme: str = "group", cuts=None, k: int | None = 3, gap: float | None = None,
                normalize: bool = True, **srd_kwargs) -> pd.Series:
    r"""Data-driven weights of the columns from an SRD analysis.

    Parameters
    ----------
    result_or_X : SRDResult or array-like
        An SRD result, or the data (then ``srd(X, reference)`` is computed).
    scheme : {"group", "rank", "complement"}
        ``"group"``: the columns are grouped by their SRD values
        (:func:`group_srd_values`) and group :math:`g` of :math:`G` (1 = best)
        gets :math:`(G-g+1)/\sum_{h=1}^G h` --- 3/6, 2/6, 1/6 for three groups,
        the scheme of Gere et al. (2022). ``"rank"``: reversed SRD rank,
        :math:`w_j\propto m+1-\mathrm{rank}_j`. ``"complement"``:
        :math:`w_j\propto 1-\mathrm{SRD}_j/\mathrm{SRD}_{\max}`, which keeps the
        distances between the columns.
    cuts, k, gap
        Grouping rule for ``scheme="group"`` (``cuts`` in percent of the maximum).
    normalize : bool
        Scale the weights to sum 1 (for ``"group"`` the group weights of the paper
        are returned when False).

    >>> import numpy as np
    >>> X = np.array([[1, 1, 2, 5], [2, 2, 1, 4], [3, 3, 3, 3], [4, 5, 4, 2], [5, 4, 5, 1]])
    >>> srd_weights(X, scheme="group", k=2, normalize=False).round(3).tolist()
    [0.667, 0.667, 0.667, 0.333]
    """
    res = result_or_X if isinstance(result_or_X, SRDResult) else srd(result_or_X, reference=reference, **srd_kwargs)
    pct = res.percent
    m = len(pct)
    if scheme == "group":
        g = group_srd_values(pct, cuts=cuts, k=k, gap=gap)
        G = int(g.max())
        w = (G - g + 1) / (G * (G + 1) / 2)
    elif scheme == "rank":
        w = (m + 1 - pct.rank(method="average")).astype(float)
    elif scheme == "complement":
        w = (1 - res.normalized).clip(lower=0)
    else:
        raise ValueError("scheme must be 'group', 'rank' or 'complement'")
    w = pd.Series(w, index=pct.index, name="weight", dtype=float)
    if normalize and w.sum() > 0:
        w = w / w.sum()
    return w


def weighted_reference_srd(X, weights, method: str = "mean", **srd_kwargs) -> SRDResult:
    """SRD against the weighted reference (weighted row mean, or weighted median with ``method="median"``)."""
    df = as_frame(X)
    w = pd.Series(weights, index=df.columns, dtype=float) if not isinstance(weights, pd.Series) else weights.reindex(df.columns)
    w = w.fillna(0).to_numpy()
    A = df.to_numpy(float)
    if method == "mean":
        y = A @ w / w.sum()
    elif method == "median":
        y = np.empty(A.shape[0])
        for i, row in enumerate(A):
            o = np.argsort(row)
            cw = np.cumsum(w[o]) / w.sum()
            y[i] = row[o][np.searchsorted(cw, 0.5)]
    else:
        raise ValueError("method must be 'mean' or 'median'")
    res = srd(df, reference=y, **srd_kwargs)
    res.reference_method = f"weighted {method}"
    res.meta["weights"] = pd.Series(w, index=df.columns)
    return res


@dataclass
class SelfWeightedResult:
    """Result of :func:`self_weighted_srd`."""

    result: SRDResult
    weights: pd.Series
    history: pd.DataFrame
    converged: bool
    n_iter: int
    meta: dict = field(default_factory=dict)

    def __repr__(self) -> str:
        return (f"SelfWeightedResult(converged={self.converged}, n_iter={self.n_iter}, "
                f"weights={self.weights.round(3).to_dict()})")


def self_weighted_srd(X, reference="mean", scheme: str = "group", k: int | None = 3, cuts=None, gap: float | None = None,
                      max_iter: int = 25, tol: float = 1e-9, **srd_kwargs) -> SelfWeightedResult:
    """Iterate SRD → data-driven weights → weighted reference → SRD to a fixed point (new).

    The first step is the unweighted analysis against ``reference``; the
    following steps use the weighted row mean. With the discrete schemes
    (``"group"``, ``"rank"``) the iteration either reaches a fixed point or
    cycles; a cycle is reported as not converged and the last weights are kept.
    """
    df = as_frame(X)
    res = srd(df, reference=reference, **srd_kwargs)
    hist, seen = [], {}
    converged = False
    w = None
    for it in range(1, max_iter + 1):
        w_new = srd_weights(res, scheme=scheme, k=k, cuts=cuts, gap=gap)
        hist.append(w_new.rename(f"iter{it}"))
        key = tuple(np.round(w_new.to_numpy(), 12))
        if w is not None and np.max(np.abs(w_new.to_numpy() - w.to_numpy())) <= tol:
            converged = True
            w = w_new
            break
        if key in seen:      # a cycle of the discrete map
            w = w_new
            break
        seen[key] = it
        w = w_new
        res = weighted_reference_srd(df, w, **srd_kwargs)
    return SelfWeightedResult(result=res, weights=w, history=pd.DataFrame(hist), converged=converged, n_iter=len(hist),
                              meta={"scheme": scheme})


def criterion_weights(D, directions=None, reference="borda", scheme: str = "complement", **kwargs) -> pd.Series:
    """Criterion weights for the MCDM methods of :mod:`srdkit.mcda`, taken from the data.

    ``D`` is a decision matrix in MCDM orientation (rows = alternatives, columns =
    criteria). Cost criteria (``directions`` ``"min"``) are reversed, every
    criterion is treated as a solution ranking the alternatives, and the
    criteria that agree best with the consensus ranking (``reference``, by
    default the mean rank) get the largest weights (:func:`srd_weights`).
    """
    df = as_frame(D)
    if directions is not None:
        dirs = [directions.get(c, "max") for c in df.columns] if isinstance(directions, dict) else list(directions)
        for c, d in zip(df.columns, dirs):
            if str(d).lower() == "min":
                df[c] = -df[c]
    return srd_weights(df, reference=reference, scheme=scheme, **kwargs)
