> Raw scores of the alternatives (columns of X) by the consensus methods. SRD, DnE, DnM and HM: smaller is better; CEpW, WtpW and PWR: larger is better. directions (+1/-1 per row) is needed by PWR only;

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.method_scores.html

# srdkit.framework.method_scores

srdkit.framework.method_scores(*X*, *reference='mean'*, *methods=('SRD','DnE','DnM','HM','CEpW','WtpW','PWR')*, *directions=None*, *value_scaling=None*, *ties='average'*, *alpha_gpcm=0.05*, *reference_kwargs=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/framework.html#method_scores)

Raw scores of the alternatives (columns of `X`) by the consensus methods.

SRD, DnE, DnM and HM: smaller is better; CEpW, WtpW and PWR: larger is better. `directions` (+1/-1 per row) is needed by PWR only; by default it follows the reference (`"min"` → smaller is better, `"mixed"` → its row rules, otherwise larger is better). `value_scaling` is passed to DnE/DnM (`"row-range"` puts criteria of different units on a common scale).
