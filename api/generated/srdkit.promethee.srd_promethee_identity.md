> Largest deviation between the usual-criterion unicriterion flows and (2 r - n - 1)/(n - 1). The value is zero up to rounding, which is the exact form of “SRD is a special case of Promethee”.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.srd_promethee_identity.html

# srdkit.promethee.srd_promethee_identity

srdkit.promethee.srd_promethee_identity(*X*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/promethee.html#srd_promethee_identity)

Largest deviation between the usual-criterion unicriterion flows and `(2r-n-1)/(n-1)`.

The value is zero up to rounding, which is the exact form of “SRD is a special case of Promethee”.

```
>>> X = np.array([[1, 5], [2, 2], [2, 7], [9, 1]], dtype=float)
>>> srd_promethee_identity(X) < 1e-12
True

```

## Examples using `srdkit.promethee.srd_promethee_identity`

!

[Promethee, GAIA and P-SRD](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_02_promethee_psrd.html)

Promethee, GAIA and P-SRD
