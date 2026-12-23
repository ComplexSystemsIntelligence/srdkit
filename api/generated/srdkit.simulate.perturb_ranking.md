> Adjacent-swap perturbations of the identity ranking (scenarios of Sziklai et al., 2025).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.simulate.perturb_ranking.html

# srdkit.simulate.perturb_ranking

srdkit.simulate.perturb_ranking(*n*, *kind='x'*, *n_swaps=1*, *random_state=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/simulate.html#perturb_ranking)

Adjacent-swap perturbations of the identity ranking (scenarios of Sziklai et al., 2025).

`kind`: `"x"` swaps anywhere, `"xt"` in the top half, `"xb"` in the bottom half, `"1u"` a random bottom-half object swapped with the first, `"4m"` four swaps spaced `ceil(n/4)` apart.
