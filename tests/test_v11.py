"""Tests of the additions of version 1.1."""

import numpy as np
import pytest

import srdkit as sk
from srdkit import distances as D


@pytest.mark.parametrize("n", [5, 8, 9, 10, 13, 20])
def test_brackets_enclose_percentiles_and_match_verdicts(n):
    d = sk.null_distribution(n=n)
    br = d.brackets(0.05, normalized=False)
    lo_out, lo_in = br["lower"]
    hi_in, hi_out = br["upper"]
    assert d.cdf(lo_out) <= 0.05 + 1e-12 < d.cdf(lo_in)
    if np.isfinite(hi_out):
        assert d.sf(hi_out) <= 0.05 + 1e-12 < d.sf(hi_in)
    p = d.percentiles(normalized=False)
    assert lo_out <= p["XX1"] <= lo_in
    assert p["XX1"] == pytest.approx(0.5 * (lo_out + lo_in))
    old = d.percentiles(normalized=False, method="ppf")
    assert old["XX1"] == lo_in  # srdkit 1.0 reported the inner value


def test_scaled_lattice_and_mean_parity():
    for n in (9, 10):
        d = sk.footrule_null_exact(n=n)
        assert np.all(d.values % 2 == 0)
        step = np.diff(d.normalized_values)
        assert np.allclose(step, 2 / sk.srd_max(n))
    assert sk.null_distribution(n=9).mean / sk.srd_max(9) == pytest.approx(2 / 3)
    assert sk.null_distribution(n=10).mean / sk.srd_max(10) == pytest.approx(2 / 3 * (1 - 1 / 100))


def test_scaled_alias():
    X, y = sk.datasets.small_example()
    r = sk.srd(X, reference=y)
    assert r.scaled.equals(r.normalized)


def test_correlation_distances_and_metric_check():
    assert D.check_metric("footrule", n=5)["metric"]
    assert D.check_metric("euclidean", n=4, ties=True)["metric"]
    assert not D.check_metric("spearman", n=5)["metric"]
    half = D.correlation_distance("spearman", "half")
    assert not D.check_metric(half, n=5)["metric"]
    assert D.check_metric(D.correlation_distance("spearman", "sqrt"), n=5)["metric"]
    kt = D.correlation_distance("kendall", "half")
    assert D.check_metric(kt, n=5)["metric"]
    assert not D.check_metric(kt, n=4, ties=True)["metric"]
    ab = D.check_metric(D.correlation_distance("spearman", "abs"), n=5)
    assert ab["zero_pairs"] > 0
    r = np.arange(1, 7.0)
    assert half(r, r[::-1]) == pytest.approx(1.0)
    assert kt(r, r) == pytest.approx(0.0)
    assert D.euclidean(r, r[::-1]) == pytest.approx(np.sqrt(D.spearman(r, r[::-1])))


def test_bundesliga_reproduces_rsrd():
    X, pts = sk.datasets.load_bundesliga()
    r = sk.srd(X, reference=pts)
    expected = {"possession": 0.315, "shots": 0.340, "passes": 0.395, "dribbles": 0.605, "offsides": 0.660,
                "cards": 0.704, "fouls": 0.889}
    for k, v in expected.items():
        assert r.normalized[k] == pytest.approx(v, abs=5e-4)


def test_leiden_ranking_loader():
    fr = sk.datasets.load_leiden_ranking("fractional")
    fu = sk.datasets.load_leiden_ranking("full")
    assert fr.shape[0] == fu.shape[0] == 1176
    ind = sum(sk.datasets.LEIDEN_GROUPS.values(), [])
    assert set(ind) <= set(fr.columns)
    # only the impact indicators depend on the counting method
    assert np.allclose(fr["PP_OA"], fu.loc[fr.index, "PP_OA"])
    assert not np.allclose(fr["PP_top10"], fu.loc[fr.index, "PP_top10"])
