> Representations of SRD results: maps, constellations and profiles. SRD values are distances, and a set of solutions together with the reference forms a finite metric space (the footrule is a metric on rankings).

Source: https://complexsystemsintelligence.github.io/srdkit/api/representation.html

# Representations

Representations of SRD results: maps, constellations and profiles.

SRD values are distances, and a set of solutions together with the reference forms a finite metric space (the footrule is a metric on rankings). Three representations make that space visible:

- the **SRD map** ([`srd_map()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.representation.srd_map.html#srdkit.representation.srd_map)): classical multidimensional scaling of the pairwise SRD matrix including the reference; distances on the map approximate the SRD values between any two solutions;

- the **SRD constellation** ([`constellation()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.representation.constellation.html#srdkit.representation.constellation)): a polar layout in which the reference sits at the origin and every solution at its *exact* scaled SRD from the reference (the radius); the angles are the deviation angles of Ipkovich, Héberger and Abonyi (2021), measured from the best solution and signed so that the planar distances reproduce the pairwise SRD values as well as possible. Unlike the one-dimensional SRD plot it separates solutions that are equally far from the reference but far from each other;

- the **rank profile** ([`rank_profile()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.representation.rank_profile.html#srdkit.representation.rank_profile)): a long table of the ranks of every object in the reference and in every solution, the input of bump (slope) charts.

SRD maps, constellations, rank profiles, fingerprints.

## Functions

| [`classical_mds`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.representation.classical_mds.html#srdkit.representation.classical_mds)(D[, n_components]) | Classical (Torgerson) MDS of a distance matrix; coordinates and eigenvalues. |
|---|---|
| [`srd_map`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.representation.srd_map.html#srdkit.representation.srd_map)(X[, reference, ties, n_components, ...]) | Classical MDS map of the solutions and the reference (columns `dim1`, `dim2`; the reference is centred). |
| [`constellation`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.representation.constellation.html#srdkit.representation.constellation)(X[, reference, ties, anchor]) | Polar SRD constellation: radius = scaled SRD from the reference, angle = signed deviation angle. |
| [`rank_profile`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.representation.rank_profile.html#srdkit.representation.rank_profile)(X[, reference, ties]) | Long table (object, solution, rank, reference rank, difference) for bump charts and further analysis. |
| [`soft_srd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.representation.soft_srd.html#srdkit.representation.soft_srd)(X[, reference, sigma]) | SRD on soft ranks (expected ranks under Gaussian error with relative standard deviation `sigma`). |
| [`srd_fingerprint`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.representation.srd_fingerprint.html#srdkit.representation.srd_fingerprint)(X[, reference, ties, normalize]) | Per-object contribution profile of every solution (objects x solutions), optionally as shares of SRD. |
