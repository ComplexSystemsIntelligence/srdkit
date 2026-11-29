"""Static visualizations of SRD analyses (matplotlib). Every function returns the ``Axes`` (or ``Figure``) and accepts ``ax=``."""

from .applications import (
    plot_change_score,
    plot_displacement,
    plot_gaia,
    plot_local_profile,
    plot_pareto_layers,
    plot_ranking_sequence,
    plot_utilities,
)
from .basic import plot_contributions, plot_distribution, plot_heatmap, plot_rank_flow, plot_report, plot_srd
from .framework import (
    plot_consensus,
    plot_covat,
    plot_fair_comparison,
    plot_method_parallel,
    plot_pwr_sequence,
    plot_weights,
)
from .maps import plot_constellation, plot_dendrogram, plot_parallel, plot_srd_map
from .validation import plot_anova_means, plot_cd, plot_cv, plot_influence, plot_power

__all__ = [
    "plot_srd", "plot_distribution", "plot_heatmap", "plot_contributions", "plot_rank_flow", "plot_report",
    "plot_cv", "plot_cd", "plot_anova_means", "plot_influence", "plot_power",
    "plot_srd_map", "plot_constellation", "plot_dendrogram", "plot_parallel",
    "plot_local_profile", "plot_ranking_sequence", "plot_change_score", "plot_gaia", "plot_pareto_layers",
    "plot_utilities", "plot_displacement",
    "plot_covat", "plot_consensus", "plot_method_parallel", "plot_fair_comparison", "plot_pwr_sequence", "plot_weights",
]
