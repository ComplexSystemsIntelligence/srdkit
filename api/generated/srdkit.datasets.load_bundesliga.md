> Game statistics of the 18 Bundesliga teams in the 2020/21 season. Columns: shots per game, red and yellow cards (season total), possession (%), pass success (%), dribbles per game, offsides per game and fouls per game;

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.datasets.load_bundesliga.html

# srdkit.datasets.load_bundesliga

srdkit.datasets.load_bundesliga(*return_reference=True*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/datasets.html#load_bundesliga)

Game statistics of the 18 Bundesliga teams in the 2020/21 season.

Columns: shots per game, red and yellow cards (season total), possession (%), pass success (%), dribbles per game, offsides per game and fouls per game; the reference is the number of points at the end of the season. The data were compiled from whoscored.com and are distributed with the rSRD package (file `bundesliga20_21.csv`), where they illustrate the SRD procedure (Sziklai, Gere, Héberger and Staudacher, *The R Journal* 18(3), 2026, doi:10.32614/RJ-2026-045). With `return_reference=True` the function returns `(X,y)`, otherwise one table with the column `pts`.

## Examples using `srdkit.datasets.load_bundesliga`

!

[A worked example: which game statistics predict the league table?](https://complexsystemsintelligence.github.io/srdkit/auto_examples/02_validation/plot_05_bundesliga.html)

A worked example: which game statistics predict the league table?
