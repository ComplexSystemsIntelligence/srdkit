r"""Rank distances: the generalized SRD family.

SRD is the :math:`L_1` (footrule) distance between a rank vector and the
reference ranks. Replacing the footrule by another distance between rankings
gives a family of SRD-like measures, all usable with :func:`srdkit.srd`
(``distance=...``), :func:`srdkit.pairwise_srd` and :func:`srdkit.crrn`:

==============  ===========================================================  ============================
name            definition                                                   maximum
==============  ===========================================================  ============================
``footrule``    :math:`\sum_i |r_i-q_i|` (SRD)                                :math:`\lfloor n^2/2\rfloor`
``spearman``    :math:`\sum_i (r_i-q_i)^2`                                    :math:`n(n^2-1)/3`
``euclidean``   :math:`\sqrt{\sum_i (r_i-q_i)^2}`                             :math:`\sqrt{n(n^2-1)/3}`
``kendall``     discordant pairs (+1/2 per pair tied in one ranking only)     :math:`n(n-1)/2`
``cayley``      minimum number of transpositions, :math:`n-\#\text{cycles}`   :math:`n-1`
``ulam``        :math:`n-` longest increasing subsequence                     :math:`n-1`
``hamming``     number of objects with different ranks                        :math:`n`
``chebyshev``   :math:`\max_i |r_i-q_i|`                                      :math:`n-1`
==============  ===========================================================  ============================

Metric properties. Without ties the footrule, the Euclidean, Kendall, Cayley,
Ulam, Hamming and Chebyshev distances are metrics on permutations; the Spearman
distance :math:`\sum_i (r_i-q_i)^2` is not (it is a squared Euclidean distance
and violates the triangle inequality), its square root is. The same holds for
distances derived from correlation coefficients (:func:`correlation_distance`):
:math:`1-\rho` and :math:`(1-\rho)/2` are proportional to the Spearman
distance and are not metrics, :math:`\sqrt{(1-\rho)/2}` is;
:math:`(1-\tau)/2` is the scaled Kendall distance (a metric without ties, but
not with the :math:`\tau_b` correction for ties); :math:`1-|\rho|`,
:math:`1-\rho^2`, :math:`1-|\tau|` and :math:`1-\tau^2` are not metrics, since
they give distance zero to a ranking and its reverse. :func:`check_metric`
verifies such statements by brute force for small ``n``.

Comparisons of SRD with Kendall's and Spearman's coefficients are reported by
Héberger and Škrbić (2012) and Sipos et al. (2018); the latter also combine the
Cayley distance with the footrule. Top-*k* lists follow Fagin, Kumar and Sivakumar
(2003); position- and element-weighted footrules follow Kumar and Vassilvitskii
(2010) and are in :mod:`srdkit.weighted`.
"""

from __future__ import annotations

import bisect

import numpy as np


def footrule(r, q) -> float:
    """Spearman's footrule (SRD): sum of absolute rank differences.

    >>> footrule([1, 2, 3, 4], [4, 3, 2, 1])
    8.0
    """
    return float(np.abs(np.asarray(r, float) - np.asarray(q, float)).sum())


def spearman(r, q) -> float:
    """Sum of squared rank differences (the numerator of Spearman's rho)."""
    return float(((np.asarray(r, float) - np.asarray(q, float)) ** 2).sum())


def euclidean(r, q) -> float:
    """Euclidean (:math:`L_2`) rank distance, the square root of the Spearman distance (a metric)."""
    return float(np.sqrt(spearman(r, q)))


def kendall(r, q) -> float:
    """Kendall (Kemeny) distance: discordant pairs, and 1/2 for every pair tied in exactly one ranking.

    >>> kendall([1, 2, 3], [3, 2, 1])
    3.0
    >>> kendall([1, 2, 3], [1.5, 1.5, 3])
    0.5
    """
    r = np.asarray(r, float)
    q = np.asarray(q, float)
    dr = np.sign(r[:, None] - r[None, :])
    dq = np.sign(q[:, None] - q[None, :])
    iu = np.triu_indices(r.size, 1)
    a, b = dr[iu], dq[iu]
    disc = np.sum(a * b < 0)
    half = np.sum((a == 0) ^ (b == 0))
    return float(disc + 0.5 * half)


def _perm(r, q) -> np.ndarray:
    """Permutation sigma with sigma[position of i in q] = position of i in r (ties broken by order)."""
    r = np.asarray(r, float)
    q = np.asarray(q, float)
    pr = np.argsort(np.argsort(r, kind="stable"), kind="stable")
    pq = np.argsort(np.argsort(q, kind="stable"), kind="stable")
    sigma = np.empty(r.size, dtype=int)
    sigma[pq] = pr
    return sigma


