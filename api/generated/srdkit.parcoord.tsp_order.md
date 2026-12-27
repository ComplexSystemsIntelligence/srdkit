> Axis order minimizing the summed SRD (or the exact crossings) of adjacent axes. criterion="srd" uses the pairwise SRD matrix, "crossings" the exact crossing counts. With a reference it is included as an axis.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.tsp_order.html

# srdkit.parcoord.tsp_order

srdkit.parcoord.tsp_order(*X*, *criterion='srd'*, *reference=None*, *ties='average'*, *exact_limit=13*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/parcoord.html#tsp_order)

Axis order minimizing the summed SRD (or the exact crossings) of adjacent axes.

`criterion="srd"` uses the pairwise SRD matrix, `"crossings"` the exact crossing counts. With a `reference` it is included as an axis. Positions are the cumulative distances along the path.
