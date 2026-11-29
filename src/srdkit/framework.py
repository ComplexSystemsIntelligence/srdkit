r"""A statistically tested consensus of complementary ranking methods (fair model comparison).

More than two hundred MCDM methods exist, and with the many weighting schemes
almost any ranking of the alternatives can be produced by *some* method. As
far as Héberger (2026a, Table 4) could establish, the classical MCDM methods
have no built-in statistical validation, whereas SRD has two: the
randomization test (CRRN) and the uncertainties obtained by cross-validation,
which make statistical comparison of the alternatives possible. Héberger
(2026b) therefore proposed a standard: a small consensus of *complementary*
methods guided by parsimony, the bias--variance trade-off, different
theoretical foundations and statistical testing. His seven methods fall into
four groups,

* A --- SRD, DnE and DnM against a gold standard (reference),
* B --- the generalized pair-correlation method with the conditional exact test
  (CEpW) and with Williams' :math:`t` test (WtpW), probability-weighted ordering,
* C --- the heatmap of SRD values with every alternative serving once as the
  benchmark (HM, the COVAT idea of Andrić and Héberger, 2017), ordered by the
  column sums,
* D --- the benchmark-agnostic power-eigenvector ranking (DRAPE; here the
  power--weakness ratio of :mod:`srdkit.tournament`).

The rankings are put in the same direction (rank 1 = best), the mean ranks give
the consensus and their standard deviations the variation across methods;
Wilcoxon matched-pairs tests compare the alternatives and the Friedman test
(with Kendall's coefficient of concordance :math:`W`) tests them all at once.
The methods themselves are characterized by the sum of their Kendall
distances, by the order of axes that minimizes the summed absolute rank
differences of neighbouring methods in a parallel-coordinate plot, and by a
leave-one-method-out validation. No more than thirteen methods are recommended
because of rank degeneration.

:func:`covat` computes the heatmap matrix and its ordering, :func:`method_ranks`
the rank table of the methods and :func:`fair_comparison` the whole framework.
As additions the result reports proficiency-test :math:`z`-scores of the
methods (the analogy with round-robin tests is Héberger's) and accepts further
methods as extra columns.

References
----------
Héberger, K. (2026a). Sum of Euclidean distance differences and sum of absolute
Manhattan distance differences: multicriteria decision making tools for small
data tables. *Analytica Chimica Acta* 1381, 344649.

Héberger, K. (2026b). Framework for fair model comparison as standard for
multicriteria decision making. *Decision Making and Analysis* 4(1), 257--283.

Andrić, F. and Héberger, K. (2017). How to compare separation selectivity of
high-performance liquid chromatographic columns properly? *Journal of
Chromatography A* 1488, 45--56.
"""

from __future__ import annotations

import itertools
import warnings
from dataclasses import dataclass, field

import numpy as np
import pandas as pd
from scipy import stats

from ._utils import as_frame
from .core import pairwise_srd, srd
from .reference import make_reference

LOWER_IS_BETTER = {"SRD", "DnE", "DnM", "HM"}
DEFAULT_METHODS = ("SRD", "DnE", "DnM", "HM", "CEpW", "WtpW", "PWR")
MAX_METHODS = 13


# ============================================================================ COVAT heatmap
@dataclass
class CovatResult:
    """Every column as the benchmark of the others once (Andrić and Héberger, 2017)."""

    matrix: pd.DataFrame        # reordered by increasing column sums
    sums: pd.Series             # column sums, ascending
    measure: str

    @property
    def order(self) -> list[str]:
        return list(self.sums.index)

    @property
    def ranks(self) -> pd.Series:
        return self.sums.rank(method="average").rename("rank")

    def plot(self, ax=None, **kwargs):
        from .viz import plot_covat

        return plot_covat(self, ax=ax, **kwargs)


def covat(X, measure: str = "srd", ties: str = "average") -> CovatResult:
    """SRD (or DnE/DnM) of every pair of columns, ordered by increasing column sums.

    ``measure``: ``"srd"`` (normalized SRD in percent), ``"dne"`` or ``"dnm"``
    (in percent). The column with the smallest sum is the most similar to all
    others; HM in the consensus framework ranks the alternatives by these sums.
    """
    df = as_frame(X)
    if measure == "srd":
        M = 100 * pairwise_srd(df, ties=ties, normalize=True)
    elif measure in ("dne", "dnm"):
        from .value import pairwise_value_srd

        M = 100 * pairwise_value_srd(df, p=2.0 if measure == "dne" else 1.0)
    else:
        raise ValueError("measure must be 'srd', 'dne' or 'dnm'")
    sums = M.sum(axis=0).sort_values(kind="stable")
    order = list(sums.index)
    return CovatResult(matrix=M.loc[order, order], sums=sums.rename("sum"), measure=measure)


