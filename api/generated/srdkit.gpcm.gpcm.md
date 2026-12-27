> Generalized pair-correlation method: pairwise decisions and three rankings. Returns a dict with decisions (one row per pair), wins and losses matrices and the ranking table (wins, wins-losses, probability-weighted wins-losses…

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.gpcm.gpcm.html

# srdkit.gpcm.gpcm

srdkit.gpcm.gpcm(*X*, *y*, *test='mcnemar'*, *alpha=0.05*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/gpcm.html#gpcm)

Generalized pair-correlation method: pairwise decisions and three rankings.

Returns a dict with `decisions` (one row per pair), `wins` and `losses` matrices and the `ranking` table (wins, wins-losses, probability-weighted wins-losses, rank by the latter, 1 = best).
