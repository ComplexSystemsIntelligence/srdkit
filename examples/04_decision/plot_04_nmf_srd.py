"""
Many-objective ranking with NMF and SRD
=======================================

With many objectives almost every alternative is Pareto optimal. Abonyi,
Ipkovich, Dörg\u0151 and Héberger (2023) aggregate the objectives by non-negative
matrix factorization --- whose non-negative loadings never mix conflicting
objectives --- and rank the alternatives by the layers of non-dominated sorting of
the NMF scores. SRD with the row-maximum reference removes the objectives that
rank the alternatives randomly or reversely. PCA, by contrast, mixes negatively
correlated objectives into the same component.
"""

import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

# %%
# A many-objective problem with a conflicting block
# -------------------------------------------------
# [snippet:nmf]
D = sk.datasets.make_decision_problem(n_alternatives=120, n_criteria=12, n_groups=3, conflict=0.5, random_state=4)
out = sk.nmf_srd_ranking(D, n_components=2)
print("objectives kept by SRD:", out["objectives"])
print(out["selection"]["removed"])
print("relative entropy of the ranking:", round(out["relative_entropy"], 3))
print("alternatives per layer:", out["rank"].value_counts().sort_index().head(8).tolist())
print(out["loadings"].round(2))
# [/snippet:nmf]

pca = sk.nmf.pca_pareto_ranking(D[out["objectives"]])
print("PCA loadings (signs mix):")
print(pca["loadings"].round(2))
fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
viz.plot_pareto_layers(out["scores"], out["rank"], ax=axs[0])
axs[0].set_title("NMF scores", fontsize=9, loc="left")
viz.plot_pareto_layers(pca["scores"], pca["rank"], ax=axs[1])
axs[1].set_title("PCA scores", fontsize=9, loc="left")
fig.tight_layout()

# %%
# Parameter study: number of NMF components
# -----------------------------------------
for k in (1, 2, 3, 4):
    o = sk.nmf_srd_ranking(D, n_components=k)
    print(f"k={k}: layers={o['rank'].max() + 1:3d}  RE={o['relative_entropy']:.3f}  residual={o['residual']:.3f}")
