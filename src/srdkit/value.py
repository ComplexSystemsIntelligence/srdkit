r"""Value-based SRD: sums of Euclidean and Manhattan distance differences (DnE, DnM).

The rank transformation makes SRD robust and scale-free but discards the size
of the differences. Héberger (2026) extended SRD to the *non-ranking*
environment. With :math:`T_{\min}` and :math:`T_{\max}` the smallest and
largest elements of the input matrix extended by the reference column
:math:`\mathbf{y}`, and :math:`v_i=\max(y_i-T_{\min},\,T_{\max}-y_i)` the largest
possible deviation in row :math:`i`, the measures of column :math:`k` are

.. math::

   D_nE_k = \frac{\sqrt{\sum_i (x_{ki}-y_i)^2}}{\sqrt{\sum_i v_i^2}},\qquad
   D_nM_k = \frac{\sum_i |x_{ki}-y_i|}{\sum_i v_i},

both between 0 and 1. Their randomization test fills the interval
:math:`[T_{\min},T_{\max}]` with uniformly distributed random numbers (the
distributions are slightly biased: DnE upwards, DnM downwards). The input must be
on a common scale (the columns are compared directly), which is why the
measures suit small data tables of scores, accuracies or rank-like values.

As additions this module offers a permutation null distribution (the column's
values are reassigned to the rows at random, which keeps their empirical
distribution) and the general :math:`L_p` version.
"""

from __future__ import annotations

import itertools
import math

import numpy as np
import pandas as pd

from ._utils import as_frame, as_rng
from .core import SRDResult
from .distribution import SRDDistribution
from .reference import make_reference, reference_name


def _vmax(Z: np.ndarray, y: np.ndarray) -> np.ndarray:
    tmin, tmax = Z.min(), Z.max()
    return np.maximum(y - tmin, tmax - y)


def value_srd(X, reference="mean", p: float = 1.0, scaling: str | None = None, **reference_kwargs) -> SRDResult:
    r"""Value-based SRD (DnM for ``p=1``, DnE for ``p=2``, Chebyshev for ``p=inf``).

    Parameters
    ----------
    X : array-like or DataFrame
        Input matrix on a common scale.
    reference : str, callable or array-like
        Reference specification (see :func:`srdkit.make_reference`).
    p : float
        Order of the distance.
    scaling : {None, "range", "standard", "row-range", "row-standard"}
        Optional scaling applied *before* the reference is built: of the columns
        (``"range"``, ``"standard"``) or of the rows (``"row-range"``,
        ``"row-standard"``), the latter puts criteria of different units on a
        common scale. The original measures use the raw values.
    """
    df = as_frame(X)
    if scaling == "range":
        df = (df - df.min()) / (df.max() - df.min()).replace(0, 1)
    elif scaling == "standard":
        df = (df - df.mean()) / df.std(ddof=1).replace(0, 1)
    elif scaling is not None and scaling not in ("row-range", "row-standard"):
        raise ValueError("scaling must be None, 'range', 'standard', 'row-range' or 'row-standard'")
    a = df.to_numpy(dtype=float)
    y = make_reference(df, reference, **reference_kwargs)
    if y.ndim != 1:
        raise ValueError("value_srd needs a single reference vector")
    if scaling in ("row-range", "row-standard"):
        # rows of the extended matrix are scaled together (affine and increasing,
        # so aggregated references commute with the scaling)
        ext = np.column_stack([a, y])
        if scaling == "row-range":
            lo, sc = ext.min(axis=1), ext.max(axis=1) - ext.min(axis=1)
        else:
            lo, sc = ext.mean(axis=1), ext.std(axis=1, ddof=1)
        sc[sc == 0] = 1.0
        ext = (ext - lo[:, None]) / sc[:, None]
        a, y = ext[:, :-1], ext[:, -1]
        df = pd.DataFrame(a, index=df.index, columns=df.columns)
    Z = np.column_stack([a, y])
    v = _vmax(Z, y)
    dev = np.abs(a - y[:, None])
    if np.isinf(p):
        num, den = dev.max(axis=0), v.max()
    else:
        num = (dev ** p).sum(axis=0) ** (1 / p)
        den = (v ** p).sum() ** (1 / p)
    name = {1.0: "DnM", 2.0: "DnE"}.get(float(p), f"Dn{p:g}")
    diff = pd.DataFrame(a - y[:, None], index=df.index, columns=df.columns)
    return SRDResult(srd=pd.Series(num, index=df.columns, name=name), srd_max=float(den), n=a.shape[0], ranks=df.copy(),
                     reference=y, reference_ranks=y, differences=diff, data=df, reference_method=reference_name(reference),
                     ties="none", distance=name,
                     meta={"p": p, "Tmin": float(Z.min()), "Tmax": float(Z.max()), "v": v, "value_based": True,
                           "reference_spec": reference if isinstance(reference, str) or callable(reference) else y})


