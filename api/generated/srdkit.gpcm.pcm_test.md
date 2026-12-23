> PCM decision between two predictors. Returns the counts, the two-sided p-value and the winner ("x1", "x2" or None).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.gpcm.pcm_test.html

# srdkit.gpcm.pcm_test

srdkit.gpcm.pcm_test(*x1*, *x2*, *y*, *test='mcnemar'*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/gpcm.html#pcm_test)

PCM decision between two predictors.

Returns the counts, the two-sided p-value and the winner (`"x1"`, `"x2"` or `None`). `test`: `"mcnemar"`/`"ce"` (conditional exact binomial test of B vs C), `"fisher"` (Fisher’s exact test of the table) or `"williams"` (Williams’ t test of the two correlations with `y`).
