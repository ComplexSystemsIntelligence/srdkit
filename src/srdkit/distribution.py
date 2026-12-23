r"""Null distributions of SRD: exact, Monte Carlo and normal.

The first validation step of SRD, the *comparison of ranks with random numbers*
(CRRN; Héberger and Kollár-Hunek, 2011), asks whether a solution is closer to
the reference than a random ranking would be. Its null distribution is that of

.. math:: D = \sum_{i=1}^{n} \lvert x_{\pi(i)} - y_i \rvert ,

where :math:`\mathbf{y}` are the reference ranks, :math:`\mathbf{x}` the
(multi)set of ranks of the solution and :math:`\pi` a uniformly random
permutation.

Exact distribution for any tie pattern
--------------------------------------
Héberger and Kollár-Hunek enumerated all permutations up to :math:`n=13` and used
a normal approximation above; the rSRD package simulates the distribution. Here
the distribution is computed *exactly* and in polynomial time for arbitrary tie
patterns of both vectors by a transfer-matrix (sweep) dynamic programme:

* write every rank as an integer in half units (mid-ranks of ties become
  integers) and sweep a cut point :math:`t` from left to right;
* :math:`\sum_i |x_{\pi(i)}-y_i| = \int N(t)\,dt`, where :math:`N(t)` is the number of
  pairs straddling the cut, i.e. :math:`u+v` with :math:`u` the solution slots left of
  :math:`t` whose partner lies to the right and :math:`v` the reference positions
  left of :math:`t` whose partner lies to the right;
* :math:`u - v` equals the known difference of the numbers of solution and
  reference values left of :math:`t`, so :math:`u` alone is the state;
* a block of :math:`m` solution values closes :math:`a` open reference positions in
  :math:`\binom{m}{a} v^{\underline{a}}` ways and leaves :math:`m-a` open; a block of
  reference values is handled symmetrically.

The programme runs in :math:`O(n^2 \cdot n^2)` time at worst and reproduces, without
ties, the classical result that Spearman's footrule takes the values
:math:`0,2,\dots,2\lfloor n^2/4\rfloor` (OEIS A062869; Guay-Paquet and Petersen,
2014). With ``exact=True`` it returns integer counts that sum to :math:`n!`.

Exact moments for any tie pattern
---------------------------------
By Hoeffding's combinatorial central limit theorem (Hoeffding, 1951), with
:math:`c_{ik}=|x_k-y_i|` and :math:`d_{ik}` its doubly centred version,
:math:`\mathbb{E}D = \frac1n\sum_{i,k}c_{ik}` and
:math:`\mathrm{Var}\,D = \frac{1}{n-1}\sum_{i,k}d_{ik}^2`; without ties these are
:math:`(n^2-1)/3` and :math:`(n+1)(2n^2+7)/45` (Diaconis and Graham, 1977).
"""

from __future__ import annotations

import itertools
import math
from dataclasses import dataclass, field

import numpy as np
from scipy import stats

from ._utils import as_rng, falling_factorial, srd_max
from .ranking import midranks_from_blocks, tie_blocks

PERCENTILES = {"XX1": 0.05, "Q1": 0.25, "Med": 0.5, "Q3": 0.75, "XX19": 0.95}


