> One-call SRD analysis and report. analyze() runs the complete SRD procedure — SRD values, the exact randomization test, cross-validation with paired tests, the compact letter display of indistinguishable solutions and optional…

Source: https://complexsystemsintelligence.github.io/srdkit/api/report.html

# Reports

One-call SRD analysis and report.

[`analyze()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.report.analyze.html#srdkit.report.analyze) runs the complete SRD procedure — SRD values, the exact randomization test, cross-validation with paired tests, the compact letter display of indistinguishable solutions and optional diagnostics — and returns an [`SRDReport`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.report.SRDReport.html#srdkit.report.SRDReport) that can be printed, exported to Markdown or HTML, or plotted.

The one-call analysis and its Markdown/HTML report.

## Classes

| [`SRDReport`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.report.SRDReport.html#srdkit.report.SRDReport)(result, crrn, cv, table[, tests, ...]) | Everything an SRD analysis produces (see [`analyze()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.report.analyze.html#srdkit.report.analyze)). |
|---|---|

## Functions

| [`summarize`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.report.summarize.html#srdkit.report.summarize)(result[, crrn_result, cv, test, alpha]) | Summary table: SRD, SRD%, CRRN probabilities and verdict, CV median and IQR, group letters. |
|---|---|
| [`analyze`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.report.analyze.html#srdkit.report.analyze)(X[, reference, ties, alpha, ...]) | The complete SRD procedure in one call. |
