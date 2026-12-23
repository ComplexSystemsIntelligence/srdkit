> Friedman test of a rank table (alternatives x methods) and Kendall’s W. With tie correction, W=12S/[m^2(k^3-k)-mΣ T], chi^2=m(k-1)W with k-1 degrees of freedom, and the mean Spearman correlation of the methods bar…

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.friedman_concordance.html

# srdkit.framework.friedman_concordance

srdkit.framework.friedman_concordance(*R*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/framework.html#friedman_concordance)

Friedman test of a rank table (alternatives x methods) and Kendall’s $W$.

With tie correction, $W=12S/[m^2(k^3-k)-m\sum T]$, $\chi^2=m(k-1)W$ with $k-1$ degrees of freedom, and the mean Spearman correlation of the methods $\bar r_s=(mW-1)/(m-1)$.

```
>>> import pandas as pd
>>> R = pd.DataFrame({"m1": [1, 2, 3], "m2": [1, 2, 3], "m3": [1, 3, 2]})
>>> round(friedman_concordance(R)["W"], 4)
0.7778

```
