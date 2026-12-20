srdkit: sum of ranking differences in Python
============================================

.. image:: _static/banner.png
   :alt: srdkit
   :class: fc-banner

**srdkit** compares methods, models, laboratories, experts or alternatives fairly.
The sum of ranking differences (SRD), introduced by Héberger (2010), ranks every
solution and a reference --- a gold standard or a consensus fused from the data
--- and sums the absolute rank differences; a randomization test and
cross-validation validate the result. The package implements the complete SRD
family with exact null distributions for any number of objects and any ties, the
value-based DnE and DnM, utility-based SRD, the Promethee link, NMF-based
many-objective ranking, SRD-ordered parallel coordinates, weights taken from the
data, and Héberger's statistically tested consensus of complementary methods as
a standard for multicriteria decision making --- together with new tools for
segmentation, representation, diagnostics and reporting.

.. grid:: 1 2 2 3
   :gutter: 3

   .. grid-item-card:: SRD and references
      :link: api/core
      :link-type: doc

      SRD with mid-ranks for ties, every data-fusion rule, footrule and Kemeny
      consensus references, leave-one-out references, pairwise SRD.

   .. grid-item-card:: Validation
      :link: api/validation
      :link-type: doc

      Exact null distribution for any ties, exact moments, CRRN, cross-validation
      with Wilcoxon, Dietterich, Alpaydin and Nadeau--Bengio tests, Friedman,
      letter displays, SRD-ANOVA, power.

   .. grid-item-card:: The SRD family
      :link: api/value
      :link-type: doc

      Kendall, Cayley, Ulam, Hamming and other rank distances, weighted and top-k
      SRD, soft ranks, DnE and DnM, utility-based SRD.

   .. grid-item-card:: Decision making
      :link: api/framework
      :link-type: doc

      MCDM methods and their consensus, Promethee and P-SRD, NMF-SRD, post-Pareto
      analysis, data-driven weights, the seven-method consensus framework.

   .. grid-item-card:: Visualization
      :link: auto_examples/05_visualization/index
      :link-type: doc

      SRD plots, contributions, heatmaps and dendrograms, SRD-ordered parallel
      coordinates, SRD maps and constellations.

   .. grid-item-card:: Segmentation and fusion
      :link: api/segmentation
      :link-type: doc

      Regimes of ranking sequences, range-dependent agreement, model-merit
      fusion, consensus outliers, ROC thresholds, GPCM.

   .. grid-item-card:: Diagnostics
      :link: api/diagnostics
      :link-type: doc

      Object influence, reference and tie sensitivity, noise robustness, criteria
      reduction and the one-call report.

   .. grid-item-card:: Other SRD software
      :link: software
      :link-type: doc

      Correspondence with rSRD, the Excel macro, the MATLAB codes and srdpy.

   .. grid-item-card:: The book
      :link: book
      :link-type: doc

      *Sum of Ranking Differences in Python*: methods, proofs, algorithms and
      every example of the gallery.

Quick start
-----------

.. code-block:: python

   import srdkit as sk

   X, y = sk.datasets.small_example()          # 8 objects, 5 solutions, a gold standard
   res = sk.srd(X, reference=y)                # or reference="mean", "max", "min", ...
   val = res.validate()                        # exact randomization test (CRRN)
   cv = res.cross_validate(n_folds=8)          # uncertainties, Wilcoxon tests
   print(cv.test())
   sk.viz.plot_srd(res, val)                   # the classical SRD plot

   e = sk.dne(X, reference=y)                  # beyond ranks: DnE and DnM
   fc = sk.fair_comparison(X, reference=y)     # consensus of seven methods
   rep = sk.analyze(X, reference=y)            # everything in one report

.. toctree::
   :maxdepth: 1
   :hidden:

   installation
   auto_examples/index
   api/index
   book
   software
   choosing
   citing
   changelog
