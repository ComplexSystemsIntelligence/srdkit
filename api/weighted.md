> Weighted SRD: object weights, position weights and top- k emphasis. Classical SRD treats every object and every rank position equally.

Source: https://complexsystemsintelligence.github.io/srdkit/api/weighted.html

# Weighted and top-k SRD

Weighted SRD: object weights, position weights and top-*k* emphasis.

Classical SRD treats every object and every rank position equally. Many applications are top-heavy (the best few alternatives matter most, as in draft rankings or virtual screening) or weight the objects by importance. Following the generalized footrule of Kumar and Vassilvitskii (2010), a displacement of object $i$ from position $a$ to position $b$ costs

$$
w_i\,\lvert P(a)-P(b)\rvert,\qquad P(a)=\sum_{l\le a}\delta_l,
$$

where $w_i$ are object weights and $\delta_l$ position weights (mid-ranks are interpolated linearly). With unit weights the measure is SRD.

The normalizing constant is the *largest attainable* weighted distance, found exactly as a maximum-cost assignment problem (Hungarian algorithm), so the normalized weighted SRD lies in $[0,1]$ for any weights. The null distribution is obtained by permutation (Monte Carlo); weighting adds subjectivity and lowers the power of the test, as noted by Sziklai et al. (2026).

Position and object weights with exact normalization, top-k footrule.

## Functions

| [`position_weights`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weighted.position_weights.html#srdkit.weighted.position_weights)(n[, kind, k, base]) | Position weights `delta_1..delta_n`(position 1 = rank 1). |
|---|---|
| [`weighted_footrule`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weighted.weighted_footrule.html#srdkit.weighted.weighted_footrule)(r, q[, object_weights, ...]) | Generalized (weighted) footrule between two rank vectors. |
| [`weighted_max`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weighted.weighted_max.html#srdkit.weighted.weighted_max)(r, q[, object_weights, ...]) | Largest weighted footrule over all rearrangements of `r` (maximum-cost assignment). |
| [`weighted_srd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weighted.weighted_srd.html#srdkit.weighted.weighted_srd)(X[, reference, object_weights, ...]) | Weighted SRD of every column. |
| [`topk_srd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weighted.topk_srd.html#srdkit.weighted.topk_srd)(X, k[, reference, top, ties]) | SRD restricted to the top-*k* positions (Fagin et al. location parameter `k+1`). |
| [`object_weight_profile`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weighted.object_weight_profile.html#srdkit.weighted.object_weight_profile)(X[, reference, ties]) | Share of every object in the SRD of every solution (columns sum to one). |
