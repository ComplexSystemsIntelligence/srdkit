> Promethee II, GAIA and the Promethee-based SRD (P-SRD). Promethee (Brans and Vincke, 1985) compares the alternatives a_i pairwise on every criterion g_k.

Source: https://complexsystemsintelligence.github.io/srdkit/api/promethee.html

# Promethee and GAIA

Promethee II, GAIA and the Promethee-based SRD (P-SRD).

Promethee (Brans and Vincke, 1985) compares the alternatives $a_i$ pairwise on every criterion $g_k$. A preference function $F_k$ maps the difference $d_k(a_i,a_j)=g_k(a_i)-g_k(a_j)$ to a preference degree $P_k(a_i,a_j)\in[0,1]$; the unicriterion net flow is

$$
\phi_k(a_i)=\frac{1}{n-1}\sum_{j}\bigl[P_k(a_i,a_j)-P_k(a_j,a_i)\bigr],
$$

and Promethee II ranks the alternatives by the global net flow $\phi(a_i)=\sum_k w_k\phi_k(a_i)$. GAIA projects the matrix of unicriterion flows onto its first principal plane (Brans and Mareschal).

## SRD as a special case of Promethee

Abonyi, Czvetkó, Kosztyán and Héberger (2022) showed that SRD is a special case of Promethee and proposed P-SRD, $\sum_i|\phi_k(a_i)-\phi(a_i)|$. The connection is exact: with the *usual* preference function ($P=1$ if $d>0$, else 0) the unicriterion flow is an affine function of the mid-rank,

$$
\phi_k(a_i)=\frac{L_i-G_i}{n-1}=\frac{2r_{ik}-n-1}{n-1},
$$

where $L_i$ ($G_i$) counts the alternatives below (above) $a_i$; hence the footrule distance of two criteria equals $\frac{n-1}{2}\sum_i|\phi_k(a_i)-\phi_l(a_i)|$ ([`srd_promethee_identity()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.srd_promethee_identity.html#srdkit.promethee.srd_promethee_identity) checks this numerically). P-SRD with the usual criterion is SRD against the mean rank, and other preference functions give a family of SRD variants that use the size of the differences. The module also implements the two other improvements of the paper: principal factoring with communality analysis (P-PFA) and sparse principal components for the GAIA plane (P-sPCA).

Promethee II, P-SRD, GAIA, sparse GAIA and P-PFA.

## Classes

| [`PrometheeResult`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.PrometheeResult.html#srdkit.promethee.PrometheeResult)(phi_plus, phi_minus, phi, ...) | Flows of Promethee: `phi_plus`, `phi_minus`, `phi`(net) and the unicriterion flows `unicriterion`. |
|---|---|
| [`GAIAResult`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.GAIAResult.html#srdkit.promethee.GAIAResult)(scores, loadings, explained, ...) |  |

## Functions

| [`preference`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.preference.html#srdkit.promethee.preference)(d[, kind, q, p, s]) | Preference degree of a difference (or array of differences). |
|---|---|
| [`promethee`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.promethee.html#srdkit.promethee.promethee)(X[, weights, functions, params, ...]) | Promethee I/II flows. |
| [`srd_promethee_identity`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.srd_promethee_identity.html#srdkit.promethee.srd_promethee_identity)(X) | Largest deviation between the usual-criterion unicriterion flows and `(2r-n-1)/(n-1)`. |
| [`p_srd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.p_srd.html#srdkit.promethee.p_srd)(X[, weights, functions, params, ...]) | Promethee-based SRD (P-SRD) of every criterion against the global net flow. |
| [`gaia`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.gaia.html#srdkit.promethee.gaia)(flows[, weights, n_components, ...]) | GAIA plane: principal components of the unicriterion net flow matrix. |
| [`sparse_pca`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.sparse_pca.html#srdkit.promethee.sparse_pca)(Z[, n_components, n_nonzero, ...]) | Sparse loadings by the truncated power method with deflation (exactly `n_nonzero` per component). |
| [`index_of_sparseness`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.index_of_sparseness.html#srdkit.promethee.index_of_sparseness)(Z, V) | Index of sparseness $(V_a V_s/V_o^2)\cdot(\#0/(n p))$ of sparse loadings `V`. |
| [`msa`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.msa.html#srdkit.promethee.msa)(X) | Kaiser's measure of sampling adequacy: overall value and one value per criterion. |
| [`varimax`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.varimax.html#srdkit.promethee.varimax)(L[, gamma, max_iter, tol]) | Varimax rotation of a loading matrix. |
| [`principal_factors`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.principal_factors.html#srdkit.promethee.principal_factors)(X[, n_factors, rotate]) | Principal component factoring of the correlation matrix (optionally varimax rotated); loadings and communalities. |
| [`p_pfa`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.p_pfa.html#srdkit.promethee.p_pfa)(X[, n_factors, msa_min, ...]) | Criteria reduction by principal factoring (P-PFA, Abonyi et al. 2022). |
