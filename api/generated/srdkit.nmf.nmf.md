> Non-negative matrix factorization X ~ W H with optional L2 penalties. Returns W (n x p scores), H (p x m loadings) and the relative residual. The best of n_init random initializations is kept.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.nmf.nmf.html

# srdkit.nmf.nmf

srdkit.nmf.nmf(*X*, *n_components=2*, *alpha=0.0*, *beta=0.0*, *max_iter=2000*, *tol=1e-08*, *random_state=0*, *n_init=5*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/nmf.html#nmf)

Non-negative matrix factorization `X~WH` with optional L2 penalties.

Returns `W` (n x p scores), `H` (p x m loadings) and the relative residual. The best of `n_init` random initializations is kept.