def cayley(r, q) -> float:
    """Cayley distance: minimum number of transpositions turning one ranking into the other.

    >>> cayley([1, 2, 3, 4], [2, 1, 4, 3])
    2.0
    """
    s = _perm(r, q)
    seen = np.zeros(s.size, bool)
    cycles = 0
    for i in range(s.size):
        if not seen[i]:
            cycles += 1
            j = i
            while not seen[j]:
                seen[j] = True
                j = s[j]
    return float(s.size - cycles)


def ulam(r, q) -> float:
    """Ulam distance: ``n`` minus the length of the longest increasing subsequence.

    >>> ulam([1, 2, 3, 4], [2, 3, 4, 1])
    1.0
    """
    s = _perm(r, q)
    tails: list[int] = []
    for v in s:
        k = bisect.bisect_left(tails, v)
        if k == len(tails):
            tails.append(v)
        else:
            tails[k] = v
    return float(s.size - len(tails))


def hamming(r, q) -> float:
    """Number of objects whose ranks differ."""
    return float(np.sum(~np.isclose(np.asarray(r, float), np.asarray(q, float))))


def chebyshev(r, q) -> float:
    """Largest absolute rank difference."""
    return float(np.abs(np.asarray(r, float) - np.asarray(q, float)).max())


def lp_distance(p: float):
    """The :math:`L_p` rank distance ``(sum |r - q|^p)^(1/p)`` as a function."""

    def f(r, q):
        return float((np.abs(np.asarray(r, float) - np.asarray(q, float)) ** p).sum() ** (1.0 / p))

    f.__name__ = f"l{p:g}"
    return f


def topk_footrule(r, q, k: int, location: float | None = None, ascending: bool = True) -> float:
    r"""Footrule between two top-*k* lists with location parameter :math:`\ell` (Fagin et al., 2003).

    Objects outside the top *k* of a ranking get the rank :math:`\ell` (default
    :math:`k+1`). With ``ascending=True`` the top of a ranking is rank 1.
    """
    r = np.asarray(r, float)
    q = np.asarray(q, float)
    n = r.size
    if not ascending:
        r, q = n + 1 - r, n + 1 - q
    ell = k + 1 if location is None else location
    rr = np.where(r <= k, r, ell)
    qq = np.where(q <= k, q, ell)
    return float(np.abs(rr - qq).sum())


