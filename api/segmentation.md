> Segmentation with SRD: regimes of ranking sequences and range-dependent agreement.

Source: https://complexsystemsintelligence.github.io/srdkit/api/segmentation.html

# Segmentation

Segmentation with SRD: regimes of ranking sequences and range-dependent agreement.

Two segmentation problems arise naturally around SRD and are solved here exactly by dynamic programming over contiguous segments (Bellman’s optimal partition, $O(KT^2)$ segment evaluations):

**Regimes of a ranking sequence.** When the same $n$ objects are ranked at $T$ consecutive times (league tables, yearly indicators, process states), the sequence splits into periods in which the ranking is stable. The cost of a segment is the summed SRD (footrule) of its rankings from the segment’s footrule-optimal consensus; this consensus is computed exactly as an assignment problem whose cost matrix is a difference of prefix sums, so every segment costs one Hungarian solve. The number of segments is chosen by a permutation test on the cost reduction (the time order is shuffled) or given by the user. [`change_score()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.change_score.html#srdkit.segmentation.change_score) gives a quick profile: the SRD between the consensus of a window before and after every time point.

**Range-dependent agreement.** A method may follow the reference well for small values and fail for large ones. Sorting the objects by the reference turns the contributions $|r_{ij}-q_i|$ into a signal; its optimal piecewise-constant segmentation ([`displacement_segmentation()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.displacement_segmentation.html#srdkit.segmentation.displacement_segmentation)) and the sliding-window SRD ([`local_srd_profile()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.local_srd_profile.html#srdkit.segmentation.local_srd_profile)) show *where* in the range a solution departs from the reference.

Regimes of ranking sequences, change scores, range-dependent agreement.

## Classes

| [`RankingSegmentation`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.RankingSegmentation.html#srdkit.segmentation.RankingSegmentation)(boundaries, segments, ...) | Result of [`segment_rankings()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.segment_rankings.html#srdkit.segmentation.segment_rankings). |
|---|---|

## Functions

| [`optimal_partition`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.optimal_partition.html#srdkit.segmentation.optimal_partition)(C, n_segments[, min_size]) | Exact optimal partition of `0..T`into `n_segments`contiguous segments. |
|---|---|
| [`segment_costs`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.segment_costs.html#srdkit.segmentation.segment_costs)(R[, consensus, min_size]) | Cost matrix `C[a,b]` = summed footrule of the rankings `R[a:b]` from their consensus. |
| [`segment_rankings`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.segment_rankings.html#srdkit.segmentation.segment_rankings)(seq[, n_segments, ...]) | Optimal segmentation of a sequence of rankings into stable regimes. |
| [`change_score`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.change_score.html#srdkit.segmentation.change_score)(seq[, window, ascending]) | Scaled SRD between the mean-rank consensus of `window` rankings before and after every time point. |
| [`local_srd_profile`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.local_srd_profile.html#srdkit.segmentation.local_srd_profile)(X[, reference, window, ...]) | Sliding-window SRD along the reference. |
| [`piecewise_constant`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.piecewise_constant.html#srdkit.segmentation.piecewise_constant)(signal, n_segments[, ...]) | Least-squares optimal piecewise-constant segmentation of a 1-D signal (boundaries, segment means). |
| [`displacement_segmentation`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.displacement_segmentation.html#srdkit.segmentation.displacement_segmentation)(X, column[, ...]) | Segments of the reference range with homogeneous displacement of one solution. |
