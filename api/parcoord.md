> SRD-based ordering of parallel coordinates. In a parallel-coordinate plot of ranks every object is a polyline;

Source: https://complexsystemsintelligence.github.io/srdkit/api/parcoord.html

# Parallel coordinates

SRD-based ordering of parallel coordinates.

In a parallel-coordinate plot of ranks every object is a polyline; two adjacent axes produce one line crossing for every discordant pair of objects, so the number of crossings between axes $a$ and $b$ is the Kendall distance of their rankings, $c=(1-\tau)N(N-1)/4$ without ties. The plot is easiest to read when similar variables are neighbours.

Ipkovich, Héberger and Abonyi (2021) order the axes by SRD: the reference sits at position 0, every variable at the distance $\mathrm{SRD}_{0j}$ from it, and the *deviation angle* of two variables seen from the reference,

$$
\cos\gamma_{jm}=\frac{\mathrm{SRD}_{0j}^2+\mathrm{SRD}_{0m}^2-\mathrm{SRD}_{jm}^2}{2\,\mathrm{SRD}_{0j}\mathrm{SRD}_{0m}},
$$

decides on which side a variable is placed ([`angle_order()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.angle_order.html#srdkit.parcoord.angle_order), a faithful port of the authors’ MATLAB/Octave toolbox, github.com/abonyilab/parcoord). The module adds orderings that minimize the total distance (or the exact number of crossings) of adjacent axes as a travelling-salesman path, solved exactly by the Held-Karp dynamic programme for up to 13 axes and by nearest neighbour plus 2-opt above, and the multidimensional scaling order used as a benchmark in the paper.

Crossings, SRD-angle, MDS and travelling-salesman orderings of axes.

## Functions

| [`crossings`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.crossings.html#srdkit.parcoord.crossings)(a, b) | Number of line crossings between two adjacent axes (discordant pairs of objects). |
|---|---|
| [`crossing_matrix`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.crossing_matrix.html#srdkit.parcoord.crossing_matrix)(X[, ties]) | Crossings of every pair of variables (on ranks). |
| [`total_crossings`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.total_crossings.html#srdkit.parcoord.total_crossings)(X, order) | Total number of crossings of a parallel-coordinate plot with the given axis order. |
| [`kendall_crossings`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.kendall_crossings.html#srdkit.parcoord.kendall_crossings)(a, b) | The estimate $(1-\tau)N(N-1)/4$ of the crossings (exact without ties). |
| [`deviation_angle`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.deviation_angle.html#srdkit.parcoord.deviation_angle)(s0j, s0m, sjm) | Deviation angle (degrees) of two variables seen from the reference (law of cosines). |
| [`angle_matrix`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.angle_matrix.html#srdkit.parcoord.angle_matrix)(X[, reference, ties]) | Deviation angles of every pair of variables (reference = vertex). |
| [`srd_order`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.srd_order.html#srdkit.parcoord.srd_order)(X[, reference, ties]) | Classical SRD order: the variables sorted by their SRD from the reference; positions = SRD values. |
| [`angle_order`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.angle_order.html#srdkit.parcoord.angle_order)(X[, reference, ties, ...]) | Deviation-angle ordering of Ipkovich, Héberger and Abonyi (2021). |
| [`mds_order`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.mds_order.html#srdkit.parcoord.mds_order)(X[, ties, reference]) | Order by the first coordinate of classical MDS of the Kendall dissimilarity `1-tau`. |
| [`tsp_order`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.tsp_order.html#srdkit.parcoord.tsp_order)(X[, criterion, reference, ties, ...]) | Axis order minimizing the summed SRD (or the exact crossings) of adjacent axes. |
| [`order_axes`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.order_axes.html#srdkit.parcoord.order_axes)(X[, method, reference, ties]) | Dispatch: `"alphabetical"`, `"srd"`, `"angle"`, `"mds"`, `"tsp"`, `"tsp-crossings"`. |
| [`compare_orderings`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.compare_orderings.html#srdkit.parcoord.compare_orderings)(X[, reference, methods]) | Total crossings of the parallel-coordinate plot for several orderings (the benchmark of the paper). |
