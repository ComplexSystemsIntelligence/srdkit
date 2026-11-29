"""Consensus framework, tournament tables, Williams' test, data-driven weights and DnE/DnM cross-validation."""

import numpy as np
import pandas as pd
import pytest

import srdkit as sk
from srdkit import framework, gpcm, weights


@pytest.fixture
def table():
    rng = np.random.default_rng(7)
    truth = np.arange(8, dtype=float)
    cols = {f"M{j}": truth + rng.normal(0, 0.6 + 0.4 * j, 8) for j in range(6)}
    cols["Rev"] = -truth + rng.normal(0, 0.5, 8)
    return pd.DataFrame(cols, index=[f"o{i}" for i in range(8)])


# ----------------------------------------------------------------------------- Friedman / Kendall W
def test_friedman_matches_scipy_without_ties():
    from scipy import stats

    rng = np.random.default_rng(0)
    R = pd.DataFrame({f"m{j}": rng.permutation(6) + 1 for j in range(7)}, dtype=float)
    f = framework.friedman_concordance(R)
    chi2, p = stats.friedmanchisquare(*R.to_numpy())
    assert f["chi2"] == pytest.approx(chi2)
    assert f["p"] == pytest.approx(p)
    assert f["mean_spearman"] == pytest.approx((7 * f["W"] - 1) / 6)


def test_mean_spearman_relation_reported_by_heberger():
    # Héberger (2026b), case study 1: W = 0.560 with seven methods -> mean rank correlation 0.486
    assert (7 * 0.560 - 1) / 6 == pytest.approx(0.4867, abs=1e-3)


def test_perfect_agreement_gives_w_one():
    R = pd.DataFrame({f"m{j}": [1.0, 2.0, 3.0, 4.0] for j in range(5)})
    assert framework.friedman_concordance(R)["W"] == pytest.approx(1.0)


# ----------------------------------------------------------------------------- COVAT
def test_covat_symmetric_and_sorted(table):
    cv = sk.covat(table)
    M = cv.matrix.to_numpy()
    assert np.allclose(M, M.T)
    assert np.allclose(np.diag(M), 0)
    assert list(cv.sums.values) == sorted(cv.sums.values)
    assert cv.order[-1] == "Rev"


def test_fair_comparison_structure(table):
    fc = sk.fair_comparison(table.T.iloc[:6], reference="mean")  # 6 criteria, alternatives = objects o0..o7
    assert fc.ranks.shape == (8, 7)
    assert set(fc.ranks.columns) == set(framework.DEFAULT_METHODS)
    assert fc.consensus["mean_rank"].is_monotonic_increasing
    assert 0 <= fc.friedman["W"] <= 1
    assert len(fc.pairwise) == 7
    order, total = fc.adjacent
    assert sorted(order) == sorted(fc.ranks.columns)
    A = fc.ranks[order].to_numpy()
    assert total == pytest.approx(np.abs(np.diff(A, axis=1)).sum())


def test_fair_comparison_identifies_reversed_column(table):
    fc = sk.fair_comparison(table, reference="mean")
    assert fc.order[-1] == "Rev"


def test_too_many_methods_warns(table):
    extra = pd.DataFrame({f"x{j}": np.arange(1, 8) for j in range(7)}, index=table.columns, dtype=float)
    with pytest.warns(UserWarning, match="rank degeneration"):
        sk.fair_comparison(table, extra=extra)


# ----------------------------------------------------------------------------- tournament / PWR
def test_tournament_complementary():
    rng = np.random.default_rng(1)
    X = rng.random((6, 5))
    for kind in ("pwr", "spwr"):
        T = sk.tournament_table(X, kind=kind).to_numpy()
        off = ~np.eye(5, dtype=bool)
        assert np.allclose((T + T.T)[off], 1.0)
        assert np.allclose(np.diag(T), 0)


def test_pwr_dominance_order():
    X = np.array([[5, 4, 3, 2, 1], [9, 7, 5, 3, 1], [1.5, 1.4, 1.3, 1.2, 1.1]])
    r = sk.pwr(X)
    assert list(r.index) == ["c1", "c2", "c3", "c4", "c5"]
    assert list(sk.pwr(X, directions="min").index) == ["c5", "c4", "c3", "c2", "c1"]
    assert list(sk.spwr(X).index) == ["c1", "c2", "c3", "c4", "c5"]


