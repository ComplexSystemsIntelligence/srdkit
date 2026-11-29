r"""Utility function-based SRD (uSRD).

Ipkovich, Héberger, Sebestyén and Abonyi (2024) observed that the
transformation applied to the data before SRD and the rule that fuses the
reference are, in decision-analytic terms, *single-attribute utility functions*
:math:`u_j` and a *multi-attribute utility function*. The utility-based SRD of
indicator :math:`j` is

.. math:: \mathrm{uSRD}_j=\sum_{i=1}^{N}\bigl|\operatorname{rank}(u_j(x_{ij}))-\operatorname{rank}(\rho_i)\bigr|,

where the reference :math:`\rho_i` aggregates the utilities of row :math:`i`:

* additive: :math:`\rho_i=\sum_j w_j u_j(x_{ij})` (utilities on a common range, additive independence);
* multiplicative: :math:`1+\omega\rho_i=\prod_j(1+\omega w_j u_j(x_{ij}))`, with the scaling constant
  :math:`\omega` solving :math:`1+\omega=\prod_j(1+\omega w_j)` (mutual utility independence;
  :math:`\omega=0` is the additive case);
* preferential: :math:`\rho_i=\max_j w_j u_j(x_{ij})`;
* conjunctive (min) and disjunctive (max).

A strictly increasing utility leaves the ranks of its indicator unchanged
(:func:`is_rank_preserving`, eq. 1 of the paper) and influences uSRD only through
the reference; non-monotone utilities such as target-is-best desirabilities change
the ranks themselves. The module provides the transformation catalogue of the
paper (min-max, p-norm min-max, compare with leader, level, standardization, Pareto
scaling, unit length, rank, rank-normalization, log, Box-Cox, Yeo-Johnson,
logistic) together with empirical-distribution (quantile) utilities and the
Derringer-Suich and Harrington desirability functions.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
import pandas as pd
from scipy import optimize, stats

from ._utils import as_frame
from .core import SRDResult, srd
from .ranking import rank_normalize, rank_vector


# --------------------------------------------------------------------------- transformations
def minmax(x):
    """Min-max scaling to [0, 1]."""
    x = np.asarray(x, float)
    r = np.ptp(x)
    return (x - x.min()) / r if r > 0 else np.zeros_like(x)


def minmax_p(x, p: float = 2.0):
    """Min-max scaling in the p-norm: ``(x - min) / ||x - min||_p``."""
    x = np.asarray(x, float)
    z = x - x.min()
    nrm = (np.abs(z) ** p).sum() ** (1 / p)
    return z / nrm if nrm > 0 else z


def compare_with_leader(x):
    """``x / max(x)``."""
    x = np.asarray(x, float)
    return x / x.max()


def level_scale(x):
    """``(x - mean) / mean``."""
    x = np.asarray(x, float)
    return (x - x.mean()) / x.mean()


def standardize(x):
    """z-scores."""
    x = np.asarray(x, float)
    s = x.std(ddof=1)
    return (x - x.mean()) / s if s > 0 else np.zeros_like(x)


def pareto_scale(x):
    """``(x - mean) / sqrt(std)``."""
    x = np.asarray(x, float)
    s = x.std(ddof=1)
    return (x - x.mean()) / np.sqrt(s) if s > 0 else np.zeros_like(x)


def unit_length(x):
    """``x / ||x||_2``."""
    x = np.asarray(x, float)
    nrm = np.sqrt((x ** 2).sum())
    return x / nrm if nrm > 0 else x


def log_center(x):
    """``log10(x) - mean(log10(x))`` (positive data)."""
    lx = np.log10(np.asarray(x, float))
    return lx - lx.mean()


def boxcox(x, lam: float | None = None):
    """Box-Cox transformation (positive data); ``lam=None`` estimates it by maximum likelihood."""
    x = np.asarray(x, float)
    if lam is None:
        return stats.boxcox(x)[0]
    return stats.boxcox(x, lmbda=lam)


def yeojohnson(x, lam: float | None = None):
    """Yeo-Johnson transformation; ``lam=None`` estimates it by maximum likelihood."""
    x = np.asarray(x, float)
    if lam is None:
        return stats.yeojohnson(x)[0]
    return stats.yeojohnson(x, lmbda=lam)


def logistic(x, center: float | None = None, scale: float | None = None):
    """Logistic (sigmoid) utility ``1 / (1 + exp(-(x - center)/scale))`` (defaults: median and IQR/2)."""
    x = np.asarray(x, float)
    c = np.median(x) if center is None else center
    s = (np.subtract(*np.percentile(x, [75, 25])) / 2 or 1.0) if scale is None else scale
    return 1.0 / (1.0 + np.exp(-(x - c) / s))


def ecdf(x):
    """Empirical cumulative distribution function value of every element (a quantile utility)."""
    x = np.asarray(x, float)
    return rank_vector(x, ties="max") / x.size


def derringer(x, low: float, high: float, kind: str = "larger", target: float | None = None, s: float = 1.0, t: float = 1.0):
    r"""Derringer-Suich desirability.

    ``kind="larger"``: 0 below ``low``, :math:`((x-L)/(U-L))^s` between, 1 above ``high``;
    ``kind="smaller"``: 1 below ``low``, :math:`((U-x)/(U-L))^s` between, 0 above;
    ``kind="target"``: two-sided with exponents ``s`` (below the target) and ``t`` (above).
    """
    x = np.asarray(x, float)
    L, U = float(low), float(high)
    if kind == "larger":
        return np.clip((x - L) / (U - L), 0, 1) ** s
    if kind == "smaller":
        return np.clip((U - x) / (U - L), 0, 1) ** s
    if kind == "target":
        T = (L + U) / 2 if target is None else float(target)
        left = np.clip((x - L) / (T - L), 0, 1) ** s
        right = np.clip((U - x) / (U - T), 0, 1) ** t
        return np.where(x <= T, left, right)
    raise ValueError("kind must be 'larger', 'smaller' or 'target'")


def derringer_percentile(x, lower: float = 25, upper: float = 75, kind: str = "larger", s: float = 1.0):
    """Derringer desirability with the zone limits set at percentiles of the data.

    The detrimental zone lies beyond the ``lower`` (or ``upper``) percentile, the
    acceptable zone beyond the other one, with a linear (``s=1``) transition between.
    """
    x = np.asarray(x, float)
    lo, hi = np.percentile(x, [lower, upper])
    if hi <= lo:
        hi = lo + 1e-12
    return derringer(x, lo, hi, kind=kind, s=s)


def harrington(x, low: float, high: float, kind: str = "larger"):
    r"""Harrington's one-sided desirability :math:`\exp(-\exp(-z))`, with ``low`` and ``high``
    mapped to the desirabilities 0.2 and 0.8 (``kind="smaller"`` mirrors it)."""
    x = np.asarray(x, float)
    z_lo, z_hi = -np.log(-np.log(0.2)), -np.log(-np.log(0.8))
    b1 = (z_hi - z_lo) / (high - low)
    b0 = z_lo - b1 * low
    z = b0 + b1 * x
    if kind == "smaller":
        z = b0 + b1 * (high + low - x)
    return np.exp(-np.exp(-z))


TRANSFORMS: dict[str, Callable] = {
    "identity": lambda x: np.asarray(x, float), "minmax": minmax, "minmax_p": minmax_p, "leader": compare_with_leader,
    "level": level_scale, "standardize": standardize, "pareto": pareto_scale, "unit": unit_length, "rank": rank_vector,
    "rank_normalize": rank_normalize, "log": log_center, "boxcox": boxcox, "yeojohnson": yeojohnson,
    "logistic": logistic, "ecdf": ecdf, "derringer_percentile": derringer_percentile,
}


def transform(X, utilities="minmax", directions=None) -> pd.DataFrame:
    """Apply single-attribute utilities column by column.

    ``utilities`` is a transformation name, a callable, or a mapping
    ``{column: name or callable}``. ``directions`` (``{column: "min"/"max"}``)
    reverses utilities of indicators to be minimized (``1 - u`` for utilities on
    [0, 1], ``-u`` otherwise).
    """
    df = as_frame(X)
    out = {}
    for c in df.columns:
        spec = utilities.get(c, "identity") if isinstance(utilities, dict) else utilities
        f = TRANSFORMS[spec] if isinstance(spec, str) else spec
        u = np.asarray(f(df[c].to_numpy()), float)
        if directions is not None and str(directions.get(c, "max")).lower() == "min":
            u = 1 - u if (u.min() >= 0 and u.max() <= 1) else -u
        out[c] = u
    return pd.DataFrame(out, index=df.index)


def is_rank_preserving(u: Callable, x) -> bool:
    """Eq. (1) of Ipkovich et al. (2024): does the utility keep the ranking of ``x``?"""
    x = np.asarray(x, float)
    return bool(np.array_equal(rank_vector(np.asarray(u(x), float)), rank_vector(x)))


# --------------------------------------------------------------------------- aggregation
def multiplicative_constant(weights) -> float:
    r"""Scaling constant :math:`\omega` of the multiplicative utility, :math:`1+\omega=\prod_j(1+\omega w_j)`.

    Returns 0 when the weights sum to one (additive case).

    >>> round(multiplicative_constant([0.3, 0.3]), 4)
    4.4444
    """
    w = np.asarray(weights, float)
    s = w.sum()
    if abs(s - 1) < 1e-12:
        return 0.0

    def f(om):
        return np.prod(1 + om * w) - (1 + om)

    if s < 1:  # omega > 0
        hi = 1.0
        while f(hi) < 0:
            hi *= 2
        return float(optimize.brentq(f, 1e-12, hi))
    return float(optimize.brentq(f, -1 + 1e-12, -1e-12))


def aggregate(U, method: str = "additive", weights=None) -> np.ndarray:
    """Aggregate a utility matrix row by row into the reference (gold standard).

    ``method``: ``"additive"``, ``"multiplicative"``, ``"preferential"``,
    ``"min"`` (conjunction), ``"max"`` (disjunction), ``"geometric"``.
    """
    A = as_frame(U).to_numpy(float)
    m = A.shape[1]
    w = np.full(m, 1.0 / m) if weights is None else np.asarray(weights, float)
    if method == "additive":
        return A @ w
    if method == "multiplicative":
        om = multiplicative_constant(w)
        if om == 0.0:
            return A @ w
        return (np.prod(1 + om * w[None, :] * A, axis=1) - 1) / om
    if method == "preferential":
        return (A * w[None, :]).max(axis=1)
    if method == "min":
        return A.min(axis=1)
    if method == "max":
        return A.max(axis=1)
    if method == "geometric":
        if (A <= 0).any():
            raise ValueError("geometric aggregation needs positive utilities")
        return np.exp(np.log(A) @ (w / w.sum()))
    raise ValueError("method must be 'additive', 'multiplicative', 'preferential', 'min', 'max' or 'geometric'")


def usrd(X, utilities="minmax", aggregation: str = "additive", weights=None, directions=None, reference=None,
         ties: str = "average", **srd_kwargs) -> SRDResult:
    """Utility function-based SRD (Ipkovich et al., 2024).

    The columns of ``X`` are mapped to utilities (:func:`transform`), the
    reference is the multi-attribute utility (:func:`aggregate`) unless an
    external ``reference`` is given, and SRD is computed on the utilities. The
    utility matrix is stored in ``result.meta["utilities"]``.
    """
    U = transform(X, utilities, directions=directions)
    ref = aggregate(U, aggregation, weights) if reference is None else reference
    res = srd(U, reference=ref, ties=ties, **srd_kwargs)
    res.reference_method = f"{aggregation} utility" if reference is None else res.reference_method
    res.meta.update({"utilities": U, "aggregation": aggregation, "weights": weights, "original": as_frame(X), "label": "uSRD"})
    return res
