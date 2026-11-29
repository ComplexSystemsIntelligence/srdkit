r"""Synthetic data for SRD studies: method comparisons, ranking models, sequences, decision problems.

Every example of the book uses either bundled real data or one of these
generators, so that the expected answer is known:

* :func:`make_method_comparison` — :math:`m` methods measure a latent property of
  :math:`n` objects with method-specific noise, bias, nonlinearity and rounding (ties);
* :func:`mallows` — rankings from the Mallows model with Kendall distance, sampled
  exactly by the repeated insertion model;
* :func:`perturb_ranking` — the adjacent-swap perturbations used in the cross-
  validation study of Sziklai, Baranyi and Héberger (2025);
* :func:`make_ranking_sequence` — a sequence of rankings with regime changes
  (for :func:`srdkit.segment_rankings`);
* :func:`make_decision_problem` — alternatives evaluated on correlated, partly
  conflicting criteria (for MCDM, Promethee and NMF examples).
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from ._utils import as_rng


def make_method_comparison(n_objects: int = 20, noise=(0.1, 0.3, 0.6, 1.0, 2.0), bias=None, nonlinear=None,
                           decimals=None, reversed_methods=(), random_state=None, return_truth: bool = True):
    """Methods measuring a latent property with increasing noise.

    Parameters
    ----------
    noise : sequence of float
        Noise standard deviation of every method (relative to the unit variance of the truth).
    bias : sequence of float, optional
        Additive bias of every method (does not change SRD).
    nonlinear : sequence of str, optional
        ``None``, ``"exp"``, ``"square"`` or ``"saturate"`` per method (monotone or not).
    decimals : int or sequence, optional
        Rounding of every method (produces ties).
    reversed_methods : sequence of int
        Indices of methods that measure the negative of the property.

    Returns
    -------
    X : DataFrame (objects x methods), and the truth (Series) if ``return_truth``.
    """
    rng = as_rng(random_state)
    t = rng.standard_normal(n_objects)
    cols = {}
    for j, s in enumerate(noise):
        v = t + rng.normal(0, s, n_objects)
        f = None if nonlinear is None else nonlinear[j]
        if f == "exp":
            v = np.exp(v)
        elif f == "square":
            v = v ** 2
        elif f == "saturate":
            v = np.tanh(v)
        if j in reversed_methods:
            v = -v
        if bias is not None:
            v = v + bias[j]
        if decimals is not None:
            d = decimals[j] if np.ndim(decimals) else decimals
            v = np.round(v, d)
        cols[f"M{j + 1}"] = v
    X = pd.DataFrame(cols, index=[f"obj{i + 1}" for i in range(n_objects)])
    truth = pd.Series(t, index=X.index, name="truth")
    return (X, truth) if return_truth else X


def mallows(n: int, theta: float, size: int = 1, center=None, random_state=None) -> np.ndarray:
    r"""Rankings from the Mallows model :math:`P(\pi)\propto e^{-\theta d_K(\pi,\pi_0)}` (repeated insertion model).

    Returns an array (size x n) of ranks (1 = first) around ``center`` (identity by default).
    """
    rng = as_rng(random_state)
    q = np.exp(-theta)
    out = np.empty((size, n))
    c = np.arange(1, n + 1) if center is None else np.asarray(center)
    for s in range(size):
        order: list[int] = []
        for i in range(n):
            # insert item i at position j (0..i) with probability prop. to q^(i-j)
            w = q ** (i - np.arange(i + 1))
            j = rng.choice(i + 1, p=w / w.sum())
            order.insert(j, i)
        ranks = np.empty(n)
        ranks[np.asarray(order)] = np.arange(1, n + 1)
        out[s] = ranks[np.argsort(np.argsort(c))]  # relabel around the centre
    return out


def perturb_ranking(n: int, kind: str = "x", n_swaps: int = 1, random_state=None) -> np.ndarray:
    """Adjacent-swap perturbations of the identity ranking (scenarios of Sziklai et al., 2025).

    ``kind``: ``"x"`` swaps anywhere, ``"xt"`` in the top half, ``"xb"`` in the
    bottom half, ``"1u"`` a random bottom-half object swapped with the first,
    ``"4m"`` four swaps spaced ``ceil(n/4)`` apart.
    """
    rng = as_rng(random_state)
    r = np.arange(1, n + 1, dtype=float)
    pos = np.argsort(r)  # positions of the objects in rank order

    def swap(i):
        a, b = pos[i], pos[i + 1]
        r[a], r[b] = r[b], r[a]
        pos[i], pos[i + 1] = b, a

    if kind == "x":
        for _ in range(n_swaps):
            swap(rng.integers(0, n - 1))
    elif kind == "xt":
        for _ in range(n_swaps):
            swap(rng.integers(0, max(n // 2 - 1, 1)))
    elif kind == "xb":
        for _ in range(n_swaps):
            swap(rng.integers(n // 2, n - 1))
    elif kind == "1u":
        k = rng.integers(n // 2, n)
        a, b = pos[0], pos[k]
        r[a], r[b] = r[b], r[a]
    elif kind == "4m":
        step = int(np.ceil(n / 4))
        for i in range(0, n - 1, step):
            swap(i)
    else:
        raise ValueError("kind must be 'x', 'xt', 'xb', '1u' or '4m'")
    return r


def make_ranking_sequence(T: int = 60, n: int = 12, change_points=(20, 40), theta: float = 1.0, random_state=None,
                          return_centers: bool = False):
    """A sequence of ``T`` rankings of ``n`` objects with regime changes at ``change_points``.

    Every regime has its own central ranking; the rankings of a regime are drawn
    from the Mallows model around it with concentration ``theta``.
    """
    rng = as_rng(random_state)
    bounds = [0, *change_points, T]
    rows, centers = [], []
    for a, b in zip(bounds[:-1], bounds[1:]):
        center = rng.permutation(n) + 1.0
        centers.append(center)
        rows.append(mallows(n, theta, size=b - a, center=center, random_state=rng))
    R = pd.DataFrame(np.vstack(rows), columns=[f"o{i + 1}" for i in range(n)])
    return (R, centers) if return_centers else R


def make_decision_problem(n_alternatives: int = 30, n_criteria: int = 8, n_groups: int = 2, conflict: float = 0.5,
                          noise: float = 0.3, random_state=None) -> pd.DataFrame:
    """Alternatives on criteria driven by ``n_groups`` latent factors.

    Criteria of the same group are positively correlated; with ``conflict > 0``
    the latent factors are negatively correlated (correlation ``-conflict`` between
    neighbouring factors), which makes the criteria groups partly conflicting.
    Values are shifted to be positive.
    """
    rng = as_rng(random_state)
    C = np.eye(n_groups)
    for g in range(n_groups - 1):
        C[g, g + 1] = C[g + 1, g] = -conflict
    w, V = np.linalg.eigh(C)
    L = V @ np.diag(np.sqrt(np.clip(w, 1e-9, None)))
    F = rng.standard_normal((n_alternatives, n_groups)) @ L.T
    cols = {}
    for k in range(n_criteria):
        g = k % n_groups
        cols[f"C{k + 1}"] = F[:, g] * rng.uniform(0.6, 1.0) + rng.normal(0, noise, n_alternatives)
    X = pd.DataFrame(cols, index=[f"A{i + 1}" for i in range(n_alternatives)])
    return X - X.min() + 1.0