# --------------------------------------------------------------------------- distribution object
@dataclass
class SRDDistribution:
    """A discrete null distribution of SRD (or of another rank distance).

    Attributes
    ----------
    values : numpy.ndarray
        Support in raw units (sorted).
    probs : numpy.ndarray
        Probabilities of the support points.
    n : int
        Number of objects.
    scale : float
        Normalizing constant (``floor(n^2/2)`` for SRD).
    kind : str
        ``"exact"``, ``"monte-carlo"``, ``"normal"`` or ``"enumeration"``.
    """

    values: np.ndarray
    probs: np.ndarray
    n: int
    scale: float
    kind: str = "exact"
    counts: list | None = None
    info: dict = field(default_factory=dict)

    @property
    def normalized_values(self) -> np.ndarray:
        """Support divided by ``scale`` (the *scaled* SRD values, between 0 and 1)."""
        return self.values / self.scale if self.scale > 0 else self.values

    @property
    def scaled_values(self) -> np.ndarray:
        """Alias of :attr:`normalized_values`: SRD scaled by its maximum (multiply by 100 for SRD%)."""
        return self.normalized_values

    @property
    def mean(self) -> float:
        return float(np.dot(self.values, self.probs))

    @property
    def std(self) -> float:
        mu = self.mean
        return float(np.sqrt(np.dot((self.values - mu) ** 2, self.probs)))

    def cdf(self, d, normalized: bool = False):
        """P(D <= d)."""
        d = np.asarray(d, dtype=float) * (self.scale if normalized else 1.0)
        c = np.cumsum(self.probs)
        idx = np.searchsorted(self.values, d + 1e-9, side="right") - 1
        out = np.where(idx >= 0, c[np.clip(idx, 0, None)], 0.0)
        return np.clip(out, 0.0, 1.0) if out.ndim else float(np.clip(out, 0.0, 1.0))

    def sf(self, d, normalized: bool = False):
        """P(D >= d)."""
        d = np.asarray(d, dtype=float) * (self.scale if normalized else 1.0)
        tail = np.cumsum(self.probs[::-1])[::-1]
        idx = np.searchsorted(self.values, d - 1e-9, side="left")
        out = np.where(idx < self.values.size, tail[np.clip(idx, None, self.values.size - 1)], 0.0)
        return np.clip(out, 0.0, 1.0) if out.ndim else float(np.clip(out, 0.0, 1.0))

    def ppf(self, q, normalized: bool = False):
        """Smallest support value ``d`` with ``P(D <= d) >= q``."""
        c = np.cumsum(self.probs)
        idx = np.searchsorted(c, np.asarray(q, dtype=float) - 1e-12, side="left")
        v = self.values[np.clip(idx, 0, self.values.size - 1)]
        return v / self.scale if normalized else v

    def brackets(self, alpha: float = 0.05, normalized: bool = True) -> dict:
        r"""Attainable values that bracket the :math:`\alpha` and :math:`1-\alpha` points.

        The distribution is discrete, so a 5% point is in general not attainable: it
        lies between two neighbouring support values. For the lower tail the *outer*
        value is the largest :math:`d` with :math:`P(D\le d)\le\alpha` (certainly
        significant, "certainly below 5%") and the *inner* value is the next support
        point (no longer significant). For the upper tail the outer value is the
        smallest :math:`d` with :math:`P(D\ge d)\le\alpha` and the inner value the
        previous support point. CRRN calls a solution similar (reversed) exactly when
        its value is at or beyond the outer value of the lower (upper) tail. An outer
        value that does not exist (very small ``n``) is ``nan``.

        Returns ``{"lower": (outer, inner), "upper": (inner, outer)}``.
        """
        v = self.values
        c = np.cumsum(self.probs)
        tail = np.cumsum(self.probs[::-1])[::-1]
        lo_sig = np.flatnonzero(c <= alpha + 1e-12)
        if lo_sig.size:
            lo_out = v[lo_sig[-1]]
            lo_in = v[min(lo_sig[-1] + 1, v.size - 1)]
        else:
            lo_out, lo_in = np.nan, v[0]
        hi_sig = np.flatnonzero(tail <= alpha + 1e-12)
        if hi_sig.size:
            hi_out = v[hi_sig[0]]
            hi_in = v[max(hi_sig[0] - 1, 0)]
        else:
            hi_out, hi_in = np.nan, v[-1]
        f = (1.0 / self.scale) if (normalized and self.scale > 0) else 1.0
        return {"lower": (float(lo_out * f), float(lo_in * f)), "upper": (float(hi_in * f), float(hi_out * f))}

    def percentiles(self, normalized: bool = True, method: str = "mid") -> dict:
        r"""The 5%, 25%, 50%, 75% and 95% points used on SRD plots.

        The keys keep the names of the SRD literature: ``XX1`` (5%, the first
        vigintile), ``Q1``, ``Med``, ``Q3`` and ``XX19`` (95%). Because the
        distribution is discrete a percentile falls between two attainable values;
        ``method`` decides which number represents it:

        * ``"mid"`` (default): the midpoint of the two attainable values that
          bracket it (:meth:`brackets` for the 5% and 95% points), the best single
          estimate of the percentile line;
        * ``"outer"``: the attainable value that is still significant at 5% (for
          ``Q1``, ``Med``, ``Q3`` the same as ``"mid"``);
        * ``"ppf"``: the smallest attainable value with :math:`P(D\le d)\ge q`
          (the convention of srdkit 1.0).
        """
        if method == "ppf":
            return {k: float(self.ppf(q, normalized=normalized)) for k, q in PERCENTILES.items()}
        if method not in ("mid", "outer"):
            raise ValueError("method must be 'mid', 'outer' or 'ppf'")
        f = (1.0 / self.scale) if (normalized and self.scale > 0) else 1.0
        c = np.cumsum(self.probs)
        out = {}
        for k, q in PERCENTILES.items():
            below = np.flatnonzero(c <= q + 1e-12)
            above = np.flatnonzero(c >= q - 1e-12)
            a = self.values[below[-1]] if below.size else self.values[0]
            b = self.values[above[0]] if above.size else self.values[-1]
            out[k] = float(0.5 * (a + b) * f)
        alpha = PERCENTILES["XX1"]
        br = self.brackets(alpha, normalized=normalized)
        lo, hi = br["lower"], br["upper"]
        if method == "mid":
            out["XX1"] = float(np.nanmean(lo)) if np.isfinite(lo[0]) else float(lo[1])
            out["XX19"] = float(np.nanmean(hi)) if np.isfinite(hi[1]) else float(hi[0])
        else:
            out["XX1"], out["XX19"] = lo[0], hi[1]
        return out

    def pvalues(self, d, normalized: bool = False):
        """Lower and upper tail probabilities (similar-to-reference and reversed)."""
        return self.cdf(d, normalized=normalized), self.sf(d, normalized=normalized)

    def sample(self, size: int, random_state=None) -> np.ndarray:
        rng = as_rng(random_state)
        return rng.choice(self.values, size=size, p=self.probs / self.probs.sum())

    def __repr__(self) -> str:
        p = self.percentiles()
        return (f"SRDDistribution(n={self.n}, kind={self.kind!r}, mean={self.mean / self.scale:.4f}, "
                f"XX1={p['XX1']:.4f}, Med={p['Med']:.4f}, XX19={p['XX19']:.4f})")


