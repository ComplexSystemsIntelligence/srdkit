r"""Diagnostics, sensitivity, power and simplification of SRD analyses.

An SRD ranking of solutions is only as trustworthy as its stability under the
choices and perturbations it depends on. The functions of this module answer the
questions a careful analysis asks after the SRD values are computed:

* :func:`object_influence` — which objects drive the result? (leave-one-object-out
  change of every SRD value and of the order of the solutions);
* :func:`reference_sensitivity` — does the conclusion depend on the reference
  rule? (SRD under several references, Kendall's coefficient of concordance *W*
  of the resulting orders);
* :func:`tie_sensitivity` — does the tie convention matter?
* :func:`noise_robustness` — how stable is the order under measurement noise?
  (probability that the best solution stays best, rank stability of each solution);
* :func:`power_analysis` — how many objects are needed to recognise a solution of a
  given quality as better than random? (simulation with a Gaussian-copula model);
* :func:`reduce_criteria` — which criteria can be dropped without changing the
  fused reference? (greedy backward elimination by SRD; simplification of
  the decision problem in the spirit of P-PFA).
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from ._utils import as_frame, as_rng, srd_max
from .core import srd
from .distribution import null_distribution
from .ranking import rank_vector
from .reference import make_reference


def kendall_w(orders: pd.DataFrame) -> float:
    """Kendall's coefficient of concordance of rankings in the columns of ``orders`` (rows = items)."""
    R = orders.apply(lambda c: pd.Series(rank_vector(c.to_numpy()), index=c.index)).to_numpy()
    n, m = R.shape
    if n < 2 or m < 2:
        return 1.0
    S = ((R.sum(axis=1) - m * (n + 1) / 2) ** 2).sum()
    return float(12 * S / (m ** 2 * (n ** 3 - n)))


def object_influence(X, reference="mean", ties: str = "average") -> dict:
    """Leave-one-object-out influence on the normalized SRD values.

    Returns ``delta`` (objects x solutions: change of normalized SRD when the
    object is removed), ``order_changes`` (number of pairs of solutions whose order
    flips) and ``best_changes`` (whether the best solution changes).
    """
    df = as_frame(X)
    full = srd(df, reference=reference, ties=ties)
    base = full.normalized
    order0 = full.order
    rows, flips, best = {}, {}, {}
    for obj in df.index:
        sub = df.drop(index=obj)
        ref = reference if isinstance(reference, str) or callable(reference) else np.asarray(reference)[df.index != obj]
        r = srd(sub, reference=ref, ties=ties)
        rows[obj] = r.normalized - base
        pos0 = {c: i for i, c in enumerate(order0)}
        pos1 = {c: i for i, c in enumerate(r.order)}
        cols = list(base.index)
        flips[obj] = sum(1 for i in range(len(cols)) for j in range(i + 1, len(cols))
                         if (pos0[cols[i]] - pos0[cols[j]]) * (pos1[cols[i]] - pos1[cols[j]]) < 0)
        best[obj] = r.best != full.best
    return {"delta": pd.DataFrame(rows).T, "order_changes": pd.Series(flips, name="order_changes"),
            "best_changes": pd.Series(best, name="best_changes")}


def reference_sensitivity(X, references=("mean", "median", "min", "max", "borda", "consensus"), ties: str = "average") -> dict:
    """SRD of every solution under several references and the concordance of the resulting orders."""
    df = as_frame(X)
    tab = {}
    for r in references:
        try:
            tab[str(r)] = srd(df, reference=r, ties=ties).normalized
        except ValueError:
            continue
    T = pd.DataFrame(tab)
    return {"srd": T, "kendall_w": kendall_w(T), "best": T.idxmin()}


def tie_sensitivity(X, reference="mean", methods=("average", "min", "max", "dense")) -> pd.DataFrame:
    """Normalized SRD under different tie conventions."""
    df = as_frame(X)
    return pd.DataFrame({m: srd(df, reference=reference, ties=m).normalized for m in methods})


