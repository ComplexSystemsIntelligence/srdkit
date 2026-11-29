import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import pytest  # noqa: E402

import srdkit as sk  # noqa: E402
from srdkit import viz  # noqa: E402


@pytest.fixture(autouse=True)
def close():
    yield
    plt.close("all")


def test_basic_plots():
    X, y = sk.datasets.small_example()
    r = sk.srd(X, reference=y.to_numpy())
    v = r.validate()
    for show in ("cumulative", "density", None):
        assert viz.plot_srd(r, v, show=show) is not None
    assert viz.plot_distribution(v.distribution, values={"M2": 0.15}) is not None
    assert viz.plot_heatmap(sk.pairwise_srd(X), cluster=True) is not None
    assert viz.plot_contributions(r) is not None
    assert viz.plot_rank_flow(r) is not None
    cv = r.cross_validate(n_folds=8, random_state=0)
    assert viz.plot_cv(cv) is not None
    assert viz.plot_cd(cv.friedman()) is not None
    assert viz.plot_constellation(sk.constellation(X, y.to_numpy()), percentiles=v.percentiles) is not None
    assert viz.plot_srd_map(sk.srd_map(X, y.to_numpy())) is not None
    assert sk.analyze(X, reference=y.to_numpy()).plot() is not None


def test_application_plots():
    D = sk.datasets.make_decision_problem(25, 6, random_state=0)
    pr = sk.promethee_flows(D)
    assert viz.plot_gaia(sk.gaia(pr), phi=pr.phi) is not None
    out = sk.nmf_srd_ranking(D, 2)
    assert viz.plot_pareto_layers(out["scores"], out["rank"]) is not None
    assert viz.plot_dendrogram(D) is not None
    assert viz.plot_parallel(D, method="tsp") is not None
    seq = sk.datasets.make_ranking_sequence(T=30, n=8, change_points=(15,), random_state=0)
    seg = sk.segment_rankings(seq.to_numpy(), n_segments=2)
    assert viz.plot_ranking_sequence(seg) is not None
    assert viz.plot_change_score(sk.change_score(seq.to_numpy(), 4), change_points=seg.change_points) is not None
    Xm, t = sk.datasets.make_method_comparison(30, random_state=0)
    assert viz.plot_local_profile(sk.local_srd_profile(Xm, t.to_numpy(), window=10)) is not None
    r = sk.srd(Xm, reference=t.to_numpy())
    seg2 = sk.displacement_segmentation(Xm, "M3", reference=t.to_numpy())
    assert viz.plot_displacement(r, "M3", segments=seg2) is not None
    assert viz.plot_utilities(Xm["M1"], {"minmax": sk.utility.minmax, "ecdf": sk.utility.ecdf}) is not None
    assert viz.plot_power(sk.power_analysis((5, 10), (0.5,), n_sim=100, random_state=0)) is not None
    inf = sk.object_influence(Xm.iloc[:12], t.to_numpy()[:12])
    assert viz.plot_influence(inf) is not None
    long = sk.anova.multilevel_cv(Xm, folds=(5, 7))
    assert viz.plot_anova_means(long, "solution", by="n_folds") is not None
