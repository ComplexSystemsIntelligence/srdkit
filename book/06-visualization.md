# 6 Visualization

> The SRD plot made the method popular: one line per solution on a common axis, with the distribution of random rankings drawn over it.

Source: https://complexsystemsintelligence.github.io/srdkit/book/06-visualization.html

## Chapter 6
Visualization

The SRD plot made the method popular: one line per solution on a common axis, with the distribution of random rankings drawn over it. But the plot is one-dimensional — two solutions equally far from the reference may be far from each other — and it hides which objects cause the differences. This chapter collects the views that complement it: contributions and rank flows that open up a single SRD value, heatmaps and dendrograms of the pairwise SRD matrix, SRD-ordered parallel coordinates, and two maps that place the solutions in the plane.

### 6.1 Inside an SRD value: contributions and rank flows

An SRD value is a sum of object-wise contributions |rij−qi|. The contribution heatmap (viz.plot_contributions) shows them with the objects sorted by the reference, so that a solution failing in one part of the range appears as a coloured band; chapter [7](https://complexsystemsintelligence.github.io/srdkit/book/07-segmentation.html#x9-780007) turns such bands into segments. The rank flow (viz.plot_rank_flow) connects the position of every object in the reference with its positions in selected solutions, a slope chart of the ranks: long, steep lines are the large displacements (fig. [6.1]).

![Figure 6.1](https://complexsystemsintelligence.github.io/srdkit/book/figures/01_basics/plot_01_first_srd_2.png)

Figure 6.1. The illustrative example of chapter [1](https://complexsystemsintelligence.github.io/srdkit/book/01-introduction.html#x3-50001). Left: contributions |rij−qi|of every object (rows, sorted by the reference) to the SRD of every solution. Right: rank flow from the reference to three solutions; colours follow the signed displacement.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/01_basics/plot_01_first_srd.ipynb)[Example `plot_01_first_srd.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/01_basics/plot_01_first_srd.html)

### 6.2 Heatmaps, dendrograms and groups

Taking every solution in turn as the reference of the others gives the matrix of pairwise SRD values (pairwise_srd). Without ties it is a matrix of footrule distances, a metric; its heatmap, reordered by optimal leaf ordering [[77](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@barjoseph:2001:leaf)], and its average-linkage dendrogram show which solutions rank the objects alike (fig. [6.2]). srd_clusters cuts the dendrogram, representative_solutions finds medoids that can stand for their groups — one variable per SRD-defined group can be enough, which makes SRD a tool of variable selection [[5](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@heberger:2026:dne)] — and similarity_groups marks the pairs whose mutual SRD is significantly small, using the exact null distribution of each pair’s tie patterns. The rSRD package draws the same heatmap [[14](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@sziklai:2026:rsrd)]; the column-sum ordering of the matrix is the HM member of the consensus framework (fig. [5.10](https://complexsystemsintelligence.github.io/srdkit/book/05-srd-in-decision-making.html#x7-70009r10)).

```
D = sk.datasets.make_decision_problem(n_alternatives=40, n_criteria=12, n_groups=3, conflict=0.3, random_state=3)
P = sk.pairwise_srd(D)
print(sk.srd_clusters(D, 3).sort_values().to_dict())
print(sk.representative_solutions(D, 3))
S = sk.similarity_groups(D)
print("significantly similar pairs:", int(S.to_numpy().sum() // 2))

```

![Figure 6.2](https://complexsystemsintelligence.github.io/srdkit/book/figures/05_visualization/plot_03_heatmaps_dendrograms_1.png)

Figure 6.2. Twelve simulated criteria driven by three latent factors (40 alternatives). Left: pairwise SRD reordered by optimal leaf ordering. Right: average-linkage dendrogram; the three groups of criteria are recovered.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/05_visualization/plot_03_heatmaps_dendrograms.ipynb)[Example `plot_03_heatmaps_dendrograms.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/05_visualization/plot_03_heatmaps_dendrograms.html)

### 6.3 SRD-ordered parallel coordinates

Parallel coordinates [[78](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@inselberg:1985:parallel)] draw every object as a polyline across vertical axes. With ranks on the axes, two neighbouring axes produce exactly one crossing for every discordant pair of objects, so the number of crossings between axes a and b is their Kendall distance, (1−τ)n(n−1)∕4 without ties (fig. [6.3]). The order of the axes therefore decides how readable the plot is: similar variables should be neighbours.

![Figure 6.3](https://complexsystemsintelligence.github.io/srdkit/book/main_web6x.svg)

Figure 6.3. Left: in a parallel-coordinate plot of ranks every crossing between neighbouring axes is a discordant pair, so the crossings count the Kendall distance. Right: the deviation angleγjmof two variables seen from the reference, from the three SRD values by the law of cosines.

Ipkovich, Héberger and Abonyi [[9](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@ipkovich:2021:parcoord)] order the axes by SRD: the reference is placed at position 0 and every variable at its distance SRD0j from it, and the deviation angle

| cos⁡γjm=SRD0j2+SRD0m2−SRDjm22SRD0jSRD0m | (6.1) |
|---|---|

decides on which side of the reference a variable goes, so that variables that deviate from the reference in similar ways are drawn next to each other. parcoord.angle_order is a faithful port of the authors’ MATLAB/Octave code [[79](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@abonyilab:parcoord)]. The package adds orderings that minimize the summed SRD, or directly the exact number of crossings, of neighbouring axes: a shortest Hamiltonian path, solved exactly by the Held–Karp dynamic programme [[73](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@held:1962:tsp)] for up to thirteen axes and by nearest neighbour with 2-opt above (new), and the multidimensional-scaling order [[80](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@torgerson:1952:mds)] used as a benchmark in the paper. compare_orderings counts the crossings of every ordering.

```
X, total = sk.datasets.load_co2(return_reference=True)
sub = X[["ENGeAllGHG", "ELHeCO_2", "TRPeCO_2", "MANeCO_2", "INDeAllGHG", "BLDeCO_2", "AGReAllGHG",
         "WASeAllGHG", "LUCFeAllGHG", "GDPpc", "RuralPop", "UrbanGrowth"]]
tab = sk.compare_orderings(sub, reference=total)
print(tab)

```

![Figure 6.4](https://complexsystemsintelligence.github.io/srdkit/book/figures/05_visualization/plot_01_parallel_coordinates_1.png)

Figure 6.4. Twelve indicators of 146 countries (2018) with total emissions per capita as reference, ranks on the axes. Top: alphabetical order of the axes. Bottom: the SRD-angle order of Ipkovich et al., axes placed at their SRD from the reference; lines are coloured by the reference class.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/05_visualization/plot_01_parallel_coordinates.ipynb)[Example `plot_01_parallel_coordinates.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/05_visualization/plot_01_parallel_coordinates.html)

![Figure 6.5](https://complexsystemsintelligence.github.io/srdkit/book/figures/05_visualization/plot_01_parallel_coordinates_2.png)

Figure 6.5. The same data with the axis order that minimizes the exact number of crossings (Held–Karp), equidistant axes.

### 6.4 SRD maps and constellations

Two solutions with the same SRD value may make very different errors. The SRD map (srd_map, new) applies classical multidimensional scaling [[80](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@torgerson:1952:mds)] to the pairwise SRD matrix including the reference, so that planar distances approximate all SRD values. The SRD constellation (constellation, new) keeps the SRD from the reference exact: the reference is the origin, every solution sits at its scaled SRD as radius, and the angle is the deviation angle of eq. ([6.1]) measured from the best solution, with the sign chosen so that the planar distances reproduce the pairwise SRD values as well as possible. Both report their stress, the relative error of the represented distances. In fig. [6.6] two of the six simulated methods have nearly the same SRD but err differently — one by a nonlinear transformation, the other by noise — and the second dimension separates them; the rings of the constellation are the XX1, Med and XX19 limits.

```
X, truth = sk.datasets.make_method_comparison(
    30, noise=(0.2, 0.6, 0.6, 1.2, 3.0, 0.6), nonlinear=[None, None, "square", None, None, "saturate"], random_state=9)
res = sk.srd(X, reference=truth)
val = res.validate()
verdicts = val.table["verdict"].to_dict()
mp = sk.srd_map(X, reference=truth)
cs = sk.constellation(X, reference=truth)
print(mp.round(3), "stress:", round(mp.attrs["stress"], 3))
print(cs.round(3), "stress:", round(cs.attrs["stress"], 3))

```

![Figure 6.6](https://complexsystemsintelligence.github.io/srdkit/book/figures/05_visualization/plot_02_maps_constellations_1.png)

Figure 6.6. Six simulated methods against the true ranking (30 objects). Left: SRD plot. Middle: SRD map (classical MDS of all pairwise SRD values). Right: SRD constellation, radius = exact SRD from the reference, rings at the XX1, Med and XX19 limits.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/05_visualization/plot_02_maps_constellations.ipynb)[Example `plot_02_maps_constellations.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/05_visualization/plot_02_maps_constellations.html)

In a nutshell: Visualization

Contributions and rank flows open up an SRD value object by object. The pairwise SRD matrix, shown as a heatmap and a dendrogram, reveals groups of solutions and their representatives. In parallel coordinates of ranks the crossings of neighbouring axes are discordant pairs; SRD-angle orderings and crossing-minimal Hamiltonian paths make the plot readable. The SRD map and the SRD constellation add the second dimension that the one-dimensional SRD plot lacks.
