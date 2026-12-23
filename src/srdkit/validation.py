r"""Validation of SRD: randomization test (CRRN), cross-validation and statistical tests.

The SRD procedure has two validation steps (Héberger and Kollár-Hunek, 2011;
Kollár-Hunek and Héberger, 2013):

1. **CRRN** (comparison of ranks with random numbers) locates every SRD value in
   the null distribution of random rankings. Values below the 5% point (XX1) are
   *better than random* (similar to the reference), values above the 95% point
   (XX19) are *reversed*, values between them cannot be told from a random
   ranking. :func:`crrn` uses the exact distribution of
   :mod:`srdkit.distribution`, computed for the tie pattern of every column.
2. **Cross-validation** assigns an uncertainty to every SRD value by repeating
   the analysis on subsets of the rows, and paired tests decide whether two
   solutions differ. :func:`cross_validate` implements random (Monte Carlo)
   resampling, k-fold, contiguous (stratified) blocks, leave-one-out, bootstrap and
   the 5x2 scheme; :meth:`CVResult.test` provides the Wilcoxon signed-rank test
   (Kollár-Hunek and Héberger, 2013), the Dietterich 5x2cv *t*-test and the Alpaydin
   5x2cv *F*-test as adapted to SRD by Sziklai, Baranyi and Héberger (2025), and,
   as additions, the sign test, an exact paired permutation test and the corrected
   resampled *t*-test of Nadeau and Bengio (2003). :meth:`CVResult.friedman` gives
   the Friedman test with the Nemenyi critical difference (Demšar, 2006), and
   :meth:`CVResult.groups` a compact letter display of indistinguishable solutions.
"""

from __future__ import annotations

import itertools
import math
from dataclasses import dataclass, field

import numpy as np
import pandas as pd
from scipy import stats

from ._utils import as_frame, as_rng, srd_max
from .core import SRDResult, srd
from .distribution import PERCENTILES, Ranks, SRDDistribution, null_distribution

VERDICTS = ("similar", "random", "reversed")


# =========================================================================== CRRN
@dataclass
class CRRNResult:
    """Outcome of the comparison of ranks with random numbers.

    ``table`` holds, for every solution, the SRD value, its normalized value, the
    lower tail probability ``p_lower = P(D <= SRD)`` (small: better than random),
    the upper tail probability ``p_upper = P(D >= SRD)`` (small: reversed) and the
    verdict. ``distribution`` is the null distribution drawn on SRD plots (the one
    of a tie-free solution against the reference); ``distributions`` holds the
    distribution actually used for every column.
    """

    table: pd.DataFrame
    distribution: SRDDistribution
    distributions: dict
    alpha: float
    result: SRDResult | None = None

    @property
    def percentiles(self) -> dict:
        return self.distribution.percentiles(normalized=True)

    def __repr__(self) -> str:
        p = self.percentiles
        head = (f"CRRNResult(n={self.distribution.n}, kind={self.distribution.kind!r}, alpha={self.alpha}, "
                f"XX1={p['XX1']:.4f}, Med={p['Med']:.4f}, XX19={p['XX19']:.4f})")
        return head + "\n" + self.table.round(4).to_string()


def _verdict(pl: float, pu: float, alpha: float) -> str:
    if pl <= alpha:
        return "similar"
    if pu <= alpha:
        return "reversed"
    return "random"


