> SRD of every pair of columns, each column taken in turn as the reference. With reference given (a specification as in srd()), the reference is added as the first row/column (labelled "reference").

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.pairwise_srd.html

# srdkit.core.pairwise_srd

srdkit.core.pairwise_srd(*X*, ***, *ties='average'*, *normalize=True*, *reference=None*, *distance='footrule'*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/core.html#pairwise_srd)

SRD of every pair of columns, each column taken in turn as the reference.

With `reference` given (a specification as in [`srd()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.srd.html#srdkit.core.srd)), the reference is added as the first row/column (labelled `"reference"`). The footrule matrix is symmetric with a zero diagonal; it is the distance matrix behind the SRD heatmap, the SRD map, clustering and the SRD-ordered parallel coordinates.
