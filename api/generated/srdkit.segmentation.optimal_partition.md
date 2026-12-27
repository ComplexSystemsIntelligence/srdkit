> Exact optimal partition of 0..T into n_segments contiguous segments. C[a, b] is the cost of the segment [a, b) (inf where not allowed). Returns the boundaries [0, b1,..., T] and the total cost.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.optimal_partition.html

# srdkit.segmentation.optimal_partition

srdkit.segmentation.optimal_partition(*C*, *n_segments*, *min_size=1*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/segmentation.html#optimal_partition)

Exact optimal partition of `0..T` into `n_segments` contiguous segments.

`C[a,b]` is the cost of the segment `[a,b)` (`inf` where not allowed). Returns the boundaries `[0,b1,...,T]` and the total cost.
