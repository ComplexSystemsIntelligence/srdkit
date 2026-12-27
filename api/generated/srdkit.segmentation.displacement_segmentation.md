> Segments of the reference range with homogeneous displacement of one solution. The contributions |r_ij - q_i| of column are ordered by the reference and segmented optimally;

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.displacement_segmentation.html

# srdkit.segmentation.displacement_segmentation

srdkit.segmentation.displacement_segmentation(*X*, *column*, *reference='mean'*, *n_segments=3*, *min_size=3*, *ties='average'*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/segmentation.html#displacement_segmentation)

Segments of the reference range with homogeneous displacement of one solution.

The contributions `|r_ij-q_i|` of `column` are ordered by the reference and segmented optimally; the table gives, for every segment, the range of the reference, the number of objects, the mean displacement and its share of the SRD of the column.
