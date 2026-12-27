> Grouping of solutions with SRD-type dissimilarities. SRD groups solutions: close SRD values on the SRD plot suggest similar rankings, and Héberger (2026) proposed DnE and DnM as clustering tools as well.

Source: https://complexsystemsintelligence.github.io/srdkit/api/clustering.html

# Grouping

Grouping of solutions with SRD-type dissimilarities.

SRD groups solutions: close SRD values on the SRD plot suggest similar rankings, and Héberger (2026) proposed DnE and DnM as clustering tools as well. Because the one-dimensional distance from the reference can put two very different solutions side by side, grouping should use the *pairwise* dissimilarities. This module offers hierarchical clustering with optimal leaf ordering, k-medoids, and statistically founded groups: solutions whose pairwise SRD is not smaller than the XX1 point of the null distribution are not considered similar.

Dissimilarities, linkage, clusters, representatives, similarity groups.

## Functions

| [`dissimilarity`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.clustering.dissimilarity.html#srdkit.clustering.dissimilarity)(X[, kind, ties, reference]) | Pairwise dissimilarity of the columns: `"srd"`(normalized footrule), `"kendall"`, `"dne"`, `"dnm"`. |
|---|---|
| [`srd_linkage`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.clustering.srd_linkage.html#srdkit.clustering.srd_linkage)(X[, method, kind, ties, ...]) | Hierarchical clustering of the solutions; returns `(linkagematrix,labels)`. |
| [`srd_clusters`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.clustering.srd_clusters.html#srdkit.clustering.srd_clusters)(X[, n_clusters, method, kind, ties]) | Flat clusters (labels 1..k) of the solutions from the hierarchical tree. |
| [`kmedoids`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.clustering.kmedoids.html#srdkit.clustering.kmedoids)(D, k[, max_iter, random_state]) | Partitioning around medoids on a dissimilarity matrix; returns medoid indices and labels. |
| [`representative_solutions`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.clustering.representative_solutions.html#srdkit.clustering.representative_solutions)(X[, k, kind, ties]) | The `k` most representative solutions (medoids) and the group of every solution. |
| [`similarity_groups`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.clustering.similarity_groups.html#srdkit.clustering.similarity_groups)(X[, alpha, ties]) | Pairs of solutions whose mutual SRD is significantly small (better than random at level `alpha`). |
