"""
Post-Pareto analysis with SRD
=============================

A multi-objective optimizer returns a Pareto set; the decision maker has to
choose one solution. Following Lourenço and Lebensztajn (2018), the Pareto
solutions are scored by several MCDM methods, SRD compares the methods with
their consensus, and the transposed SRD problem points to the solution that is
consistently at the top.
"""

import numpy as np
import pandas as pd

import srdkit as sk
from srdkit import viz

# %%
# A bi-objective front with noise
# -------------------------------
# [snippet:pareto]
rng = np.random.default_rng(2)
t = rng.uniform(0, np.pi / 2, 200)
F = pd.DataFrame({"f1": np.cos(t) + rng.normal(0, 0.06, 200), "f2": np.sin(t) + rng.normal(0, 0.06, 200),
                  "f3": rng.normal(0, 1, 200)})
F["f3"] = 0.5 * F["f1"] + 0.5 * F["f2"] + 0.2 * F["f3"]
out = sk.post_pareto_srd(F, directions=["max", "max", "max"])
print("Pareto solutions:", len(out["pareto"]))
print(out["methods"].validate().table.round(3).head(6))
print("selected solution:", out["best"], out["pareto"].loc[out["best"]].round(3).to_dict())
# [/snippet:pareto]
lay = sk.nondominated_layers(F[["f1", "f2"]])
ax = viz.plot_pareto_layers(F[["f1", "f2"]], lay, annotate=[out["best"]])
