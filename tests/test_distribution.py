import itertools
import math

import numpy as np
import pytest

import srdkit as sk
from srdkit import distribution as dist
from srdkit.ranking import rank_vector


@pytest.mark.parametrize("n", range(2, 9))
def test_exact_no_ties_matches_enumeration(n):
    d = dist.footrule_null_exact(n=n, exact=True)
    e = dist.footrule_null_enumerate(n=n)
    assert d.counts == e.counts
    assert sum(d.counts) == math.factorial(n)
    assert np.allclose(d.values, e.values)


def test_known_footrule_counts():
    # OEIS A062869, rows 3-5
    assert dist.footrule_null_exact(n=3, exact=True).counts == [1, 2, 3]
    assert dist.footrule_null_exact(n=4, exact=True).counts == [1, 3, 7, 9, 4]
    assert dist.footrule_null_exact(n=5, exact=True).counts == [1, 4, 12, 24, 35, 24, 20]


def test_exact_with_ties_matches_enumeration():
    rng = np.random.default_rng(11)
    for _ in range(120):
        n = int(rng.integers(2, 9))
        x = rank_vector(rng.integers(0, 4, n))
        y = rank_vector(rng.integers(0, 5, n))
        d = dist.footrule_null_exact(x, y, exact=True)
        e = dist.footrule_null_enumerate(x, y)
        assert d.counts == e.counts
        f = dist.footrule_null_exact(x, y)
        assert np.allclose(f.probs, e.probs)
        assert np.allclose(f.values, e.values)


@pytest.mark.parametrize("n", [5, 10, 40, 120])
def test_moments_closed_form(n):
    m, v = dist.footrule_null_moments(n=n)
    assert m == pytest.approx((n * n - 1) / 3)
    assert v == pytest.approx((n + 1) * (2 * n * n + 7) / 45)
    d = dist.footrule_null_exact(n=n)
    assert d.mean == pytest.approx(m, rel=1e-9)
    assert d.std ** 2 == pytest.approx(v, rel=1e-7)


def test_moments_with_ties_match_exact():
    x = rank_vector([1, 1, 2, 3, 3, 3, 4, 5, 6, 6])
    y = rank_vector([1, 2, 2, 3, 4, 5, 6, 7, 7, 8])
    m, v = dist.footrule_null_moments(x, y)
    d = dist.footrule_null_exact(x, y)
    assert d.mean == pytest.approx(m)
    assert d.std ** 2 == pytest.approx(v)


def test_monte_carlo_close_to_exact():
    x = rank_vector([1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 9, 10])
    e = dist.footrule_null_exact(x, None, n=12)
    mc = dist.footrule_null_monte_carlo(x, None, n=12, n_sim=60_000, option="d", random_state=0)
    assert mc.mean == pytest.approx(e.mean, rel=0.01)
    assert mc.ppf(0.05) == pytest.approx(e.ppf(0.05), abs=2.0)
    for opt in ("n", "r", "f"):
        assert dist.footrule_null_monte_carlo(n=8, n_sim=2000, option=opt, random_state=1).mean == pytest.approx(21, rel=0.05)
    t = dist.footrule_null_monte_carlo(n=8, n_sim=2000, option="t", tie_probability=0.3, random_state=1)
    assert t.kind == "monte-carlo"


def test_normal_approximation_and_dispatch():
    nd = sk.null_distribution(n=300)
    assert nd.kind == "normal"
    assert nd.cdf(nd.mean) == pytest.approx(0.5)
    ex = sk.null_distribution(n=30)
    assert ex.kind == "exact"
    p = ex.percentiles()
    assert p["XX1"] < p["Q1"] <= p["Med"] <= p["Q3"] < p["XX19"]


def test_cdf_sf_consistency():
    d = dist.footrule_null_exact(n=7)
    for v in d.values:
        assert d.cdf(v) + d.sf(v) == pytest.approx(1 + d.probs[d.values == v].sum())


def _enum(n, f):
    out = {}
    for p in itertools.permutations(range(1, n + 1)):
        k = f(np.array(p, float), np.arange(1, n + 1, dtype=float))
        out[k] = out.get(k, 0) + 1
    return [out[k] for k in sorted(out)]


@pytest.mark.parametrize("n", [3, 4, 5, 6])
def test_other_exact_nulls(n):
    assert dist.kendall_null_exact(n).counts == _enum(n, sk.distances.kendall)
    assert [c for c in dist.cayley_null_exact(n).counts if c] == _enum(n, sk.distances.cayley)
    assert [c for c in dist.hamming_null_exact(n).counts if c] == _enum(n, sk.distances.hamming)


def test_percentile_table():
    tab = sk.percentile_table(range(4, 9))
    assert list(tab.index) == [4, 5, 6, 7, 8]
    assert (tab["XX1"] < tab["XX19"]).all()
