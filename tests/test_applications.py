import itertools

import numpy as np
import pytest

import srdkit as sk


def test_mcda_scores_agree_on_dominant_alternative():
    D = sk.datasets.make_decision_problem(20, 6, conflict=0.0, random_state=0)
    D.loc["BEST"] = D.max() + 1
    S = sk.mcda_scores(D)
    assert (S.idxmax() == "BEST").all()
    R = sk.mcda_ranks(D)
    assert (R.loc["BEST"] == 1).all()


def test_pareto_tools():
    F = np.array([[1, 5], [2, 4], [3, 3], [2, 2], [1, 1], [4, 1]], dtype=float)
    lay = sk.nondominated_layers(F)
    assert lay.tolist() == [0, 0, 0, 1, 2, 0]
    assert sk.pareto.hypervolume([[2, 1], [1, 2]], reference_point=[0, 0]) == pytest.approx(3.0)
    assert sk.pareto.relative_entropy([0, 1, 2, 3]) == pytest.approx(1.0)
    pp = sk.post_pareto_srd(sk.datasets.make_decision_problem(25, 3, random_state=1))
    assert pp["best"] in pp["pareto"].index


def test_nmf_and_ranking():
    D = sk.datasets.make_decision_problem(40, 8, random_state=2)
    W, H, res = sk.nmf.nmf((D - D.min()) / (D.max() - D.min()), 2)
    assert (W >= 0).all() and (H >= 0).all() and res < 0.6
    out = sk.nmf_srd_ranking(D, 2)
    assert out["rank"].min() == 0
    assert 0 < out["relative_entropy"] <= 1
    pca = sk.nmf.pca_pareto_ranking(D)
    assert pca["scores"].shape == (40, 2)


def test_parcoord_crossings_and_orders():
    rng = np.random.default_rng(0)
    a, b = rng.permutation(15), rng.permutation(15)
    assert sk.parcoord.crossings(a, b) == sk.distances.kendall(a + 1.0, b + 1.0)
    assert sk.parcoord.kendall_crossings(a, b) == pytest.approx(sk.parcoord.crossings(a, b))
    Xc, yc = sk.datasets.load_co2(return_reference=True)
    sub = Xc.iloc[:, :7]
    tab = sk.compare_orderings(sub, reference=yc.to_numpy())
    assert tab.loc["tsp-crossings", "crossings"] <= tab.loc["alphabetical", "crossings"]
    order, pos = sk.order_axes(sub, "angle", yc.to_numpy())
    assert "reference" in order and len(order) == 8
    assert pos[order.index("reference")] == 0


def test_tsp_exact_is_optimal():
    rng = np.random.default_rng(3)
    X = rng.normal(size=(20, 6))
    order, _ = sk.parcoord.tsp_order(X)
    D = sk.pairwise_srd(X).to_numpy()
    cols = [f"c{j + 1}" for j in range(6)]
    idx = [cols.index(c) for c in order]
    best = min(sum(D[p[k], p[k + 1]] for k in range(5)) for p in itertools.permutations(range(6)))
    assert sum(D[idx[k], idx[k + 1]] for k in range(5)) == pytest.approx(best)


def test_gpcm_prefers_better_predictor():
    rng = np.random.default_rng(0)
    y = rng.normal(size=40)
    X = np.column_stack([y + rng.normal(0, 0.2, 40), y + rng.normal(0, 1.5, 40), rng.normal(size=40)])
    out = sk.gpcm_ranking(X, y)
    assert out["ranking"].index[0] == "c1"
    t = sk.gpcm.pcm_table(X[:, 0], X[:, 1], y)
    assert sum(t.values()) <= 40 * 39 / 2