# ============================================================================ the method table
def _infer_directions(df: pd.DataFrame, reference, reference_kwargs: dict):
    if isinstance(reference, str):
        if reference == "min":
            return -np.ones(df.shape[0])
        if reference == "mixed" and reference_kwargs.get("row_methods") is not None:
            rm = reference_kwargs["row_methods"]
            rm = [rm.get(i, "max") for i in df.index] if isinstance(rm, dict) else list(rm)
            return np.array([-1.0 if str(r) == "min" else 1.0 for r in rm])
    return np.ones(df.shape[0])


def method_scores(X, reference="mean", methods=DEFAULT_METHODS, directions=None, value_scaling=None, ties: str = "average",
                  alpha_gpcm: float = 0.05, reference_kwargs: dict | None = None) -> pd.DataFrame:
    """Raw scores of the alternatives (columns of ``X``) by the consensus methods.

    SRD, DnE, DnM and HM: smaller is better; CEpW, WtpW and PWR: larger is better.
    ``directions`` (+1/-1 per row) is needed by PWR only; by default it follows the
    reference (``"min"`` → smaller is better, ``"mixed"`` → its row rules,
    otherwise larger is better). ``value_scaling`` is passed to DnE/DnM
    (``"row-range"`` puts criteria of different units on a common scale).
    """
    from .gpcm import gpcm
    from .tournament import pwr
    from .value import value_srd

    df = as_frame(X)
    rk = reference_kwargs or {}
    y = make_reference(df, reference, ties=ties, **rk)
    out = {}
    for m in methods:
        if m == "SRD":
            out[m] = srd(df, reference=reference, ties=ties, **rk).normalized
        elif m in ("DnE", "DnM"):
            out[m] = value_srd(df, reference=y, p=2.0 if m == "DnE" else 1.0, scaling=value_scaling).normalized
        elif m == "HM":
            out[m] = covat(df, "srd", ties=ties).sums.reindex(df.columns)
        elif m in ("CEpW", "WtpW"):
            g = gpcm(df, y, test="ce" if m == "CEpW" else "williams", alpha=alpha_gpcm)
            out[m] = g["ranking"]["pW"].reindex(df.columns)
        elif m == "PWR":
            d = _infer_directions(df, reference, rk) if directions is None else directions
            out[m] = pwr(df, directions=d)["PWR"].reindex(df.columns)
        else:
            raise ValueError(f"unknown method {m!r}; choose from {DEFAULT_METHODS}")
    return pd.DataFrame(out, index=df.columns)


def method_ranks(X, reference="mean", methods=DEFAULT_METHODS, extra=None, **kwargs) -> pd.DataFrame:
    """Ranks (1 = best, mid-ranks for ties) of the alternatives by every method.

    ``extra``: a DataFrame of further *ranks* (alternatives x methods, 1 = best),
    e.g. from :func:`srdkit.mcda_ranks`, appended as columns.
    """
    S = method_scores(X, reference=reference, methods=methods, **kwargs)
    R = pd.DataFrame({m: (S[m] if m in LOWER_IS_BETTER else -S[m]).rank(method="average") for m in S.columns})
    if extra is not None:
        E = pd.DataFrame(extra).reindex(R.index)
        R = pd.concat([R, E.astype(float)], axis=1)
    return R


# ============================================================================ statistics
def friedman_concordance(R: pd.DataFrame) -> dict:
    r"""Friedman test of a rank table (alternatives x methods) and Kendall's :math:`W`.

    With tie correction, :math:`W=12S/[m^2(k^3-k)-m\sum T]`,
    :math:`\chi^2=m(k-1)W` with :math:`k-1` degrees of freedom, and the mean
    Spearman correlation of the methods :math:`\bar r_s=(mW-1)/(m-1)`.

    >>> import pandas as pd
    >>> R = pd.DataFrame({"m1": [1, 2, 3], "m2": [1, 2, 3], "m3": [1, 3, 2]})
    >>> round(friedman_concordance(R)["W"], 4)
    0.7778
    """
    A = R.to_numpy(float)
    k, m = A.shape
    Rj = A.sum(axis=1)
    S = float(np.sum((Rj - m * (k + 1) / 2) ** 2))
    T = 0.0
    for c in range(m):
        _, cnt = np.unique(A[:, c], return_counts=True)
        T += float(np.sum(cnt ** 3 - cnt))
    den = m ** 2 * (k ** 3 - k) - m * T
    W = 12 * S / den if den > 0 else 1.0
    chi2 = m * (k - 1) * W
    p = float(stats.chi2.sf(chi2, k - 1))
    rs = (m * W - 1) / (m - 1) if m > 1 else np.nan
    return {"chi2": chi2, "df": k - 1, "p": p, "W": W, "mean_spearman": rs, "k": k, "m": m}


