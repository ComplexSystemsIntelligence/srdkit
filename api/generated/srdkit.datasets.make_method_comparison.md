> Methods measuring a latent property with increasing noise. Noise standard deviation of every method (relative to the unit variance of the truth). Additive bias of every method (does not change SRD).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.make_method_comparison.html

# srdkit.datasets.make_method_comparison

srdkit.datasets.make_method_comparison(*n_objects=20*, *noise=(0.1,0.3,0.6,1.0,2.0)*, *bias=None*, *nonlinear=None*, *decimals=None*, *reversed_methods=()*, *random_state=None*, *return_truth=True*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/simulate.html#make_method_comparison)

Methods measuring a latent property with increasing noise.

Parameters:

**noise**[sequence](https://docs.python.org/3/glossary.html#term-sequence)`of`[`float`](https://docs.python.org/3/builtins/functions.html#float)

Noise standard deviation of every method (relative to the unit variance of the truth).

**bias**[sequence](https://docs.python.org/3/glossary.html#term-sequence)`of`[`float`](https://docs.python.org/3/builtins/functions.html#float), `optional`

Additive bias of every method (does not change SRD).

**nonlinear**[sequence](https://docs.python.org/3/glossary.html#term-sequence)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), `optional`

`None`, `"exp"`, `"square"` or `"saturate"` per method (monotone or not).

**decimals**[`int`](https://docs.python.org/3/builtins/functions.html#int) or [sequence](https://docs.python.org/3/glossary.html#term-sequence), `optional`

Rounding of every method (produces ties).

**reversed_methods**[sequence](https://docs.python.org/3/glossary.html#term-sequence)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Indices of methods that measure the negative of the property.

Returns:

**X**`DataFrame` (`objects``x``methods`), `and``the``truth` (`Series`) `if``return_truth`.

## Examples using `srdkit.datasets.make_method_comparison`

!

[Choosing the reference](https://complexsystemsintelligence.github.io/srdkit/auto_examples/01_basics/plot_02_references.html)

Choosing the reference

!

[Ties, rank conventions and soft ranks](https://complexsystemsintelligence.github.io/srdkit/auto_examples/01_basics/plot_03_ties_and_ranks.html)

Ties, rank conventions and soft ranks

!

[CRRN and cross-validation](https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_02_crrn_and_cv.html)

CRRN and cross-validation

!

[SRD and analysis of variance](https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_03_anova.html)

SRD and analysis of variance

!

[The generalized SRD family: other rank distances](https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_01_rank_distances.html)

The generalized SRD family: other rank distances

!

[Weighted and top-k SRD](https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_02_weighted_and_topk.html)

Weighted and top-k SRD

!

[SRD maps and SRD constellations](https://complexsystemsintelligence.github.io/srdkit/auto_examples/05_visualization/plot_02_maps_constellations.html)

SRD maps and SRD constellations

!

[The generalized pair-correlation method](https://complexsystemsintelligence.github.io/srdkit/auto_examples/07_fusion/plot_03_gpcm.html)

The generalized pair-correlation method

!

[Influence, reference sensitivity and noise robustness](https://complexsystemsintelligence.github.io/srdkit/auto_examples/08_diagnostics/plot_01_influence_sensitivity.html)

Influence, reference sensitivity and noise robustness
