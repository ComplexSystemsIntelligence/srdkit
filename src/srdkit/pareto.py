r"""Pareto fronts, non-dominated sorting and post-Pareto analysis with SRD.

A solution dominates another if it is at least as good in every objective and
strictly better in one. Removing the non-dominated set repeatedly gives the
"onion" layers of non-dominated sorting (Deb et al., 2002), the ranking used on
the NMF-reduced objectives by Abonyi, Ipkovich, Dörgő and Héberger (2023).
The relative entropy of the layer sizes measures how evenly a ranking spreads
the solutions over its ranks (their eq. 13):

.. math:: \mathrm{RE}(D)=\frac{\sum_r \frac{D(r)}{N}\log\frac{D(r)}{N}}{\log(1/N)} .

Post-Pareto analysis (Lourenço and Lebensztajn, 2018) has to pick one solution
of a Pareto set; :func:`post_pareto_srd` ranks the Pareto solutions with several
MCDM methods, uses SRD to find which methods agree with their consensus, and uses
the transposed SRD problem to pick the solution that is consistently at the top.
"""

from __future__ import annotations

import numpy as np

from ._utils import as_frame, as_rng


def _oriented(F, directions):
    df = as_frame(F)
    A = df.to_numpy(float)
    if directions is not None:
        if isinstance(directions, dict):
            directions = [directions.get(c, "max") for c in df.columns]
        sign = np.array([-1.0 if str(d).lower() == "min" else 1.0 for d in directions])
        A = A * sign
    return df, A


def dominates(a, b) -> bool:
    """Whether ``a`` dominates ``b`` (maximization)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    return bool(np.all(a >= b) and np.any(a > b))


def nondominated_layers(F, directions=None) -> np.ndarray:
    """Non-dominated sorting: layer index of every solution (0 = Pareto front), maximization by default."""
    _, A = _oriented(F, directions)
    n = A.shape[0]
    ge = (A[:, None, :] >= A[None, :, :]).all(axis=2)
    gt = (A[:, None, :] > A[None, :, :]).any(axis=2)
    dom = ge & gt  # dom[i, j]: i dominates j
    count = dom.sum(axis=0)
    layer = np.full(n, -1)
    current = np.flatnonzero(count == 0)
    k = 0
    while current.size:
        layer[current] = k
        for i in current:
            count[dom[i]] -= 1
        nxt = np.flatnonzero((count == 0) & (layer == -1))
        current = nxt
        k += 1
    return layer


def pareto_front(F, directions=None) -> np.ndarray:
    """Boolean mask of the non-dominated solutions."""
    return nondominated_layers(F, directions) == 0


def relative_entropy(ranks) -> float:
    """Relative entropy of the rank (layer) frequencies, eq. 13 of Abonyi et al. (2023): 1 = all ranks distinct."""
    r = np.asarray(ranks)
    N = r.size
    _, cnt = np.unique(r, return_counts=True)
    p = cnt / N
    return float((p * np.log(p)).sum() / np.log(1.0 / N)) if N > 1 else 1.0


def hypervolume(F, reference_point=None, directions=None, n_samples: int = 200_000, random_state=None) -> float:
    """Hypervolume dominated by the Pareto front (maximization); exact in 2-D, Monte Carlo above.

    ``reference_point`` defaults to the component-wise minimum (a point dominated by all).
    """
    _, A = _oriented(F, directions)
    A = A[pareto_front(A)]
    ref = A.min(axis=0) if reference_point is None else np.asarray(reference_point, float)
    if A.shape[1] == 2:
        P = A[np.argsort(-A[:, 0])]
        hv, ymax = 0.0, ref[1]
        for x, y in P:
            if y > ymax:
                hv += (x - ref[0]) * (y - ymax)
                ymax = y
        return float(hv)
    rng = as_rng(random_state)
    hi = A.max(axis=0)
    S = rng.uniform(ref, hi, size=(n_samples, A.shape[1]))
    dom = np.zeros(n_samples, bool)
    for a in A:
        dom |= (S <= a).all(axis=1)
    return float(dom.mean() * np.prod(hi - ref))


def post_pareto_srd(F, weights=None, directions=None, methods=None, pareto_only: bool = True) -> dict:
    """Post-Pareto selection with SRD.

    1. (optionally) keep the Pareto-optimal solutions;
    2. score them with several MCDM methods (:func:`srdkit.mcda.mcda_scores`);
    3. compare the methods by SRD against the mean-rank consensus;
    4. transpose: methods become objects, solutions become columns, the row
       maximum (best score of every method) is the reference; the solution with
       the smallest SRD is the one most consistently at the top.

    Returns a dict with the scores, the method comparison and the solution ranking.
    """
    from .core import srd
    from .mcda import mcda_scores

    df, _ = _oriented(F, None)
    mask = pareto_front(df, directions) if pareto_only else np.ones(len(df), bool)
    P = df[mask]
    S = mcda_scores(P, weights, directions, methods)
    methods_srd = srd(S, reference="borda")
    # transposed problem: rank solutions within every method on a common [0, 1] scale
    Sn = (S - S.min()) / (S.max() - S.min()).replace(0, 1)
    sol = srd(Sn.T, reference="max")
    labels = {str(i): i for i in P.index}
    return {"pareto": P, "scores": S, "methods": methods_srd, "solutions": sol, "best": labels.get(sol.best, sol.best)}