def noise_robustness(X, reference="mean", noise: float = 0.05, n_rep: int = 500, random_state=None, ties: str = "average") -> dict:
    """Stability of the SRD order under Gaussian noise added to every value.

    ``noise`` is the standard deviation as a fraction of each column's standard
    deviation. Returns the probability that each solution is the best, the mean
    and standard deviation of its rank among the solutions, and the distribution of
    its normalized SRD.
    """
    df = as_frame(X)
    rng = as_rng(random_state)
    sd = df.std(ddof=1).replace(0, 1).to_numpy()
    cols = list(df.columns)
    ranks, vals, best = [], [], []
    ext_ref = None if (isinstance(reference, str) or callable(reference)) else np.asarray(reference, float)
    for _ in range(n_rep):
        noisy = df + rng.normal(0, 1, df.shape) * noise * sd
        ref = reference if ext_ref is None else ext_ref
        r = srd(noisy, reference=ref, ties=ties)
        v = r.normalized.to_numpy()
        vals.append(v)
        ranks.append(stats.rankdata(v))
        best.append(r.best)
    V = pd.DataFrame(vals, columns=cols)
    Rk = pd.DataFrame(ranks, columns=cols)
    pbest = pd.Series(best).value_counts(normalize=True).reindex(cols, fill_value=0.0)
    out = pd.DataFrame({"p_best": pbest, "mean_rank": Rk.mean(), "sd_rank": Rk.std(ddof=1), "srd_mean": V.mean(),
                        "srd_sd": V.std(ddof=1)})
    return {"table": out.sort_values("mean_rank"), "srd_samples": V}


def power_analysis(n_values=(5, 7, 10, 15, 20, 30, 50), rho_values=(0.2, 0.4, 0.6, 0.8), alpha: float = 0.05,
                   n_sim: int = 2000, random_state=None) -> pd.DataFrame:
    r"""Probability that a solution is found better than random (below XX1) by CRRN.

    The solution and the reference are standard bivariate normal scores with
    correlation :math:`\rho`; for every :math:`n` the exact critical value of SRD
    is used. Returns a table (rows = n, columns = rho) of rejection rates.
    """
    rng = as_rng(random_state)
    out = {}
    for rho in rho_values:
        col = {}
        for n in n_values:
            d = null_distribution(n=int(n))
            crit = d.ppf(alpha)
            if d.cdf(crit) > alpha:  # largest value with P(D <= v) <= alpha
                below = d.values[np.cumsum(d.probs) <= alpha + 1e-12]
                crit = below.max() if below.size else -1
            y = rng.standard_normal((n_sim, int(n)))
            x = rho * y + np.sqrt(1 - rho ** 2) * rng.standard_normal((n_sim, int(n)))
            ry = np.argsort(np.argsort(y, axis=1), axis=1)
            rx = np.argsort(np.argsort(x, axis=1), axis=1)
            D = np.abs(rx - ry).sum(axis=1)
            col[int(n)] = float(np.mean(D <= crit))
        out[rho] = col
    tab = pd.DataFrame(out)
    tab.index.name = "n"
    tab.columns.name = "rho"
    return tab


def required_n(rho: float, power: float = 0.8, alpha: float = 0.05, n_max: int = 200, n_sim: int = 2000, random_state=0) -> int:
    """Smallest number of objects for which a solution with correlation ``rho`` is detected with the given power."""
    for n in range(4, n_max + 1):
        p = power_analysis((n,), (rho,), alpha, n_sim, random_state).iloc[0, 0]
        if p >= power:
            return n
    return -1


def reduce_criteria(X, reference="mean", tolerance: float = 0.05, min_keep: int = 2, ties: str = "average") -> dict:
    """Greedy backward elimination of criteria that do not change the fused reference.

    In every step the criterion whose removal changes the ranking of the reference
    least (normalized SRD between the reduced and the full reference) is dropped,
    as long as that change stays below ``tolerance``. Returns the kept criteria and
    the elimination path.
    """
    df = as_frame(X)
    full = rank_vector(make_reference(df, reference, ties=ties), ties=ties)
    n = df.shape[0]
    keep = list(df.columns)
    path = []
    while len(keep) > min_keep:
        best_c, best_d = None, np.inf
        for c in keep:
            rest = [k for k in keep if k != c]
            q = rank_vector(make_reference(df[rest], reference, ties=ties), ties=ties)
            d = np.abs(q - full).sum() / srd_max(n)
            if d < best_d:
                best_c, best_d = c, d
        if best_d > tolerance:
            break
        keep.remove(best_c)
        path.append({"removed": best_c, "reference_change": best_d, "remaining": len(keep)})
    return {"kept": keep, "path": pd.DataFrame(path)}