def crrn(result, reference="mean", method: str = "auto", alpha: float = 0.05, per_column: bool = True,
         n_sim: int = 100_000, random_state=None, **srd_kwargs) -> CRRNResult:
    """Comparison of ranks with random numbers (randomization test of SRD).

    Parameters
    ----------
    result : SRDResult or array-like
        An SRD result, or a data matrix (then :func:`srdkit.srd` is called with
        ``reference`` and ``srd_kwargs``).
    method : {"auto", "exact", "enumerate", "monte-carlo", "normal"}
        How the null distribution is obtained (see :func:`srdkit.null_distribution`).
    alpha : float
        Error level of both tails (5% gives the XX1 and XX19 limits).
    per_column : bool
        Use the exact distribution of every column's own tie pattern (default).
        With ``False`` a single distribution (tie-free solution, the reference's
        tie pattern) is used for all columns, as on the classical SRD plots.

    Examples
    --------
    >>> import numpy as np
    >>> rng = np.random.default_rng(1)
    >>> y = np.arange(12.0)
    >>> X = np.column_stack([y + rng.normal(0, 1, 12), rng.normal(0, 1, 12), -y])
    >>> crrn(X, reference=y).table["verdict"].tolist()
    ['similar', 'random', 'reversed']
    """
    if not isinstance(result, SRDResult):
        result = srd(result, reference=reference, **srd_kwargs)
    if result.distance != "footrule" or result.meta.get("soft_sigma") is not None:
        per_column = False
    soft = result.meta.get("soft_sigma") is not None  # soft ranks: only the tie pattern is used
    q = result.reference_ranks
    n = result.n
    qd = q if q.ndim == 1 else q[:, 0]
    display = null_distribution(None, qd if soft else Ranks(qd), n, method=method, distance=result.distance,
                                n_sim=n_sim, random_state=random_state)
    dists, rows = {}, []
    cache: dict = {}
    for j, c in enumerate(result.columns):
        if per_column:
            xr = result.ranks[c].to_numpy()
            qj = q if q.ndim == 1 else q[:, j]
            key = (tuple(np.sort(xr)), tuple(np.sort(qj)))
            if key not in cache:
                cache[key] = null_distribution(Ranks(xr), Ranks(qj), n, method=method, n_sim=n_sim, random_state=random_state)
            d = cache[key]
        else:
            d = display
        dists[c] = d
        val = float(result.srd[c])
        pl, pu = d.cdf(val), d.sf(val)
        rows.append({"solution": c, "SRD": val, "SRD%": 100 * val / result.srd_max if result.srd_max else np.nan,
                     "p_lower": pl, "p_upper": pu, "verdict": _verdict(pl, pu, alpha)})
    table = pd.DataFrame(rows).set_index("solution").sort_values("SRD", kind="stable")
    return CRRNResult(table=table, distribution=display, distributions=dists, alpha=alpha, result=result)


# =========================================================================== cross-validation
CV_SCHEMES = ("random", "kfold", "contiguous", "loo", "bootstrap", "5x2")


