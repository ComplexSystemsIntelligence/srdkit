r"""SRD combined with analysis of variance (SRD-ANOVA).

Cross-validation turns every SRD value into a sample; analysis of variance then
decomposes the variation of the SRD values into the effects of the factors of a
study design: the solutions themselves, the cross-validation variant and the
number of folds (Héberger and Kollár-Hunek, 2019), or the levels of a multi-level
comparison such as modelling method × performance metric × data split (Rácz,
Bajusz and Héberger, 2015, 2019) or evaluation method × tissue × preprocessing.

:func:`anova` fits a factorial linear model with sum-to-zero (effect) coding and
returns the type II table (sums of squares of each term adjusted for all terms
not containing it; for balanced designs identical to the classical table).
:func:`posthoc` provides Tukey's HSD, Bonferroni- or Scheffé-adjusted pairwise
comparisons of one factor, :func:`levene` the homogeneity test, and
:func:`srd_long` / :func:`multilevel_cv` build the long table from
cross-validation results.
"""

from __future__ import annotations

import itertools

import numpy as np
import pandas as pd
from scipy import stats


def _effect_coding(col: pd.Series) -> np.ndarray:
    levels = list(pd.unique(col))
    k = len(levels)
    M = np.zeros((len(col), k - 1))
    idx = col.map({lv: i for i, lv in enumerate(levels)}).to_numpy()
    for j in range(k - 1):
        M[idx == j, j] = 1.0
    M[idx == k - 1, :] = -1.0
    return M


def _design(df: pd.DataFrame, terms: list[tuple]) -> dict:
    blocks = {}
    base = {f: _effect_coding(df[f].astype(str)) for f in {f for t in terms for f in t}}
    for t in terms:
        mats = [base[f] for f in t]
        M = mats[0]
        for B in mats[1:]:
            M = np.einsum("ni,nj->nij", M, B).reshape(len(df), -1)
        blocks[t] = M
    return blocks


def _rss(y, blocks: list) -> tuple[float, int]:
    X = np.column_stack([np.ones(len(y))] + blocks) if blocks else np.ones((len(y), 1))
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ beta
    return float(r @ r), int(np.linalg.matrix_rank(X))


def anova(data: pd.DataFrame, response: str = "srd", factors=None, interactions: int | None = None) -> pd.DataFrame:
    """Factorial ANOVA (type II sums of squares).

    Parameters
    ----------
    data : DataFrame
        Long table, one row per observation.
    response : str
        Response column (normalized SRD values).
    factors : list of str
        Factor columns; all object/categorical columns except the response by default.
    interactions : int, optional
        Highest order of interactions (all by default).

    Returns
    -------
    DataFrame with ``df``, ``SS``, ``MS``, ``F``, ``p`` and ``eta2_partial`` per term.
    """
    df = data.copy()
    if factors is None:
        factors = [c for c in df.columns if c != response and not np.issubdtype(df[c].dtype, np.number)]
    factors = list(factors)
    order = len(factors) if interactions is None else int(interactions)
    terms = [t for k in range(1, order + 1) for t in itertools.combinations(factors, k)]
    y = df[response].to_numpy(float)
    blocks = _design(df, terms)
    rss_full, rank_full = _rss(y, list(blocks.values()))
    df_res = len(y) - rank_full
    rows = []
    for t in terms:
        others = [blocks[s] for s in terms if not set(t) <= set(s)]
        with_t = others + [blocks[t]]
        rss_without, r0 = _rss(y, others)
        rss_with, r1 = _rss(y, with_t)
        ss = rss_without - rss_with
        dft = r1 - r0
        ms = ss / dft if dft > 0 else np.nan
        mse = rss_full / df_res if df_res > 0 else np.nan
        F = ms / mse if mse and mse > 0 else np.nan
        p = stats.f.sf(F, dft, df_res) if np.isfinite(F) else np.nan
        rows.append({"term": ":".join(t), "df": dft, "SS": ss, "MS": ms, "F": F, "p": p,
                     "eta2_partial": ss / (ss + rss_full) if ss + rss_full > 0 else np.nan})
    rows.append({"term": "Residual", "df": df_res, "SS": rss_full, "MS": rss_full / df_res if df_res > 0 else np.nan,
                 "F": np.nan, "p": np.nan, "eta2_partial": np.nan})
    return pd.DataFrame(rows).set_index("term")


