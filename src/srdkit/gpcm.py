r"""Pair-correlation method (PCM) and its generalization (GPCM).

PCM (Rajkó and Héberger, 2001) decides which of two predictors :math:`x_1`,
:math:`x_2` is more closely related to a response :math:`y` without assuming a
model. For every pair of objects with :math:`y_i\ne y_j` the change of each
predictor either agrees with the change of :math:`y` (+) or disagrees (−); the
four outcomes are counted in a :math:`2\times2` table,

=====  ==================  ==================
       :math:`x_2` agrees  :math:`x_2` disagrees
=====  ==================  ==================
x1 +   A                   B
x1 −   C                   D
=====  ==================  ==================

and :math:`x_1` is superior when :math:`B` exceeds :math:`C` significantly. The
generalization (GPCM; Héberger and Rajkó, 2002) compares all predictors pairwise;
each comparison yields a winner, a loser or no decision, and the predictors are
ranked by (i) the number of wins, (ii) wins minus losses or (iii) probability-
weighted wins minus losses. With the gold standard as :math:`y`, GPCM is an
MCDM tool parallel to SRD (Andrić et al., 2015; Héberger, 2026).

Decisions use the conditional exact test of :math:`B` against :math:`B+C` (the
exact McNemar test, default; ``"ce"``), Fisher's exact test of the whole table,
or Williams' :math:`t` test of two dependent correlations with :math:`y`
(Williams, 1959, in the form given by Steiger, 1980),

.. math::

   t = (r_{1y}-r_{2y})\sqrt{\frac{(n-1)(1+r_{12})}
       {2\frac{n-1}{n-3}\lvert\mathbf R\rvert+\bar r^{2}(1-r_{12})^{3}}},
   \qquad \nu=n-3,

with :math:`\lvert\mathbf R\rvert=1-r_{1y}^2-r_{2y}^2-r_{12}^2+2r_{1y}r_{2y}r_{12}`
and :math:`\bar r=(r_{1y}+r_{2y})/2`. The probability-weighted rankings with the
two tests are the CEpW and WtpW orderings used by Héberger (2026) in the
consensus framework of :mod:`srdkit.framework`. Pairs tied in a predictor are
not counted in the contingency table.
"""

from __future__ import annotations

import itertools

import numpy as np
import pandas as pd
from scipy import stats

from ._utils import as_frame


def pcm_table(x1, x2, y) -> dict:
    """The PCM contingency counts A, B, C, D of two predictors against ``y``."""
    x1, x2, y = (np.asarray(v, float) for v in (x1, x2, y))
    iu = np.triu_indices(y.size, 1)
    dy = (y[:, None] - y[None, :])[iu]
    s1 = np.sign((x1[:, None] - x1[None, :])[iu] * dy)
    s2 = np.sign((x2[:, None] - x2[None, :])[iu] * dy)
    ok = (dy != 0) & (s1 != 0) & (s2 != 0)
    s1, s2 = s1[ok], s2[ok]
    return {"A": int(np.sum((s1 > 0) & (s2 > 0))), "B": int(np.sum((s1 > 0) & (s2 < 0))),
            "C": int(np.sum((s1 < 0) & (s2 > 0))), "D": int(np.sum((s1 < 0) & (s2 < 0)))}