@dataclass
class NormalSRD(SRDDistribution):
    """Normal approximation with exact first two moments (continuous)."""

    mu: float = 0.0
    sigma: float = 1.0

    @property
    def mean(self) -> float:
        return self.mu

    @property
    def std(self) -> float:
        return self.sigma

    def cdf(self, d, normalized: bool = False):
        d = np.asarray(d, dtype=float) * (self.scale if normalized else 1.0)
        out = stats.norm.cdf(d, self.mu, self.sigma)
        return out if out.ndim else float(out)

    def sf(self, d, normalized: bool = False):
        d = np.asarray(d, dtype=float) * (self.scale if normalized else 1.0)
        out = stats.norm.sf(d, self.mu, self.sigma)
        return out if out.ndim else float(out)

    def ppf(self, q, normalized: bool = False):
        v = stats.norm.ppf(np.asarray(q, dtype=float), self.mu, self.sigma)
        return v / self.scale if normalized else v

    def brackets(self, alpha: float = 0.05, normalized: bool = True) -> dict:
        """Continuous approximation: both bracketing values coincide with the percentile."""
        a = float(self.ppf(alpha, normalized=normalized))
        b = float(self.ppf(1 - alpha, normalized=normalized))
        return {"lower": (a, a), "upper": (b, b)}

    def percentiles(self, normalized: bool = True, method: str = "mid") -> dict:
        return {k: float(self.ppf(q, normalized=normalized)) for k, q in PERCENTILES.items()}


