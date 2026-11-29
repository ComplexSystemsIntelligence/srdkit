r"""The sum of ranking differences (SRD).

Let :math:`\mathbf{X}\in\mathbb{R}^{n\times m}` hold :math:`m` solutions
(methods, models, criteria, experts) evaluated on :math:`n` objects, and let
:math:`\mathbf{y}` be the reference. With :math:`r_{ij}` the rank of object
:math:`i` in column :math:`j` and :math:`q_i` its rank in the reference,

.. math:: \mathrm{SRD}_j = \sum_{i=1}^{n} \lvert r_{ij} - q_i \rvert ,

the city-block (:math:`L_1`) distance of the rank vectors (Héberger, 2010).
Without ties it is Spearman's footrule; the maximum, attained by the reversed
ranking, is :math:`\lfloor n^2/2\rfloor` (:math:`n^2/2` for even and
:math:`(n^2-1)/2` for odd :math:`n`), so that the scaled value
:math:`\mathrm{SRD}_j/\lfloor n^2/2\rfloor` lies in :math:`[0,1]` and is usually
reported in percent (SRD%). In the literature it is often called the
*normalized* SRD; the attribute names of srdkit keep that word. Without ties
SRD is always even, so the scaled values form a lattice with step
:math:`2/\lfloor n^2/2\rfloor`, which differs for even and odd :math:`n`.
The smaller the SRD, the closer the solution to the reference.

:func:`srd` computes the values together with everything that later steps need
(ranks, signed rank differences, the reference); :func:`pairwise_srd` takes every
solution in turn as the reference; :class:`SRD` wraps the computation in a
scikit-learn-like estimator.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from ._utils import as_frame, check_finite, srd_max
from .ranking import rank_matrix, rank_vector, soft_rank_matrix, soft_rank_vector
from .reference import make_reference, reference_name

NORMALIZATIONS = ("max", "attainable", "leader", "none")


@dataclass
class SRDResult:
    """Outcome of an SRD computation.

    Attributes
    ----------
    srd : pandas.Series
        Raw SRD value of every solution (column order of the input).
    srd_max : float
        Normalizing constant (``floor(n^2/2)`` by default).
    n : int
        Number of objects (rows).
    ranks : pandas.DataFrame
        Ranks of the solutions, shape ``(n, m)``.
    reference : numpy.ndarray
        Reference values, shape ``(n,)`` (or ``(n, m)`` for leave-one-out references).
    reference_ranks : numpy.ndarray
        Ranks of the reference (same shape as ``reference``).
    differences : pandas.DataFrame
        Signed rank differences ``r_ij - q_i``; their absolute values are the
        contributions of the objects to SRD.
    data : pandas.DataFrame
        The input matrix.
    """

    srd: pd.Series
    srd_max: float
    n: int
    ranks: pd.DataFrame
    reference: np.ndarray
    reference_ranks: np.ndarray
    differences: pd.DataFrame
    data: pd.DataFrame
    reference_method: str = "mean"
    ties: str = "average"
    distance: str = "footrule"
    meta: dict = field(default_factory=dict)

    # ------------------------------------------------------------------ views
    @property
    def normalized(self) -> pd.Series:
        """SRD divided by :attr:`srd_max` (between 0 and 1), the *scaled* SRD."""
        return self.srd / self.srd_max if self.srd_max > 0 else self.srd * 0.0

    @property
    def scaled(self) -> pd.Series:
        """Alias of :attr:`normalized`: SRD scaled by its maximum (between 0 and 1)."""
        return self.normalized

    @property
    def percent(self) -> pd.Series:
        """Scaled SRD in percent (SRD%)."""
        return 100.0 * self.normalized

    @property
    def contributions(self) -> pd.DataFrame:
        """Absolute rank differences ``|r_ij - q_i|`` (objects x solutions)."""
        return self.differences.abs()

    @property
    def order(self) -> list[str]:
        """Solutions sorted from the closest to the farthest from the reference."""
        return list(self.srd.sort_values(kind="stable").index)

    @property
    def best(self) -> str:
        """The solution closest to the reference."""
        return self.order[0]

    @property
    def columns(self) -> list[str]:
        return list(self.srd.index)

    def to_frame(self, sort: bool = True) -> pd.DataFrame:
        """Table of SRD, scaled SRD and SRD% (sorted by SRD when ``sort``)."""
        df = pd.DataFrame({"SRD": self.srd, "SRD_norm": self.normalized, "SRD%": self.percent})
        df.index.name = "solution"
        return df.sort_values("SRD", kind="stable") if sort else df

    def summary(self) -> pd.DataFrame:  # alias used throughout the documentation
        return self.to_frame()

    # --------------------------------------------------------- convenience API
    def validate(self, method: str = "auto", alpha: float = 0.05, **kwargs):
        """Comparison of ranks with random numbers (CRRN); see :func:`srdkit.crrn`."""
        if self.meta.get("value_based"):
            from .value import value_crrn

            return value_crrn(self, alpha=alpha, **kwargs)
        from .validation import crrn

        return crrn(self, method=method, alpha=alpha, **kwargs)

    def cross_validate(self, **kwargs):
        """Cross-validation of the SRD values; see :func:`srdkit.cross_validate`."""
        from .validation import cross_validate

        ref = self.meta.get("reference_spec", self.reference_method)
        if self.meta.get("value_based"):
            kwargs.setdefault("measure", float(self.meta["p"]))
            return cross_validate(self.data, reference=ref, **kwargs)
        return cross_validate(self.data, reference=ref, ties=self.ties, **kwargs)

    def plot(self, ax=None, **kwargs):
        """The classical SRD plot; see :func:`srdkit.viz.plot_srd`."""
        from .viz import plot_srd

        return plot_srd(self, ax=ax, **kwargs)

    def __repr__(self) -> str:
        head = (f"SRDResult(n={self.n}, m={len(self.srd)}, reference={self.reference_method!r}, "
                f"ties={self.ties!r}, distance={self.distance!r})")
        tab = self.to_frame().round(3).to_string()
        return head + "\n" + tab


def _reference_ranks(ref: np.ndarray, ties: str, rank_reference: bool, soft_sigma=None) -> np.ndarray:
    if not rank_reference:
        return np.asarray(ref, dtype=float)
    if ref.ndim == 1:
        return soft_rank_vector(ref, soft_sigma) if soft_sigma is not None else rank_vector(ref, ties=ties)
    cols = [soft_rank_vector(ref[:, j], soft_sigma) if soft_sigma is not None else rank_vector(ref[:, j], ties=ties)
            for j in range(ref.shape[1])]
    return np.column_stack(cols)


def attainable_max(r, q) -> float:
    """Largest footrule distance between rearrangements of the tie patterns of ``r`` and ``q``.

    Solved exactly as a maximum-cost assignment; equals ``floor(n^2/2)`` without ties.
    """
    from scipy.optimize import linear_sum_assignment

    r = np.asarray(r, dtype=float)
    q = np.asarray(q, dtype=float)
    cost = np.abs(r[:, None] - q[None, :])
    i, j = linear_sum_assignment(cost, maximize=True)
    return float(cost[i, j].sum())


def srd(X, reference="mean", *, ties: str = "average", normalization: str = "max", distance="footrule",
        rank_reference: bool = True, ascending=True, soft_sigma=None, missing: str = "raise", **reference_kwargs) -> SRDResult:
    r"""Sum of ranking differences of every column of ``X`` from a reference.

    Parameters
    ----------
    X : array-like or DataFrame, shape (n_objects, n_solutions)
        Rows are objects (samples, alternatives, compounds), columns are the
        solutions to be compared (methods, models, criteria, experts).
    reference : str, callable or array-like, default "mean"
        Reference specification, see :func:`srdkit.make_reference`. An array of
        length ``n`` is an external gold standard.
    ties : {"average", "min", "max", "dense", "ordinal", "random"}
        Rank convention for equal values (mid-ranks by default).
    normalization : {"max", "attainable", "leader", "none"}
        ``"max"`` divides by ``floor(n^2/2)`` (the SRD convention);
        ``"attainable"`` by the largest distance reachable with the observed tie
        patterns; ``"leader"`` by the largest SRD of the solutions ("compare with
        leader", Héberger 2026); ``"none"`` keeps raw values (``normalized == srd``).
    distance : str or callable, default "footrule"
        Rank distance; ``"footrule"`` is SRD. Other choices (``"kendall"``,
        ``"spearman"``, ``"cayley"``, ``"ulam"``, ``"hamming"``, ``"chebyshev"``, or
        a callable ``f(r, q) -> float``) give the generalized SRD family of
        :mod:`srdkit.distances`.
    rank_reference : bool, default True
        Rank the reference. Set to ``False`` when the reference is already on the
        rank scale (e.g. a mean rank) and should be used as it is.
    ascending : bool, list or dict
        Ranking direction(s) of the solutions (see :func:`srdkit.rank_matrix`).
    soft_sigma : float or None
        If given, soft ranks with relative error ``soft_sigma`` replace the ranks
        (see :func:`srdkit.ranking.soft_rank_matrix`).
    missing : {"raise", "drop"}
        Treatment of rows with missing values.
    **reference_kwargs
        Passed to :func:`srdkit.make_reference` (``weights``, ``row_methods``, ``trim``).

    Returns
    -------
    SRDResult

    Examples
    --------
    >>> import numpy as np
    >>> X = np.array([[1, 3, 2], [2, 1, 3], [3, 2, 1], [4, 4, 4]], dtype=float)
    >>> res = srd(X, reference=[1, 2, 3, 4])
    >>> res.srd.tolist()
    [0.0, 4.0, 4.0]
    >>> res.srd_max
    8
    """
    df = check_finite(as_frame(X), missing=missing)
    n, m = df.shape
    if n < 2:
        raise ValueError("SRD needs at least two objects (rows)")
    ref = make_reference(df, reference, ties=ties, **reference_kwargs)
    if soft_sigma is not None:
        R = soft_rank_matrix(df, sigma=soft_sigma)
        sig_ref = soft_sigma * (np.std(ref, ddof=1) if ref.ndim == 1 else 1.0)
        q = _reference_ranks(ref, ties, rank_reference, soft_sigma=sig_ref)
    else:
        R = rank_matrix(df, ties=ties, ascending=ascending)
        q = _reference_ranks(ref, ties, rank_reference)
    Q = q[:, None] if q.ndim == 1 else q
    Rv = R.to_numpy()
    if distance == "footrule":
        values = np.abs(Rv - Q).sum(axis=0)
        dist_name = "footrule"
    else:
        from .distances import get_distance

        f, dist_name = get_distance(distance)
        values = np.asarray([f(Rv[:, j], Q[:, min(j, Q.shape[1] - 1)]) for j in range(m)], dtype=float)
    diff = pd.DataFrame(Rv - Q, index=df.index, columns=df.columns)
    if normalization == "max":
        if distance == "footrule":
            smax = srd_max(n)
        else:
            from .distances import distance_max

            smax = distance_max(dist_name, n)
    elif normalization == "attainable":
        if distance != "footrule":
            raise ValueError("normalization='attainable' is defined for the footrule (SRD) only")
        smax = max(attainable_max(Rv[:, j], Q[:, min(j, Q.shape[1] - 1)]) for j in range(m))
    elif normalization == "leader":
        smax = float(values.max()) if values.max() > 0 else 1.0
    elif normalization == "none":
        smax = 1.0
    else:
        raise ValueError(f"normalization must be one of {NORMALIZATIONS}")
    return SRDResult(srd=pd.Series(values, index=df.columns, name="SRD"), srd_max=smax, n=n, ranks=R,
                     reference=ref, reference_ranks=q, differences=diff, data=df,
                     reference_method=reference_name(reference), ties=ties, distance=dist_name,
                     meta={"reference_spec": reference if isinstance(reference, str) or callable(reference) else ref,
                           "normalization": normalization, "soft_sigma": soft_sigma})


def pairwise_srd(X, *, ties: str = "average", normalize: bool = True, reference=None, distance="footrule") -> pd.DataFrame:
    """SRD of every pair of columns, each column taken in turn as the reference.

    With ``reference`` given (a specification as in :func:`srd`), the reference
    is added as the first row/column (labelled ``"reference"``). The footrule
    matrix is symmetric with a zero diagonal; it is the distance matrix behind
    the SRD heatmap, the SRD map, clustering and the SRD-ordered parallel
    coordinates.
    """
    df = as_frame(X)
    n = df.shape[0]
    if reference is not None:
        ref = make_reference(df, reference, ties=ties)
        if ref.ndim != 1:
            raise ValueError("pairwise_srd needs a single reference vector")
        df = pd.concat([pd.Series(ref, index=df.index, name="reference"), df], axis=1)
    R = rank_matrix(df, ties=ties).to_numpy()
    if distance == "footrule":
        D = np.abs(R[:, :, None] - R[:, None, :]).sum(axis=0)
        smax = srd_max(n)
    else:
        from .distances import distance_max, get_distance

        f, name = get_distance(distance)
        k = R.shape[1]
        D = np.zeros((k, k))
        for a in range(k):
            for b in range(a + 1, k):
                D[a, b] = D[b, a] = f(R[:, a], R[:, b])
        smax = distance_max(name, n)
    if normalize and smax > 0:
        D = D / smax
    return pd.DataFrame(D, index=df.columns, columns=df.columns)


class SRD:
    """Scikit-learn-style estimator for the sum of ranking differences.

    Parameters are those of :func:`srd`. After :meth:`fit` the attributes
    ``srd_``, ``srd_norm_``, ``ranks_``, ``reference_``, ``order_`` and
    ``result_`` are available; :meth:`validate` and :meth:`cross_validate`
    run the two validation steps of the SRD procedure.

    Examples
    --------
    >>> import numpy as np
    >>> X = np.array([[1, 2, 3], [2, 1, 2], [3, 3, 1], [4, 4, 4], [5, 5, 5]], dtype=float)
    >>> model = SRD(reference="mean").fit(X)
    >>> model.order_
    ['c2', 'c1', 'c3']
    """

    def __init__(self, reference="mean", ties: str = "average", normalization: str = "max", distance="footrule",
                 rank_reference: bool = True, soft_sigma=None, **reference_kwargs):
        self.reference = reference
        self.ties = ties
        self.normalization = normalization
        self.distance = distance
        self.rank_reference = rank_reference
        self.soft_sigma = soft_sigma
        self.reference_kwargs = reference_kwargs

    def fit(self, X, y=None):
        """Compute SRD; ``y`` (optional) is an external reference that overrides ``reference``."""
        ref = self.reference if y is None else y
        self.result_ = srd(X, reference=ref, ties=self.ties, normalization=self.normalization, distance=self.distance,
                           rank_reference=self.rank_reference, soft_sigma=self.soft_sigma, **self.reference_kwargs)
        self.srd_ = self.result_.srd
        self.srd_norm_ = self.result_.normalized
        self.ranks_ = self.result_.ranks
        self.reference_ = self.result_.reference
        self.order_ = self.result_.order
        return self

    def fit_transform(self, X, y=None) -> pd.Series:
        return self.fit(X, y).srd_norm_

    def validate(self, **kwargs):
        return self.result_.validate(**kwargs)

    def cross_validate(self, **kwargs):
        return self.result_.cross_validate(**kwargs)

    def get_params(self, deep: bool = True) -> dict:
        return {"reference": self.reference, "ties": self.ties, "normalization": self.normalization,
                "distance": self.distance, "rank_reference": self.rank_reference, "soft_sigma": self.soft_sigma,
                **self.reference_kwargs}

    def set_params(self, **params):
        for k, v in params.items():
            setattr(self, k, v)
        return self

    def __repr__(self) -> str:
        return f"SRD(reference={self.reference!r}, ties={self.ties!r}, distance={self.distance!r})"
