> Classical “objective” criterion weights of a decision matrix (rows = alternatives). "equal"; "entropy" (Shannon entropy of the column shares of the min-max normalized values, w_jpropto 1-E_j; Hwang and Yoon, 1981);

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.objective_weights.html

# srdkit.mcda.objective_weights

srdkit.mcda.objective_weights(*X*, *method='entropy'*, *directions=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/mcda.html#objective_weights)

Classical “objective” criterion weights of a decision matrix (rows = alternatives).

`"equal"`; `"entropy"` (Shannon entropy of the column shares of the min-max normalized values, $w_j\propto 1-E_j$; Hwang and Yoon, 1981); `"std"` (standard deviation of the normalized values); `"critic"` ($w_j\propto\sigma_j\sum_k(1-r_{jk})$; Diakoulaki, Mavrotas and Papayannakis, 1995). Different schemes give different weights and often different rankings — the reason why Héberger (2026) regards the choice among them as subjective, and why SRD-based weights taken from the data are offered in [`srdkit.weights`](https://complexsystemsintelligence.github.io/srdkit/api/weights.html#module-srdkit.weights).

```
>>> objective_weights([[1, 10], [2, 10], [3, 11]], "std").round(3).tolist()
[0.464, 0.536]

```

## Examples using `srdkit.mcda.objective_weights`

!

[Weights taken from the data](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_07_data_driven_weights.html)

Weights taken from the data
