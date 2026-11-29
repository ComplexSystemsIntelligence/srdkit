"""
Influence, reference sensitivity and noise robustness
=====================================================

Before an SRD ordering is reported, three questions deserve an answer. Do a few
objects drive it (leave-one-object-out influence)? Does it depend on the
reference rule (Kendall's W of the orders under several references)? Does it
survive measurement noise (probability that the best solution stays best)?
"""

import matplotlib.pyplot as plt

import srdkit as sk
from srdkit import viz

X, truth = sk.datasets.make_method_comparison(20, noise=(0.3, 0.35, 0.6, 1.0, 1.5), random_state=13)

# %%
# Influence of the objects
# ------------------------
# [snippet:influence]
inf = sk.object_influence(X, reference=truth)
print("objects that change the order:", inf["order_changes"][inf["order_changes"] > 0].to_dict())
# [/snippet:influence]

# %%
# Reference sensitivity and noise
# -------------------------------
# [snippet:sensitivity]
rs = sk.reference_sensitivity(X)
print(rs["srd"].round(3))
print("Kendall's W:", round(rs["kendall_w"], 3))
nr = sk.noise_robustness(X, reference=truth, noise=0.1, n_rep=300, random_state=0)
print(nr["table"].round(3))
# [/snippet:sensitivity]

fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
viz.plot_influence(inf, ax=axs[0], top=12)
nr["srd_samples"].mul(100).boxplot(ax=axs[1], grid=False)
axs[1].set_ylabel("SRD (%) under 10% noise")
fig.tight_layout()