# --------------------------------------------------------------------------- exact DP
class Ranks(np.ndarray):
    """Rank vector whose values enter the null distribution as they stand.

    A plain array passed to :func:`null_distribution` only defines a tie pattern, which is
    turned into average ranks. Ranks of another ``ties`` rule (``"min"``, ``"max"``,
    ``"dense"``) have to be wrapped in this class.

    >>> null_distribution([1, 1, 3], [1, 2, 3]).values.tolist()
    [1.0, 3.0, 4.0]
    >>> null_distribution(Ranks([1, 1, 3]), Ranks([1, 2, 3])).values.tolist()
    [1.0, 3.0, 5.0]
    """

    def __new__(cls, a):
        return np.asarray(a, dtype=float).view(cls)


def _as_multiset(spec, n: int | None = None) -> np.ndarray:
    """Mid-rank multiset from a rank vector, a value vector or ``None`` (no ties)."""
    if spec is None:
        if n is None:
            raise ValueError("n is required when no rank vector is given")
        return np.arange(1, n + 1, dtype=float)
    if isinstance(spec, Ranks):
        return np.sort(np.asarray(spec, dtype=float))
    return midranks_from_blocks(tie_blocks(spec))


def footrule_null_exact(x=None, y=None, n: int | None = None, exact: bool = False) -> SRDDistribution:
    r"""Exact null distribution of :math:`\sum_i |x_{\pi(i)}-y_i|` for any tie patterns.

    Parameters
    ----------
    x, y : array-like or None
        Rank (or value) vectors of the solution and of the reference; only their
        tie patterns matter. ``None`` means no ties.
    n : int, optional
        Number of objects (needed if both ``x`` and ``y`` are ``None``).
    exact : bool
        Return integer counts (Python integers, summing to ``n!``) in
        ``SRDDistribution.counts``; otherwise floating point is used throughout.

    Examples
    --------
    >>> d = footrule_null_exact(n=4, exact=True)
    >>> d.values.tolist(), d.counts
    ([0.0, 2.0, 4.0, 6.0, 8.0], [1, 3, 7, 9, 4])
    """
    xs = _as_multiset(x, n)
    ys = _as_multiset(y, xs.size if n is None else n)
    if xs.size != ys.size:
        raise ValueError("x and y must have the same length")
    n = xs.size
    cx = np.rint(2 * xs).astype(int)
    cy = np.rint(2 * ys).astype(int)
    coords = np.unique(np.concatenate([cx, cy]))
    mxs = {int(c): int(k) for c, k in zip(*np.unique(cx, return_counts=True))}
    mys = {int(c): int(k) for c, k in zip(*np.unique(cy, return_counts=True))}
    dtype = object if exact else float
    # at most n open partners in any gap; for mid-ranks the total never exceeds n^2
    Hmax = max(n * n, n * int(coords[-1] - coords[0])) + 2
    P = np.zeros((n + 1, Hmax), dtype=dtype)
    Q = np.zeros((n + 1, Hmax), dtype=dtype)
    if exact:
        P[:] = 0
        Q[:] = 0
    P[0, 0] = 1
    L = 1                      # active length of the distance axis
    lo, hi = 0, 0              # active range of the state u
    A = B = 0
    prev = int(coords[0])
    for c in coords.tolist():
        gap = c - prev
        if gap:
            d0 = A - B
            Lnew = L
            for u in range(lo, hi + 1):
                if u - d0 >= 0:
                    Lnew = max(Lnew, gap * (2 * u - d0) + L)
            if Lnew > Hmax:
                raise RuntimeError("distance buffer overflow")
            Q[:, :Lnew] = 0
            for u in range(lo, hi + 1):
                if u - d0 < 0:
                    continue
                s = gap * (2 * u - d0)
                Q[u, s:s + L] = P[u, :L]
            P, Q = Q, P
            L = Lnew
        mx = mxs.get(c, 0)
        if mx:
            d0 = A - B
            nlo, nhi = n + 1, -1
            Q[:, :L] = 0
            for a in range(mx + 1):
                k = mx - a
                for u in range(lo, hi + 1):
                    v = u - d0
                    # keep only completable states: open slots need partners still to come
                    if v < a or u + k > n - B or (v - a) > n - (A + mx):
                        continue
                    w = math.comb(mx, a) * falling_factorial(v, a)
                    Q[u + k, :L] += (w if exact else float(w)) * P[u, :L]
                    nlo, nhi = min(nlo, u + k), max(nhi, u + k)
            P, Q = Q, P
            lo, hi = nlo, nhi
            A += mx
        my = mys.get(c, 0)
        if my:
            nlo, nhi = n + 1, -1
            Q[:, :L] = 0
            for b in range(min(my, n) + 1):
                for u in range(max(lo, b), hi + 1):
                    v2 = u - (A - B) + my - b
                    if u - b > n - (B + my) or v2 > n - A or v2 < 0:
                        continue
                    w = math.comb(my, b) * falling_factorial(u, b)
                    Q[u - b, :L] += (w if exact else float(w)) * P[u, :L]
                    nlo, nhi = min(nlo, u - b), max(nhi, u - b)
            P, Q = Q, P
            lo, hi = nlo, nhi
            B += my
        if not exact:
            tot = P[lo:hi + 1, :L].sum()
            if tot > 0:
                P[lo:hi + 1, :L] /= tot
        prev = c
    P = P[:, :L]
    final = P[0]
    nz = [h for h in range(final.size) if final[h] != 0]
    values = np.asarray(nz, dtype=float) / 2.0
    if exact:
        counts = [int(final[h]) for h in nz]
        tot = sum(counts)
        probs = np.asarray([cnt / tot for cnt in counts], dtype=float)
    else:
        counts = None
        probs = np.asarray([final[h] for h in nz], dtype=float)
        probs = probs / probs.sum()
    return SRDDistribution(values=values, probs=probs, n=n, scale=srd_max(n), kind="exact", counts=counts,
                           info={"x_blocks": tie_blocks(xs), "y_blocks": tie_blocks(ys)})


