> Reference (gold standard, benchmark) construction. SRD measures every solution against a reference vector y.

Source: https://complexsystemsintelligence.github.io/srdkit/api/reference.html

# References

Reference (gold standard, benchmark) construction.

SRD measures every solution against a reference vector $\mathbf{y}$. When a known standard exists (a certified value, a measured property, the true class of a sample) it is passed as an external vector. Otherwise the reference is *fused* from the data row by row (Héberger, 2010; Héberger and Kollár-Hunek, 2019): the row mean (random errors cancel), the row median (robust to outliers), the row minimum (errors, residuals, PRESS) or maximum (accuracies, correlation coefficients), or a different rule for every row (`"mixed"`).

Beyond the classical rules this module offers

- rank aggregates: the Borda (mean-rank) reference, the footrule-optimal consensus ranking computed exactly as a linear assignment problem (Dwork et al., 2001), and the Kemeny (Kendall-optimal) consensus (exact dynamic programming over subsets for $n\le 16$ objects, local search above);

- a first-principal-component reference;

- leave-one-out (jackknife) references: the reference of solution $j$ is fused from the other solutions only, which removes the self-influence of a solution on a reference built with its own participation.

Data-fusion rules, mixed and weighted references, footrule and Kemeny consensus.

## Functions

| [`footrule_consensus`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.reference.footrule_consensus.html#srdkit.reference.footrule_consensus)(R) | Footrule-optimal consensus ranking of the columns of a rank matrix. |
|---|---|
| [`kemeny_consensus`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.reference.kemeny_consensus.html#srdkit.reference.kemeny_consensus)(R[, method, max_exact]) | Kemeny (Kendall-distance optimal) consensus ranking of the columns of `R`. |
| [`make_reference`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.reference.make_reference.html#srdkit.reference.make_reference)(X[, method, weights, ...]) | Build the reference vector (or one reference per column for `"loo-*"`). |
| [`reference_name`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.reference.reference_name.html#srdkit.reference.reference_name)(method) | A short label of a reference specification (used in tables and plots). |