def williams_t(x1, x2, y) -> dict:
    """Williams' t test of :math:`r(x_1,y)=r(x_2,y)` for dependent correlations (Steiger, 1980, Eq. 7).

    >>> r = williams_t([1, 2, 3, 4, 5, 6], [1, 3, 2, 4, 6, 5], [1, 2, 3, 4, 5, 6])
    >>> round(r["r1y"], 3), round(r["r2y"], 3), r["df"]
    (1.0, 0.886, 3)
    """
    x1, x2, y = (np.asarray(v, float) for v in (x1, x2, y))
    n = y.size
    if n < 4:
        raise ValueError("Williams' test needs at least four objects")
    r1, r2, r12 = (float(np.corrcoef(a, b)[0, 1]) for a, b in ((x1, y), (x2, y), (x1, x2)))
    detR = 1 - r1 ** 2 - r2 ** 2 - r12 ** 2 + 2 * r1 * r2 * r12
    rbar = (r1 + r2) / 2
    den = 2 * (n - 1) / (n - 3) * detR + rbar ** 2 * (1 - r12) ** 3
    t = (r1 - r2) * np.sqrt((n - 1) * (1 + r12) / den) if den > 0 else (np.inf * np.sign(r1 - r2) if r1 != r2 else 0.0)
    p = 2 * stats.t.sf(abs(t), n - 3) if np.isfinite(t) else 0.0
    return {"r1y": r1, "r2y": r2, "r12": r12, "t": float(t), "df": n - 3, "p": float(p)}


def pcm_test(x1, x2, y, test: str = "mcnemar") -> dict:
    """PCM decision between two predictors.

    Returns the counts, the two-sided p-value and the winner (``"x1"``, ``"x2"`` or
    ``None``). ``test``: ``"mcnemar"``/``"ce"`` (conditional exact binomial test of
    B vs C), ``"fisher"`` (Fisher's exact test of the table) or ``"williams"``
    (Williams' t test of the two correlations with ``y``).
    """
    t = pcm_table(x1, x2, y)
    B, C = t["B"], t["C"]
    if test in ("mcnemar", "ce", "conditional"):
        p = stats.binomtest(B, B + C, 0.5).pvalue if B + C > 0 else 1.0
        winner = "x1" if B > C else "x2" if C > B else None
    elif test == "fisher":
        p = stats.fisher_exact([[t["A"], t["B"]], [t["C"], t["D"]]])[1]
        winner = "x1" if B > C else "x2" if C > B else None
    elif test in ("williams", "wt"):
        w = williams_t(x1, x2, y)
        p = w["p"]
        winner = "x1" if w["r1y"] > w["r2y"] else "x2" if w["r2y"] > w["r1y"] else None
        t = {**t, "r1y": w["r1y"], "r2y": w["r2y"], "t": w["t"]}
    else:
        raise ValueError("test must be 'mcnemar' ('ce'), 'fisher' or 'williams'")
    return {**t, "p": float(p), "winner": winner}


def gpcm(X, y, test: str = "mcnemar", alpha: float = 0.05) -> dict:
    """Generalized pair-correlation method: pairwise decisions and three rankings.

    Returns a dict with ``decisions`` (one row per pair), ``wins`` and ``losses``
    matrices and the ``ranking`` table (wins, wins-losses, probability-weighted
    wins-losses, rank by the latter, 1 = best).
    """
    df = as_frame(X)
    y = np.asarray(y, float)
    cols = list(df.columns)
    rows = []
    W = pd.DataFrame(0, index=cols, columns=cols)
    pw = {c: 0.0 for c in cols}
    for a, b in itertools.combinations(cols, 2):
        r = pcm_test(df[a], df[b], y, test=test)
        win = None
        if r["p"] < alpha and r["winner"] is not None:
            win = a if r["winner"] == "x1" else b
            lose = b if win == a else a
            W.loc[win, lose] = 1
            pw[win] += 1 - r["p"]
            pw[lose] -= 1 - r["p"]
        rows.append({"A_var": a, "B_var": b, **{k: r[k] for k in "ABCD"}, "p": r["p"], "winner": win})
    wins = W.sum(axis=1)
    losses = W.sum(axis=0)
    tab = pd.DataFrame({"wins": wins, "wins-losses": wins - losses, "pW": pd.Series(pw)})
    tab["rank"] = tab["pW"].rank(ascending=False, method="min").astype(int)
    return {"decisions": pd.DataFrame(rows), "wins": W, "ranking": tab.sort_values(["pW", "wins"], ascending=False)}
