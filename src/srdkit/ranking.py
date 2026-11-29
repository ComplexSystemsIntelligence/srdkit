r"""Rank transformation, tie handling and soft (probabilistic) ranks.

SRD compares solutions through the ranks of the objects. Every column of the
input matrix is ranked separately in ascending order (1 for the smallest value,
:math:`n` for the largest). Equal values (ties) get the mean of the positions they
occupy (fractional or *mid*-ranks), as introduced for SRD by Kollár-Hunek and
Héberger (2013); other conventions are available for sensitivity studies.

Soft ranks replace the step function of the rank transform by a smooth one: if
every value carries a Gaussian measurement error with standard deviation
:math:`\sigma`, the expected rank of object :math:`i` is

.. math:: \mathbb{E}[r_i] = 1 + \sum_{k\neq i} \Phi\!\left(\frac{x_i-x_k}{\sigma\sqrt2}\right),

which tends to the mid-rank as :math:`\sigma\to0` (a tie contributes
:math:`\Phi(0)=1/2`). Soft ranks make SRD continuous in the data and robust to
measurement noise that is smaller than the resolution of the ranking.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import special, stats

from ._utils import as_frame, as_rng

TIE_METHODS = ("average", "min", "max", "dense", "ordinal", "random")


def rank_vector(x, ties: str = "average", ascending: bool = True, random_state=None) -> np.ndarray:
    """Ranks of a 1-D array (1 = smallest when ``ascending``).

    Parameters
    ----------
    x : array-like
        The values.
    ties : {"average", "min", "max", "dense", "ordinal", "random"}
        Treatment of equal values. ``"average"`` gives mid-ranks (the SRD
        convention); ``"random"`` breaks ties at random.
    ascending : bool
        Rank in ascending order (default) or descending order.
    random_state : int, Generator or None
        Used by ``ties="random"``.

    Examples
    --------
    >>> rank_vector([32, 52, 44, 44, 47]).tolist()
    [1.0, 5.0, 2.5, 2.5, 4.0]
    """
    a = np.asarray(x, dtype=float)
    if not ascending:
        a = -a
    if ties not in TIE_METHODS:
        raise ValueError(f"ties must be one of {TIE_METHODS}")
    if ties == "random":
        rng = as_rng(random_state)
        perm = rng.permutation(a.size)
        r = np.empty(a.size)
        order = np.lexsort((perm, a))
        r[order] = np.arange(1, a.size + 1)
        return r
    return stats.rankdata(a, method=ties).astype(float)


def rank_matrix(X, ties: str = "average", ascending: bool | dict | list = True, axis: int = 0, random_state=None) -> pd.DataFrame:
    """Rank every column (``axis=0``) or every row (``axis=1``) of ``X``.

    ``ascending`` may be a single flag, a list (one per column) or a mapping
    ``{column: bool}`` so that criteria with different directions can be put on
    the same scale before ranking.
    """
    df = as_frame(X)
    if axis == 1:
        return rank_matrix(df.T, ties=ties, ascending=ascending, random_state=random_state).T
    rng = as_rng(random_state)
    out = {}
    for j, c in enumerate(df.columns):
        if isinstance(ascending, dict):
            asc = ascending.get(c, True)
        elif isinstance(ascending, (list, tuple, np.ndarray)):
            asc = bool(ascending[j])
        else:
            asc = bool(ascending)
        out[c] = rank_vector(df[c].to_numpy(), ties=ties, ascending=asc, random_state=rng)
    return pd.DataFrame(out, index=df.index)


def tie_blocks(r) -> list[int]:
    """Sizes of the tie blocks of a rank (or value) vector, in increasing order of the values.

    >>> tie_blocks([1, 2.5, 2.5, 4, 5])
    [1, 2, 1, 1]
    """
    v = np.sort(np.asarray(r, dtype=float))
    if v.size == 0:
        return []
    cuts = np.flatnonzero(np.diff(v) != 0) + 1
    edges = np.concatenate([[0], cuts, [v.size]])
    return np.diff(edges).astype(int).tolist()


def midranks_from_blocks(blocks) -> np.ndarray:
    """Mid-rank values (sorted) of a tie pattern given by block sizes.

    >>> midranks_from_blocks([1, 2, 1]).tolist()
    [1.0, 2.5, 2.5, 4.0]
    """
    out, start = [], 0
    for b in blocks:
        out += [start + (b + 1) / 2.0] * int(b)
        start += int(b)
    return np.asarray(out, dtype=float)


def tie_probability(x) -> float:
    """Share of tied adjacent positions in the sorted vector, as in the rSRD package.

    A vector of length :math:`n` has :math:`n-1` adjacent positions; the tie
    probability is the number of positions occupied by equal neighbours divided
    by :math:`n-1`.

    >>> tie_probability([1, 2, 2, 3, 4, 4, 4])
    0.5
    """
    v = np.sort(np.asarray(x, dtype=float))
    if v.size < 2:
        return 0.0
    return float(np.mean(np.diff(v) == 0))


def rank_normalize(x) -> np.ndarray:
    r"""Rank-based normalization to :math:`[0,1]`, :math:`(r-1)/(\max r - 1)`."""
    r = rank_vector(x)
    m = r.max()
    return (r - 1) / (m - 1) if m > 1 else np.zeros_like(r)


def soft_rank_vector(x, sigma) -> np.ndarray:
    r"""Expected ranks of ``x`` under independent Gaussian errors with standard deviation ``sigma``.

    ``sigma`` may be a scalar or one value per element. For ``sigma -> 0`` the
    result tends to the mid-ranks.

    >>> np.round(soft_rank_vector([0.0, 0.0, 10.0], 1e-9), 6).tolist()
    [1.5, 1.5, 3.0]
    """
    a = np.asarray(x, dtype=float)
    s = np.broadcast_to(np.asarray(sigma, dtype=float), a.shape)
    diff = a[:, None] - a[None, :]
    scale = np.sqrt(s[:, None] ** 2 + s[None, :] ** 2)
    with np.errstate(divide="ignore", invalid="ignore"):
        z = np.where(scale > 0, diff / np.where(scale > 0, scale, 1.0), np.sign(diff) * np.inf)
    p = special.ndtr(z)
    p[np.isnan(p)] = 0.5
    np.fill_diagonal(p, 0.0)
    return 1.0 + p.sum(axis=1)


def soft_rank_matrix(X, sigma=0.05, relative: bool = True) -> pd.DataFrame:
    """Soft ranks of every column.

    ``sigma`` is the error standard deviation; with ``relative=True`` it is given
    as a fraction of the column's standard deviation (a scale-free choice).
    """
    df = as_frame(X)
    out = {}
    for c in df.columns:
        v = df[c].to_numpy()
        s = sigma * (np.std(v, ddof=1) if v.size > 1 else 1.0) if relative else sigma
        out[c] = soft_rank_vector(v, s)
    return pd.DataFrame(out, index=df.index)


def orient(X, directions) -> pd.DataFrame:
    """Flip the columns (or rows) to be minimized so that larger is better everywhere.

    ``directions`` maps column names to ``"max"`` or ``"min"`` (or is a list in
    column order). Minimized columns are multiplied by -1, which reverses their
    ranking and leaves maximized ones unchanged.
    """
    df = as_frame(X)
    if isinstance(directions, dict):
        dirs = [directions.get(c, "max") for c in df.columns]
    else:
        dirs = list(directions)
    if len(dirs) != df.shape[1]:
        raise ValueError("one direction per column is required")
    out = df.copy()
    for c, d in zip(df.columns, dirs):
        if str(d).lower() in ("min", "minimize", "cost", "-1", "smaller"):
            out[c] = -out[c]
    return out