def dne(X, reference="mean", **kw) -> SRDResult:
    """Sum of Euclidean distance differences, DnE (Héberger, 2026)."""
    return value_srd(X, reference=reference, p=2.0, **kw)


def dnm(X, reference="mean", **kw) -> SRDResult:
    """Sum of absolute Manhattan distance differences, DnM (Héberger, 2026)."""
    return value_srd(X, reference=reference, p=1.0, **kw)


def value_null(result: SRDResult, method: str = "uniform", n_sim: int = 100_000, column: str | None = None,
               random_state=None, chunk: int = 50_000) -> SRDDistribution:
    """Null distribution of a value-based SRD (normalized units, scale 1).

    ``method="uniform"``: every element of a random column is uniform on
    :math:`[T_{\\min},T_{\\max}]` (Héberger, 2026). ``method="permutation"``: the values
    of ``column`` are randomly reassigned to the rows (exact enumeration for
    ``n <= 8``, Monte Carlo above).
    """
    if not result.meta.get("value_based"):
        raise ValueError("value_null needs a result of value_srd/dne/dnm")
    y = result.reference
    p = result.meta["p"]
    den = result.srd_max
    n = y.size
    rng = as_rng(random_state)

    def dist(M):  # rows of M are random columns
        dev = np.abs(M - y[None, :])
        if np.isinf(p):
            return dev.max(axis=1) / den
        return (dev ** p).sum(axis=1) ** (1 / p) / den

    if method == "uniform":
        lo, hi = result.meta["Tmin"], result.meta["Tmax"]
        vals, done = [], 0
        while done < n_sim:
            k = min(chunk, n_sim - done)
            vals.append(dist(rng.uniform(lo, hi, size=(k, n))))
            done += k
        d = np.concatenate(vals)
        kind = "monte-carlo"
    elif method == "permutation":
        if column is None:
            raise ValueError("method='permutation' needs the column whose values are permuted")
        x = result.data[column].to_numpy(dtype=float)
        if n <= 8:
            d = dist(np.array([x[list(pp)] for pp in itertools.permutations(range(n))]))
            kind = "enumeration"
        else:
            d = dist(x[np.argsort(rng.random((n_sim, n)), axis=1)])
            kind = "monte-carlo"
    else:
        raise ValueError("method must be 'uniform' or 'permutation'")
    # bin to a fine grid so that the discrete machinery (cdf, percentiles) applies
    v, cnt = np.unique(np.round(d, 6), return_counts=True)
    return SRDDistribution(values=v, probs=cnt / cnt.sum(), n=n, scale=1.0, kind=kind,
                           info={"method": method, "n_sim": n_sim if kind != "enumeration" else math.factorial(n)})


def value_crrn(result: SRDResult, method: str = "uniform", alpha: float = 0.05, n_sim: int = 100_000, random_state=None):
    """Randomization test of DnE/DnM values; returns a :class:`srdkit.validation.CRRNResult`."""
    from .validation import CRRNResult, _verdict

    rows, dists = [], {}
    shared = value_null(result, "uniform", n_sim=n_sim, random_state=random_state) if method == "uniform" else None
    for c in result.columns:
        d = shared if shared is not None else value_null(result, "permutation", n_sim=n_sim, column=c, random_state=random_state)
        dists[c] = d
        s = float(result.normalized[c])
        pl, pu = d.cdf(s), d.sf(s)
        rows.append({"solution": c, "SRD": float(result.srd[c]), "SRD%": 100 * s, "p_lower": pl, "p_upper": pu,
                     "verdict": _verdict(pl, pu, alpha)})
    table = pd.DataFrame(rows).set_index("solution").sort_values("SRD", kind="stable")
    disp = shared if shared is not None else next(iter(dists.values()))
    return CRRNResult(table=table, distribution=disp, distributions=dists, alpha=alpha, result=result)


def pairwise_value_srd(X, p: float = 1.0) -> pd.DataFrame:
    """Value-based dissimilarity of every pair of columns (each column as reference in turn)."""
    df = as_frame(X)
    cols = list(df.columns)
    M = np.zeros((len(cols), len(cols)))
    for a, ca in enumerate(cols):
        res = value_srd(df.drop(columns=[ca]) if len(cols) > 1 else df, reference=df[ca].to_numpy(), p=p)
        for cb, val in res.normalized.items():
            M[a, cols.index(cb)] = val
    return pd.DataFrame(M, index=cols, columns=cols)