def footrule_null_enumerate(x=None, y=None, n: int | None = None) -> SRDDistribution:
    """Brute-force enumeration of all ``n!`` arrangements (reference implementation, ``n <= 10``)."""
    xs = _as_multiset(x, n)
    ys = _as_multiset(y, xs.size if n is None else n)
    n = xs.size
    if n > 10:
        raise ValueError("enumeration is limited to n <= 10")
    vals: dict[float, int] = {}
    for p in itertools.permutations(range(n)):
        d = float(np.abs(xs[list(p)] - ys).sum())
        vals[d] = vals.get(d, 0) + 1
    keys = sorted(vals)
    counts = [vals[k] for k in keys]
    probs = np.asarray(counts, dtype=float) / math.factorial(n)
    return SRDDistribution(values=np.asarray(keys), probs=probs, n=n, scale=srd_max(n), kind="enumeration", counts=counts)


# --------------------------------------------------------------------------- moments, normal
def footrule_null_moments(x=None, y=None, n: int | None = None) -> tuple[float, float]:
    r"""Exact mean and variance of the null distribution (Hoeffding, 1951), any ties.

    >>> m, v = footrule_null_moments(n=10)
    >>> round(m, 6), round(v, 6)
    (33.0, 50.6)
    """
    xs = _as_multiset(x, n)
    ys = _as_multiset(y, xs.size if n is None else n)
    nn = xs.size
    C = np.abs(ys[:, None] - xs[None, :])
    mean = C.sum() / nn
    D = C - C.mean(axis=1, keepdims=True) - C.mean(axis=0, keepdims=True) + C.mean()
    var = (D ** 2).sum() / (nn - 1) if nn > 1 else 0.0
    return float(mean), float(var)


def footrule_null_normal(x=None, y=None, n: int | None = None) -> NormalSRD:
    """Normal approximation with exact moments for the given tie patterns."""
    nn = _as_multiset(x, n).size
    m, v = footrule_null_moments(x, y, nn)
    return NormalSRD(values=np.array([m]), probs=np.array([1.0]), n=nn, scale=srd_max(nn), kind="normal",
                     mu=m, sigma=math.sqrt(max(v, 1e-300)))


