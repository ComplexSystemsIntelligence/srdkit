r"""Bundled and generated data sets.

* :func:`load_co2` — greenhouse gas emissions by sector and economic indicators of
  146 countries in 2018 (Climate Watch CAIT, FAO, OECD/IEA and World Bank data as
  compiled by Ipkovich, Héberger and Abonyi, 2021, github.com/abonyilab/parcoord);
  the data of the SRD-based parallel coordinates and of the uSRD study.
* :func:`small_example` — a small illustrative table (8 objects, 5 methods) used
  in the first chapter of the book; the numbers are invented for teaching.
* :func:`calibration_merits` — model merits of ridge-regression calibration models
  along a path of the ridge parameter, computed on simulated spectra (for the
  merit-fusion example of Kalivas, Héberger and Andries, 2015).
* :func:`outlier_measures` — several outlier measures of simulated multivariate
  samples with planted outliers (for consensus outlier detection).
* :func:`load_bundesliga` — game statistics and points of the 18 Bundesliga teams
  in the 2020/21 season (compiled from whoscored.com and distributed with the
  rSRD package; Sziklai, Gere, Héberger and Staudacher, 2026).
* :func:`load_leiden_ranking` — size-independent indicators of the 1176
  universities of the CWTS Leiden Ranking 2020 (period 2015–2018, all sciences)
  under full and fractional counting (the data of Abonyi, Ipkovich, Dörgő and
  Héberger, 2023).
"""

from __future__ import annotations

from importlib import resources

import numpy as np
import pandas as pd

from .._utils import as_rng
from ..simulate import make_decision_problem, make_method_comparison, make_ranking_sequence, mallows

SECTORS = {"AGR": "Agriculture", "BLD": "Building", "BNK": "Bunker fuels", "ELH": "Electricity/heat", "ENG": "Energy",
           "IND": "Industrial processes", "LUCF": "Land-use change and forestry", "MAN": "Manufacturing/construction",
           "OFC": "Other fuel combustion", "TOT": "Total excluding LUCF", "TRP": "Transportation", "WAS": "Waste"}


def load_co2(per_capita: bool = True, include_world: bool = False, return_reference: bool = False):
    """Greenhouse gas emissions by sector and economic indicators of 146 countries (2018).

    Emission columns are named ``<sector>e<gas>`` (``TOTeAllGHG`` is the total of
    all greenhouse gases excluding land use, the gold standard of the original
    study). With ``per_capita=True`` emissions are converted to tonnes CO2e per
    capita and GDP to GDP per capita; the population column is dropped.
    ``include_world`` keeps the aggregate row ``World`` that is present in the
    original file. With ``return_reference=True`` the function returns
    ``(X, y)`` where ``y`` is total emissions per capita and ``X`` the other columns.
    """
    with resources.files(__package__).joinpath("data/co2_2018.csv").open("r", encoding="utf-8") as fh:
        df = pd.read_csv(fh)
    df = df.set_index("CountryName")
    df.index.name = "country"
    if not include_world:
        df = df.drop(index="World", errors="ignore")
    if per_capita:
        pop = df["Pop"]
        emis = [c for c in df.columns if "e" in c and c.split("e")[0] in SECTORS]
        out = df[emis].div(pop, axis=0) * 1e6
        out["GDPpc"] = df["GDP"] / pop
        for c in ("RuralPop", "GDPGrowth", "UrbanGrowth"):
            out[c] = df[c]
        df = out
    if return_reference:
        y = df["TOTeAllGHG"].rename("TOTeAllGHG")
        return df.drop(columns=["TOTeAllGHG"]), y
    return df


def small_example() -> tuple[pd.DataFrame, pd.Series]:
    """An illustrative table: five methods estimate a property of eight samples; the last vector is the reference.

    The numbers are invented for teaching (no measurement behind them): M1 follows
    the reference closely, M2 has two swaps, M3 is noisy, M4 is almost random and
    M5 reverses the order. M2 and M3 contain ties.
    """
    ref = pd.Series([1.2, 2.0, 2.9, 4.1, 5.2, 6.0, 7.1, 8.3], name="reference",
                    index=[f"S{i}" for i in range(1, 9)])
    X = pd.DataFrame({
        "M1": [1.0, 2.2, 3.1, 3.9, 5.0, 6.2, 7.0, 8.4],
        "M2": [2.1, 1.9, 3.0, 4.4, 4.4, 6.3, 8.0, 7.2],
        "M3": [1.5, 3.3, 2.2, 5.6, 3.9, 5.6, 8.1, 6.6],
        "M4": [4.0, 7.5, 1.0, 6.1, 2.8, 8.2, 3.3, 5.0],
        "M5": [8.0, 7.1, 6.0, 5.2, 3.8, 3.1, 2.2, 1.0],
    }, index=ref.index)
    return X, ref


