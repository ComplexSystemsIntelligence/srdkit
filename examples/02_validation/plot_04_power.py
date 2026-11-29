"""
How many objects are needed? Power of the CRRN test
====================================================

A method whose values correlate with the reference with coefficient rho is
recognised as better than random only if enough objects are compared. The power
of the test is estimated by simulation with the exact critical value of SRD for
every n. The curves help to plan a comparison and to read a "random" verdict
correctly: with few objects it often means "not enough evidence".
"""

import srdkit as sk
from srdkit import viz

# [snippet:power]
tab = sk.power_analysis(n_values=(5, 7, 10, 13, 20, 30, 50), rho_values=(0.2, 0.4, 0.6, 0.8), n_sim=1500, random_state=0)
print(tab.round(3))
print("objects needed for rho = 0.5 at 80% power:", sk.diagnostics.required_n(0.5, n_sim=800))
# [/snippet:power]
viz.plot_power(tab)
