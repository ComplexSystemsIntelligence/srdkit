> Williams’ t test of r(x_1,y)=r(x_2,y) for dependent correlations (Steiger, 1980, Eq. 7).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.gpcm.williams_t.html

# srdkit.gpcm.williams_t

srdkit.gpcm.williams_t(*x1*, *x2*, *y*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/gpcm.html#williams_t)

Williams’ t test of $r(x_1,y)=r(x_2,y)$ for dependent correlations (Steiger, 1980, Eq. 7).

```
>>> r = williams_t([1, 2, 3, 4, 5, 6], [1, 3, 2, 4, 6, 5], [1, 2, 3, 4, 5, 6])
>>> round(r["r1y"], 3), round(r["r2y"], 3), r["df"]
(1.0, 0.886, 3)

```