def kendall_distance_matrix(R: pd.DataFrame) -> pd.DataFrame:
    r"""Normalized Kendall distances :math:`(1-\tau_b)/2` between the columns (methods) of a rank table."""
    cols = list(R.columns)
    D = pd.DataFrame(0.0, index=cols, columns=cols)
    for a, b in itertools.combinations(cols, 2):
        tau = stats.kendalltau(R[a], R[b]).statistic
        d = (1 - (tau if np.isfinite(tau) else 0.0)) / 2
        D.loc[a, b] = D.loc[b, a] = d
    return D


def adjacent_order(R: pd.DataFrame) -> tuple[list[str], float]:
    """Order of methods minimizing the summed absolute rank differences of neighbours.

    The path is exact (Held--Karp) for up to 13 methods, nearest neighbour with
    2-opt above. Returns the order and its total; the reverse order is equally optimal.
    """
    from .parcoord import _held_karp_path, _two_opt

    A = R.to_numpy(float)
    D = np.abs(A[:, :, None] - A[:, None, :]).sum(axis=0)
    m = D.shape[0]
    if m <= MAX_METHODS:
        path = _held_karp_path(D)
    else:
        start = int(np.argmin(D.sum(axis=1)))
        path, left = [start], set(range(m)) - {start}
        while left:
            nxt = min(left, key=lambda j: D[path[-1], j])
            path.append(nxt)
            left.remove(nxt)
        path = _two_opt(path, D)
    total = float(sum(D[path[i], path[i + 1]] for i in range(m - 1)))
    return [R.columns[i] for i in path], total


def pairwise_alternatives(R: pd.DataFrame, order=None, pairs: str = "neighbors", test: str = "wilcoxon",
                          correction: str | None = None) -> pd.DataFrame:
    """Pairwise tests of the alternatives on their ranks across the methods.

    ``test``: ``"wilcoxon"`` (matched pairs, the methods are the blocks; default),
    ``"mannwhitney"`` or ``"ttest"`` (two-sample). ``pairs``: neighbours in
    ``order`` (default: by mean rank) or ``"all"``; ``correction``: None,
    ``"holm"`` or ``"bonferroni"``.
    """
    order = list(R.mean(axis=1).sort_values(kind="stable").index) if order is None else list(order)
    combos = list(zip(order[:-1], order[1:])) if pairs == "neighbors" else list(itertools.combinations(order, 2))
    rows = []
    for a, b in combos:
        x, y = R.loc[a].to_numpy(float), R.loc[b].to_numpy(float)
        if test == "wilcoxon":
            d = x - y
            p = 1.0 if np.allclose(d, 0) else float(stats.wilcoxon(x, y, zero_method="wilcox").pvalue)
        elif test == "mannwhitney":
            p = float(stats.mannwhitneyu(x, y, alternative="two-sided").pvalue)
        elif test == "ttest":
            p = float(stats.ttest_ind(x, y).pvalue) if (np.std(x) + np.std(y)) > 0 else 1.0
        else:
            raise ValueError("test must be 'wilcoxon', 'mannwhitney' or 'ttest'")
        rows.append({"A": a, "B": b, "mean_A": x.mean(), "mean_B": y.mean(), "p": p})
    tab = pd.DataFrame(rows)
    if correction and len(tab):
        from .validation import _adjust

        tab["p_adj"] = _adjust(tab["p"].to_numpy(), correction)
    return tab


