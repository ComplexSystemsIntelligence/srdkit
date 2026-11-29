"""srdkit — the sum of ranking differences (SRD) in Python.

The package implements the complete SRD family and its validation:

* the classical SRD of Héberger (2010) with ties (Kollár-Hunek and Héberger, 2013),
  every reference rule and normalization (:func:`srd`, :class:`SRD`, :func:`pairwise_srd`);
* exact null distributions for any tie pattern, exact moments, Monte Carlo and
  normal approximations (:mod:`srdkit.distribution`), the CRRN randomization test
  and cross-validation with Wilcoxon, Dietterich, Alpaydin and further tests
  (:mod:`srdkit.validation`), SRD-ANOVA (:mod:`srdkit.anova`);
* SRD variants: rank distances (:mod:`srdkit.distances`), weighted and top-k SRD
  (:mod:`srdkit.weighted`), value-based DnE and DnM (:mod:`srdkit.value`), the
  utility-based uSRD (:mod:`srdkit.utility`), Promethee P-SRD and GAIA
  (:mod:`srdkit.promethee`), NMF-SRD multi-objective ranking (:mod:`srdkit.nmf`),
  SRD-ordered parallel coordinates (:mod:`srdkit.parcoord`), GPCM (:mod:`srdkit.gpcm`);
* SRD as a fusion tool (:mod:`srdkit.fusion`), MCDM methods (:mod:`srdkit.mcda`),
  Pareto analysis (:mod:`srdkit.pareto`);
* new tools: segmentation (:mod:`srdkit.segmentation`), representations
  (:mod:`srdkit.representation`), clustering (:mod:`srdkit.clustering`),
  diagnostics, power analysis and simplification (:mod:`srdkit.diagnostics`),
  one-call reports (:func:`analyze`) and visualizations (:mod:`srdkit.viz`);
* the consensus framework for a fair comparison of alternatives with seven
  complementary, statistically tested methods (:mod:`srdkit.framework`),
  tournament tables and power–weakness ratios (:mod:`srdkit.tournament`) and
  weights taken from the data (:mod:`srdkit.weights`).
"""

from . import (
    anova,
    clustering,
    datasets,
    diagnostics,
    distances,
    distribution,
    framework,
    fusion,
    gpcm,
    mcda,
    nmf,
    parcoord,
    pareto,
    promethee,
    ranking,
    reference,
    representation,
    segmentation,
    simulate,
    tournament,
    utility,
    validation,
    value,
    viz,
    weighted,
    weights,
)
from ._utils import srd_max
from ._version import __version__
from .anova import anova as srd_anova
from .clustering import representative_solutions, similarity_groups, srd_clusters, srd_linkage
from .core import SRD, SRDResult, pairwise_srd, srd
from .diagnostics import noise_robustness, object_influence, power_analysis, reduce_criteria, reference_sensitivity
from .distribution import SRDDistribution, footrule_null_exact, footrule_null_moments, null_distribution
from .framework import FairComparison, covat, fair_comparison, method_ranks
from .fusion import consensus_outliers, merit_fusion, srd_roc
from .gpcm import gpcm as gpcm_ranking
from .mcda import mcda_ranks, mcda_scores
from .nmf import nmf_srd_ranking
from .parcoord import compare_orderings, order_axes
from .pareto import nondominated_layers, post_pareto_srd
from .promethee import gaia, p_srd
from .promethee import promethee as promethee_flows
from .ranking import rank_matrix, soft_rank_matrix
from .reference import footrule_consensus, kemeny_consensus, make_reference
from .report import SRDReport, analyze, summarize
from .representation import constellation, rank_profile, soft_srd, srd_map
from .segmentation import change_score, displacement_segmentation, local_srd_profile, segment_rankings
from .tournament import pwr, pwr_sequence, spwr, tournament_table
from .utility import usrd
from .validation import CRRNResult, CVResult, bootstrap_srd, cross_validate, crrn, percentile_table
from .value import dne, dnm, value_crrn, value_srd
from .weighted import topk_srd, weighted_srd
from .weights import criterion_weights, self_weighted_srd, srd_weights, weighted_reference_srd

__all__ = [
    "__version__", "srd", "SRD", "SRDResult", "pairwise_srd", "srd_max", "make_reference", "rank_matrix",
    "soft_rank_matrix", "footrule_consensus", "kemeny_consensus",
    "null_distribution", "footrule_null_exact", "footrule_null_moments", "SRDDistribution",
    "crrn", "CRRNResult", "cross_validate", "CVResult", "bootstrap_srd", "percentile_table", "srd_anova",
    "weighted_srd", "topk_srd", "dne", "dnm", "value_srd", "value_crrn", "usrd", "promethee_flows", "p_srd", "gaia",
    "nmf_srd_ranking", "order_axes", "compare_orderings", "gpcm_ranking", "merit_fusion", "consensus_outliers", "srd_roc",
    "mcda_scores", "mcda_ranks", "nondominated_layers", "post_pareto_srd",
    "segment_rankings", "change_score", "local_srd_profile", "displacement_segmentation",
    "srd_map", "constellation", "rank_profile", "soft_srd", "srd_linkage", "srd_clusters", "representative_solutions",
    "similarity_groups", "object_influence", "reference_sensitivity", "noise_robustness", "power_analysis",
    "reduce_criteria", "analyze", "summarize", "SRDReport",
    "fair_comparison", "FairComparison", "covat", "method_ranks", "pwr", "spwr", "pwr_sequence", "tournament_table",
    "srd_weights", "self_weighted_srd", "weighted_reference_srd", "criterion_weights",
    "anova", "clustering", "datasets", "diagnostics", "distances", "distribution", "framework", "fusion", "gpcm",
    "mcda", "nmf", "parcoord", "pareto", "promethee", "ranking", "reference", "representation", "segmentation",
    "simulate", "tournament", "utility", "validation", "value", "viz", "weighted", "weights",
]