@dataclass
class CVResult:
    """Cross-validated SRD values.

    ``folds`` is a DataFrame (folds x solutions) of scaled SRD values computed
    on the retained rows of every fold. For the 5x2 scheme ``complement`` holds
    the values on the complementary halves.
    """

    folds: pd.DataFrame
    scheme: str
    n_folds: int
    fold_rows: list
    complement: pd.DataFrame | None = None
    complement_rows: list | None = None
    full: pd.Series | None = None
    n: int = 0
    meta: dict = field(default_factory=dict)

    # ---------------------------------------------------------------- summaries
    def summary(self) -> pd.DataFrame:
        """Box-plot statistics of every solution, ordered by the median."""
        f = self.folds
        tab = pd.DataFrame({"min": f.min(), "XX1": f.quantile(0.05), "Q1": f.quantile(0.25), "median": f.median(),
                            "Q3": f.quantile(0.75), "XX19": f.quantile(0.95), "max": f.max(), "mean": f.mean(),
                            "std": f.std(ddof=1)})
        if self.full is not None:
            tab.insert(0, "full", self.full)
        tab.index.name = "solution"
        return tab.sort_values(["median", "mean"], kind="stable")

    @property
    def order(self) -> list[str]:
        return list(self.summary().index)

    # ---------------------------------------------------------------- tests
    def test(self, test: str = "wilcoxon", pairs: str = "consecutive", alpha: float = 0.05, correction: str | None = None,
             random_state=None) -> pd.DataFrame:
        """Paired tests between solutions.

        Parameters
        ----------
        test : {"wilcoxon", "dietterich", "alpaydin", "nadeau-bengio", "sign", "permutation"}
            ``"dietterich"`` and ``"alpaydin"`` need ``scheme="5x2"``.
        pairs : {"consecutive", "all"} or list of pairs
            ``"consecutive"`` tests the neighbours in the order of the medians (as
            the rSRD package does), ``"all"`` every pair.
        correction : {None, "holm", "bonferroni"}
            Multiple-testing correction of the p-values.
        """
        order = self.order
        if pairs == "consecutive":
            plist = list(zip(order[:-1], order[1:]))
        elif pairs == "all":
            plist = list(itertools.combinations(order, 2))
        else:
            plist = [tuple(p) for p in pairs]
        rows = []
        for a, b in plist:
            stat, p = _paired_test(self, a, b, test, random_state)
            rows.append({"A": a, "B": b, "statistic": stat, "p": p})
        df = pd.DataFrame(rows)
        if df.empty:
            return df
        if correction in ("holm", "bonferroni"):
            df["p_adj"] = _adjust(df["p"].to_numpy(), correction)
        else:
            df["p_adj"] = df["p"]
        df["significant"] = df["p_adj"] < alpha
        df["mark"] = [_stars(p) for p in df["p_adj"]]
        df.attrs["test"] = test
        return df

    def friedman(self, alpha: float = 0.05) -> dict:
        """Friedman test over the folds and the Nemenyi critical difference of the mean ranks."""
        F = self.folds.to_numpy()
        k = F.shape[1]
        if k < 3:
            raise ValueError("the Friedman test needs at least three solutions")
        stat, p = stats.friedmanchisquare(*[F[:, j] for j in range(k)])
        ranks = np.apply_along_axis(stats.rankdata, 1, F)
        mean_ranks = pd.Series(ranks.mean(axis=0), index=self.folds.columns).sort_values()
        N = F.shape[0]
        q = stats.studentized_range.ppf(1 - alpha, k, np.inf) / math.sqrt(2)
        cd = q * math.sqrt(k * (k + 1) / (6 * N))
        return {"statistic": float(stat), "p": float(p), "mean_ranks": mean_ranks, "cd": float(cd), "alpha": alpha,
                "n_folds": N}

    def groups(self, test: str = "wilcoxon", alpha: float = 0.05, correction: str | None = None) -> pd.Series:
        """Compact letter display: solutions sharing a letter are not significantly different.

        All pairs are tested; without ``correction`` (the SRD practice) the
        letters agree with the consecutive tests, with ``"holm"`` they control the
        family-wise error rate (with seven or eight folds the smallest attainable
        Wilcoxon p-value is 2/2^k, so a correction may leave no pair significant).
        """
        res = self.test(test=test, pairs="all", alpha=alpha, correction=correction)
        sig = {(r.A, r.B) for r in res.itertuples() if r.significant}
        return compact_letters(self.order, sig)

    def plot(self, ax=None, **kwargs):
        from .viz import plot_cv

        return plot_cv(self, ax=ax, **kwargs)

    def __repr__(self) -> str:
        return f"CVResult(scheme={self.scheme!r}, n_folds={self.n_folds})\n" + self.summary().round(4).to_string()


def _stars(p: float) -> str:
    if not np.isfinite(p):
        return ""
    return "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else "." if p < 0.1 else "n.s."


def _adjust(p: np.ndarray, how: str) -> np.ndarray:
    p = np.asarray(p, dtype=float)
    m = p.size
    if how == "bonferroni":
        return np.minimum(1.0, p * m)
    order = np.argsort(p)
    adj = np.empty(m)
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (m - rank) * p[i])
        adj[i] = min(1.0, run)
    return adj


