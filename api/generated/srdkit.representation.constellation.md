> Polar SRD constellation: radius = scaled SRD from the reference, angle = signed deviation angle. Returns a table with radius, angle (degrees), x and y; the reference is the origin.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.representation.constellation.html

# srdkit.representation.constellation

srdkit.representation.constellation(*X*, *reference='mean'*, *ties='average'*, *anchor=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/representation.html#constellation)

Polar SRD constellation: radius = scaled SRD from the reference, angle = signed deviation angle.

Returns a table with `radius`, `angle` (degrees), `x` and `y`; the reference is the origin. `anchor` (default: the best solution with a positive SRD; solutions identical to the reference sit at the origin) lies on the positive x axis. Solutions are placed in increasing SRD; the sign of each angle is the one whose planar distances to the already placed solutions match their SRD values better.
