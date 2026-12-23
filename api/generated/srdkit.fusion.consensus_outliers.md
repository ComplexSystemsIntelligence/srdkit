> Consensus outlier detection by fusing many outlier measures with rank differences.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.fusion.consensus_outliers.html

# srdkit.fusion.consensus_outliers

srdkit.fusion.consensus_outliers(*measures*, *alpha=0.05*, *correction=None*, *null='correlated'*, *max_rounds=1*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/fusion.html#consensus_outliers)

Consensus outlier detection by fusing many outlier measures with rank differences.

Following the idea of Brownfield and Kalivas (2017) — fuse many outlier measures (across tuning windows) by their rank differences from the most outlying value — every measure ranks the samples (1 = least, `n` = most outlying) and every sample gets the sum of its rank differences from the top rank, $D_s=\sum_k (n-r_{sk})$, normalized by $K(n-1)$. This is the SRD of the sample’s rank profile against the row-maximum profile. Small values mean *consistently outlying*. Under the null hypothesis of exchangeable samples every rank is uniform on $1..n$; `null="independent"` uses the exact convolution of discrete uniform distributions (valid for independent measures, anti-conservative when they are positively correlated, as outlier measures usually are), `null="correlated"` (default) a normal approximation whose variance $\frac{n^2-1}{12}\sum_{k,l}\rho_{kl}$ accounts for the rank correlations $\rho_{kl}$ of the measures (new). With `max_rounds>1` flagged samples are removed and the analysis is repeated (masking check).

Parameters:

**measures**`DataFrame`

Rows = outlier measures, columns = samples; larger = more outlying in every row.

**alpha**[`float`](https://docs.python.org/3/builtins/functions.html#float)

Error level; `correction="bonferroni"` divides it by the number of samples.

**max_rounds**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Number of rounds; with more than one round the flagged samples are removed and the ranks recomputed (masking check). The test is exploratory: ranks cannot express how far a sample lies, only how consistently it is on top.
