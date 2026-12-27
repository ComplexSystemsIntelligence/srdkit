> Methods measuring a latent property with increasing noise. Noise standard deviation of every method (relative to the unit variance of the truth). Additive bias of every method (does not change SRD).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.simulate.make_method_comparison.html

# srdkit.simulate.make_method_comparison

srdkit.simulate.make_method_comparison(*n_objects=20*, *noise=(0.1,0.3,0.6,1.0,2.0)*, *bias=None*, *nonlinear=None*, *decimals=None*, *reversed_methods=()*, *random_state=None*, *return_truth=True*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/simulate.html#make_method_comparison)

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
