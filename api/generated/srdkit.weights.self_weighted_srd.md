> Iterate SRD → data-driven weights → weighted reference → SRD to a fixed point (new). The first step is the unweighted analysis against reference; the following steps use the weighted row mean.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.self_weighted_srd.html

# srdkit.weights.self_weighted_srd

srdkit.weights.self_weighted_srd(*X*, *reference='mean'*, *scheme='group'*, *k=3*, *cuts=None*, *gap=None*, *max_iter=25*, *tol=1e-09*, ***srd_kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/weights.html#self_weighted_srd)

Iterate SRD → data-driven weights → weighted reference → SRD to a fixed point (new).

The first step is the unweighted analysis against `reference`; the following steps use the weighted row mean. With the discrete schemes (`"group"`, `"rank"`) the iteration either reaches a fixed point or cycles; a cycle is reported as not converged and the last weights are kept.