def test_fusion_tools():
    M = sk.datasets.calibration_merits(random_state=0)
    f = sk.merit_fusion(M)
    assert f["best"] in M.columns and f["best"] in f["equivalent"]
    O, true = sk.datasets.outlier_measures(random_state=0)
    out = sk.consensus_outliers(O)
    assert set(out["outliers"]) <= set(O.columns)
    assert len(set(out["outliers"]) & set(true)) >= 1
    roc = sk.srd_roc([0.1, 0.2, 0.15], [0.5, 0.6, 0.3])
    assert roc["auc"] == pytest.approx(1.0)
    mf = sk.fusion.merits_from_cv({"a": [1, 2, 3], "b": [1, 1, 1]}, [1, 2, 3])
    assert mf.loc["RMSE", "a"] == 0


def test_segmentation_recovers_change_points():
    seq = sk.datasets.make_ranking_sequence(T=45, n=10, change_points=(15, 30), theta=1.5, random_state=0)
    seg = sk.segment_rankings(seq.to_numpy(), n_perm=9)
    assert seg.change_points == [15, 30]
    seg2 = sk.segment_rankings(seq.to_numpy(), n_segments=3, consensus="borda")
    assert seg2.n_segments == 3
    cs = sk.change_score(seq.to_numpy(), 5)
    assert int(np.nanargmax(cs.to_numpy())) in range(12, 34)
    b, means = sk.segmentation.piecewise_constant(np.r_[np.zeros(10), np.ones(10) * 5], 2)
    assert b == [0, 10, 20]


def test_local_profile_and_displacement():
    Xm, t = sk.datasets.make_method_comparison(40, noise=(0.2, 0.5), random_state=0)
    prof = sk.local_srd_profile(Xm, reference=t.to_numpy(), window=10, step=5)
    assert prof.shape[1] == 2 and prof.to_numpy().max() <= 1
    seg = sk.displacement_segmentation(Xm, "M2", reference=t.to_numpy(), n_segments=3)
    assert seg["n"].sum() == 40
    assert seg["share_of_srd"].sum() == pytest.approx(1.0)


def test_representations():
    Xm, t = sk.datasets.make_method_comparison(25, random_state=0)
    mp = sk.srd_map(Xm, t.to_numpy())
    assert np.allclose(mp.loc["reference"], 0)
    assert mp.attrs["stress"] >= 0
    cs = sk.constellation(Xm, t.to_numpy())
    res = sk.srd(Xm, reference=t.to_numpy())
    assert np.allclose(cs["radius"].sort_index(), res.normalized.sort_index())
    rp = sk.rank_profile(Xm, t.to_numpy())
    assert set(rp.columns) >= {"object", "solution", "rank", "reference_rank", "difference"}


def test_clustering_and_diagnostics():
    D = sk.datasets.make_decision_problem(30, 8, random_state=0)
    cl = sk.srd_clusters(D, 2)
    assert set(cl.unique()) == {1, 2}
    rep = sk.representative_solutions(D, 2)
    assert rep["medoid"].nunique() == 2
    X, y = sk.datasets.small_example()
    inf = sk.object_influence(X, y.to_numpy())
    assert inf["delta"].shape == (8, 5)
    rs = sk.reference_sensitivity(X)
    assert 0 <= rs["kendall_w"] <= 1
    nr = sk.noise_robustness(X, y.to_numpy(), n_rep=50, random_state=0)
    assert nr["table"]["p_best"].sum() == pytest.approx(1.0)
    pw = sk.power_analysis((10, 40), (0.6,), n_sim=300, random_state=0)
    assert pw.iloc[1, 0] > pw.iloc[0, 0]
    red = sk.reduce_criteria(D, tolerance=0.2)
    assert len(red["kept"]) >= 2
    assert sk.diagnostics.tie_sensitivity(X).shape == (5, 4)


def test_report():
    X, y = sk.datasets.small_example()
    rep = sk.analyze(X, reference=y.to_numpy(), diagnostics=True)
    md = rep.to_markdown()
    assert "SRD analysis" in md and "M1" in md
    assert "<table" in rep.to_html()
    assert {"verdict", "group"} <= set(rep.table.columns)
