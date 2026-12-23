> Outlier measures (rows) of simulated samples (columns) with planted outliers. Measures: Hotelling’s T^2 and Q residuals of PCA models with 2, 3 and 4 components, Mahalanobis distance, distance to the median and the k-nearest…

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.outlier_measures.html

# srdkit.datasets.outlier_measures

srdkit.datasets.outlier_measures(*n_samples=40*, *n_features=10*, *n_outliers=4*, *random_state=0*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/datasets.html#outlier_measures)

Outlier measures (rows) of simulated samples (columns) with planted outliers.

Measures: Hotelling’s T^2 and Q residuals of PCA models with 2, 3 and 4 components, Mahalanobis distance, distance to the median and the k-nearest neighbour distance (k = 3, 5). Returns the measure table and the names of the planted outliers.

## Examples using `srdkit.datasets.outlier_measures`

!

[Consensus outliers and one-class decisions](https://complexsystemsintelligence.github.io/srdkit/auto_examples/07_fusion/plot_02_outliers_and_roc.html)

Consensus outliers and one-class decisions