def calibration_merits(n_samples: int = 60, n_wavelengths: int = 40, alphas=None, n_splits: int = 10, random_state=0) -> pd.DataFrame:
    """Merits of ridge-regression calibration models along the ridge path (rows = merits, columns = models).

    Simulated spectra: three Gaussian bands whose intensities depend on the
    concentration plus an interferent and noise. For every ridge parameter the
    function computes RMSEC, RMSECV (``n_splits`` random 2/3-1/3 splits, one row per
    split), ``1 - R^2`` of calibration and of cross-validation, the L2 norm of the
    regression vector and its jaggedness (sum of squared second differences). All
    merits are to be minimized.
    """
    rng = as_rng(random_state)
    wl = np.linspace(0, 1, n_wavelengths)
    bands = np.vstack([np.exp(-((wl - c) / 0.08) ** 2) for c in (0.25, 0.5, 0.75)])
    y = rng.uniform(0, 10, n_samples)
    interf = rng.uniform(0, 5, n_samples)
    S = np.outer(y, bands[0] + 0.5 * bands[1]) + np.outer(interf, bands[1] + bands[2]) + rng.normal(0, 0.3, (n_samples, n_wavelengths))
    alphas = np.logspace(-4, 3, 15) if alphas is None else np.asarray(alphas, float)

    def fit(A, b, lam):
        mu_a, mu_b = A.mean(axis=0), b.mean()
        Ac = A - mu_a
        coef = np.linalg.solve(Ac.T @ Ac + lam * np.eye(A.shape[1]), Ac.T @ (b - mu_b))
        return coef, mu_b - mu_a @ coef

    cols = {}
    splits = [rng.permutation(n_samples) for _ in range(n_splits)]
    for lam in alphas:
        coef, b0 = fit(S, y, lam)
        pred = S @ coef + b0
        rmsec = np.sqrt(np.mean((pred - y) ** 2))
        r2c = 1 - np.sum((pred - y) ** 2) / np.sum((y - y.mean()) ** 2)
        merits = {"RMSEC": rmsec, "1-R2cal": 1 - r2c, "norm(b)": np.linalg.norm(coef),
                  "jaggedness": float(np.sum(np.diff(coef, 2) ** 2))}
        press, ss = 0.0, 0.0
        for k, perm in enumerate(splits):
            tr, te = perm[: 2 * n_samples // 3], perm[2 * n_samples // 3:]
            c, b = fit(S[tr], y[tr], lam)
            e = S[te] @ c + b - y[te]
            merits[f"RMSECV{k + 1}"] = float(np.sqrt(np.mean(e ** 2)))
            press += float(np.sum(e ** 2))
            ss += float(np.sum((y[te] - y[tr].mean()) ** 2))
        merits["1-R2cv"] = press / ss
        cols[f"ridge {lam:.2g}"] = merits
    return pd.DataFrame(cols)


def outlier_measures(n_samples: int = 40, n_features: int = 10, n_outliers: int = 4, random_state=0) -> tuple[pd.DataFrame, list]:
    """Outlier measures (rows) of simulated samples (columns) with planted outliers.

    Measures: Hotelling's T^2 and Q residuals of PCA models with 2, 3 and 4
    components, Mahalanobis distance, distance to the median and the k-nearest
    neighbour distance (k = 3, 5). Returns the measure table and the names of the
    planted outliers.
    """
    rng = as_rng(random_state)
    L = rng.normal(size=(3, n_features))
    Z = rng.normal(size=(n_samples, 3)) @ L + rng.normal(0, 0.3, (n_samples, n_features))
    idx = rng.choice(n_samples, n_outliers, replace=False)
    Z[idx] += rng.normal(0, 2.5, (n_outliers, n_features))
    names = [f"s{i + 1}" for i in range(n_samples)]
    Zc = Z - Z.mean(axis=0)
    u, s, vt = np.linalg.svd(Zc, full_matrices=False)
    rows = {}
    for k in (2, 3, 4):
        T = u[:, :k] * s[:k]
        rows[f"T2(k={k})"] = (T ** 2 / (s[:k] ** 2 / (n_samples - 1))).sum(axis=1)
        rows[f"Q(k={k})"] = ((Zc - T @ vt[:k]) ** 2).sum(axis=1)
    C = np.cov(Z, rowvar=False)
    rows["Mahalanobis"] = np.einsum("ij,jk,ik->i", Zc, np.linalg.pinv(C), Zc)
    rows["median distance"] = np.linalg.norm(Z - np.median(Z, axis=0), axis=1)
    D = np.linalg.norm(Z[:, None] - Z[None], axis=2)
    Ds = np.sort(D, axis=1)
    for k in (3, 5):
        rows[f"kNN(k={k})"] = Ds[:, k]
    M = pd.DataFrame(rows, index=names).T
    return M, [names[i] for i in sorted(idx)]




def load_bundesliga(return_reference: bool = True):
    """Game statistics of the 18 Bundesliga teams in the 2020/21 season.

    Columns: shots per game, red and yellow cards (season total), possession
    (%), pass success (%), dribbles per game, offsides per game and fouls per
    game; the reference is the number of points at the end of the season. The
    data were compiled from whoscored.com and are distributed with the rSRD
    package (file ``bundesliga20_21.csv``), where they illustrate the SRD
    procedure (Sziklai, Gere, Héberger and Staudacher, *The R Journal* 18(3),
    2026, doi:10.32614/RJ-2026-045). With ``return_reference=True`` the function
    returns ``(X, y)``, otherwise one table with the column ``pts``.
    """
    with resources.files(__package__).joinpath("data/bundesliga_2020_21.csv").open("r", encoding="utf-8") as fh:
        df = pd.read_csv(fh, sep=";", index_col=0)
    df.index.name = "team"
    df = df.rename(columns={"Shots pg": "shots", "RY cards": "cards", "Possession%": "possession", "Pass": "passes",
                            "Dribbles pg": "dribbles", "Offsides pg": "offsides", "Fouls pg": "fouls"})
    if return_reference:
        return df.drop(columns="pts"), df["pts"]
    return df


LEIDEN_GROUPS = {
    "impact": ["MCS", "MNCS", "PP_top1", "PP_top5", "PP_top10", "PP_top50"],
    "collaboration": ["PP_collab", "PP_int_collab", "PP_industry_collab", "PP_short_dist_collab", "PP_long_dist_collab"],
    "open access": ["PP_OA", "PP_gold_OA", "PP_hybrid_OA", "PP_bronze_OA", "PP_green_OA", "PP_OA_unknown"],
    "gender": ["PA_F_MF"],
}


def load_leiden_ranking(counting: str = "fractional"):
    """Indicators of the 1176 universities of the CWTS Leiden Ranking 2020.

    Period 2015–2018, all sciences. ``counting``: ``"fractional"`` or ``"full"``
    returns one table (universities x indicators, with the columns ``country``
    and ``P``, the number of publications); ``"both"`` returns the long table
    with a ``counting`` column. Only the impact indicators (``MCS``, ``MNCS``,
    ``PP_top1``, ``PP_top5``, ``PP_top10``, ``PP_top50`` and ``P``) depend on the
    counting method; the collaboration, open access and gender indicators are
    the same in both. The proportions were recomputed from the published counts
    (for example ``PP_top10 = P_top10 / P``), which restores the precision lost
    by the rounding of the published proportions; :data:`LEIDEN_GROUPS` lists
    the indicators by dimension.

    Source: CWTS Leiden Ranking 2020, Centre for Science and Technology Studies,
    Leiden University (www.leidenranking.com, doi:10.5281/zenodo.4745545), based
    on Web of Science data. The data were analysed with SRD and NMF by Abonyi,
    Ipkovich, Dörgő and Héberger, *PLoS ONE* 18(4), e0284078, 2023.
    """
    with resources.files(__package__).joinpath("data/leiden_ranking_2020.csv.gz").open("rb") as fh:
        df = pd.read_csv(fh, compression="gzip")
    if counting == "both":
        return df
    if counting not in ("full", "fractional"):
        raise ValueError("counting must be 'full', 'fractional' or 'both'")
    return df[df["counting"] == counting].drop(columns="counting").set_index("university")


__all__ = ["load_co2", "small_example", "calibration_merits", "outlier_measures", "load_bundesliga",
           "load_leiden_ranking", "LEIDEN_GROUPS", "make_method_comparison", "make_ranking_sequence",
           "make_decision_problem", "mallows", "SECTORS"]
