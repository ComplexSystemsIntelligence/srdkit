"""Small internal helpers shared by the modules (input checking, random states)."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import pandas as pd


def as_frame(X, columns: Sequence | None = None, index: Sequence | None = None, name: str = "X") -> pd.DataFrame:
    """Return ``X`` as a float :class:`pandas.DataFrame` (rows = objects, columns = solutions).

    NumPy arrays get the column names ``c1, c2, ...`` and the row names ``0, 1, ...``
    unless ``columns``/``index`` are given. A 1-D input becomes a single column.
    """
    if isinstance(X, pd.DataFrame):
        df = X.copy()
        if columns is not None:
            df.columns = list(columns)
        if index is not None:
            df.index = list(index)
    elif isinstance(X, pd.Series):
        df = X.to_frame(name=X.name if X.name is not None else "c1")
    else:
        a = np.asarray(X, dtype=float)
        if a.ndim == 1:
            a = a[:, None]
        if a.ndim != 2:
            raise ValueError(f"{name} must be a 2-D array or DataFrame, got shape {a.shape}")
        cols = list(columns) if columns is not None else [f"c{j + 1}" for j in range(a.shape[1])]
        df = pd.DataFrame(a, columns=cols, index=index)
    try:
        df = df.astype(float)
    except (TypeError, ValueError) as exc:  # pragma: no cover - message only
        raise ValueError(f"{name} must contain numbers only (non-numeric column found)") from exc
    df.columns = [str(c) for c in df.columns]
    return df


def check_finite(df: pd.DataFrame, missing: str = "raise", name: str = "X") -> pd.DataFrame:
    """Handle missing values: ``"raise"`` (default) or ``"drop"`` (drop rows with a missing value)."""
    bad = ~np.isfinite(df.to_numpy(dtype=float))
    if bad.any():
        if missing == "drop":
            return df.loc[~bad.any(axis=1)]
        raise ValueError(f"{name} contains missing or infinite values; use missing='drop' to drop those rows")
    return df


def as_rng(random_state=None) -> np.random.Generator:
    """A :class:`numpy.random.Generator` from ``None``, an int or a generator."""
    if isinstance(random_state, np.random.Generator):
        return random_state
    return np.random.default_rng(random_state)


def srd_max(n: int) -> int:
    r"""Theoretical maximum of SRD for ``n`` objects without ties, :math:`\lfloor n^2/2 \rfloor`.

    It is attained by the reversed ranking (Héberger and Kollár-Hunek, 2011).

    >>> [srd_max(n) for n in range(1, 8)]
    [0, 2, 4, 8, 12, 18, 24]
    """
    n = int(n)
    return (n * n) // 2


def falling_factorial(v: int, a: int) -> int:
    """``v (v-1) ... (v-a+1)`` (number of ordered choices of ``a`` out of ``v``)."""
    out = 1
    for k in range(a):
        out *= v - k
    return out
