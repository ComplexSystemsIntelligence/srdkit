r"""Classical multicriteria decision making (MCDM) scores.

SRD is often used to compare the rankings produced by different MCDM methods
and to find their consensus: Lourenço and Lebensztajn (2018) applied it to eight
methods in post-Pareto analysis, and Héberger and co-workers showed that SRD with
the row-average reference agrees with the consensus of desirability, quality
loss, weighted Tchebycheff, MOORA and other methods. This module provides compact
implementations so that such comparisons run inside the package:
:func:`mcda_scores` returns an (alternatives x methods) table of scores in which
larger is always better; it can be passed directly to :func:`srdkit.srd`.

All methods take ``directions`` (``"max"``/``"min"`` per criterion) and
``weights`` (equal by default).
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from ._utils import as_frame
from .ranking import rank_vector


def _prep(X, weights, directions):
    df = as_frame(X)
    A = df.to_numpy(float)
    m = A.shape[1]
    w = np.full(m, 1.0 / m) if weights is None else np.asarray(weights, float) / np.sum(weights)
    if directions is None:
        benefit = np.ones(m, bool)
    elif isinstance(directions, dict):
        benefit = np.array([str(directions.get(c, "max")).lower() != "min" for c in df.columns])
    else:
        benefit = np.array([str(d).lower() != "min" for d in directions])
    return df, A, w, benefit


def _minmax_benefit(A, benefit):
    lo, hi = A.min(axis=0), A.max(axis=0)
    rng = np.where(hi > lo, hi - lo, 1.0)
    N = (A - lo) / rng
    N[:, ~benefit] = 1 - N[:, ~benefit]
    return N


def saw(X, weights=None, directions=None) -> pd.Series:
    """Simple additive weighting on min-max normalized criteria."""
    df, A, w, b = _prep(X, weights, directions)
    return pd.Series(_minmax_benefit(A, b) @ w, index=df.index, name="SAW")


def wpm(X, weights=None, directions=None) -> pd.Series:
    """Weighted product model (positive data): product of ``(x/max)^w`` (benefit) and ``(min/x)^w`` (cost)."""
    df, A, w, b = _prep(X, weights, directions)
    if (A <= 0).any():
        raise ValueError("WPM needs positive data")
    R = np.where(b, A / A.max(axis=0), A.min(axis=0) / A)
    return pd.Series(np.exp(np.log(R) @ w), index=df.index, name="WPM")


def topsis(X, weights=None, directions=None) -> pd.Series:
    """TOPSIS closeness coefficient (vector normalization, Euclidean distances)."""
    df, A, w, b = _prep(X, weights, directions)
    nrm = np.sqrt((A ** 2).sum(axis=0))
    V = A / np.where(nrm > 0, nrm, 1.0) * w
    ideal = np.where(b, V.max(axis=0), V.min(axis=0))
    anti = np.where(b, V.min(axis=0), V.max(axis=0))
    dp = np.sqrt(((V - ideal) ** 2).sum(axis=1))
    dm = np.sqrt(((V - anti) ** 2).sum(axis=1))
    return pd.Series(dm / np.where(dp + dm > 0, dp + dm, 1.0), index=df.index, name="TOPSIS")


def vikor(X, weights=None, directions=None, v: float = 0.5) -> pd.Series:
    """VIKOR; the score is ``-Q`` (larger is better)."""
    df, A, w, b = _prep(X, weights, directions)
    best = np.where(b, A.max(axis=0), A.min(axis=0))
    worst = np.where(b, A.min(axis=0), A.max(axis=0))
    rng = np.where(best != worst, best - worst, 1.0)
    D = w * (best - A) / rng
    S, R = D.sum(axis=1), D.max(axis=1)
    sr = S.max() - S.min() or 1.0
    rr = R.max() - R.min() or 1.0
    Q = v * (S - S.min()) / sr + (1 - v) * (R - R.min()) / rr
    return pd.Series(-Q, index=df.index, name="VIKOR")


def moora(X, weights=None, directions=None) -> pd.Series:
    """MOORA ratio system: weighted vector-normalized benefits minus costs."""
    df, A, w, b = _prep(X, weights, directions)
    nrm = np.sqrt((A ** 2).sum(axis=0))
    N = A / np.where(nrm > 0, nrm, 1.0) * w
    return pd.Series(N[:, b].sum(axis=1) - N[:, ~b].sum(axis=1), index=df.index, name="MOORA")


def tchebycheff(X, weights=None, directions=None) -> pd.Series:
    """Weighted Tchebycheff distance to the ideal point on normalized criteria (score = -distance)."""
    df, A, w, b = _prep(X, weights, directions)
    N = _minmax_benefit(A, b)
    return pd.Series(-np.max(w * (1 - N), axis=1), index=df.index, name="Tchebycheff")


def desirability_index(X, weights=None, directions=None, eps: float = 1e-3) -> pd.Series:
    """Weighted geometric mean of linear (Derringer, s = 1) desirabilities."""
    df, A, w, b = _prep(X, weights, directions)
    N = np.clip(_minmax_benefit(A, b), eps, 1)
    return pd.Series(np.exp(np.log(N) @ w), index=df.index, name="Desirability")


def quality_loss(X, weights=None, directions=None) -> pd.Series:
    """Taguchi-type quadratic quality loss from the ideal (score = -loss)."""
    df, A, w, b = _prep(X, weights, directions)
    N = _minmax_benefit(A, b)
    return pd.Series(-((1 - N) ** 2) @ w, index=df.index, name="QualityLoss")


def borda(X, weights=None, directions=None) -> pd.Series:
    """Weighted Borda count: weighted sum of the criterion ranks (larger = better)."""
    df, A, w, b = _prep(X, weights, directions)
    R = np.column_stack([rank_vector(A[:, k] if b[k] else -A[:, k]) for k in range(A.shape[1])])
    return pd.Series(R @ w, index=df.index, name="Borda")


def copeland(X, weights=None, directions=None) -> pd.Series:
    """Copeland score: weighted pairwise majority wins minus losses."""
    df, A, w, b = _prep(X, weights, directions)
    G = np.where(b, A, -A)
    D = np.sign(G[:, None, :] - G[None, :, :]) @ w
    return pd.Series(np.sign(D).sum(axis=1), index=df.index, name="Copeland")


def promethee_ii(X, weights=None, directions=None, functions="usual", params=None) -> pd.Series:
    """Promethee II net flow (see :mod:`srdkit.promethee`)."""
    from .promethee import promethee

    return promethee(X, weights, functions, params, directions).phi.rename("PrometheeII")


METHODS = {"SAW": saw, "WPM": wpm, "TOPSIS": topsis, "VIKOR": vikor, "MOORA": moora, "Tchebycheff": tchebycheff,
           "Desirability": desirability_index, "QualityLoss": quality_loss, "Borda": borda, "Copeland": copeland,
           "PrometheeII": promethee_ii}


def objective_weights(X, method: str = "entropy", directions=None) -> pd.Series:
    r"""Classical "objective" criterion weights of a decision matrix (rows = alternatives).

    ``"equal"``; ``"entropy"`` (Shannon entropy of the column shares of the
    min-max normalized values, :math:`w_j\propto 1-E_j`; Hwang and Yoon, 1981);
    ``"std"`` (standard deviation of the normalized values); ``"critic"``
    (:math:`w_j\propto\sigma_j\sum_k(1-r_{jk})`; Diakoulaki, Mavrotas and
    Papayannakis, 1995). Different schemes give different weights and often
    different rankings --- the reason why Héberger (2026) regards the choice among
    them as subjective, and why SRD-based weights taken from the data are offered
    in :mod:`srdkit.weights`.

    >>> objective_weights([[1, 10], [2, 10], [3, 11]], "std").round(3).tolist()
    [0.464, 0.536]
    """
    df, A, _, benefit = _prep(X, None, directions)
    N = _minmax_benefit(A, benefit)
    m = A.shape[1]
    if method == "equal":
        w = np.ones(m)
    elif method == "entropy":
        P = (N + 1e-12) / (N + 1e-12).sum(axis=0)
        E = -(P * np.log(P)).sum(axis=0) / np.log(A.shape[0])
        w = 1 - E
    elif method == "std":
        w = N.std(axis=0, ddof=0)
    elif method == "critic":
        sd = N.std(axis=0, ddof=0)
        C = np.corrcoef(N, rowvar=False) if m > 1 else np.ones((1, 1))
        C = np.nan_to_num(C, nan=0.0)
        w = sd * (1 - C).sum(axis=0)
    else:
        raise ValueError("method must be 'equal', 'entropy', 'std' or 'critic'")
    w = np.clip(w, 0, None)
    w = w / w.sum() if w.sum() > 0 else np.ones(m) / m
    return pd.Series(w, index=df.columns, name=method)


def mcda_scores(X, weights=None, directions=None, methods=None) -> pd.DataFrame:
    """Scores of several MCDM methods (columns), larger is better for every method.

    ``methods`` is a list of names from :data:`METHODS` (all applicable methods by
    default; WPM is skipped for non-positive data).
    """
    df = as_frame(X)
    names = list(METHODS) if methods is None else list(methods)
    out = {}
    for name in names:
        if name == "WPM" and methods is None and (df.to_numpy() <= 0).any():
            continue
        out[name] = METHODS[name](df, weights, directions)
    return pd.DataFrame(out, index=df.index)


def mcda_ranks(X, weights=None, directions=None, methods=None) -> pd.DataFrame:
    """Ranks (1 = best) of the alternatives by several MCDM methods."""
    S = mcda_scores(X, weights, directions, methods)
    return S.apply(lambda s: pd.Series(rank_vector(-s.to_numpy()), index=s.index))
