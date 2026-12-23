Other SRD software
==================

SRD has been implemented several times since 2010. The table maps the functions
of the R package `rSRD <https://cran.r-project.org/package=rSRD>`__ to ``srdkit``;
appendix B of the :doc:`book <book>` also covers the Excel macro, the MATLAB codes
and srdpy.

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - rSRD
     - srdkit
   * - ``calculateSRDValues``
     - :func:`srdkit.srd` (values in ``.srd``, normalized in ``.normalized``)
   * - ``calculateSRDDistribution``
     - :func:`srdkit.null_distribution` (exact for any ties),
       :func:`srdkit.distribution.footrule_null_monte_carlo` (options ``"n"``, ``"r"``, ``"t"``, ``"p"``, ``"d"``, ``"f"``)
   * - ``plotPermTest``
     - :func:`srdkit.viz.plot_srd`
   * - ``calculateCrossValidation``
     - :func:`srdkit.cross_validate`, :meth:`srdkit.CVResult.test`
   * - ``plotCrossValidation``
     - :func:`srdkit.viz.plot_cv`
   * - ``plotHeatmapSRD``
     - :func:`srdkit.viz.plot_heatmap` with :func:`srdkit.pairwise_srd`; :func:`srdkit.viz.plot_covat`
   * - ``utilsCreateReference``
     - :func:`srdkit.make_reference`
   * - ``utilsCalculateRank``, ``utilsRankingMatrix``
     - :func:`srdkit.ranking.rank_vector`, :func:`srdkit.rank_matrix`
   * - ``utilsMaxSRD``
     - :func:`srdkit.srd_max`
   * - ``utilsTieProbability``
     - :func:`srdkit.ranking.tie_probability`

Other implementations
---------------------

* The Excel macro of Héberger and Kollár-Hunek (with macros for DnE, DnM, PCM and GPCM): http://aki.ttk.hu/srd/
* MATLAB/Octave SRD-ordered parallel coordinates: https://github.com/abonyilab/parcoord (:func:`srdkit.parcoord.angle_order`)
* srdpy by D. Bajusz: https://github.com/davidbajusz/srdpy
* SRD online by A. Gere: https://attilagere.shinyapps.io/srdonline/
