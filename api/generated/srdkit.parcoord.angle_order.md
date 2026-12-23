> Deviation-angle ordering of Ipkovich, Héberger and Abonyi (2021). The reference is the left anchor and the variable closest to it the right anchor. The remaining variables are taken in increasing SRD;

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.parcoord.angle_order.html

# srdkit.parcoord.angle_order

srdkit.parcoord.angle_order(*X*, *reference='mean'*, *ties='average'*, *matlab_compatible=True*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/parcoord.html#angle_order)

Deviation-angle ordering of Ipkovich, Héberger and Abonyi (2021).

The reference is the left anchor and the variable closest to it the right anchor. The remaining variables are taken in increasing SRD; each is placed next to the anchor with the smaller deviation angle (an angle is taken as 0 when the triangle inequality fails) and becomes the new anchor on that side. Right-hand variables are placed at `+SRD`, left-hand ones at `-SRD`.

With `matlab_compatible=True` the behaviour of the original code is kept: as long as the left anchor is the reference itself, its angle is undefined and the variable goes to the left. With `False` the anchor closer in SRD wins in that situation.

Returns the order (including `"reference"`) and the axis positions.
