> Diagnostics, sensitivity, power and simplification of SRD analyses. An SRD ranking of solutions is only as trustworthy as its stability under the choices and perturbations it depends on.

Source: https://complexsystemsintelligence.github.io/srdkit/api/diagnostics.html

# Diagnostics

Diagnostics, sensitivity, power and simplification of SRD analyses.

An SRD ranking of solutions is only as trustworthy as its stability under the choices and perturbations it depends on. The functions of this module answer the questions a careful analysis asks after the SRD values are computed:

- [`object_influence()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.object_influence.html#srdkit.diagnostics.object_influence) — which objects drive the result? (leave-one-object-out change of every SRD value and of the order of the solutions);

- [`reference_sensitivity()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.reference_sensitivity.html#srdkit.diagnostics.reference_sensitivity) — does the conclusion depend on the reference rule? (SRD under several references, Kendall’s coefficient of concordance *W* of the resulting orders);

- [`tie_sensitivity()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.tie_sensitivity.html#srdkit.diagnostics.tie_sensitivity) — does the tie convention matter?

- [`noise_robustness()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.noise_robustness.html#srdkit.diagnostics.noise_robustness) — how stable is the order under measurement noise? (probability that the best solution stays best, rank stability of each solution);

- [`power_analysis()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.power_analysis.html#srdkit.diagnostics.power_analysis) — how many objects are needed to recognise a solution of a given quality as better than random? (simulation with a Gaussian-copula model);

- [`reduce_criteria()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.reduce_criteria.html#srdkit.diagnostics.reduce_criteria) — which criteria can be dropped without changing the fused reference? (greedy backward elimination by SRD; simplification of the decision problem in the spirit of P-PFA).

Influence, sensitivity, noise robustness, power, criteria reduction.

## Functions

| [`kendall_w`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.kendall_w.html#srdkit.diagnostics.kendall_w)(orders) | Kendall's coefficient of concordance of rankings in the columns of `orders`(rows = items). |
|---|---|
| [`object_influence`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.object_influence.html#srdkit.diagnostics.object_influence)(X[, reference, ties]) | Leave-one-object-out influence on the scaled SRD values. |
| [`reference_sensitivity`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.reference_sensitivity.html#srdkit.diagnostics.reference_sensitivity)(X[, references, ties]) | SRD of every solution under several references and the concordance of the resulting orders. |
| [`tie_sensitivity`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.tie_sensitivity.html#srdkit.diagnostics.tie_sensitivity)(X[, reference, methods]) | Scaled SRD under different tie conventions. |
| [`noise_robustness`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.noise_robustness.html#srdkit.diagnostics.noise_robustness)(X[, reference, noise, ...]) | Stability of the SRD order under Gaussian noise added to every value. |
| [`power_analysis`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.power_analysis.html#srdkit.diagnostics.power_analysis)([n_values, rho_values, ...]) | Probability that a solution is found better than random (below XX1) by CRRN. |
| [`required_n`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.required_n.html#srdkit.diagnostics.required_n)(rho[, power, alpha, n_max, ...]) | Smallest number of objects for which a solution with correlation `rho` is detected with the given power. |
| [`reduce_criteria`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.reduce_criteria.html#srdkit.diagnostics.reduce_criteria)(X[, reference, tolerance, ...]) | Greedy backward elimination of criteria that do not change the fused reference. |
