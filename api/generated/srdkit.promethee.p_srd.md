> Promethee-based SRD (P-SRD) of every criterion against the global net flow. The flows are mapped to the rank scale, r=((n-1)φ+n+1)/2, so that the values are directly comparable with SRD (with the usual preference function P-SRD…

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.p_srd.html

# srdkit.promethee.p_srd

srdkit.promethee.p_srd(*X*, *weights=None*, *functions='usual'*, *params=None*, *directions=None*, *rerank=False*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/promethee.html#p_srd)

Promethee-based SRD (P-SRD) of every criterion against the global net flow.

The flows are mapped to the rank scale, $r=((n-1)\phi+n+1)/2$, so that the values are directly comparable with SRD (with the usual preference function P-SRD equals SRD against the mean rank). With `rerank=True` the global net flow is ranked first (the classical SRD convention of a ranked reference).