def _paired_test(cv: CVResult, a: str, b: str, test: str, random_state=None) -> tuple[float, float]:
    x = cv.folds[a].to_numpy()
    y = cv.folds[b].to_numpy()
    d = x - y
    if test == "wilcoxon":
        if np.allclose(d, 0):
            return 0.0, 1.0
        r = stats.wilcoxon(x, y, zero_method="wilcox", alternative="two-sided")
        return float(r.statistic), float(r.pvalue)
    if test == "sign":
        pos, neg = int((d > 0).sum()), int((d < 0).sum())
        if pos + neg == 0:
            return 0.0, 1.0
        return float(pos - neg), float(stats.binomtest(pos, pos + neg, 0.5).pvalue)
    if test == "permutation":
        dd = d[d != 0]
        if dd.size == 0:
            return 0.0, 1.0
        obs = abs(dd.sum())
        if dd.size <= 20:
            signs = np.array(list(itertools.product([-1, 1], repeat=dd.size)))
        else:
            rng = as_rng(random_state)
            signs = rng.choice([-1, 1], size=(100_000, dd.size))
        null = np.abs(signs @ dd)
        return float(dd.sum()), float(np.mean(null >= obs - 1e-12))
    if test in ("nadeau-bengio", "nadeau_bengio", "corrected-t"):
        J = d.size
        n_test = cv.meta.get("n_left_out", 1)
        n_train = cv.meta.get("n_kept", max(cv.n - n_test, 1))
        s2 = d.var(ddof=1)
        if s2 <= 0:
            return 0.0, 1.0
        t = d.mean() / math.sqrt((1.0 / J + n_test / n_train) * s2)
        return float(t), float(2 * stats.t.sf(abs(t), J - 1))
    if test in ("dietterich", "alpaydin"):
        if cv.complement is None:
            raise ValueError(f"the {test} test needs scheme='5x2'")
        dc = cv.complement[a].to_numpy() - cv.complement[b].to_numpy()
        mean_i = (d + dc) / 2
        s2 = (d - mean_i) ** 2 + (dc - mean_i) ** 2
        k = d.size
        if s2.sum() <= 0:
            return 0.0, 1.0
        if test == "dietterich":
            t = d[0] / math.sqrt(s2.mean())
            return float(t), float(2 * stats.t.sf(abs(t), k))
        f = (d ** 2 + dc ** 2).sum() / (2 * s2.sum())
        return float(f), float(stats.f.sf(f, 2 * k, k))
    raise ValueError(f"unknown test {test!r}")


def compact_letters(order: list, significant_pairs: set) -> pd.Series:
    """Compact letter display by the insert-and-absorb algorithm (Piepho, 2004)."""
    groups = [set(order)]
    for a, b in significant_pairs:
        new = []
        for g in groups:
            if a in g and b in g:
                new += [g - {a}, g - {b}]
            else:
                new.append(g)
        groups = [g for g in new if not any(g < h for h in new)]
        uniq = []
        for g in groups:
            if g not in uniq:
                uniq.append(g)
        groups = uniq
    pos = {s: i for i, s in enumerate(order)}
    groups.sort(key=lambda g: min(pos[s] for s in g))
    letters = "abcdefghijklmnopqrstuvwxyz"
    out = {s: "".join(letters[k % 26] for k, g in enumerate(groups) if s in g) for s in order}
    return pd.Series(out, name="group")


def _fold_reference(reference, df_sub, rows):
    if isinstance(reference, str) or callable(reference):
        return reference
    ref = np.asarray(reference, dtype=float)
    return ref[rows] if ref.ndim == 1 else ref[rows, :]


