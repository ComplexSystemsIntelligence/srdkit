import numpy as np
import pytest

import srdkit as sk
from srdkit import distances as dd


def test_distance_properties():
    rng = np.random.default_rng(0)
    for _ in range(20):
        a, b, c = (rng.permutation(7) + 1.0 for _ in range(3))
        for f in (dd.footrule, dd.kendall, dd.cayley, dd.ulam, dd.hamming, dd.spearman):
            assert f(a, a) == 0
            assert f(a, b) == pytest.approx(f(b, a))
        for f in (dd.footrule, dd.kendall, dd.cayley, dd.ulam, dd.hamming):
            assert f(a, c) <= f(a, b) + f(b, c) + 1e-12
        # Diaconis-Graham inequality: K <= F <= 2K
        assert dd.kendall(a, b) <= dd.footrule(a, b) <= 2 * dd.kendall(a, b)


@pytest.mark.parametrize("name", ["footrule", "kendall", "spearman", "cayley", "ulam", "hamming", "chebyshev"])
def test_distance_max_attained_by_reversal_or_bound(name):
    n = 8
    f, _ = dd.get_distance(name)
    r = np.arange(1, n + 1, dtype=float)
    assert f(r, r[::-1]) <= dd.distance_max(name, n) + 1e-9


def test_weighted_reduces_to_srd():
    X, y = sk.datasets.small_example()
    a = sk.srd(X, reference=y.to_numpy())
    w = sk.weighted_srd(X, reference=y.to_numpy())
    assert np.allclose(a.srd, w.srd)
    assert w.srd_max == pytest.approx(a.srd_max)
    t = sk.weighted_srd(X, reference=y.to_numpy(), position="dcg", top="high", n_sim=200, random_state=0)
    assert (t.normalized <= 1 + 1e-12).all()
    assert "p_lower" in t.meta


def test_topk():
    r = np.arange(1, 11, dtype=float)
    assert dd.topk_footrule(r, r, 3) == 0
    assert dd.topk_footrule(r, r[::-1], 3) == 3 * 4
    X, y = sk.datasets.small_example()
    res = sk.topk_srd(X, 3, reference=y.to_numpy(), top="high")
    assert res.normalized["M1"] == 0 and res.normalized["M5"] == 1


def test_dne_dnm_definitions():
    X, y = sk.datasets.small_example()
    Z = np.column_stack([X.to_numpy(), y.to_numpy()])
    v = np.maximum(y - Z.min(), Z.max() - y).to_numpy()
    e = sk.dne(X, reference=y.to_numpy())
    m = sk.dnm(X, reference=y.to_numpy())
    for c in X.columns:
        d = X[c].to_numpy() - y.to_numpy()
        assert e.normalized[c] == pytest.approx(np.sqrt((d ** 2).sum()) / np.sqrt((v ** 2).sum()))
        assert m.normalized[c] == pytest.approx(np.abs(d).sum() / v.sum())
    val = sk.value_crrn(m, n_sim=5000, random_state=0)
    assert val.table.loc["M1", "verdict"] == "similar"
    perm = sk.value_crrn(m, method="permutation")
    assert perm.distribution.kind == "enumeration"


def test_utility_srd():
    X, y = sk.datasets.small_example()
    assert sk.utility.is_rank_preserving(sk.utility.minmax, X["M1"])
    assert not sk.utility.is_rank_preserving(lambda x: -x, X["M1"])
    u = sk.usrd(X, utilities="minmax", aggregation="additive")
    plain = sk.srd(sk.utility.transform(X, "minmax"), reference="mean")
    assert np.allclose(u.srd, plain.srd)
    assert sk.utility.multiplicative_constant([0.3, 0.3]) == pytest.approx(0.4 / 0.09)
    assert sk.utility.multiplicative_constant([0.25, 0.25, 0.5]) == 0.0
    w = [0.6, 0.6]
    om = sk.utility.multiplicative_constant(w)
    assert np.prod(1 + om * np.array(w)) == pytest.approx(1 + om)
    for agg in ("multiplicative", "preferential", "min", "max"):
        assert sk.usrd(X, utilities="minmax", aggregation=agg, weights=[0.3] * 5).srd.shape == (5,)
    d = sk.utility.derringer(np.array([0, 5, 10]), 2, 8)
    assert d.tolist() == pytest.approx([0, 0.5, 1])
    tgt = sk.utility.derringer(np.array([2, 5, 8]), 2, 8, kind="target")
    assert tgt.tolist() == pytest.approx([0, 1, 0])
    h = sk.utility.harrington(np.array([1.0, 2.0]), 1.0, 2.0)
    assert h.tolist() == pytest.approx([0.2, 0.8])


def test_promethee_srd_identity_and_psrd():
    rng = np.random.default_rng(2)
    X = rng.integers(0, 6, size=(12, 4)).astype(float)
    assert sk.promethee.srd_promethee_identity(X) < 1e-12
    p = sk.p_srd(X)
    b = sk.srd(X, reference="borda", rank_reference=False)
    assert np.allclose(p.srd, b.srd)
    p2 = sk.p_srd(X, functions="vshape", params={"p": 2.0})
    assert p2.srd.shape == (4,)
    pr = sk.promethee_flows(X, weights=[1, 1, 2, 1], directions=["max", "min", "max", "max"])
    assert np.allclose(pr.unicriterion.sum(axis=0), 0)
    assert pr.phi.to_numpy() == pytest.approx(pr.unicriterion.to_numpy() @ pr.weights)


def test_gaia_and_sparse():
    D = sk.datasets.make_decision_problem(30, 8, random_state=0)
    pr = sk.promethee_flows(D)
    g = sk.gaia(pr)
    assert g.scores.shape == (30, 2)
    assert 0 < g.explained.sum() <= 1
    s = sk.gaia(pr, sparse_nonzero=3)
    assert (np.abs(s.loadings.to_numpy()) > 1e-12).sum(axis=0).tolist() == [3, 3]
    Z = pr.unicriterion.to_numpy()
    V = sk.promethee.sparse_pca(Z - Z.mean(0), 2, 3)
    assert 0 <= sk.promethee.index_of_sparseness(Z - Z.mean(0), V) <= 1.5
    overall, per = sk.promethee.msa(D)
    assert 0 <= overall <= 1 and per.between(0, 1).all()
    out = sk.promethee.p_pfa(D, n_factors=2)
    assert set(out["kept"]) <= set(D.columns)


@pytest.mark.parametrize("pref", ["usual", "ushape", "vshape", "level", "linear", "gaussian"])
def test_preference_functions_range(pref):
    d = np.linspace(-3, 3, 31)
    p = sk.promethee.preference(d, pref, q=0.5, p=1.5, s=1.0)
    assert p.min() >= 0 and p.max() <= 1
    assert np.all(p[d <= 0] == 0)
