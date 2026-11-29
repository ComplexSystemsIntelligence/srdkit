r"""Grouping of solutions with SRD-type dissimilarities.

SRD groups solutions: close SRD values on the SRD plot suggest similar rankings,
and Héberger (2026) proposed DnE and DnM as clustering tools as well. Because the
one-dimensional distance from the reference can put two very different solutions
side by side, grouping should use the *pairwise* dissimilarities. This module
offers hierarchical clustering with optimal leaf ordering, k-medoids, and
statistically founded groups: solutions whose pairwise SRD is not smaller than
the XX1 point of the null distribution are not considered similar.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.cluster import hierarchy
from scipy.spatial.distance import squareform

from ._utils import as_frame, as_rng
from .core import pairwise_srd


def dissimilarity(X, kind: str = "srd", ties: str = "average", reference=None) -> pd.DataFrame:
    """Pairwise dissimilarity of the columns: ``"srd"`` (normalized footrule), ``"kendall"``, ``"dne"``, ``"dnm"``."""
    if kind in ("srd", "footrule"):
        return pairwise_srd(X, ties=ties, reference=reference)
    if kind in ("kendall", "spearman", "cayley", "ulam", "hamming"):
        return pairwise_srd(X, ties=ties, reference=reference, distance=kind)
    if kind in ("dne", "dnm"):
        from .value import pairwise_value_srd

        M = pairwise_value_srd(X, p=2.0 if kind == "dne" else 1.0)
        return (M + M.T) / 2
    raise ValueError("kind must be 'srd', 'kendall', 'spearman', 'cayley', 'ulam', 'hamming', 'dne' or 'dnm'")


def srd_linkage(X, method: str = "average", kind: str = "srd", ties: str = "average", optimal_ordering: bool = True):
    """Hierarchical clustering of the solutions; returns ``(linkage matrix, labels)``."""
    D = dissimilarity(X, kind, ties)
    Z = hierarchy.linkage(squareform(D.to_numpy(), checks=False), method=method, optimal_ordering=optimal_ordering)
    return Z, list(D.index)


def srd_clusters(X, n_clusters: int = 3, method: str = "average", kind: str = "srd", ties: str = "average") -> pd.Series:
    """Flat clusters (labels 1..k) of the solutions from the hierarchical tree."""
    Z, labels = srd_linkage(X, method, kind, ties)
    return pd.Series(hierarchy.fcluster(Z, n_clusters, criterion="maxclust"), index=labels, name="cluster")


def kmedoids(D, k: int, max_iter: int = 100, random_state=0) -> tuple[np.ndarray, np.ndarray]:
    """Partitioning around medoids on a dissimilarity matrix; returns medoid indices and labels."""
    D = np.asarray(D, float)
    m = D.shape[0]
    rng = as_rng(random_state)
    # BUILD: greedy start
    med = [int(np.argmin(D.sum(axis=1)))]
    while len(med) < k:
        gain = [np.minimum(D[:, med].min(axis=1), D[:, c]).sum() if c not in med else np.inf for c in range(m)]
        med.append(int(np.argmin(gain)))
    med = np.array(med)
    for _ in range(max_iter):
        labels = np.argmin(D[:, med], axis=1)
        new = med.copy()
        for c in range(k):
            members = np.flatnonzero(labels == c)
            if members.size:
                new[c] = members[np.argmin(D[np.ix_(members, members)].sum(axis=1))]
        if set(new) == set(med):
            break
        med = new
    labels = np.argmin(D[:, med], axis=1)
    _ = rng  # deterministic BUILD start; the generator is kept for API symmetry
    return med, labels


def representative_solutions(X, k: int = 3, kind: str = "srd", ties: str = "average") -> pd.DataFrame:
    """The ``k`` most representative solutions (medoids) and the group of every solution."""
    D = dissimilarity(X, kind, ties)
    med, lab = kmedoids(D.to_numpy(), k)
    names = list(D.index)
    return pd.DataFrame({"group": lab + 1, "medoid": [names[med[g]] for g in lab]}, index=names)


def similarity_groups(X, alpha: float = 0.05, ties: str = "average") -> pd.DataFrame:
    """Pairs of solutions whose mutual SRD is significantly small (better than random at level ``alpha``).

    Each column is taken in turn as the reference of the others; the exact null
    distribution of the pair's tie patterns decides. Returns the boolean matrix of
    significantly similar pairs.
    """
    from .distribution import null_distribution
    from .ranking import rank_matrix

    df = as_frame(X)
    R = rank_matrix(df, ties=ties)
    cols = list(df.columns)
    n = df.shape[0]
    S = pd.DataFrame(False, index=cols, columns=cols)
    cache = {}
    from .ranking import tie_blocks

    for i, a in enumerate(cols):
        for b in cols[i + 1:]:
            key = (tuple(tie_blocks(R[a])), tuple(tie_blocks(R[b])))
            if key not in cache:
                cache[key] = null_distribution(R[a].to_numpy(), R[b].to_numpy(), n)
            d = float(np.abs(R[a] - R[b]).sum())
            sig = cache[key].cdf(d) <= alpha
            S.loc[a, b] = S.loc[b, a] = bool(sig)
    return S