def cross_validate(X, reference="mean", scheme: str = "random", n_folds: int = 7, n_repeats: int = 1, ties: str = "average",
                   random_state=None, reference_kwargs: dict | None = None, measure="srd", **srd_kwargs) -> CVResult:
    r"""Cross-validated SRD values.

    Parameters
    ----------
    X : array-like or DataFrame
        The input matrix.
    reference : str, callable or array-like
        Reference specification; an aggregated reference is recomputed on the
        retained rows of every fold, an external one is subset.
    scheme : {"random", "kfold", "contiguous", "loo", "bootstrap", "5x2"}
        ``"random"``: every fold leaves out :math:`\lceil n/k\rceil` randomly chosen
        rows (repeated Monte Carlo resampling; the folds may overlap, as in the
        rSRD package). ``"kfold"``: a random partition into ``n_folds`` groups, each
        left out once. ``"contiguous"``: the same with contiguous blocks in the
        given row order (stratified when the rows are sorted). ``"loo"``:
        leave-one-out. ``"bootstrap"``: ``n_folds`` bootstrap samples of the rows.
        ``"5x2"``: ``n_folds`` random halvings (5 in the original tests); the SRD
        values of the complementary halves are kept for the Dietterich and Alpaydin
        tests.
    n_folds : int
        Number of folds (7 or 8 are the usual choices for SRD).
    n_repeats : int
        Repetitions of ``"kfold"``/``"contiguous"``/``"random"`` with new random splits.
    measure : {"srd", "dne", "dnm"} or float or callable
        The cross-validated measure: SRD (default), the value-based DnE or DnM of
        Héberger (2026) (a float gives the general :math:`L_p` version), or a
        callable ``f(sub, reference) -> Series`` of normalized values.

    Returns
    -------
    CVResult
    """
    df = as_frame(X)
    n = df.shape[0]
    rng = as_rng(random_state)
    rk = reference_kwargs or {}
    folds_rows: list[np.ndarray] = []
    comp_rows: list[np.ndarray] = []
    left_out = 0
    if scheme == "random":
        k = int(n_folds)
        left_out = math.ceil(n / k)
        for _ in range(n_repeats):
            for _ in range(k):
                out = rng.choice(n, size=left_out, replace=False)
                folds_rows.append(np.setdiff1d(np.arange(n), out))
    elif scheme in ("kfold", "contiguous"):
        k = min(int(n_folds), n)
        for _ in range(n_repeats):
            idx = np.arange(n) if scheme == "contiguous" else rng.permutation(n)
            parts = np.array_split(idx, k)
            left_out = max(len(p) for p in parts)
            for p in parts:
                folds_rows.append(np.setdiff1d(np.arange(n), p))
    elif scheme == "loo":
        left_out = 1
        for i in range(n):
            folds_rows.append(np.delete(np.arange(n), i))
    elif scheme == "bootstrap":
        for _ in range(int(n_folds)):
            folds_rows.append(np.sort(rng.integers(0, n, size=n)))
        left_out = int(round(n * math.exp(-1)))
    elif scheme == "5x2":
        for _ in range(int(n_folds)):
            perm = rng.permutation(n)
            half = n // 2
            folds_rows.append(np.sort(perm[:half]))
            comp_rows.append(np.sort(perm[half:]))
        left_out = n - n // 2
    else:
        raise ValueError(f"scheme must be one of {CV_SCHEMES}")

    p_value = {"dne": 2.0, "dnm": 1.0}.get(measure, measure) if not callable(measure) else None
    if not callable(measure) and measure != "srd" and not isinstance(p_value, (int, float)):
        raise ValueError("measure must be 'srd', 'dne', 'dnm', a number p or a callable")

    def evaluate(sub, ref):
        if callable(measure):
            return pd.Series(measure(sub, ref), index=sub.columns, dtype=float)
        if measure == "srd":
            return srd(sub, reference=ref, ties=ties, **rk, **srd_kwargs).normalized
        from .value import value_srd

        return value_srd(sub, reference=ref, p=float(p_value), **rk).normalized

    def run(rows):
        sub = df.iloc[rows]
        return evaluate(sub, _fold_reference(reference, sub, rows))

    vals = [run(r) for r in folds_rows]
    folds = pd.DataFrame(vals, columns=df.columns)
    folds.index = [f"fold{i + 1}" for i in range(len(vals))]
    comp = None
    if comp_rows:
        comp = pd.DataFrame([run(r) for r in comp_rows], columns=df.columns)
        comp.index = [f"fold{i + 1}c" for i in range(len(comp_rows))]
    full = evaluate(df, reference)
    return CVResult(folds=folds, scheme=scheme, n_folds=len(folds_rows), fold_rows=folds_rows, complement=comp,
                    complement_rows=comp_rows or None, full=full, n=n,
                    meta={"n_left_out": left_out, "n_kept": n - left_out if scheme != "bootstrap" else n,
                          "measure": measure if not callable(measure) else getattr(measure, "__name__", "custom")})


