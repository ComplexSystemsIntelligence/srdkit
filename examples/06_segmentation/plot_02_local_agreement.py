"""
Where does a method fail? Range-dependent agreement
===================================================

A method may follow the reference for small values and fail for large ones
(saturation of a sensor, a calibration valid only in a range). Sorting the
objects by the reference turns the contributions ``|r - q|`` into a signal; its
optimal piecewise-constant segmentation and the sliding-window SRD show where in
the range a method departs from the reference.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import srdkit as sk
from srdkit import viz

# %%
# A saturating method
# -------------------
# [snippet:local]
rng = np.random.default_rng(1)
t = np.sort(rng.uniform(0, 10, 60))
X = pd.DataFrame({"linear": t + rng.normal(0, 0.4, 60),
                  "saturating": np.minimum(t, 6) + rng.normal(0, 0.4, 60),
                  "noisy": t + rng.normal(0, 1.5, 60)})
prof = sk.local_srd_profile(X, reference=t, window=12, step=2)
seg = sk.displacement_segmentation(X, "saturating", reference=t, n_segments=2)
print(seg.round(3))
# [/snippet:local]

res = sk.srd(X, reference=t)
fig, axs = plt.subplots(1, 2, figsize=(11, 3.6))
viz.plot_local_profile(prof, ax=axs[0])
viz.plot_displacement(res, "saturating", ax=axs[1], segments=seg)
fig.tight_layout()
