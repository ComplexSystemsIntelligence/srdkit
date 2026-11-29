"""
Promethee, GAIA and P-SRD
=========================

Abonyi, Czvetkó, Kosztyán and Héberger (2022) showed that SRD is a special case
of Promethee and proposed P-SRD, the L1 distance of every criterion's
unicriterion net flow from the global net flow. With the usual preference
function the unicriterion flow is an affine function of the mid-rank, so P-SRD
equals SRD against the mean rank; other preference functions let the size of
the differences count. GAIA shows the criteria in the plane of the flows; sparse
loadings (P-sPCA) make it readable when the criteria are many.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import srdkit as sk
from srdkit import viz

# %%
# The exact link between SRD and Promethee
# ----------------------------------------
# [snippet:identity]
D = sk.datasets.make_decision_problem(n_alternatives=40, n_criteria=10, n_groups=2, conflict=0.6, random_state=8)
print("max |phi_k - (2r - n - 1)/(n - 1)| =", sk.promethee.srd_promethee_identity(D))
p = sk.p_srd(D)                                    # usual preference function
b = sk.srd(D, reference="borda", rank_reference=False)
print("P-SRD equals SRD against the mean rank:", np.allclose(p.srd, b.srd))
# [/snippet:identity]

# %%
# P-SRD with other preference functions
# -------------------------------------
# [snippet:preference]
sd = D.std()
tab = pd.DataFrame({
    "usual": sk.p_srd(D).percent,
    "V-shape (p = 1 sd)": sk.p_srd(D, functions="vshape", params={c: {"p": sd[c]} for c in D}).percent,
    "Gaussian (s = 0.5 sd)": sk.p_srd(D, functions="gaussian", params={c: {"s": 0.5 * sd[c]} for c in D}).percent,
})
print(tab.round(1))
# [/snippet:preference]

# %%
# GAIA and sparse GAIA
# --------------------
pr = sk.promethee_flows(D)
fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
viz.plot_gaia(sk.gaia(pr), ax=axs[0], phi=pr.phi)
viz.plot_gaia(sk.gaia(pr, sparse_nonzero=4), ax=axs[1], phi=pr.phi)
fig.tight_layout()

# %%
# Criteria reduction by principal factoring (P-PFA)
# -------------------------------------------------
out = sk.promethee.p_pfa(D, n_factors=2)
print("kept:", out["kept"])
print(out["assignment"].to_dict())
print(out["removed"])