# =========================================================================== bootstrap and helpers
def bootstrap_srd(X, reference="mean", n_boot: int = 1000, alpha: float = 0.05, ties: str = "average", random_state=None,
                  **srd_kwargs) -> pd.DataFrame:
    """Percentile bootstrap confidence intervals of the scaled SRD values (rows resampled)."""
    df = as_frame(X)
    n = df.shape[0]
    rng = as_rng(random_state)
    vals = []
    for _ in range(n_boot):
        rows = rng.integers(0, n, size=n)
        sub = df.iloc[rows]
        vals.append(srd(sub, reference=_fold_reference(reference, sub, rows), ties=ties, **srd_kwargs).normalized)
    B = pd.DataFrame(vals, columns=df.columns)
    full = srd(df, reference=reference, ties=ties, **srd_kwargs).normalized
    out = pd.DataFrame({"SRD_norm": full, "lower": B.quantile(alpha / 2), "upper": B.quantile(1 - alpha / 2),
                        "std": B.std(ddof=1)})
    out.index.name = "solution"
    return out.sort_values("SRD_norm", kind="stable")


def classify(srd_norm, n: int, alpha: float = 0.05) -> list[str]:
    """Verdicts (similar/random/reversed) of scaled SRD values for ``n`` objects without ties."""
    d = null_distribution(n=n)
    out = []
    for s in np.atleast_1d(srd_norm):
        val = s * srd_max(n)
        out.append(_verdict(d.cdf(val), d.sf(val), alpha))
    return out


def percentile_table(n_values=range(3, 41)) -> pd.DataFrame:
    """Exact 5%, 25%, 50%, 75% and 95% points (scaled SRD) without ties for a range of ``n``.

    This replaces the printed tables of the random-number distributions. The
    distribution is discrete: besides the midpoint estimates (columns ``XX1``,
    ``Q1``, ``Med``, ``Q3``, ``XX19``, see :meth:`SRDDistribution.percentiles`)
    the table gives the attainable values that bracket the 5% and 95% points
    (``XX1_out``/``XX1_in`` and ``XX19_in``/``XX19_out``, see
    :meth:`SRDDistribution.brackets`), the lattice step ``2/floor(n^2/2)`` and
    the scaled mean and standard deviation.
    """
    rows = []
    for n in n_values:
        d = null_distribution(n=int(n))
        p = d.percentiles(normalized=True)
        br = d.brackets(0.05, normalized=True)
        rows.append({"n": int(n), "step": 2.0 / d.scale if d.scale > 0 else np.nan, **p,
                     "XX1_out": br["lower"][0], "XX1_in": br["lower"][1],
                     "XX19_in": br["upper"][0], "XX19_out": br["upper"][1],
                     "mean": d.mean / d.scale, "std": d.std / d.scale})
    return pd.DataFrame(rows).set_index("n")


__all__ = ["CRRNResult", "crrn", "CVResult", "cross_validate", "bootstrap_srd", "compact_letters", "classify",
           "percentile_table", "PERCENTILES", "VERDICTS"]
