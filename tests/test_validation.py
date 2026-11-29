import numpy as np
import pandas as pd
import pytest

import srdkit as sk
from srdkit.validation import compact_letters


@pytest.fixture
def example():
    return sk.datasets.small_example()


def test_crrn_verdicts(example):
    X, y = example
    v = sk.crrn(X, reference=y.to_numpy())
    assert v.table.loc["M1", "verdict"] == "similar"
    assert v.table.loc["M4", "verdict"] == "random"
    assert v.table.loc["M5", "verdict"] == "reversed"
    assert (v.table["p_lower"].between(0, 1)).all()
    common = sk.crrn(X, reference=y.to_numpy(), per_column=False)
    assert common.table["verdict"].tolist() == v.table["verdict"].tolist()


@pytest.mark.parametrize("scheme", ["random", "kfold", "contiguous", "loo", "bootstrap", "5x2"])
def test_cv_schemes(example, scheme):
    X, y = example
    cv = sk.cross_validate(X, reference=y.to_numpy(), scheme=scheme, n_folds=5, random_state=0)
    assert cv.folds.shape[1] == 5
    assert cv.folds.to_numpy().min() >= 0 and cv.folds.to_numpy().max() <= 1
    s = cv.summary()
    assert list(s.columns[:2]) == ["full", "min"]
    if scheme == "5x2":
        assert cv.complement is not None
        for t in ("dietterich", "alpaydin"):
            out = cv.test(test=t)
            assert out["p"].between(0, 1).all()
    else:
        with pytest.raises(ValueError):
            cv.test(test="dietterich")


def test_tests_and_groups(example):
    X, y = example
    cv = sk.cross_validate(X, reference=y.to_numpy(), n_folds=8, random_state=1)
    for t in ("wilcoxon", "sign", "permutation", "nadeau-bengio"):
        out = cv.test(test=t, pairs="all", correction="holm")
        assert len(out) == 10
        assert (out["p_adj"] >= out["p"] - 1e-12).all()
    g = cv.groups()
    assert g["M1"] != g["M5"]
    fr = cv.friedman()
    assert fr["p"] < 0.05 and fr["cd"] > 0


def test_compact_letters():
    order = ["a", "b", "c", "d"]
    g = compact_letters(order, {("a", "c"), ("a", "d"), ("b", "d")})
    assert set(g["a"]) & set(g["b"])
    assert not (set(g["a"]) & set(g["c"]))
    assert not (set(g["b"]) & set(g["d"]))
    assert set(g["c"]) & set(g["d"])


def test_bootstrap_and_classify(example):
    X, y = example
    b = sk.bootstrap_srd(X, reference=y.to_numpy(), n_boot=100, random_state=0)
    assert (b["lower"] <= b["upper"]).all()
    assert sk.validation.classify([0.0, 0.66, 1.0], n=10) == ["similar", "random", "reversed"]


def test_external_reference_subset_in_cv():
    Xm, t = sk.datasets.make_method_comparison(20, random_state=0)
    cv = sk.cross_validate(Xm, reference=t.to_numpy(), scheme="kfold", n_folds=4, random_state=0)
    assert cv.n_folds == 4
    assert isinstance(cv.folds, pd.DataFrame)


def test_anova_matches_one_way():
    from scipy import stats

    rng = np.random.default_rng(0)
    df = pd.DataFrame({"srd": np.concatenate([rng.normal(m, 1, 8) for m in (0, 0.5, 2)]),
                       "solution": np.repeat(["a", "b", "c"], 8)})
    tab = sk.srd_anova(df, factors=["solution"])
    f, p = stats.f_oneway(*[g.srd for _, g in df.groupby("solution")])
    assert tab.loc["solution", "F"] == pytest.approx(f)
    assert tab.loc["solution", "p"] == pytest.approx(p)
    ph = sk.anova.posthoc(df, "solution")
    assert len(ph) == 3
    for m in ("bonferroni", "scheffe"):
        assert sk.anova.posthoc(df, "solution", method=m)["p"].between(0, 1).all()
    assert 0 <= sk.anova.levene(df, "solution")[1] <= 1


def test_multilevel_cv_anova(example):
    X, y = example
    long = sk.anova.multilevel_cv(X, reference="mean", folds=(5, 7))
    tab = sk.srd_anova(long, factors=["cv_variant", "n_folds", "solution"], interactions=2)
    assert "solution" in tab.index and "Residual" in tab.index
    assert tab.loc["solution", "p"] < 0.05
