> srdkit requires Python 3.10 or newer and depends on NumPy, SciPy, pandas and matplotlib.

Source: https://complexsystemsintelligence.github.io/srdkit/installation.html

# Installation

`srdkit` requires Python 3.10 or newer and depends on NumPy, SciPy, pandas and matplotlib.

```bash
pip install srdkit

```

## Optional extras

```bash
pip install "srdkit[ml]"      # scikit-learn helpers for merit tables
pip install "srdkit[excel]"   # reading and writing Excel workbooks
pip install "srdkit[all]"     # all of the above
pip install "srdkit[dev]"     # everything, plus pytest, ruff, build and twine

```

The greenhouse-gas indicators of 146 countries (2018) used by Ipkovich, Héberger and Abonyi (2021) are bundled with the package (`srdkit.datasets.load_co2`).

## From source

```bash
git clone https://github.com/ComplexSystemsIntelligence/srdkit.git
cd srdkit
pip install -e ".[dev]"
pytest

```

## Building the documentation and the book

```bash
python docs/build_api_pages.py
sphinx-build -b html docs docs/_build/html      # executes every gallery example
python book/build_figures.py                    # figures of the book from the examples
python book/build_api_appendix.py && python book/build_examples_appendix.py && python book/build_tables.py
cd book && xelatex main && bibtex main && xelatex main && xelatex main
                                                # needs TeX Live with fontspec and the Raleway,
                                                # Libertinus and IBM Plex OpenType fonts

```
