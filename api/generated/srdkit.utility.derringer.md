> Derringer-Suich desirability. kind="larger": 0 below low, ((x-L)/(U-L))^s between, 1 above high; kind="smaller": 1 below low, ((U-x)/(U-L))^s between, 0 above;

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.derringer.html

# srdkit.utility.derringer

srdkit.utility.derringer(*x*, *low*, *high*, *kind='larger'*, *target=None*, *s=1.0*, *t=1.0*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/utility.html#derringer)

Derringer-Suich desirability.

`kind="larger"`: 0 below `low`, $((x-L)/(U-L))^s$ between, 1 above `high`; `kind="smaller"`: 1 below `low`, $((U-x)/(U-L))^s$ between, 0 above; `kind="target"`: two-sided with exponents `s` (below the target) and `t` (above).
