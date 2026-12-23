> Sliding-window SRD along the reference. The objects are sorted by the reference; for every window of window consecutive objects the columns and the reference are re-ranked inside the window and the scaled SRD is computed.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.local_srd_profile.html

# srdkit.segmentation.local_srd_profile

srdkit.segmentation.local_srd_profile(*X*, *reference='mean'*, *window=None*, *step=1*, *columns=None*, *ties='average'*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/segmentation.html#local_srd_profile)

Sliding-window SRD along the reference.

The objects are sorted by the reference; for every window of `window` consecutive objects the columns and the reference are re-ranked inside the window and the scaled SRD is computed. Returns a DataFrame indexed by the mean reference value of the windows.