# ============================================================================ the framework
@dataclass
class FairComparison:
    """Result of :func:`fair_comparison`."""

    ranks: pd.DataFrame
    consensus: pd.DataFrame
    friedman: dict
    pairwise: pd.DataFrame
    kendall: pd.DataFrame
    methods: pd.DataFrame
    adjacent: tuple
    zscores: pd.DataFrame
    meta: dict = field(default_factory=dict)

    @property
    def order(self) -> list[str]:
        return list(self.consensus.index)

    def summary(self) -> str:
        f = self.friedman
        return (f"{len(self.ranks)} alternatives, {self.ranks.shape[1]} methods; Friedman chi2={f['chi2']:.2f} "
                f"(df={f['df']}), p={f['p']:.3g}; Kendall W={f['W']:.3f}, mean Spearman={f['mean_spearman']:.3f}; "
                f"best: {self.order[0]}")

    def plot(self, axes=None, **kwargs):
        from .viz import plot_fair_comparison

        return plot_fair_comparison(self, axes=axes, **kwargs)

    def __repr__(self) -> str:
        return f"FairComparison({self.summary()})"


def fair_comparison(X, reference="mean", methods=DEFAULT_METHODS, extra=None, test: str = "wilcoxon",
                    pairs: str = "neighbors", correction: str | None = None, **kwargs) -> FairComparison:
    """The consensus framework of Héberger (2026b) for a fair comparison of alternatives.

    Parameters
    ----------
    X : array-like or DataFrame
        Rows = criteria, columns = alternatives (the SRD orientation).
    reference : str or array-like
        Gold standard of the reference-based methods (SRD, DnE, DnM, CEpW,
        WtpW); row means, maxima, minima or mixed rules as in :func:`srdkit.srd`.
    methods : sequence of str
        Any subset of ``("SRD", "DnE", "DnM", "HM", "CEpW", "WtpW", "PWR")``.
    extra : DataFrame, optional
        Further ranks (alternatives x methods, 1 = best), e.g. TOPSIS or VIKOR.
    test, pairs, correction
        Pairwise comparison of the alternatives (:func:`pairwise_alternatives`).
    **kwargs
        Passed to :func:`method_scores` (``directions``, ``value_scaling``, ``ties``...).

    Returns
    -------
    FairComparison
        ``ranks`` (alternatives x methods), ``consensus`` (mean rank, standard
        deviation, consensus rank), ``friedman``, ``pairwise`` tests, ``kendall``
        distances of the methods, ``methods`` (sum of Kendall distances,
        leave-one-method-out displacement of the consensus, mean absolute
        :math:`z`-score), ``adjacent`` (optimal axis order and its total) and
        ``zscores``.
    """
    R = method_ranks(X, reference=reference, methods=methods, extra=extra, **kwargs)
    m = R.shape[1]
    if m > MAX_METHODS:
        warnings.warn(f"{m} methods: more than {MAX_METHODS} methods are not recommended (rank degeneration)",
                      stacklevel=2)
    mean, sd = R.mean(axis=1), R.std(axis=1, ddof=1)
    cons = pd.DataFrame({"mean_rank": mean, "sd": sd, "min": R.min(axis=1), "max": R.max(axis=1)})
    cons["consensus_rank"] = mean.rank(method="average")
    cons = cons.sort_values(["mean_rank", "sd"], kind="stable")
    fr = friedman_concordance(R)
    pw = pairwise_alternatives(R, order=cons.index, pairs=pairs, test=test, correction=correction)
    K = kendall_distance_matrix(R)
    # leave-one-method-out: how far the consensus moves without the method
    full = mean.rank(method="average")
    lomo = {}
    for c in R.columns:
        r_wo = R.drop(columns=c).mean(axis=1).rank(method="average")
        tau = stats.kendalltau(full, r_wo).statistic
        lomo[c] = {"footrule": float(np.abs(full - r_wo).sum()), "kendall": (1 - (tau if np.isfinite(tau) else 1.0)) / 2}
    sdz = sd.replace(0, np.nan)
    Z = R.sub(mean, axis=0).div(sdz, axis=0).fillna(0.0)
    meth = pd.DataFrame({"kendall_sum": K.sum(axis=1),
                         "lomo_footrule": pd.Series({c: v["footrule"] for c, v in lomo.items()}),
                         "lomo_kendall": pd.Series({c: v["kendall"] for c, v in lomo.items()}),
                         "mean_abs_z": Z.abs().mean(axis=0),
                         "share_abs_z_gt_2": (Z.abs() > 2).mean(axis=0)})
    meth = meth.sort_values("kendall_sum", kind="stable")
    adj = adjacent_order(R)
    return FairComparison(ranks=R, consensus=cons, friedman=fr, pairwise=pw, kendall=K, methods=meth, adjacent=adj,
                          zscores=Z, meta={"reference": reference, "test": test, "pairs": pairs})