# --------------------------------------------------------------------------- Monte Carlo
def random_ranking_with_ties(n: int, tie_probability: float = 0.0, rng=None) -> np.ndarray:
    """A random ranking of ``n`` objects in which adjacent positions are tied with the given probability."""
    rng = as_rng(rng)
    order = rng.permutation(n)
    tied = rng.random(n - 1) < tie_probability if n > 1 else np.zeros(0, bool)
    blocks, b = [], 1
    for t in tied:
        if t:
            b += 1
        else:
            blocks.append(b)
            b = 1
    blocks.append(b)
    mids = midranks_from_blocks(blocks)
    r = np.empty(n)
    r[order] = mids
    return r


def footrule_null_monte_carlo(x=None, y=None, n: int | None = None, n_sim: int = 100_000, option: str = "f",
                              tie_probability: float | None = None, random_state=None, chunk: int = 20_000) -> SRDDistribution:
    """Monte Carlo null distribution with the options of the rSRD package.

    ``option``:
    ``"n"`` no ties, fixed reference; ``"r"`` no ties, both vectors random;
    ``"t"`` both vectors with ties of probability ``tie_probability``;
    ``"p"`` random solution with tie probability ``tie_probability``, fixed reference;
    ``"d"`` the solution keeps its observed tie pattern, fixed reference;
    ``"f"`` (default) both keep their observed tie patterns (the permutation null).
    """
    rng = as_rng(random_state)
    if x is None and y is None and n is None:
        raise ValueError("give x, y or n")
    nn = n if n is not None else (len(x) if x is not None else len(y))
    xs = _as_multiset(x, nn)
    ys = _as_multiset(y, nn) if y is not None else np.arange(1, nn + 1, dtype=float)
    out = []
    done = 0
    while done < n_sim:
        k = min(chunk, n_sim - done)
        if option in ("n", "r"):
            base_x, base_y = np.arange(1, nn + 1, dtype=float), np.arange(1, nn + 1, dtype=float)
        elif option == "d":
            base_x, base_y = xs, np.arange(1, nn + 1, dtype=float)
        elif option == "f":
            base_x, base_y = xs, ys
        elif option in ("t", "p"):
            if tie_probability is None:
                raise ValueError("option 't' or 'p' needs tie_probability")
            base_x = base_y = None
        else:
            raise ValueError("option must be one of 'n', 'r', 't', 'p', 'd', 'f'")
        if base_x is not None:
            perm = np.argsort(rng.random((k, nn)), axis=1)
            Xp = base_x[perm]
            if option == "r":
                Yp = base_y[np.argsort(rng.random((k, nn)), axis=1)]
            else:
                Yp = np.broadcast_to(base_y, (k, nn))
            d = np.abs(Xp - Yp).sum(axis=1)
        else:
            d = np.empty(k)
            yfix = np.arange(1, nn + 1, dtype=float)
            for s in range(k):
                xr = random_ranking_with_ties(nn, tie_probability, rng)
                yr = random_ranking_with_ties(nn, tie_probability, rng) if option == "t" else yfix
                d[s] = np.abs(xr - yr).sum()
        out.append(d)
        done += k
    d = np.concatenate(out)
    vals, cnt = np.unique(np.round(d * 2) / 2, return_counts=True)
    return SRDDistribution(values=vals.astype(float), probs=cnt / cnt.sum(), n=nn, scale=srd_max(nn), kind="monte-carlo",
                           info={"n_sim": n_sim, "option": option})


# --------------------------------------------------------------------------- other distances
def kendall_null_exact(n: int) -> SRDDistribution:
    r"""Exact distribution of the number of discordant pairs (Mahonian numbers).

    The generating function is :math:`\prod_{k=1}^{n}(1+q+\dots+q^{k-1})`.

    >>> kendall_null_exact(3).counts
    [1, 2, 2, 1]
    """
    c = [1]
    for k in range(1, n + 1):
        new = [0] * (len(c) + k - 1)
        for i, ci in enumerate(c):
            for j in range(k):
                new[i + j] += ci
        c = new
    tot = sum(c)
    return SRDDistribution(values=np.arange(len(c), dtype=float), probs=np.asarray([x / tot for x in c]), n=n,
                           scale=n * (n - 1) / 2, kind="exact", counts=c)


