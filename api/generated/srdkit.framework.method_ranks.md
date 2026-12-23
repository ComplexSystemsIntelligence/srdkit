> Ranks (1 = best, mid-ranks for ties) of the alternatives by every method. extra: a DataFrame of further ranks (alternatives x methods, 1 = best), e.g. from srdkit.mcda_ranks(), appended as columns.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.method_ranks.html

# srdkit.framework.method_ranks

srdkit.framework.method_ranks(*X*, *reference='mean'*, *methods=('SRD','DnE','DnM','HM','CEpW','WtpW','PWR')*, *extra=None*, ***kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/framework.html#method_ranks)

Ranks (1 = best, mid-ranks for ties) of the alternatives by every method.

`extra`: a DataFrame of further *ranks* (alternatives x methods, 1 = best), e.g. from `srdkit.mcda_ranks()`, appended as columns.
