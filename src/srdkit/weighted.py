r"""Weighted SRD: object weights, position weights and top-*k* emphasis.

Classical SRD treats every object and every rank position equally. Many
applications are top-heavy (the best few alternatives matter most, as in
draft rankings or virtual screening) or weight the objects by importance.
Following the generalized footrule of Kumar and Vassilvitskii (2010), a
displacement of object :math:`i` from position :math:`a` to position :math:`b`
costs

.. math:: w_i\,\lvert P(a)-P(b)\rvert,\qquad P(a)=\sum_{l\le a}\delta_l,

where :math:`w_i` are object weights and :math:`\delta_l` position weights
(mid-ranks are interpolated linearly). With unit weights the measure is SRD.

The normalizing constant is the *largest attainable* weighted distance, found
exactly as a maximum-cost assignment problem (Hungarian algorithm), so the
normalized weighted SRD lies in :math:`[0,1]` for any weights. The null
distribution is obtained by permutation (Monte Carlo); weighting adds
subjectivity and lowers the power of the test, as noted by Sziklai et al. (2026).
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment

from ._utils import as_frame, as_rng
from .core import SRDResult, srd
from .distribution import SRDDistribution


def position_weights(n: int, kind="uniform", k: int | None = None, base: float = 2.0) -> np.ndarray:
    """Position weights ``delta_1..delta_n`` (position 1 = rank 1).

    ``kind``: ``"uniform"``; ``"linear"`` (``n, n-1, ..., 1``); ``"dcg"``
    (``1/log_base(l+1)``, the discount of discounted cumulative gain);
    ``"reciprocal"`` (``1/l``); ``"topk"`` (1 for the first ``k`` positions, 0 after);
    or an array of length ``n``.
    """
    pos = np.arange(1, n + 1, dtype=float)
    if not isinstance(kind, str):
        w = np.asarray(kind, dtype=float)
        if w.size != n:
            raise ValueError("position weights must have length n")
        return w
    if kind == "uniform":
        return np.ones(n)
    if kind == "linear":
        return n + 1 - pos
    if kind == "dcg":
        return 1.0 / (np.log(pos + 1) / np.log(base))
    if kind == "reciprocal":
        return 1.0 / pos
    if kind == "topk":
        if k is None:
            raise ValueError("kind='topk' needs k")
        return (pos <= k).astype(float)
    raise ValueError("kind must be 'uniform', 'linear', 'dcg', 'reciprocal', 'topk' or an array")


def _cumulative_position(r, delta: np.ndarray) -> np.ndarray:
    """P(r) with linear interpolation at mid-ranks; P(0) = 0, P(l) = delta_1 + ... + delta_l."""
    cum = np.concatenate([[0.0], np.cumsum(delta)])
    grid = np.arange(0, delta.size + 1, dtype=float)
    # positions are centred: position l occupies (l-1, l]; use the centre of mass of each unit cell
    centre = (cum[:-1] + cum[1:]) / 2
    return np.interp(np.asarray(r, float), grid[1:], centre)


def weighted_footrule(r, q, object_weights=None, position_weights_=None) -> float:
    """Generalized (weighted) footrule between two rank vectors."""
    r = np.asarray(r, float)
    q = np.asarray(q, float)
    n = r.size
    w = np.ones(n) if object_weights is None else np.asarray(object_weights, float)
    delta = np.ones(n) if position_weights_ is None else np.asarray(position_weights_, float)
    return float(np.sum(w * np.abs(_cumulative_position(r, delta) - _cumulative_position(q, delta))))


def weighted_max(r, q, object_weights=None, position_weights_=None) -> float:
    """Largest weighted footrule over all rearrangements of ``r`` (maximum-cost assignment)."""
    r = np.asarray(r, float)
    q = np.asarray(q, float)
    n = r.size
    w = np.ones(n) if object_weights is None else np.asarray(object_weights, float)
    delta = np.ones(n) if position_weights_ is None else np.asarray(position_weights_, float)
    Pr = _cumulative_position(r, delta)
    Pq = _cumulative_position(q, delta)
    cost = w[:, None] * np.abs(Pr[None, :] - Pq[:, None])  # object i (reference side) receives value k
    i, k = linear_sum_assignment(cost, maximize=True)
    return float(cost[i, k].sum())


def weighted_srd(X, reference="mean", object_weights=None, position="uniform", k: int | None = None,
                 top: str = "low", ties: str = "average", n_sim: int = 0, random_state=None, **reference_kwargs) -> SRDResult:
    """Weighted SRD of every column.

    Parameters
    ----------
    object_weights : array-like, optional
        One weight per object (row).
    position : str or array-like
        Position weights (see :func:`position_weights`); ``"dcg"`` or ``"topk"``
        emphasise the top of the ranking.
    top : {"low", "high"}
        Which end of the rank scale is the "top": rank 1 (``"low"``, e.g. the
        smallest error) or rank ``n`` (``"high"``, e.g. the largest score).
    n_sim : int
        If positive, a permutation null distribution with ``n_sim`` draws is
        attached to every column (``result.meta["null"]``) together with lower-tail
        p-values (``result.meta["p_lower"]``).

    Returns
    -------
    SRDResult
        ``srd`` holds the weighted distances, ``srd_max`` the largest attainable one.
    """
    base = srd(X, reference=reference, ties=ties, **reference_kwargs)
    R = base.ranks.to_numpy()
    q = base.reference_ranks
    n = base.n
    if top == "high":
        R = n + 1 - R
        q = n + 1 - q
    delta = position_weights(n, position, k=k)
    vals = np.array([weighted_footrule(R[:, j], q, object_weights, delta) for j in range(R.shape[1])])
    smax = max(weighted_max(R[:, j], q, object_weights, delta) for j in range(R.shape[1]))
    res = SRDResult(srd=pd.Series(vals, index=base.columns, name="wSRD"), srd_max=smax, n=n, ranks=base.ranks,
                    reference=base.reference, reference_ranks=base.reference_ranks, differences=base.differences,
                    data=base.data, reference_method=base.reference_method, ties=ties, distance="weighted footrule",
                    meta={"object_weights": object_weights, "position": position, "k": k, "top": top})
    if n_sim:
        rng = as_rng(random_state)
        nulls, pl = {}, {}
        for j, c in enumerate(base.columns):
            d = np.array([weighted_footrule(R[rng.permutation(n), j], q, object_weights, delta) for _ in range(n_sim)])
            v, cnt = np.unique(np.round(d, 9), return_counts=True)
            nulls[c] = SRDDistribution(values=v, probs=cnt / cnt.sum(), n=n, scale=smax, kind="monte-carlo")
            pl[c] = float(np.mean(d <= vals[j] + 1e-9))
        res.meta["null"] = nulls
        res.meta["p_lower"] = pd.Series(pl)
    return res


def topk_srd(X, k: int, reference="mean", top: str = "low", ties: str = "average", **kwargs) -> SRDResult:
    """SRD restricted to the top-*k* positions (Fagin et al. location parameter ``k+1``)."""
    from .distances import topk_footrule

    base = srd(X, reference=reference, ties=ties, **kwargs)
    R = base.ranks.to_numpy()
    q = base.reference_ranks
    asc = top == "low"
    vals = np.array([topk_footrule(R[:, j], q, k, ascending=asc) for j in range(R.shape[1])])
    smax = k * (k + 1)  # two disjoint top-k lists
    return SRDResult(srd=pd.Series(vals, index=base.columns, name=f"top{k}SRD"), srd_max=float(smax), n=base.n,
                     ranks=base.ranks, reference=base.reference, reference_ranks=q, differences=base.differences,
                     data=base.data, reference_method=base.reference_method, ties=ties, distance=f"top-{k} footrule",
                     meta={"k": k, "top": top})


def object_weight_profile(X, reference="mean", ties: str = "average") -> pd.DataFrame:
    """Share of every object in the SRD of every solution (columns sum to one)."""
    res = srd(as_frame(X), reference=reference, ties=ties)
    C = res.contributions
    tot = C.sum(axis=0).replace(0, np.nan)
    return C / tot
