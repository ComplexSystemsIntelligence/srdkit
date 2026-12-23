> Rank every column (axis=0) or every row (axis=1) of X. ascending may be a single flag, a list (one per column) or a mapping {column: bool} so that criteria with different directions can be put on the same scale before ranking.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.rank_matrix.html

# srdkit.ranking.rank_matrix

srdkit.ranking.rank_matrix(*X*, *ties='average'*, *ascending=True*, *axis=0*, *random_state=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/ranking.html#rank_matrix)

Rank every column (`axis=0`) or every row (`axis=1`) of `X`.

`ascending` may be a single flag, a list (one per column) or a mapping `{column:bool}` so that criteria with different directions can be put on the same scale before ranking.
