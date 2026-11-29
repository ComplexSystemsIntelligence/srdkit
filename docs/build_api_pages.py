"""Generate docs/api/*.rst (autosummary stubs) from the public API of every module."""

from __future__ import annotations

import importlib
import inspect
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent / "api"
ROOT.mkdir(exist_ok=True)

SECTIONS = [
    ("srdkit.core", "The sum of ranking differences", "srd, the SRDResult object, pairwise SRD and the scikit-learn style estimator."),
    ("srdkit.ranking", "Ranks and ties", "Mid-ranks and other tie conventions, tie blocks, soft ranks, orientation."),
    ("srdkit.reference", "References", "Data-fusion rules, mixed and weighted references, footrule and Kemeny consensus."),
    ("srdkit.distribution", "Null distributions",
     "Exact null distributions for any ties, exact moments, Monte Carlo and normal approximations."),
    ("srdkit.validation", "Validation", "CRRN, cross-validation schemes, paired tests, Friedman test, letter displays, bootstrap."),
    ("srdkit.anova", "SRD-ANOVA", "Factorial ANOVA of cross-validated SRD values, post hoc tests, Levene's test."),
    ("srdkit.distances", "Rank distances", "Footrule, Spearman, Kendall, Cayley, Ulam, Hamming, Chebyshev, top-k and combinations."),
    ("srdkit.weighted", "Weighted and top-k SRD", "Position and object weights with exact normalization, top-k footrule."),
    ("srdkit.value", "DnE and DnM", "Value-based SRD of Héberger (2026): definitions, randomization and permutation tests."),
    ("srdkit.utility", "Utility-based SRD", "Transformations, desirabilities and aggregations of uSRD."),
    ("srdkit.promethee", "Promethee and GAIA", "Promethee II, P-SRD, GAIA, sparse GAIA and P-PFA."),
    ("srdkit.mcda", "MCDM methods", "Eleven classical MCDM methods and objective weighting schemes."),
    ("srdkit.pareto", "Pareto analysis", "Non-dominated sorting, relative entropy, hypervolume, post-Pareto SRD."),
    ("srdkit.nmf", "NMF-SRD", "Matrix factorization-based many-objective ranking."),
    ("srdkit.weights", "Weights from the data", "SRD-based weights, weighted references, self-consistent weighting, criterion weights."),
    ("srdkit.tournament", "Tournament tables", "Power-weakness ratio, smoothed PWR and threshold sequences."),
    ("srdkit.framework", "Consensus framework", "The seven-method consensus of Héberger (2026) for fair comparison, COVAT heatmaps."),
    ("srdkit.parcoord", "Parallel coordinates", "Crossings, SRD-angle, MDS and travelling-salesman orderings of axes."),
    ("srdkit.gpcm", "Pair-correlation method", "PCM, GPCM, conditional exact and Williams' tests."),
    ("srdkit.fusion", "Data fusion", "Model-merit fusion, consensus outliers, SRD-ROC."),
    ("srdkit.segmentation", "Segmentation", "Regimes of ranking sequences, change scores, range-dependent agreement."),
    ("srdkit.representation", "Representations", "SRD maps, constellations, rank profiles, fingerprints."),
    ("srdkit.clustering", "Grouping", "Dissimilarities, linkage, clusters, representatives, similarity groups."),
    ("srdkit.diagnostics", "Diagnostics", "Influence, sensitivity, noise robustness, power, criteria reduction."),
    ("srdkit.report", "Reports", "The one-call analysis and its Markdown/HTML report."),
    ("srdkit.simulate", "Simulated data", "Generators of method comparisons, decision problems and ranking sequences."),
    ("srdkit.datasets", "Data sets", "Greenhouse-gas indicators of 146 countries and small examples."),
    ("srdkit.viz", "Static visualizations", "SRD plots, distributions, heatmaps, maps, parallel coordinates and more."),
]


def kind(obj):
    if inspect.isclass(obj):
        return "class"
    if callable(obj):
        return "function"
    return "data"


def main():
    index = ["API reference", "=" * 13, "",
             "The public API of ``srdkit`` by module. Functions take the input matrix ``X`` (objects in the rows, "
             "solutions in the columns; NumPy array or pandas DataFrame) and a ``reference``. "
             "The notation is the one of the :doc:`book <../book>`.", "",
             ".. toctree::", "   :maxdepth: 1", ""]
    for modname, title, blurb in SECTIONS:
        mod = importlib.import_module(modname)
        names = list(getattr(mod, "__all__", []))
        if not names:
            names = [k for k, v in vars(mod).items() if not k.startswith("_") and (inspect.isclass(v) or inspect.isfunction(v))
                     and getattr(v, "__module__", "") == modname]
        classes = [n for n in names if kind(getattr(mod, n)) == "class"]
        funcs = [n for n in names if kind(getattr(mod, n)) == "function"]
        data = [n for n in names if kind(getattr(mod, n)) == "data"]
        slug = modname.split(".")[-1]
        lines = [f"{title}", "=" * len(title), "", f".. currentmodule:: {modname}", "",
                 f".. automodule:: {modname}", "   :no-members:", "", blurb, ""]
        for heading, items, tmpl in [("Classes", classes, "autosummary/class.rst"),
                                     ("Functions", funcs, "autosummary/function.rst"), ("Constants", data, None)]:
            if not items:
                continue
            lines += [heading, "-" * len(heading), "", ".. autosummary::", "   :toctree: generated/"]
            if tmpl:
                lines.append(f"   :template: {tmpl}")
            lines.append("")
            lines += [f"   {n}" for n in items]
            lines.append("")
        (ROOT / f"{slug}.rst").write_text("\n".join(lines))
        index.append(f"   {slug}")
    (ROOT / "index.rst").write_text("\n".join(index) + "\n")
    print("api pages written")


if __name__ == "__main__":
    main()
