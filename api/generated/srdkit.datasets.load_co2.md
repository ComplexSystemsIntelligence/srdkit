> Greenhouse gas emissions by sector and economic indicators of 146 countries (2018).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.load_co2.html

# srdkit.datasets.load_co2

srdkit.datasets.load_co2(*per_capita=True*, *include_world=False*, *return_reference=False*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/datasets.html#load_co2)

Greenhouse gas emissions by sector and economic indicators of 146 countries (2018).

Emission columns are named `<sector>e<gas>` (`TOTeAllGHG` is the total of all greenhouse gases excluding land use, the gold standard of the original study). With `per_capita=True` emissions are converted to tonnes CO2e per capita and GDP to GDP per capita; the population column is dropped. `include_world` keeps the aggregate row `World` that is present in the original file. With `return_reference=True` the function returns `(X,y)` where `y` is total emissions per capita and `X` the other columns.

## Examples using `srdkit.datasets.load_co2`

!

[Utility-based SRD on greenhouse gas emissions](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_01_usrd_emissions.html)

Utility-based SRD on greenhouse gas emissions

!

[SRD-ordered parallel coordinates](https://complexsystemsintelligence.github.io/srdkit/auto_examples/05_visualization/plot_01_parallel_coordinates.html)

SRD-ordered parallel coordinates
