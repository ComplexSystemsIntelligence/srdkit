# 9 Diagnostics, simplification and reporting

> An SRD ordering is only as trustworthy as its stability under the choices and perturbations it depends on: a few influential objects, the rule that fused the reference, the tie convention, measurement noise.

Source: https://complexsystemsintelligence.github.io/srdkit/book/09-diagnostics-simplification-and-reporting.html

## Chapter 9
Diagnostics, simplification and reporting

An SRD ordering is only as trustworthy as its stability under the choices and perturbations it depends on: a few influential objects, the rule that fused the reference, the tie convention, measurement noise. This chapter collects the checks that a careful analysis runs after the SRD values are computed, a tool that removes criteria which do not change the fused reference, and the one-call report that bundles the standard analysis. It closes with a checklist for SRD studies.

### 9.1 Influence and sensitivity

Influential objects.object_influence leaves out every object in turn and records how much each SRD value changes and whether the order of the solutions changes. A conclusion that rests on one or two objects deserves suspicion; the influence matrix (viz.plot_influence) shows which objects they are (fig. [9.1]).

```
inf = sk.object_influence(X, reference=truth)
print("objects that change the order:", inf["order_changes"][inf["order_changes"] > 0].to_dict())

```

The reference rule. When the reference is fused from the data, the choice of the rule is part of the analysis. reference_sensitivity computes SRD under several references (mean, median, minimum, maximum, mean rank, footrule consensus) and summarizes the agreement of the resulting orders by Kendall’s coefficient of concordance W [[72](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kendall:1939:mrankings)]; W close to one means that the conclusion does not depend on the rule. Tie conventions are checked by diagnostics.tie_sensitivity in the same way.

Measurement noise.noise_robustness perturbs the data with Gaussian noise proportional to the spread of every column and reports, for every solution, the distribution of its SRD, its rank stability, and the probability that the best solution stays best.

```
rs = sk.reference_sensitivity(X)
print(rs["srd"].round(3))
print("Kendall’s W:", round(rs["kendall_w"], 3))
nr = sk.noise_robustness(X, reference=truth, noise=0.1, n_rep=300, random_state=0)
print(nr["table"].round(3))

```

![Figure 9.1](https://complexsystemsintelligence.github.io/srdkit/book/figures/08_diagnostics/plot_01_influence_sensitivity_1.png)

Figure 9.1. Five simulated methods of similar quality (20 objects). Left: change of the scaled SRD values when each object is left out (twelve most influential objects). Right: SRD values under 10% measurement noise.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/08_diagnostics/plot_01_influence_sensitivity.ipynb)[Example `plot_01_influence_sensitivity.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/08_diagnostics/plot_01_influence_sensitivity.html)

Power. A “random” verdict may simply mean too few objects. Section [3.6](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-400003.6) gives the power of CRRN as a function of the number of objects and of the correlation with the reference; diagnostics.required_n tells how many objects a planned comparison needs.

### 9.2 Simplification: fewer criteria

A decision problem with many criteria is easier to communicate when the criteria that do not change the fused reference are removed. reduce_criteria eliminates criteria greedily: at every step it drops the criterion whose removal changes the reference ranking least, measured by the scaled SRD between the references with and without it, and it stops when the change would exceed a tolerance. In the spirit of P-PFA (section [5.2](https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html#x7-590005.2)) and of the SRD-based selection of objectives before NMF (section [5.3](https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html#x7-600005.3)), the result is a smaller set of criteria with essentially the same consensus.

```
D = sk.datasets.make_decision_problem(n_alternatives=40, n_criteria=12, n_groups=3, random_state=2)
red = sk.reduce_criteria(D, reference="mean", tolerance=0.15)
print("kept:", red["kept"])
print(red["path"].round(4))

```

### 9.3 The one-call report

analyze runs the standard analysis in one call: SRD, the exact CRRN test, eight-fold cross-validation with Wilcoxon tests of neighbouring solutions and the compact letter display. The returned SRDReport prints as text, exports Markdown and HTML, and draws a summary figure (fig. [9.2]).

```
X, y = sk.datasets.small_example()
rep = sk.analyze(X, reference=y)
print(rep.to_markdown())
fig = rep.plot()

```

![Figure 9.2](https://complexsystemsintelligence.github.io/srdkit/book/figures/08_diagnostics/plot_02_reduction_and_report_1.png)

Figure 9.2. Summary figure of analyzefor the illustrative example: SRD plot with CRRN verdicts, cross-validated SRD values with Wilcoxon tests, and the letter display.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/08_diagnostics/plot_02_reduction_and_report.ipynb)[Example `plot_02_reduction_and_report.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/08_diagnostics/plot_02_reduction_and_report.html)

### 9.4 A checklist for SRD studies

The following list collects the decisions and checks discussed in the book; it can serve as a template for the methods section of an SRD study.

1.
Orientation. What are the objects (rows) and the solutions (columns)? Would the transposed problem also be meaningful (section [5.1](https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html#x7-570005.1))?

2.
Reference. Is there a gold standard? If not, which fusion rule follows from the meaning of the rows: minimum for errors, maximum for accuracies, a mixture, mean, median or a consensus ranking (section [2.3](https://complexsystemsintelligence.github.io/srdkit/book/02-foundations.html#x4-160002.3))? Is the conclusion stable under other rules (section [9.1])?

3.
Transformation. Are ranks appropriate, or does the size of the differences matter (DnE, DnM, uSRD; sections [4.4](https://complexsystemsintelligence.github.io/srdkit/book/04-the-srd-family.html#x6-480004.4) and [4.5](https://complexsystemsintelligence.github.io/srdkit/book/04-the-srd-family.html#x6-550004.5))? Are ties handled by mid-ranks?

4.
Randomization test. Which solutions are better than random, which are reversed? Use the exact distribution for the given tie pattern (section [3.2](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-310003.2)); report the number of objects and, if relevant, the power (section [3.6](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-400003.6)).

5.
Uncertainties. Which cross-validation scheme and number of folds (eight folds with Wilcoxon’s test as the default, Alpaydin’s test when false positives are costly; section [3.4](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-360003.4))? Are the differences significant, and how are multiple comparisons handled?

6.
Design. Do factors such as validation variant, preprocessing or metric matter? Use SRD-ANOVA (section [3.5](https://complexsystemsintelligence.github.io/srdkit/book/03-validation.html#x5-390003.5)).

7.
Consensus. When several MCDM methods are involved, report a tested consensus rather than one method’s ranking (section [5.7](https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html#x7-670005.7)).

8.
Stability. Do a few objects or measurement noise drive the result (section [9.1])?

9.
Visualization. SRD plot with the 5% and 95% points (drawn as the pairs of attainable values that bracket them) and the median; heatmap or map when the solutions form groups; parallel coordinates for many variables (chapter [6](https://complexsystemsintelligence.github.io/srdkit/book/06-visualization.html#x8-730006)).

10.
Reproducibility. Report the software version, the reference rule, the tie convention, the null distribution and the random seeds.

In a nutshell: Diagnostics

Leave-one-object-out influence, reference and tie sensitivity, noise robustness and power analysis tell how far an SRD ordering can be trusted. Greedy elimination by SRD removes criteria that do not change the fused reference. analyze bundles the standard analysis into a report, and the checklist above lists the decisions an SRD study should state.
