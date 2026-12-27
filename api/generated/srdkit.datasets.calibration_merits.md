> Merits of ridge-regression calibration models along the ridge path (rows = merits, columns = models). Simulated spectra: three Gaussian bands whose intensities depend on the concentration plus an interferent and noise.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.calibration_merits.html

# srdkit.datasets.calibration_merits

srdkit.datasets.calibration_merits(*n_samples=60*, *n_wavelengths=40*, *alphas=None*, *n_splits=10*, *random_state=0*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/datasets.html#calibration_merits)

Merits of ridge-regression calibration models along the ridge path (rows = merits, columns = models).

Simulated spectra: three Gaussian bands whose intensities depend on the concentration plus an interferent and noise. For every ridge parameter the function computes RMSEC, RMSECV (`n_splits` random 2/3-1/3 splits, one row per split), `1-R^2` of calibration and of cross-validation, the L2 norm of the regression vector and its jaggedness (sum of squared second differences). All merits are to be minimized.

## Examples using `srdkit.datasets.calibration_merits`

!

[Selecting a calibration model by fusing merits](https://complexsystemsintelligence.github.io/srdkit/auto_examples/07_fusion/plot_01_merit_fusion.html)

Selecting a calibration model by fusing merits
