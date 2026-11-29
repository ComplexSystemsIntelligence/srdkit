r"""Representations of SRD results: maps, constellations and profiles.

SRD values are distances, and a set of solutions together with the reference
forms a finite metric space (the footrule is a metric on rankings). Three
representations make that space visible:

* the **SRD map** (:func:`srd_map`): classical multidimensional scaling of the
  pairwise SRD matrix including the reference; distances on the map approximate
  the SRD values between any two solutions;
* the **SRD constellation** (:func:`constellation`): a polar layout in which the
  reference sits at the origin and every solution at its *exact* normalized SRD
  from the reference (the radius); the angles are the deviation angles of
  Ipkovich, Héberger and Abonyi (2021), measured from the best solution and signed
  so that the planar distances reproduce the pairwise SRD values as well as
  possible. Unlike the one-dimensional SRD plot it separates solutions that are
  equally far from the reference but far from each other;
* the **rank profile** (:func:`rank_profile`): a long table of the ranks of every
  object in the reference and in every solution, the input of bump (slope) charts.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from ._utils import as_frame
from .core import pairwise_srd, srd
from .parcoord import deviation_angle


def classical_mds(D, n_components: int = 2) -> tuple[np.ndarray, np.ndarray]:
    """Classical (Torgerson) MDS of a distance matrix; coordinates and eigenvalues."""
    D = np.asarray(D, float)
    m = D.shape[0]
    J = np.eye(m) - 1.0 / m
    B = -0.5 * J @ (D ** 2) @ J
    w, V = np.linalg.eigh(B)
    idx = np.argsort(w)[::-1]
    w, V = w[idx], V[:, idx]
    X = V[:, :n_components] * np.sqrt(np.clip(w[:n_components], 0, None))
    return X, w


def srd_map(X, reference="mean", ties: str = "average", n_components: int = 2, distance="footrule") -> pd.DataFrame:
    """Classical MDS map of the solutions and the reference (columns ``dim1``, ``dim2``; the reference is centred).

    The table has the attribute ``stress`` (Kruskal stress-1 of the embedding) in ``.attrs``.
    """
    D = pairwise_srd(X, ties=ties, reference=reference, distance=distance)
    Y, w = classical_mds(D.to_numpy(), n_components)
    Y = Y - Y[0]  # reference at the origin
    out = pd.DataFrame(Y, index=D.index, columns=[f"dim{k + 1}" for k in range(n_components)])
    De = np.sqrt(((Y[:, None, :] - Y[None, :, :]) ** 2).sum(axis=2))
    Dm = D.to_numpy()
    out.attrs["stress"] = float(np.sqrt(((Dm - De) ** 2).sum() / max((Dm ** 2).sum(), 1e-300)))
    out.attrs["explained"] = float(np.clip(w[:n_components], 0, None).sum() / np.clip(w, 0, None).sum())
    return out


def constellation(X, reference="mean", ties: str = "average", anchor: str | None = None) -> pd.DataFrame:
    """Polar SRD constellation: radius = normalized SRD from the reference, angle = signed deviation angle.

    Returns a table with ``radius``, ``angle`` (degrees), ``x`` and ``y``; the
    reference is the origin. ``anchor`` (default: the best solution with a positive
    SRD; solutions identical to the reference sit at the origin) lies on the
    positive x axis. Solutions are placed in increasing SRD; the sign of each angle
    is the one whose planar distances to the already placed solutions match their
    SRD values better.
    """
    D = pairwise_srd(X, ties=ties, reference=reference)
    s0 = D.loc["reference"].drop("reference").sort_values(kind="stable")
    names = list(s0.index)
    nonzero = [c for c in names if s0[c] > 0]
    a = anchor or (nonzero[0] if nonzero else names[0])
    order = [a] + [c for c in names if c != a]
    placed: dict[str, np.ndarray] = {}
    rows = []
    for c in order:
        r = float(s0[c])
        if c == a:
            ang = 0.0
        else:
            ang = deviation_angle(s0[c], s0[a], D.loc[c, a]) if s0[a] > 0 and r > 0 else 0.0
            ang = 0.0 if not np.isfinite(ang) else ang
            best_err, best_sign = np.inf, 1.0
            for sign in (1.0, -1.0):
                p = r * np.array([np.cos(np.radians(sign * ang)), np.sin(np.radians(sign * ang))])
                err = sum((np.linalg.norm(p - q) - D.loc[c, k]) ** 2 for k, q in placed.items())
                if err < best_err - 1e-15:
                    best_err, best_sign = err, sign
            ang *= best_sign
        p = r * np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))])
        placed[c] = p
        rows.append({"solution": c, "radius": r, "angle": ang, "x": p[0], "y": p[1]})
    out = pd.DataFrame(rows).set_index("solution")
    pts = out[["x", "y"]].to_numpy()
    De = np.sqrt(((pts[:, None] - pts[None]) ** 2).sum(axis=2))
    Dm = D.loc[out.index, out.index].to_numpy()
    out.attrs["stress"] = float(np.sqrt(((Dm - De) ** 2).sum() / max((Dm ** 2).sum(), 1e-300)))
    return out


def rank_profile(X, reference="mean", ties: str = "average") -> pd.DataFrame:
    """Long table (object, solution, rank, reference rank, difference) for bump charts and further analysis."""
    res = srd(X, reference=reference, ties=ties)
    q = res.reference_ranks if res.reference_ranks.ndim == 1 else res.reference_ranks[:, 0]
    long = res.ranks.copy()
    long["__reference__"] = q
    out = long.reset_index(names="object").melt(id_vars="object", var_name="solution", value_name="rank")
    qmap = dict(zip(res.ranks.index, q))
    out["reference_rank"] = out["object"].map(qmap)
    out["difference"] = out["rank"] - out["reference_rank"]
    return out


def soft_srd(X, reference="mean", sigma: float = 0.05, **kwargs):
    """SRD on soft ranks (expected ranks under Gaussian error with relative standard deviation ``sigma``)."""
    return srd(X, reference=reference, soft_sigma=sigma, **kwargs)


def srd_fingerprint(X, reference="mean", ties: str = "average", normalize: bool = True) -> pd.DataFrame:
    """Per-object contribution profile of every solution (objects x solutions), optionally as shares of SRD."""
    res = srd(as_frame(X), reference=reference, ties=ties)
    C = res.contributions
    if normalize:
        C = C / C.sum(axis=0).replace(0, np.nan)
    return C
