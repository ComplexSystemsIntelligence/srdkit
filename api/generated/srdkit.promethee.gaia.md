> GAIA plane: principal components of the unicriterion net flow matrix. flows is a PrometheeResult or an (alternatives x criteria) flow matrix.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.gaia.html

# srdkit.promethee.gaia

srdkit.promethee.gaia(*flows*, *weights=None*, *n_components=2*, *sparse_nonzero=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/promethee.html#gaia)

GAIA plane: principal components of the unicriterion net flow matrix.

`flows` is a [`PrometheeResult`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.PrometheeResult.html#srdkit.promethee.PrometheeResult) or an (alternatives x criteria) flow matrix. With `sparse_nonzero` the loadings are sparse (P-sPCA): every component keeps that many criteria (truncated power method).
