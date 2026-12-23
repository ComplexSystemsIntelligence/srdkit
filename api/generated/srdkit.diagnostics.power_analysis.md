> Probability that a solution is found better than random (below XX1) by CRRN. The solution and the reference are standard bivariate normal scores with correlation ρ; for every n the exact critical value of SRD is used.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.diagnostics.power_analysis.html

# srdkit.diagnostics.power_analysis

srdkit.diagnostics.power_analysis(*n_values=(5,7,10,15,20,30,50)*, *rho_values=(0.2,0.4,0.6,0.8)*, *alpha=0.05*, *n_sim=2000*, *random_state=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/diagnostics.html#power_analysis)

Probability that a solution is found better than random (below XX1) by CRRN.

The solution and the reference are standard bivariate normal scores with correlation $\rho$; for every $n$ the exact critical value of SRD is used. Returns a table (rows = n, columns = rho) of rejection rates.
