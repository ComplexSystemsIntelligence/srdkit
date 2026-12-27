> Flip the columns (or rows) to be minimized so that larger is better everywhere. directions maps column names to "max" or "min" (or is a list in column order).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.orient.html

# srdkit.ranking.orient

srdkit.ranking.orient(*X*, *directions*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/ranking.html#orient)

Flip the columns (or rows) to be minimized so that larger is better everywhere.

`directions` maps column names to `"max"` or `"min"` (or is a list in column order). Minimized columns are multiplied by -1, which reverses their ranking and leaves maximized ones unchanged.
