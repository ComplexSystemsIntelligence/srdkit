> Indicators of the 1176 universities of the CWTS Leiden Ranking 2020. Period 2015–2018, all sciences.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.load_leiden_ranking.html

# srdkit.datasets.load_leiden_ranking

srdkit.datasets.load_leiden_ranking(*counting='fractional'*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/datasets.html#load_leiden_ranking)

Indicators of the 1176 universities of the CWTS Leiden Ranking 2020.

Period 2015–2018, all sciences. `counting`: `"fractional"` or `"full"` returns one table (universities x indicators, with the columns `country` and `P`, the number of publications); `"both"` returns the long table with a `counting` column. Only the impact indicators (`MCS`, `MNCS`, `PP_top1`, `PP_top5`, `PP_top10`, `PP_top50` and `P`) depend on the counting method; the collaboration, open access and gender indicators are the same in both. The proportions were recomputed from the published counts (for example `PP_top10=P_top10/P`), which restores the precision lost by the rounding of the published proportions; [`LEIDEN_GROUPS`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.LEIDEN_GROUPS.html#srdkit.datasets.LEIDEN_GROUPS) lists the indicators by dimension.

Source: CWTS Leiden Ranking 2020, Centre for Science and Technology Studies, Leiden University (www.leidenranking.com, doi:10.5281/zenodo.4745545), based on Web of Science data. The data were analysed with SRD and NMF by Abonyi, Ipkovich, Dörgő and Héberger, *PLoS ONE* 18(4), e0284078, 2023.

## Examples using `srdkit.datasets.load_leiden_ranking`

!

[A worked example: the indicators of the CWTS Leiden Ranking](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_08_leiden_ranking.html)

A worked example: the indicators of the CWTS Leiden Ranking
