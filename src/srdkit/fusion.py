r"""SRD as a data-fusion tool: model-merit fusion, consensus outlier detection, one-class decisions.

Model selection by fusing merits
--------------------------------
Kalivas, Héberger and Andries (2015) select the tuning parameter of a
calibration model (PLS latent variables, ridge parameter) by SRD without any
weighting of the merits. The rows of the matrix are model merits (RMSEC, RMSECV,
:math:`R^2`, the norm of the regression vector, jaggedness, or split-wise values of
a merit), the columns the candidate models; every row is scaled (to unit length
by default), the target of each row is its best value (row minimum for errors,
maximum for :math:`R^2`-type merits) and the model with the smallest SRD is
selected. Models whose cross-validated SRD values do not differ significantly form
an equivalent set. :func:`merit_fusion` implements the procedure.

Consensus outlier detection
---------------------------
Brownfield and Kalivas (2017) evaluate many outlier measures (Hotelling's
:math:`T^2`, Q-residuals, studentized residuals, ...) across windows of tuning
parameters with SRD. :func:`consensus_outliers` ranks the samples by every
measure and scores each sample by the sum of its rank differences from the most
outlying rank (its SRD against the row-maximum profile); a null
distribution that accounts for the correlation of the measures decides which
samples are consistently outlying; optionally the analysis is repeated without
them (a masking check).

One-class classification
------------------------
Lemos and Kalivas (2020) combine SRD with a receiver operating characteristic
(ROC) curve to set the decision threshold of one-class classification;
:func:`srd_roc` computes the curve, its area and the threshold maximizing
Youden's index from SRD values of target and non-target samples.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from ._utils import as_frame
from .core import srd


def _scale_rows(M: pd.DataFrame, scaling: str) -> pd.DataFrame:
    A = M.to_numpy(float)
    if scaling == "unit":
        nrm = np.sqrt((A ** 2).sum(axis=1, keepdims=True))
        A = A / np.where(nrm > 0, nrm, 1.0)
    elif scaling == "range":
        lo, hi = A.min(axis=1, keepdims=True), A.max(axis=1, keepdims=True)
        A = (A - lo) / np.where(hi > lo, hi - lo, 1.0)
    elif scaling == "auto":
        mu, sd = A.mean(axis=1, keepdims=True), A.std(axis=1, ddof=1, keepdims=True)
        A = (A - mu) / np.where(sd > 0, sd, 1.0)
    elif scaling in (None, "none"):
        pass
    else:
        raise ValueError("scaling must be 'unit', 'range', 'auto' or None")
    return pd.DataFrame(A, index=M.index, columns=M.columns)


def merit_fusion(merits, directions=None, scaling: str = "unit", cv: bool = True, n_folds: int = 7, alpha: float = 0.05,
                 random_state=0) -> dict:
    """Select a model (or a set of equivalent models) by SRD fusion of model merits.

    Parameters
    ----------
    merits : DataFrame
        Rows = merits (or merit blocks, e.g. split-wise RMSECV values), columns =
        candidate models (tuning parameter values).
    directions : dict or list
        ``"min"`` (default; errors, norms, roughness) or ``"max"`` (R^2-type) per row.
    scaling : {"unit", "range", "auto", None}
        Row scaling (unit length in the original paper).
    cv : bool
        Run the cross-validation and Wilcoxon tests to find the models equivalent to the best one.

    Returns
    -------
    dict
        ``srd`` (SRDResult), ``best`` (selected model), ``equivalent`` (models not
        significantly different from the best), ``cv`` (CVResult or None).
    """
    M = as_frame(merits)
    rows = list(M.index)
    if directions is None:
        dirs = ["min"] * len(rows)
    elif isinstance(directions, dict):
        dirs = [directions.get(r, "min") for r in rows]
    else:
        dirs = list(directions)
    S = _scale_rows(M, scaling)
    sign = np.array([1.0 if str(d).lower() == "min" else -1.0 for d in dirs])
    S = S.mul(sign, axis=0)  # every row: smaller is better, target = row minimum
    res = srd(S, reference="min")
    out = {"srd": res, "best": res.best, "equivalent": [res.best], "cv": None, "scaled": S}
    if cv and S.shape[0] >= 4:
        from .validation import cross_validate

        cvr = cross_validate(S, reference="min", scheme="random", n_folds=n_folds, random_state=random_state)
        best = res.best
        eq = [best]
        for c in res.order[1:]:
            t = cvr.test(pairs=[(best, c)], alpha=alpha)
            if not bool(t["significant"].iloc[0]):
                eq.append(c)
        out["cv"], out["equivalent"] = cvr, eq
    return out


def _uniform_sum_null(n: int, K: int) -> np.ndarray:
    """Exact distribution of the sum of K independent discrete uniforms on 0..n-1 (probabilities by value)."""
    p = np.ones(n) / n
    out = np.array([1.0])
    for _ in range(K):
        out = np.convolve(out, p)
    return out


def consensus_outliers(measures, alpha: float = 0.05, correction: str | None = None, null: str = "correlated",
                       max_rounds: int = 1) -> dict:
    r"""Consensus outlier detection by fusing many outlier measures with rank differences.

    Following the idea of Brownfield and Kalivas (2017) — fuse many outlier
    measures (across tuning windows) by their rank differences from the most
    outlying value — every measure ranks the samples (1 = least, ``n`` = most
    outlying) and every sample gets the sum of its rank differences from the top
    rank, :math:`D_s=\sum_k (n-r_{sk})`, normalized by :math:`K(n-1)`. This is the
    SRD of the sample's rank profile against the row-maximum profile. Small values
    mean *consistently outlying*. Under the null hypothesis of exchangeable samples
    every rank is uniform on :math:`1..n`; ``null="independent"`` uses the exact
    convolution of discrete uniform distributions (valid for independent
    measures, anti-conservative when they are positively correlated, as outlier
    measures usually are), ``null="correlated"`` (default) a normal approximation
    whose variance :math:`\frac{n^2-1}{12}\sum_{k,l}\rho_{kl}` accounts for the
    rank correlations :math:`\rho_{kl}` of the measures (new). With
    ``max_rounds > 1`` flagged samples are removed and the analysis is repeated
    (masking check).

    Parameters
    ----------
    measures : DataFrame
        Rows = outlier measures, columns = samples; larger = more outlying in every row.
    alpha : float
        Error level; ``correction="bonferroni"`` divides it by the number of samples.
    max_rounds : int
        Number of rounds; with more than one round the flagged samples are removed
        and the ranks recomputed (masking check). The test is exploratory: ranks
        cannot express how far a sample lies, only how consistently it is on top.
    """
    from .ranking import rank_vector

    M = as_frame(measures)
    flagged, log, table = [], [], None
    for rnd in range(max_rounds):
        cur = [s for s in M.columns if s not in flagged]
        n, K = len(cur), M.shape[0]
        if n < 3:
            break
        R = np.vstack([rank_vector(M.loc[k, cur].to_numpy()) for k in M.index])
        D = (n - R).sum(axis=0)
        if null == "independent":
            cdf = np.cumsum(_uniform_sum_null(n, K))
            p = np.array([cdf[min(int(np.floor(d + 1e-9)), cdf.size - 1)] for d in D])
        elif null == "correlated":
            rho = np.corrcoef(R) if K > 1 else np.ones((1, 1))
            var = (n * n - 1) / 12.0 * float(np.nansum(rho))
            from scipy import stats

            p = stats.norm.cdf(D + 0.5, loc=K * (n - 1) / 2.0, scale=np.sqrt(max(var, 1e-12)))
        else:
            raise ValueError("null must be 'correlated' or 'independent'")
        a = alpha / n if correction == "bonferroni" else alpha
        table = pd.DataFrame({"D": D, "D_norm": D / (K * (n - 1)), "p": p}, index=cur).sort_values("D")
        new = list(table.index[table["p"] <= a])
        if not new:
            break
        flagged += new
        log += [(s, rnd) for s in new]
    return {"outliers": flagged, "rounds": pd.DataFrame(log, columns=["sample", "round"]), "table": table}


def srd_roc(srd_target, srd_nontarget) -> dict:
    """ROC curve of a one-class decision ``SRD <= threshold`` and the Youden-optimal threshold.

    ``srd_target`` are SRD values of samples of the target class (expected small),
    ``srd_nontarget`` those of other samples.
    """
    t = np.asarray(srd_target, float)
    f = np.asarray(srd_nontarget, float)
    thr = np.unique(np.concatenate([t, f, [-np.inf, np.inf]]))
    tpr = np.array([(t <= h).mean() for h in thr])
    fpr = np.array([(f <= h).mean() for h in thr])
    order = np.argsort(fpr, kind="stable")
    x, yv = fpr[order], tpr[order]
    auc = float(np.sum(np.diff(x) * (yv[1:] + yv[:-1]) / 2))
    j = tpr - fpr
    k = int(np.argmax(j))
    return {"thresholds": thr, "tpr": tpr, "fpr": fpr, "auc": auc, "threshold": float(thr[k]), "youden": float(j[k]),
            "sensitivity": float(tpr[k]), "specificity": float(1 - fpr[k])}


def merits_from_cv(predictions: dict, y, extra: dict | None = None) -> pd.DataFrame:
    """Build a merit table (rows = merits, columns = models) from cross-validated predictions.

    ``predictions`` maps model names to arrays of predicted values of ``y``; RMSE,
    MAE, bias, the largest absolute error and ``1 - R^2`` are computed (all to be
    minimized). ``extra`` adds rows ``{merit: {model: value}}``.
    """
    y = np.asarray(y, float)
    rows = {}
    for name, p in predictions.items():
        p = np.asarray(p, float)
        e = p - y
        ss = ((y - y.mean()) ** 2).sum()
        rows[name] = {"RMSE": np.sqrt((e ** 2).mean()), "MAE": np.abs(e).mean(), "|bias|": abs(e.mean()),
                      "MaxAE": np.abs(e).max(), "1-R2": (e ** 2).sum() / ss if ss > 0 else np.nan}
    M = pd.DataFrame(rows)
    if extra:
        for k, v in extra.items():
            M.loc[k] = pd.Series(v)
    return M
