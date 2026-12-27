> Criterion weights for the MCDM methods of srdkit.mcda, taken from the data. D is a decision matrix in MCDM orientation (rows = alternatives, columns = criteria).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.criterion_weights.html

# srdkit.weights.criterion_weights

srdkit.weights.criterion_weights(*D*, *directions=None*, *reference='borda'*, *scheme='complement'*, ***kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/weights.html#criterion_weights)

Criterion weights for the MCDM methods of [`srdkit.mcda`](https://complexsystemsintelligence.github.io/srdkit/api/mcda.html#module-srdkit.mcda), taken from the data.

`D` is a decision matrix in MCDM orientation (rows = alternatives, columns = criteria). Cost criteria (`directions``"min"`) are reversed, every criterion is treated as a solution ranking the alternatives, and the criteria that agree best with the consensus ranking (`reference`, by default the mean rank) get the largest weights ([`srd_weights()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.srd_weights.html#srdkit.weights.srd_weights)).
