> Long table from cross-validation results. cv_results maps a key (a string or a tuple of factor levels, e.g. ("random", 7)) to a srdkit.validation.CVResult. The solution names become the factor solution;

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.srd_long.html

# srdkit.anova.srd_long

srdkit.anova.srd_long(*cv_results*, *factor_names=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/anova.html#srd_long)

Long table from cross-validation results.

`cv_results` maps a key (a string or a tuple of factor levels, e.g. `("random",7)`) to a [`srdkit.validation.CVResult`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.CVResult.html#srdkit.validation.CVResult). The solution names become the factor `solution`; with tuple keys `factor_names` names their elements.

## Examples using `srdkit.anova.srd_long`

!

[SRD and analysis of variance](https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_03_anova.html)

SRD and analysis of variance
