> Monte Carlo null distribution with the options of the rSRD package. option: "n" no ties, fixed reference; "r" no ties, both vectors random; "t" both vectors with ties of probability tie_probability;

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.footrule_null_monte_carlo.html

# srdkit.distribution.footrule_null_monte_carlo

srdkit.distribution.footrule_null_monte_carlo(*x=None*, *y=None*, *n=None*, *n_sim=100000*, *option='f'*, *tie_probability=None*, *random_state=None*, *chunk=20000*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#footrule_null_monte_carlo)

Monte Carlo null distribution with the options of the rSRD package.

`option`: `"n"` no ties, fixed reference; `"r"` no ties, both vectors random; `"t"` both vectors with ties of probability `tie_probability`; `"p"` random solution with tie probability `tie_probability`, fixed reference; `"d"` the solution keeps its observed tie pattern, fixed reference; `"f"` (default) both keep their observed tie patterns (the permutation null).
