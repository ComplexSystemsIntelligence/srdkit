> Parallel coordinates of the ranks with SRD-based axis order (Ipkovich, Héberger and Abonyi, 2021). method: an ordering of srdkit.parcoord.order_axes().

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.viz.plot_parallel.html

# srdkit.viz.plot_parallel

srdkit.viz.plot_parallel(*X*, *reference='mean'*, *method='angle'*, *ax=None*, *color_by='quantile'*, *spacing='srd'*, *show_reference=True*, *lw=0.7*, *alpha=0.7*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/viz/maps.html#plot_parallel)

Parallel coordinates of the ranks with SRD-based axis order (Ipkovich, Héberger and Abonyi, 2021).

`method`: an ordering of [`srdkit.parcoord.order_axes()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.order_axes.html#srdkit.parcoord.order_axes). With `spacing="srd"` the axes are placed at their positions (SRD values or cumulative distances), with `"uniform"` equidistantly. Lines are coloured by the quantile class of the reference (`color_by="quantile"`) or by the reference rank (`"rank"`).

## Examples using `srdkit.viz.plot_parallel`

!

[SRD-ordered parallel coordinates](https://complexsystemsintelligence.github.io/srdkit/auto_examples/05_visualization/plot_01_parallel_coordinates.html)

SRD-ordered parallel coordinates