def posthoc(data: pd.DataFrame, factor: str, response: str = "srd", method: str = "tukey") -> pd.DataFrame:
    """Pairwise comparisons of the levels of one factor: ``"tukey"`` (HSD), ``"bonferroni"`` or ``"scheffe"``."""
    groups = {lv: g[response].to_numpy(float) for lv, g in data.groupby(factor, sort=False)}
    names = list(groups)
    rows = []
    if method == "tukey":
        res = stats.tukey_hsd(*groups.values())
        for i, j in itertools.combinations(range(len(names)), 2):
            rows.append({"A": names[i], "B": names[j], "diff": groups[names[i]].mean() - groups[names[j]].mean(),
                         "p": float(res.pvalue[i, j])})
    else:
        k = len(names)
        N = sum(len(g) for g in groups.values())
        mse = sum(((g - g.mean()) ** 2).sum() for g in groups.values()) / (N - k)
        m = k * (k - 1) / 2
        for i, j in itertools.combinations(range(k), 2):
            a, b = groups[names[i]], groups[names[j]]
            diff = a.mean() - b.mean()
            se = np.sqrt(mse * (1 / len(a) + 1 / len(b)))
            if method == "bonferroni":
                t = diff / se
                p = min(1.0, 2 * stats.t.sf(abs(t), N - k) * m)
            elif method == "scheffe":
                F = diff ** 2 / (se ** 2 * (k - 1))
                p = float(stats.f.sf(F, k - 1, N - k))
            else:
                raise ValueError("method must be 'tukey', 'bonferroni' or 'scheffe'")
            rows.append({"A": names[i], "B": names[j], "diff": diff, "p": float(p)})
    out = pd.DataFrame(rows)
    out["significant"] = out["p"] < 0.05
    return out


def levene(data: pd.DataFrame, factor: str, response: str = "srd") -> tuple[float, float]:
    """Levene's test (median-centred, Brown-Forsythe) of equal variances across the levels of ``factor``."""
    groups = [g[response].to_numpy(float) for _, g in data.groupby(factor, sort=False)]
    r = stats.levene(*groups, center="median")
    return float(r.statistic), float(r.pvalue)


def srd_long(cv_results: dict, factor_names=None) -> pd.DataFrame:
    """Long table from cross-validation results.

    ``cv_results`` maps a key (a string or a tuple of factor levels, e.g.
    ``("random", 7)``) to a :class:`srdkit.validation.CVResult`. The solution names
    become the factor ``solution``; with tuple keys ``factor_names`` names their
    elements.
    """
    frames = []
    for key, cv in cv_results.items():
        f = cv.folds.reset_index(names="fold").melt(id_vars="fold", var_name="solution", value_name="srd")
        keys = key if isinstance(key, tuple) else (key,)
        names = factor_names or [f"F{i + 1}" for i in range(len(keys))]
        for nm, kv in zip(names, keys):
            f[nm] = str(kv)
        frames.append(f)
    return pd.concat(frames, ignore_index=True)


def multilevel_cv(X, reference="mean", schemes=("random", "contiguous"), folds=(5, 7, 10), random_state=0, **kwargs) -> pd.DataFrame:
    """The design of Héberger and Kollár-Hunek (2019): CV variant x number of folds x solution, as a long table."""
    from .validation import cross_validate

    res = {}
    for s in schemes:
        for k in folds:
            res[(s, k)] = cross_validate(X, reference=reference, scheme=s, n_folds=k, random_state=random_state, **kwargs)
    return srd_long(res, factor_names=["cv_variant", "n_folds"])


def split_factors(data: pd.DataFrame, column: str = "solution", sep: str = "|", names=None) -> pd.DataFrame:
    """Split composite solution names (``"PLS|RMSE"``) into separate factor columns for a multi-level ANOVA."""
    parts = data[column].astype(str).str.split(sep, expand=True)
    names = names or [f"level{i + 1}" for i in range(parts.shape[1])]
    out = data.copy()
    for i, nm in enumerate(names):
        out[nm] = parts[i]
    return out


__all__ = ["anova", "posthoc", "levene", "srd_long", "multilevel_cv", "split_factors"]
