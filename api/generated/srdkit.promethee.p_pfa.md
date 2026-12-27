> Criteria reduction by principal factoring (P-PFA, Abonyi et al. 2022). Criteria are removed in turn when their MSA is below msa_min, when their communality is below communality_min and when they are common to several factors…

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.p_pfa.html

# srdkit.promethee.p_pfa

srdkit.promethee.p_pfa(*X*, *n_factors=2*, *msa_min=0.5*, *communality_min=0.5*, *c_min=0.2*, *max_rounds=50*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/promethee.html#p_pfa)

Criteria reduction by principal factoring (P-PFA, Abonyi et al. 2022).

Criteria are removed in turn when their MSA is below `msa_min`, when their communality is below `communality_min` and when they are *common* to several factors, i.e. their largest absolute loading $|p_{j1}|$ exceeds neither $|p_{j2}|+c_{\min}$ nor $2|p_{j2}|$. Returns the kept criteria, the rotated loadings, the factor assignment and the removal log.

## Examples using `srdkit.promethee.p_pfa`

!

[Promethee, GAIA and P-SRD](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_02_promethee_psrd.html)

Promethee, GAIA and P-SRD
