r"""Matrix factorization-based multi-objective ranking with SRD (NMF-SRD).

With many objectives the Pareto front saturates: almost every solution is
non-dominated. Abonyi, Ipkovich, Dörgő and Héberger (2023) reduce the
:math:`n` objectives to :math:`p\ll n` aggregated ones by non-negative matrix
factorization,

.. math:: \min_{\mathbf W\ge0,\ \mathbf H\ge0}\ \lVert\mathbf X-\mathbf W\mathbf H\rVert_F^2
          \;+\;\alpha\lVert\mathbf W\rVert_F^2\;+\;\beta\sum_k\lVert\mathbf h_k\rVert_2^2 ,

whose non-negative loadings never mix negatively correlated objectives (unlike
PCA), so that the Pareto front of the scores :math:`\mathbf W` is meaningful.
Ranks are the layers of non-dominated sorting of :math:`\mathbf W`. SRD with the
row-maximum reference selects the objectives: those ranked like random numbers
or reversely are removed before the factorization, and SRD validates the result.

:func:`nmf` implements the multiplicative updates of Lee and Seung (1999) with the
:math:`L_2` penalties of eq. 11 of the paper; :func:`nmf_srd_ranking` runs the
whole procedure.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from ._utils import as_frame, as_rng
from .pareto import hypervolume, nondominated_layers, relative_entropy


def nmf(X, n_components: int = 2, alpha: float = 0.0, beta: float = 0.0, max_iter: int = 2000, tol: float = 1e-8,
        random_state=0, n_init: int = 5) -> tuple[np.ndarray, np.ndarray, float]:
    """Non-negative matrix factorization ``X ~ W H`` with optional L2 penalties.

    Returns ``W`` (n x p scores), ``H`` (p x m loadings) and the relative residual.
    The best of ``n_init`` random initializations is kept.
    """
    A = as_frame(X).to_numpy(float)
    if (A < 0).any():
        raise ValueError("NMF needs non-negative data (min-max scale the objectives first)")
    rng = as_rng(random_state)
    n, m = A.shape
    eps = 1e-12
    best = None
    scale = np.sqrt(A.mean() / n_components) if A.mean() > 0 else 1.0
    for _ in range(n_init):
        W = rng.random((n, n_components)) * scale + eps
        H = rng.random((n_components, m)) * scale + eps
        prev = np.inf
        for it in range(max_iter):
            H *= (W.T @ A) / (W.T @ W @ H + beta * H + eps)
            W *= (A @ H.T) / (W @ H @ H.T + alpha * W + eps)
            if it % 20 == 0:
                err = np.linalg.norm(A - W @ H) ** 2
                if abs(prev - err) <= tol * max(prev, 1.0):
                    break
                prev = err
        res = np.linalg.norm(A - W @ H) / max(np.linalg.norm(A), eps)
        if best is None or res < best[2]:
            best = (W.copy(), H.copy(), float(res))
    W, H, res = best
    # order the components by their contribution and normalize H rows to unit maximum
    norm = H.max(axis=1, keepdims=True)
    norm[norm == 0] = 1.0
    H = H / norm
    W = W * norm.T
    order = np.argsort(-(W.sum(axis=0)))
    return W[:, order], H[order], res


def select_objectives_srd(X, reference="max", alpha: float = 0.05, keep: str = "similar", max_rounds: int | None = None) -> dict:
    """Remove the objectives that SRD ranks randomly or reversely (iteratively).

    In every round SRD (with the given reference, row maximum by default) and its
    CRRN test are computed on the remaining objectives; those whose verdict is not
    ``keep`` are dropped, until all remaining ones pass. Returns the kept and
    removed objectives and the final SRD/CRRN results.
    """
    from .core import srd
    from .validation import crrn

    df = as_frame(X)
    cols = list(df.columns)
    removed = []
    rounds = 0
    while True:
        res = srd(df[cols], reference=reference)
        val = crrn(res, alpha=alpha)
        bad = [c for c in cols if val.table.loc[c, "verdict"] != keep]
        if not bad or len(cols) - len(bad) < 2 or (max_rounds is not None and rounds >= max_rounds):
            break
        removed += [(c, val.table.loc[c, "verdict"], rounds) for c in bad]
        cols = [c for c in cols if c not in bad]
        rounds += 1
    return {"kept": cols, "removed": pd.DataFrame(removed, columns=["objective", "verdict", "round"]), "srd": res, "crrn": val}


def nmf_srd_ranking(X, n_components: int = 2, directions=None, select: bool = True, reference="max", alpha_srd: float = 0.05,
                    alpha: float = 0.0, beta: float = 0.0, random_state=0) -> dict:
    """The NMF-SRD multi-objective ranking of Abonyi et al. (2023).

    Steps: orientation (minimized objectives are reversed), min-max scaling,
    SRD-based objective selection, NMF, non-dominated sorting of the scores.
    Returns the Pareto layer of every solution (``"rank"``, 0 = first front), the
    scores and loadings, the relative entropy of the ranking, the hypervolume of the
    first front and the selection record.
    """
    df = as_frame(X)
    if directions is not None:
        dirs = directions if isinstance(directions, dict) else dict(zip(df.columns, directions))
        for c, d in dirs.items():
            if str(d).lower() == "min":
                df[c] = -df[c]
    Z = (df - df.min()) / (df.max() - df.min()).replace(0, 1)
    sel = select_objectives_srd(Z, reference=reference, alpha=alpha_srd) if select else None
    cols = sel["kept"] if sel else list(Z.columns)
    W, H, res = nmf(Z[cols], n_components, alpha=alpha, beta=beta, random_state=random_state)
    layers = nondominated_layers(W)
    comp = [f"NMF{k + 1}" for k in range(n_components)]
    return {"rank": pd.Series(layers, index=df.index, name="layer"),
            "scores": pd.DataFrame(W, index=df.index, columns=comp),
            "loadings": pd.DataFrame(H.T, index=cols, columns=comp), "residual": res,
            "relative_entropy": relative_entropy(layers), "hypervolume": hypervolume(W) if n_components <= 6 else np.nan,
            "selection": sel, "objectives": cols}


def pca_pareto_ranking(X, n_components: int = 2) -> dict:
    """The PCA alternative used for comparison in the paper (scores may mix conflicting objectives)."""
    Z = as_frame(X)
    Z = (Z - Z.mean()) / Z.std(ddof=1).replace(0, 1)
    u, s, vt = np.linalg.svd(Z.to_numpy(float), full_matrices=False)
    T = u[:, :n_components] * s[:n_components]
    for k in range(n_components):  # orient every component positively with the mean objective
        if np.corrcoef(T[:, k], Z.mean(axis=1))[0, 1] < 0:
            T[:, k] *= -1
            vt[k] *= -1
    layers = nondominated_layers(T)
    comp = [f"PC{k + 1}" for k in range(n_components)]
    return {"rank": pd.Series(layers, index=Z.index, name="layer"), "scores": pd.DataFrame(T, index=Z.index, columns=comp),
            "loadings": pd.DataFrame(vt[:n_components].T, index=Z.columns, columns=comp),
            "relative_entropy": relative_entropy(layers)}