def cayley_null_exact(n: int) -> SRDDistribution:
    """Exact distribution of the Cayley distance ``n - #cycles`` (Stirling numbers of the first kind)."""
    s = [[0] * (n + 1) for _ in range(n + 1)]
    s[0][0] = 1
    for i in range(1, n + 1):
        for k in range(1, i + 1):
            s[i][k] = s[i - 1][k - 1] + (i - 1) * s[i - 1][k]
    counts = [s[n][n - d] for d in range(n)]
    tot = sum(counts)
    return SRDDistribution(values=np.arange(n, dtype=float), probs=np.asarray([c / tot for c in counts]), n=n,
                           scale=max(n - 1, 1), kind="exact", counts=counts)


def hamming_null_exact(n: int) -> SRDDistribution:
    """Exact distribution of the Hamming distance ``n - #fixed points`` (rencontres numbers)."""
    der = [1, 0]
    for k in range(2, n + 1):
        der.append((k - 1) * (der[-1] + der[-2]))
    counts = [math.comb(n, n - d) * der[d] for d in range(n + 1)]
    tot = sum(counts)
    return SRDDistribution(values=np.arange(n + 1, dtype=float), probs=np.asarray([c / tot for c in counts]), n=n,
                           scale=n, kind="exact", counts=counts)


def distance_null_monte_carlo(distance, r, q, n_sim: int = 20_000, random_state=None) -> SRDDistribution:
    """Permutation null distribution of any rank distance (keeps both tie patterns)."""
    from .distances import distance_max, get_distance

    f, name = get_distance(distance)
    rng = as_rng(random_state)
    r = np.asarray(r, dtype=float)
    q = np.asarray(q, dtype=float)
    d = np.asarray([f(r[rng.permutation(r.size)], q) for _ in range(n_sim)])
    vals, cnt = np.unique(np.round(d, 9), return_counts=True)
    return SRDDistribution(values=vals, probs=cnt / cnt.sum(), n=r.size, scale=distance_max(name, r.size),
                           kind="monte-carlo", info={"n_sim": n_sim, "distance": name})


# --------------------------------------------------------------------------- dispatcher
def null_distribution(x=None, y=None, n: int | None = None, method: str = "auto", distance: str = "footrule",
                      n_sim: int = 100_000, random_state=None, max_exact: int = 200) -> SRDDistribution:
    """Null distribution of SRD (or of another rank distance) for the given tie patterns.

    ``x`` and ``y`` define tie patterns with average ranks; wrap them in
    :class:`srdkit.distribution.Ranks` to use the rank values of another tie rule.

    ``method``: ``"exact"`` (dynamic programme), ``"enumerate"`` (brute force,
    ``n <= 10``), ``"monte-carlo"``, ``"normal"`` (exact moments) or ``"auto"``
    (exact up to ``max_exact`` objects, normal above).
    """
    nn = n if n is not None else (len(x) if x is not None else len(y))
    if distance != "footrule":
        no_ties = (x is None or len(tie_blocks(x)) == nn) and (y is None or len(tie_blocks(y)) == nn)
        exact_fun = {"kendall": kendall_null_exact, "cayley": cayley_null_exact, "hamming": hamming_null_exact}
        if no_ties and distance in exact_fun and method in ("auto", "exact"):
            return exact_fun[distance](nn)
        xr = np.arange(1, nn + 1, dtype=float) if x is None else np.asarray(x, dtype=float)
        yr = np.arange(1, nn + 1, dtype=float) if y is None else np.asarray(y, dtype=float)
        return distance_null_monte_carlo(distance, xr, yr, n_sim=min(n_sim, 20_000), random_state=random_state)
    if method == "auto":
        method = "exact" if nn <= max_exact else "normal"
    if method == "exact":
        return footrule_null_exact(x, y, nn)
    if method == "enumerate":
        return footrule_null_enumerate(x, y, nn)
    if method in ("monte-carlo", "mc"):
        return footrule_null_monte_carlo(x, y, nn, n_sim=n_sim, random_state=random_state)
    if method == "normal":
        return footrule_null_normal(x, y, nn)
    raise ValueError("method must be 'auto', 'exact', 'enumerate', 'monte-carlo' or 'normal'")
