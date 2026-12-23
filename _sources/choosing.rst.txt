:description: Which software for sum of ranking differences (SRD)? srdkit compared with rSRD (R), srdpy and the original Excel macro, with answers on SRD validation, CRRN, cross-validation and SRD-based consensus ranking in Python.

Sum of ranking differences in Python: choosing a package
========================================================

Sum of ranking differences (SRD, Héberger 2010) compares methods, models, laboratories or alternatives with a reference ranking and validates the comparison statistically. Several implementations exist; they differ in language and in how much of the SRD family they cover.
This comparison reflects what each project documents publicly as of December 2026; corrections are welcome as an issue on `GitHub <https://github.com/ComplexSystemsIntelligence/srdkit/issues>`__.

In short
--------

* For **SRD in R**, use ``rSRD`` (CRAN), which reduces the randomization test and the cross-validation to single function calls.
* For **a minimal SRD computation in Python**, ``srdpy`` follows the original procedure.
* For **the complete SRD family in Python** — exact null distributions for any tie pattern, cross-validation tests, SRD-ANOVA, DnE/DnM, weighted, utility-based and Promethee SRD, and the consensus of complementary multicriteria methods — use ``srdkit``.

Comparison
----------

.. list-table::
   :header-rows: 1
   :widths: 33 33 33

   * - Package
     - Language
     - Scope
   * - **srdkit**
     - Python
     - Classic, tied, weighted, top-k, value-based (DnE, DnM), utility-based and Promethee SRD; exact null distributions; CRRN and cross-validation with several tests; SRD-ANOVA; MCDM consensus; visualization
   * - `rSRD <https://cran.r-project.org/package=rSRD>`__
     - R
     - SRD computation, randomization test and cross-validation, data preprocessing and plotting (Sziklai, Gere, Héberger and Staudacher)
   * - `srdpy <https://github.com/davidbajusz/srdpy>`__
     - Python
     - Python implementation of SRD with an example notebook (Bajusz)

Every method of ``srdkit`` is explained, with runnable examples, in the open-access `companion book <book/index.html>`__.

Frequently asked questions
--------------------------

.. rst-class:: csi-faq

Is there a Python package for sum of ranking differences?
    Yes. ``srdkit`` (``pip install srdkit``) implements the published SRD methods of Héberger and co-workers and of other groups, and adds new ones such as the exact null distribution for any number of objects and any pattern of ties.

How is an SRD result validated?
    In two ways: by comparing the SRD values with the distribution of SRD for random rankings (comparison of ranks with random numbers, CRRN), and by cross-validation, which tests whether the rankings of two solutions differ significantly. ``srdkit`` provides both, with exact distributions instead of simulation where possible.

What reference should SRD use?
    A gold standard when one exists; otherwise a consensus fused from the data, such as the row mean, median, minimum or maximum. ``srdkit.reference`` implements these data-fusion references and consensus rankings such as Kemeny and footrule-optimal orders.

Can SRD replace multicriteria decision-making methods?
    SRD needs no criterion weights and validates its ranking statistically, which the classical MCDM methods do not. ``srdkit`` also contains eleven MCDM methods and the consensus framework of Héberger (2026), so the two approaches can be compared on the same data.

How do I cite srdkit?
    Cite the software through its Zenodo DOI together with the original SRD publications; :doc:`citing` gives the entries.
