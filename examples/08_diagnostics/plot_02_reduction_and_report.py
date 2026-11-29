"""
Simplification and the one-call report
======================================

A decision problem with many criteria is easier to communicate when the
criteria that do not change the fused reference are removed. Greedy backward
elimination by SRD keeps the criteria that matter. The one-call :func:`srdkit.analyze`
runs SRD, the exact CRRN test, eight-fold cross-validation with Wilcoxon tests and
the letter display, and exports the result as Markdown or HTML.
"""

import srdkit as sk

# %%
# Reducing the criteria
# ---------------------
# [snippet:reduce]
D = sk.datasets.make_decision_problem(n_alternatives=40, n_criteria=12, n_groups=3, random_state=2)
red = sk.reduce_criteria(D, reference="mean", tolerance=0.15)
print("kept:", red["kept"])
print(red["path"].round(4))
# [/snippet:reduce]

# %%
# The report
# ----------
# [snippet:report]
X, y = sk.datasets.small_example()
rep = sk.analyze(X, reference=y)
print(rep.to_markdown())
fig = rep.plot()
# [/snippet:report]