def cayley_footrule(r, q, lam: float = 0.5) -> float:
    """Convex combination of the normalized footrule and Cayley distances (between 0 and 1).

    A simple member of the family of combined footrule-Cayley measures proposed by
    Sipos et al. (2018); ``lam = 1`` gives the normalized footrule, ``lam = 0`` the
    normalized Cayley distance.
    """
    n = len(r)
    f = footrule(r, q) / max((n * n) // 2, 1)
    c = cayley(r, q) / max(n - 1, 1)
    return float(lam * f + (1 - lam) * c)


def correlation_distance(kind: str = "spearman", transform: str = "half"):
    r"""A distance derived from a rank correlation coefficient, as a function ``f(r, q)``.

    ``kind``: ``"spearman"`` (:math:`\rho`, Pearson correlation of the mid-ranks)
    or ``"kendall"`` (:math:`\tau_b`). ``transform``:

    ===============  ====================================  =======================  ===========================
    ``transform``    distance                              range                    metric?
    ===============  ====================================  =======================  ===========================
    ``"one-minus"``  :math:`1-c`                           :math:`[0,2]`            no for :math:`\rho`; for :math:`\tau` only without ties
    ``"half"``       :math:`(1-c)/2`                       :math:`[0,1]`            no for :math:`\rho`; for :math:`\tau` only without ties
    ``"sqrt"``       :math:`\sqrt{(1-c)/2}`                :math:`[0,1]`            yes for :math:`\rho`; for :math:`\tau` without ties [*]_
    ``"abs"``        :math:`1-|c|`                         :math:`[0,1]`            no (reversed ranking at 0)
    ``"square"``     :math:`1-c^2`                         :math:`[0,1]`            no (reversed ranking at 0)
    ===============  ====================================  =======================  ===========================

    The rescaled coefficient :math:`(c+1)/2` lies in :math:`[0,1]`; one minus it
    is the ``"half"`` transform. Without ties :math:`1-\rho = 6\sum_i d_i^2/(n(n^2-1))`
    is proportional to the squared Euclidean distance of the rank vectors, which
    is why only its square root satisfies the triangle inequality, and
    :math:`(1-\tau)/2` is the number of discordant pairs divided by
    :math:`n(n-1)/2`, the scaled Kendall (inversion) distance.

    .. [*] With ties no violation was found for :math:`n\le4` by
       :func:`check_metric`, which is not a proof.
    """
    from scipy import stats

    def coef(r, q):
        r = np.asarray(r, float)
        q = np.asarray(q, float)
        if kind == "spearman":
            return float(np.corrcoef(stats.rankdata(r), stats.rankdata(q))[0, 1])
        if kind == "kendall":
            return float(stats.kendalltau(r, q).statistic)
        raise ValueError("kind must be 'spearman' or 'kendall'")

    transforms = {"one-minus": lambda c: 1 - c, "half": lambda c: (1 - c) / 2,
                  "sqrt": lambda c: float(np.sqrt(max((1 - c) / 2, 0.0))),
                  "abs": lambda c: 1 - abs(c), "square": lambda c: 1 - c * c}
    if transform not in transforms:
        raise ValueError(f"transform must be one of {sorted(transforms)}")
    t = transforms[transform]

    def f(r, q):
        return float(t(coef(r, q)))

    f.__name__ = f"{kind}_{transform}"
    return f


def check_metric(distance, n: int = 5, ties: bool = False, tol: float = 1e-9) -> dict:
    """Brute-force check of the metric axioms of a rank distance for small ``n``.

    All permutations of ``n`` objects (``ties=False``) or all weak orders written
    as mid-rank vectors, without the all-tied one (``ties=True``), are compared
    pairwise. Returns the number of rankings, the number of pairs of different
    rankings at distance zero (identity of indiscernibles), the number of
    violated triangle inequalities ``d(a,c) > d(a,b) + d(b,c)`` and the largest
    excess. Symmetry is checked as well.
    """
    import itertools

    from scipy import stats

    f, name = get_distance(distance)
    if ties:
        seen = {}
        for vals in itertools.product(range(n), repeat=n):
            if len(set(vals)) > 1:
                r = tuple(stats.rankdata(vals))
                seen.setdefault(r, None)
        objs = [np.array(r) for r in seen]
    else:
        objs = [np.array(p, float) for p in itertools.permutations(range(1, n + 1))]
    m = len(objs)
    D = np.zeros((m, m))
    asym = 0
    for i in range(m):
        for j in range(i + 1, m):
            a, b = f(objs[i], objs[j]), f(objs[j], objs[i])
            asym += abs(a - b) > tol
            D[i, j] = D[j, i] = a
    zero = int(np.sum(np.isclose(D, 0.0, atol=tol) & ~np.eye(m, dtype=bool)) // 2)
    viol, worst = 0, 0.0
    for j in range(m):
        excess = D - (D[:, [j]] + D[[j], :])
        viol += int(np.sum(excess > tol))
        worst = max(worst, float(excess.max()))
    return {"distance": name, "n": n, "ties": ties, "rankings": m, "zero_pairs": zero, "asymmetric_pairs": int(asym),
            "triangle_violations": viol, "worst_excess": worst,
            "metric": zero == 0 and viol == 0 and asym == 0}


DISTANCES = {"footrule": footrule, "srd": footrule, "l1": footrule, "spearman": spearman, "kendall": kendall,
             "euclidean": euclidean, "l2": euclidean,
             "cayley": cayley, "ulam": ulam, "hamming": hamming, "chebyshev": chebyshev,
             "cayley_footrule": cayley_footrule}


def get_distance(distance):
    """Return ``(function, name)`` for a distance name or callable."""
    if callable(distance):
        return distance, getattr(distance, "__name__", "custom")
    key = str(distance).lower()
    if key not in DISTANCES:
        raise ValueError(f"unknown distance {distance!r}; available: {sorted(DISTANCES)}")
    name = {"srd": "footrule", "l1": "footrule", "l2": "euclidean"}.get(key, key)
    return DISTANCES[key], name


def distance_max(name: str, n: int) -> float:
    """Largest value of a rank distance for ``n`` objects without ties (normalizing constant)."""
    n = int(n)
    table = {"footrule": (n * n) // 2, "spearman": n * (n * n - 1) / 3, "kendall": n * (n - 1) / 2,
             "euclidean": float(np.sqrt(n * (n * n - 1) / 3)),
             "cayley": n - 1, "ulam": n - 1, "hamming": n, "chebyshev": n - 1, "cayley_footrule": 1.0}
    if name in table:
        return float(table[name]) if table[name] else 1.0
    if name.startswith("l") and name[1:].replace(".", "").isdigit():
        p = float(name[1:])
        k = np.arange(1, n + 1)
        return float((np.abs(k - k[::-1]) ** p).sum() ** (1 / p))
    # custom callable: the reversed ranking is the natural extreme
    return float(n * n // 2) if n > 1 else 1.0


def distance_matrix(R, distance="footrule") -> np.ndarray:
    """Pairwise distance matrix between the columns of a rank matrix."""
    f, _ = get_distance(distance)
    R = np.asarray(R, float)
    m = R.shape[1]
    D = np.zeros((m, m))
    for a in range(m):
        for b in range(a + 1, m):
            D[a, b] = D[b, a] = f(R[:, a], R[:, b])
    return D