def test_pwr_sequence_shapes():
    rng = np.random.default_rng(2)
    seq = sk.pwr_sequence(rng.random((8, 6)), thresholds=(0, 0.1, 0.2))
    assert seq["ranks"].shape == (6, 3)
    assert 0 < seq["explained"] <= 1


# ----------------------------------------------------------------------------- Williams t / GPCM
def test_williams_symmetric_and_direction():
    rng = np.random.default_rng(3)
    y = rng.normal(size=30)
    x1 = y + rng.normal(0, 0.3, 30)
    x2 = y + rng.normal(0, 1.5, 30)
    a = gpcm.williams_t(x1, x2, y)
    b = gpcm.williams_t(x2, x1, y)
    assert a["t"] == pytest.approx(-b["t"])
    assert a["p"] == pytest.approx(b["p"])
    assert a["t"] > 0 and a["p"] < 0.05
    assert gpcm.pcm_test(x1, x2, y, test="williams")["winner"] == "x1"


def test_gpcm_williams_ranking(table):
    y = table.mean(axis=1).to_numpy()
    g = sk.gpcm_ranking(table, y, test="williams")
    assert g["ranking"].index[-1] == "Rev"


# ----------------------------------------------------------------------------- data-driven weights
def test_group_weights_three_groups():
    w = weights.srd_weights(np.array([[1, 1, 2, 3, 5], [2, 2, 1, 2, 4], [3, 3, 3, 1, 3], [4, 5, 4, 5, 2], [5, 4, 5, 4, 1]]),
                            scheme="group", k=3, normalize=False)
    assert set(np.round(w.unique(), 6)) <= {round(3 / 6, 6), round(2 / 6, 6), round(1 / 6, 6)}
    assert w.idxmin() == "c5"


def test_group_srd_values_rules():
    v = [5, 6, 20, 21, 50]
    assert weights.group_srd_values(v, cuts=[10, 30]).tolist() == [1, 1, 2, 2, 3]
    assert weights.group_srd_values(v, gap=10).tolist() == [1, 1, 2, 2, 3]
    assert weights.group_srd_values(v, k=2).tolist() == [1, 1, 1, 1, 2]


def test_self_weighted_converges(table):
    r = sk.self_weighted_srd(table, scheme="complement", max_iter=50, tol=1e-10)
    assert r.converged
    assert r.weights["Rev"] == pytest.approx(r.weights.min())
    assert r.weights.sum() == pytest.approx(1.0)


def test_criterion_weights_reverse_cost():
    D = pd.DataFrame({"a": [1, 2, 3, 4], "b": [1, 2, 4, 3], "cost": [4, 3, 2, 1]})
    w1 = sk.criterion_weights(D)
    w2 = sk.criterion_weights(D, directions={"cost": "min"})
    assert w1["cost"] == pytest.approx(0.0)
    assert w2["cost"] > w2["b"]


# ----------------------------------------------------------------------------- DnE/DnM extras
def test_cross_validate_value_measures(table):
    cv = sk.cross_validate(table, reference="mean", scheme="loo", measure="dnm")
    assert cv.folds.shape == (8, table.shape[1])
    assert cv.meta["measure"] == "dnm"
    res = sk.dne(table)
    cv2 = res.cross_validate(scheme="loo")
    assert cv2.meta["measure"] == 2.0
    assert cv2.full["M0"] == pytest.approx(res.normalized["M0"])


def test_constant_reference_srd_degenerates_value_measures_do_not(table):
    const = np.full(table.shape[0], table.max(axis=1).mean())
    s = sk.srd(table, reference=const)
    assert s.srd.nunique() == 1          # SRD cannot rank against an unrankable benchmark
    d = sk.dne(table, reference=const)
    assert d.srd.nunique() == table.shape[1]


def test_row_scaling_commutes_with_mean_reference():
    rng = np.random.default_rng(5)
    X = pd.DataFrame(rng.random((6, 4)) * np.array([[1], [10], [100], [1], [5], [50]]))
    a = sk.value_srd(X, reference="mean", scaling="row-range")
    lo, hi = X.min(axis=1), X.max(axis=1)
    Xs = X.sub(lo, axis=0).div(hi - lo, axis=0)
    b = sk.value_srd(Xs, reference="mean")
    assert np.allclose(a.srd, b.srd)
