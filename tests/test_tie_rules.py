"""The null distribution of CRRN and of the similarity groups follows the tie rule of the ranks."""

from itertools import permutations

import numpy as np
import pandas as pd
import pytest

from srdkit import crrn, srd
from srdkit.clustering import similarity_groups
from srdkit.ranking import rank_matrix

TIES = ["average", "min", "max", "dense"]


def exact_p(a, q):
    """P(SRD <= observed) by enumeration of all arrangements of the ranks ``a``."""
    a, q = np.asarray(a, float), np.asarray(q, float)
    P = a[np.array(list(permutations(range(a.size))))]
    return np.mean(np.abs(P - q).sum(axis=1) <= np.abs(a - q).sum() + 1e-9)


@pytest.mark.parametrize("ties", TIES)
@pytest.mark.parametrize("tied_reference", [False, True])
def test_crrn_equals_enumeration(ties, tied_reference):
    rng = np.random.default_rng(3)
    for _ in range(5):
        x = rng.integers(0, 4, 7).astype(float)
        ref = rng.integers(0, 4, 7).astype(float) if tied_reference else rng.permutation(7.0 + np.arange(7))
        r = srd(pd.DataFrame({"x": x}), reference=ref, ties=ties)
        p = exact_p(r.ranks["x"], np.ravel(r.reference_ranks))
        for method in ("exact", "enumerate"):
            assert crrn(r, method=method).table["p_lower"].iloc[0] == pytest.approx(p, abs=1e-9)


@pytest.mark.parametrize("ties", TIES)
def test_normal_approximation_uses_the_ranks(ties):
    # the normal approximation is the default above 200 objects
    x = np.repeat([1.0, 2.0, 3.0], [4, 2, 1])
    r = srd(pd.DataFrame({"x": x}), reference=np.arange(7.0), ties=ties)
    a, q = r.ranks["x"].to_numpy(), np.ravel(r.reference_ranks)
    mean = np.abs(a[:, None] - q[None, :]).mean() * a.size
    assert crrn(r, method="normal").distributions["x"].mean == pytest.approx(mean)


@pytest.mark.parametrize("ties", TIES)
def test_similarity_groups_equal_enumeration(ties):
    rng = np.random.default_rng(5)
    base = np.arange(7) // 2
    X = pd.DataFrame({f"m{i}": np.round(base + rng.normal(0, s, 7)) for i, s in enumerate((0.3, 0.6, 1.0, 2.0, 3.0))})
    R = rank_matrix(X, ties=ties)
    S = similarity_groups(X, alpha=0.05, ties=ties)
    for i, a in enumerate(X.columns):
        for b in X.columns[i + 1:]:
            assert bool(S.loc[a, b]) == bool(exact_p(R[a], R[b]) <= 0.05)
