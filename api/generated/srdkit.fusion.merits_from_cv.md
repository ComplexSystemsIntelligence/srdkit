> Build a merit table (rows = merits, columns = models) from cross-validated predictions. predictions maps model names to arrays of predicted values of y;

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.fusion.merits_from_cv.html

# srdkit.fusion.merits_from_cv

srdkit.fusion.merits_from_cv(*predictions*, *y*, *extra=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/fusion.html#merits_from_cv)

Build a merit table (rows = merits, columns = models) from cross-validated predictions.

`predictions` maps model names to arrays of predicted values of `y`; RMSE, MAE, bias, the largest absolute error and `1-R^2` are computed (all to be minimized). `extra` adds rows `{merit:{model:value}}`.
