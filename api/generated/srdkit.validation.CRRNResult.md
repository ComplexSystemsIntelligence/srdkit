> Outcome of the comparison of ranks with random numbers. table holds, for every solution, the SRD value, its normalized value, the lower tail probability p_lower = P(D <= SRD) (small: better than random), the upper tail…

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.CRRNResult.html

# srdkit.validation.CRRNResult

classsrdkit.validation.CRRNResult(*table*, *distribution*, *distributions*, *alpha*, *result=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/validation.html#CRRNResult)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Outcome of the comparison of ranks with random numbers.

`table` holds, for every solution, the SRD value, its normalized value, the lower tail probability `p_lower=P(D<=SRD)` (small: better than random), the upper tail probability `p_upper=P(D>=SRD)` (small: reversed) and the verdict. `distribution` is the null distribution drawn on SRD plots (the one of a tie-free solution against the reference); `distributions` holds the distribution actually used for every column.
