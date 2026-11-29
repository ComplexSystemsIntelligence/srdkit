import itertools

import numpy as np
import pandas as pd
import pytest

import srdkit as sk
from srdkit.reference import footrule_consensus, kemeny_consensus


def test_reversed_ranking_reaches_maximum():
    for n in range(2, 12):
        y = np.arange(n, dtype=float)
        res = sk.srd(np.column_stack([y, -y]), reference=y)
        assert res.srd.iloc[0] == 0
        assert res.srd.iloc[1] == sk.srd_max(n) == (n * n) // 2
        assert res.normalized.iloc[1] == 1.0


def test_srd_matches_definition_with_ties():
    rng = np.random.default_rng(3)
    X = rng.integers(0, 5, size=(9, 4)).astype(float)
    y = rng.normal(size=9)
    res = sk.srd(X, reference=y)
    from scipy.stats import rankdata

    q = rankdata(y)
    for j in range(4):
        assert res.srd.iloc[j] == pytest.approx(np.abs(rankdata(X[:, j]) - q).sum())
    assert np.allclose(res.differences.to_numpy(), res.ranks.to_numpy() - q[:, None])


def test_reference_rules():
    X = np.array([[1.0, 4.0, 2.0], [3.0, 1.0, 5.0], [2.0, 2.0, 2.0]])
    assert sk.make_reference(X, "mean").tolist() == pytest.approx([7 / 3, 3, 2])
    assert sk.make_reference(X, "median").tolist() == [2, 3, 2]
    assert sk.make_reference(X, "min").tolist() == [1, 1, 2]
    assert sk.make_reference(X, "max").tolist() == [4, 5, 2]
    assert sk.make_reference(X, "mixed", row_methods=["max", "min", "mean"]).tolist() == [4, 1, 2]
    assert sk.make_reference(X, "weighted", weights=[1, 0, 0]).tolist() == [1, 3, 2]
    loo = sk.make_reference(X, "loo-mean")
    assert loo.shape == (3, 3)
    assert loo[0, 0] == pytest.approx(3.0)
    with pytest.raises(ValueError):
        sk.make_reference(X, "nonsense")


def test_loo_reference_srd_runs():
    Xm, t = sk.datasets.make_method_comparison(15, random_state=0)
    res = sk.srd(Xm, reference="loo-mean")
    assert res.reference.shape == (15, 5)
    assert (res.normalized >= 0).all()


def test_footrule_consensus_is_optimal():
    rng = np.random.default_rng(0)
    R = np.column_stack([rng.permutation(5) + 1 for _ in range(4)]).astype(float)
    c = footrule_consensus(R)
    best = min(np.abs(R - np.array(p)[:, None] - 1).sum() for p in itertools.permutations(range(5)))
    assert np.abs(R - c[:, None]).sum() == pytest.approx(best)


def test_kemeny_exact_matches_brute_force():
    rng = np.random.default_rng(1)
    R = np.column_stack([rng.permutation(6) + 1 for _ in range(5)]).astype(float)
    k = kemeny_consensus(R, "exact")
    loc = kemeny_consensus(R, "local")

    def cost(r):
        return sum(sk.distances.kendall(r, R[:, j]) for j in range(R.shape[1]))

    best = min(cost(np.array(p) + 1.0) for p in itertools.permutations(range(6)))
    assert cost(k) == pytest.approx(best)
    assert cost(loc) >= best - 1e-9


def test_pairwise_symmetric_and_reference_row():
    Xm, t = sk.datasets.make_method_comparison(12, random_state=1)
    D = sk.pairwise_srd(Xm, reference=t.to_numpy())
    assert D.shape == (6, 6)
    assert np.allclose(D, D.T)
    assert np.allclose(np.diag(D), 0)
    res = sk.srd(Xm, reference=t.to_numpy())
    assert np.allclose(D.loc["reference"].drop("reference").to_numpy(), res.normalized.to_numpy())


def test_normalizations():
    X, y = sk.datasets.small_example()
    r_max = sk.srd(X, reference=y.to_numpy())
    r_lead = sk.srd(X, reference=y.to_numpy(), normalization="leader")
    r_none = sk.srd(X, reference=y.to_numpy(), normalization="none")
    r_att = sk.srd(X, reference=y.to_numpy(), normalization="attainable")
    assert r_lead.normalized.max() == 1.0
    assert np.allclose(r_none.normalized, r_none.srd)
    assert r_att.srd_max <= r_max.srd_max


def test_estimator_api():
    X, y = sk.datasets.small_example()
    m = sk.SRD().fit(X, y.to_numpy())
    assert m.order_[0] == "M1"
    assert m.get_params()["reference"] == "mean"
    assert "M5" == m.order_[-1]
    assert isinstance(m.validate(), sk.CRRNResult)


def test_soft_ranks_tend_to_midranks():
    x = np.array([1.0, 1.0, 3.0, 5.0])
    assert np.allclose(sk.ranking.soft_rank_vector(x, 1e-9), [1.5, 1.5, 3, 4])
    X, y = sk.datasets.small_example()
    a = sk.srd(X, reference=y.to_numpy())
    b = sk.soft_srd(X, reference=y.to_numpy(), sigma=1e-9)
    assert np.allclose(a.srd, b.srd, atol=1e-6)


def test_dataframe_index_and_missing():
    df = pd.DataFrame({"a": [1, 2, np.nan, 4], "b": [2, 1, 3, 4]}, index=list("wxyz"))
    with pytest.raises(ValueError):
        sk.srd(df)
    res = sk.srd(df, missing="drop")
    assert res.n == 3
    assert list(res.ranks.index) == ["w", "x", "z"]


def test_orient_and_directions():
    X = pd.DataFrame({"err": [1, 2, 3], "acc": [3, 2, 1]})
    O = sk.ranking.orient(X, {"err": "min"})
    assert O["err"].tolist() == [-1, -2, -3]
    R = sk.rank_matrix(X, ascending={"err": False})
    assert R["err"].tolist() == [3, 2, 1]
