r"""Promethee II, GAIA and the Promethee-based SRD (P-SRD).

Promethee (Brans and Vincke, 1985) compares the alternatives :math:`a_i` pairwise
on every criterion :math:`g_k`. A preference function :math:`F_k` maps the
difference :math:`d_k(a_i,a_j)=g_k(a_i)-g_k(a_j)` to a preference degree
:math:`P_k(a_i,a_j)\in[0,1]`; the unicriterion net flow is

.. math:: \phi_k(a_i)=\frac{1}{n-1}\sum_{j}\bigl[P_k(a_i,a_j)-P_k(a_j,a_i)\bigr],

and Promethee II ranks the alternatives by the global net flow
:math:`\phi(a_i)=\sum_k w_k\phi_k(a_i)`. GAIA projects the matrix of unicriterion
flows onto its first principal plane (Brans and Mareschal).

SRD as a special case of Promethee
----------------------------------
Abonyi, Czvetkó, Kosztyán and Héberger (2022) showed that SRD is a special case
of Promethee and proposed P-SRD, :math:`\sum_i|\phi_k(a_i)-\phi(a_i)|`. The
connection is exact: with the *usual* preference function
(:math:`P=1` if :math:`d>0`, else 0) the unicriterion flow is an affine function of
the mid-rank,

.. math:: \phi_k(a_i)=\frac{L_i-G_i}{n-1}=\frac{2r_{ik}-n-1}{n-1},

where :math:`L_i` (:math:`G_i`) counts the alternatives below (above) :math:`a_i`;
hence the footrule distance of two criteria equals
:math:`\frac{n-1}{2}\sum_i|\phi_k(a_i)-\phi_l(a_i)|` (:func:`srd_promethee_identity`
checks this numerically). P-SRD with the usual criterion is SRD against the mean
rank, and other preference functions give a family of SRD variants that use the
size of the differences. The module also implements the two other improvements of
the paper: principal factoring with communality analysis (P-PFA) and sparse
principal components for the GAIA plane (P-sPCA).
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from ._utils import as_frame, srd_max
from .core import SRDResult
from .ranking import rank_vector


# --------------------------------------------------------------------------- preference functions
def preference(d, kind: str = "usual", q: float = 0.0, p: float = 1.0, s: float = 1.0):
    """Preference degree of a difference (or array of differences).

    ``kind``: ``"usual"``, ``"ushape"`` (indifference threshold ``q``),
    ``"vshape"`` (preference threshold ``p``), ``"level"`` (``q``, ``p``),
    ``"linear"`` (``q``, ``p``), ``"gaussian"`` (``s``).
    """
    d = np.asarray(d, float)
    if kind == "usual":
        return (d > 0).astype(float)
    if kind == "ushape":
        return (d > q).astype(float)
    if kind == "vshape":
        return np.clip(d / p, 0, 1) * (d > 0)
    if kind == "level":
        return np.where(d > p, 1.0, np.where(d > q, 0.5, 0.0))
    if kind == "linear":
        return np.where(d > p, 1.0, np.where(d > q, (d - q) / (p - q), 0.0))
    if kind == "gaussian":
        return np.where(d > 0, 1 - np.exp(-d ** 2 / (2 * s ** 2)), 0.0)
    raise ValueError("kind must be 'usual', 'ushape', 'vshape', 'level', 'linear' or 'gaussian'")


@dataclass
class PrometheeResult:
    """Flows of Promethee: ``phi_plus``, ``phi_minus``, ``phi`` (net) and the unicriterion flows ``unicriterion``."""

    phi_plus: pd.Series
    phi_minus: pd.Series
    phi: pd.Series
    unicriterion: pd.DataFrame
    weights: np.ndarray
    meta: dict = field(default_factory=dict)

    @property
    def ranking(self) -> pd.Series:
        """Promethee II ranks (1 = best)."""
        return pd.Series(rank_vector(-self.phi.to_numpy(), ties="min"), index=self.phi.index, name="rank")

    def to_frame(self) -> pd.DataFrame:
        return pd.DataFrame({"phi+": self.phi_plus, "phi-": self.phi_minus, "phi": self.phi,
                             "rank": self.ranking}).sort_values("rank")


def _spec(spec, columns, default):
    if isinstance(spec, dict):
        return [spec.get(c, default) for c in columns]
    if isinstance(spec, (list, tuple)):
        return list(spec)
    return [spec] * len(columns)


def promethee(X, weights=None, functions="usual", params=None, directions=None) -> PrometheeResult:
    """Promethee I/II flows.

    Parameters
    ----------
    X : array-like or DataFrame (alternatives x criteria)
    weights : array-like, optional
        Criteria weights (normalized to sum to one); equal by default.
    functions : str, list or dict
        Preference function(s) (see :func:`preference`).
    params : dict, list of dicts or dict of dicts
        Thresholds ``q``, ``p``, ``s`` of the preference functions.
    directions : list or dict
        ``"max"`` (default) or ``"min"`` per criterion.
    """
    df = as_frame(X)
    A = df.to_numpy(float)
    n, m = A.shape
    w = np.full(m, 1.0 / m) if weights is None else np.asarray(weights, float) / np.sum(weights)
    funcs = _spec(functions, df.columns, "usual")
    if params is None:
        pars = [{}] * m
    elif isinstance(params, dict) and set(params) <= set(df.columns):
        pars = [params.get(c, {}) for c in df.columns]
    elif isinstance(params, dict):
        pars = [params] * m
    else:
        pars = list(params)
    dirs = _spec(directions if directions is not None else "max", df.columns, "max")
    uni = np.zeros((n, m))
    plus = np.zeros(n)
    minus = np.zeros(n)
    for k in range(m):
        g = A[:, k] if str(dirs[k]).lower() != "min" else -A[:, k]
        D = g[:, None] - g[None, :]
        P = preference(D, funcs[k], **pars[k])
        np.fill_diagonal(P, 0.0)
        fp = P.sum(axis=1) / (n - 1)
        fm = P.sum(axis=0) / (n - 1)
        uni[:, k] = fp - fm
        plus += w[k] * fp
        minus += w[k] * fm
    U = pd.DataFrame(uni, index=df.index, columns=df.columns)
    return PrometheeResult(phi_plus=pd.Series(plus, index=df.index, name="phi+"),
                           phi_minus=pd.Series(minus, index=df.index, name="phi-"),
                           phi=pd.Series(plus - minus, index=df.index, name="phi"), unicriterion=U, weights=w,
                           meta={"functions": funcs, "params": pars, "directions": dirs})


def srd_promethee_identity(X) -> float:
    """Largest deviation between the usual-criterion unicriterion flows and ``(2 r - n - 1)/(n - 1)``.

    The value is zero up to rounding, which is the exact form of "SRD is a special
    case of Promethee".

    >>> X = np.array([[1, 5], [2, 2], [2, 7], [9, 1]], dtype=float)
    >>> srd_promethee_identity(X) < 1e-12
    True
    """
    df = as_frame(X)
    n = df.shape[0]
    res = promethee(df, functions="usual")
    dev = 0.0
    for c in df.columns:
        r = rank_vector(df[c].to_numpy())
        dev = max(dev, float(np.max(np.abs(res.unicriterion[c].to_numpy() - (2 * r - n - 1) / (n - 1)))))
    return dev


def p_srd(X, weights=None, functions="usual", params=None, directions=None, rerank: bool = False) -> SRDResult:
    r"""Promethee-based SRD (P-SRD) of every criterion against the global net flow.

    The flows are mapped to the rank scale, :math:`r=((n-1)\phi+n+1)/2`, so that
    the values are directly comparable with SRD (with the usual preference function
    P-SRD equals SRD against the mean rank). With ``rerank=True`` the global net
    flow is ranked first (the classical SRD convention of a ranked reference).
    """
    df = as_frame(X)
    n = df.shape[0]
    pr = promethee(df, weights, functions, params, directions)
    to_rank = lambda v: ((n - 1) * np.asarray(v, float) + n + 1) / 2.0  # noqa: E731
    R = pr.unicriterion.apply(to_rank)
    q = rank_vector(pr.phi.to_numpy()) if rerank else to_rank(pr.phi.to_numpy())
    diff = R.sub(q, axis=0)
    vals = diff.abs().sum(axis=0)
    res = SRDResult(srd=pd.Series(vals.to_numpy(), index=df.columns, name="P-SRD"), srd_max=srd_max(n), n=n, ranks=R,
                    reference=pr.phi.to_numpy(), reference_ranks=np.asarray(q, float), differences=diff, data=df,
                    reference_method="Promethee net flow", ties="average", distance="footrule",
                    meta={"promethee": pr, "flow_l1": pr.unicriterion.sub(pr.phi, axis=0).abs().sum(axis=0),
                          "label": "P-SRD"})
    return res


# --------------------------------------------------------------------------- GAIA
@dataclass
class GAIAResult:
    scores: pd.DataFrame
    loadings: pd.DataFrame
    explained: np.ndarray
    decision_stick: np.ndarray
    sparse: bool = False


def gaia(flows, weights=None, n_components: int = 2, sparse_nonzero: int | None = None) -> GAIAResult:
    """GAIA plane: principal components of the unicriterion net flow matrix.

    ``flows`` is a :class:`PrometheeResult` or an (alternatives x criteria) flow
    matrix. With ``sparse_nonzero`` the loadings are sparse (P-sPCA): every
    component keeps that many criteria (truncated power method).
    """
    U = flows.unicriterion if isinstance(flows, PrometheeResult) else as_frame(flows)
    if weights is None and isinstance(flows, PrometheeResult):
        weights = flows.weights
    Z = U.to_numpy(float) - U.to_numpy(float).mean(axis=0)
    m = Z.shape[1]
    if sparse_nonzero is None:
        u, s, vt = np.linalg.svd(Z, full_matrices=False)
        V = vt[:n_components].T
        explained = s[:n_components] ** 2 / (s ** 2).sum()
    else:
        V = sparse_pca(Z, n_components, sparse_nonzero)
        tot = (Z ** 2).sum()
        explained = np.array([((Z @ V[:, k]) ** 2).sum() / tot for k in range(n_components)])
    scores = Z @ V
    w = np.full(m, 1.0 / m) if weights is None else np.asarray(weights, float) / np.sum(weights)
    stick = w @ V
    cols = [f"PC{k + 1}" for k in range(n_components)]
    return GAIAResult(scores=pd.DataFrame(scores, index=U.index, columns=cols),
                      loadings=pd.DataFrame(V, index=U.columns, columns=cols), explained=explained,
                      decision_stick=stick, sparse=sparse_nonzero is not None)


def sparse_pca(Z, n_components: int = 2, n_nonzero: int = 5, max_iter: int = 500, tol: float = 1e-10, random_state=0) -> np.ndarray:
    """Sparse loadings by the truncated power method with deflation (exactly ``n_nonzero`` per component)."""
    Z = np.asarray(Z, float)
    S = Z.T @ Z
    m = S.shape[0]
    k = min(int(n_nonzero), m)
    V = np.zeros((m, n_components))
    rng = np.random.default_rng(random_state)
    for c in range(n_components):
        w, vecs = np.linalg.eigh(S)
        v = vecs[:, -1] + 1e-6 * rng.standard_normal(m)
        for _ in range(max_iter):
            u = S @ v
            keep = np.argsort(np.abs(u))[-k:]
            new = np.zeros(m)
            new[keep] = u[keep]
            nrm = np.linalg.norm(new)
            if nrm == 0:
                break
            new /= nrm
            if np.linalg.norm(new - v) < tol:
                v = new
                break
            v = new
        V[:, c] = v
        lam = v @ S @ v
        S = S - lam * np.outer(v, v)  # Hotelling deflation
    return V


def index_of_sparseness(Z, V) -> float:
    r"""Index of sparseness :math:`(V_a V_s/V_o^2)\cdot(\#0/(n p))` of sparse loadings ``V``.

    :math:`V_a` is the adjusted variance (QR decomposition of the scores),
    :math:`V_s` the unadjusted variance of the sparse scores, :math:`V_o` the
    variance of the same number of ordinary principal components and
    :math:`\#0` the number of zero loadings among the :math:`n p` loadings.
    """
    Z = np.asarray(Z, float)
    V = np.asarray(V, float)
    T = Z @ V
    _, Rq = np.linalg.qr(T)
    va = float((np.diag(Rq) ** 2).sum())
    vs = float((T ** 2).sum())
    s = np.linalg.svd(Z, compute_uv=False)
    vo = float((s[:V.shape[1]] ** 2).sum())
    zeros = int(np.sum(np.isclose(V, 0)))
    return va * vs / vo ** 2 * zeros / V.size


# --------------------------------------------------------------------------- P-PFA
def msa(X) -> tuple[float, pd.Series]:
    r"""Kaiser's measure of sampling adequacy: overall value and one value per criterion.

    :math:`\mathrm{MSA}_j=\sum_{i\ne j}r_{ij}^2/\bigl(\sum_{i\ne j}r_{ij}^2+\sum_{i\ne j}q_{ij}^2\bigr)` with
    the correlations :math:`r_{ij}` and partial correlations :math:`q_{ij}`.
    """
    df = as_frame(X)
    Rm = np.corrcoef(df.to_numpy(float), rowvar=False)
    Pinv = np.linalg.pinv(Rm)
    d = np.sqrt(np.outer(np.diag(Pinv), np.diag(Pinv)))
    Qm = -Pinv / d
    np.fill_diagonal(Rm, 0)
    np.fill_diagonal(Qm, 0)
    r2, q2 = Rm ** 2, Qm ** 2
    per = r2.sum(axis=0) / (r2.sum(axis=0) + q2.sum(axis=0))
    overall = r2.sum() / (r2.sum() + q2.sum())
    return float(overall), pd.Series(per, index=df.columns, name="MSA")


def varimax(L, gamma: float = 1.0, max_iter: int = 100, tol: float = 1e-8) -> np.ndarray:
    """Varimax rotation of a loading matrix."""
    L = np.asarray(L, float)
    p, k = L.shape
    Rot = np.eye(k)
    d = 0.0
    for _ in range(max_iter):
        Lr = L @ Rot
        u, s, vt = np.linalg.svd(L.T @ (Lr ** 3 - (gamma / p) * Lr @ np.diag((Lr ** 2).sum(axis=0))))
        Rot = u @ vt
        d_new = s.sum()
        if d_new < d * (1 + tol):
            break
        d = d_new
    return L @ Rot


def principal_factors(X, n_factors: int = 2, rotate: bool = True) -> tuple[pd.DataFrame, pd.Series]:
    """Principal component factoring of the correlation matrix (optionally varimax rotated); loadings and communalities."""
    df = as_frame(X)
    Rm = np.corrcoef(df.to_numpy(float), rowvar=False)
    w, V = np.linalg.eigh(Rm)
    idx = np.argsort(w)[::-1][:n_factors]
    L = V[:, idx] * np.sqrt(np.clip(w[idx], 0, None))
    if rotate and n_factors > 1:
        L = varimax(L)
    load = pd.DataFrame(L, index=df.columns, columns=[f"F{k + 1}" for k in range(n_factors)])
    return load, (load ** 2).sum(axis=1).rename("communality")


def p_pfa(X, n_factors: int = 2, msa_min: float = 0.5, communality_min: float = 0.5, c_min: float = 0.2,
          max_rounds: int = 50) -> dict:
    """Criteria reduction by principal factoring (P-PFA, Abonyi et al. 2022).

    Criteria are removed in turn when their MSA is below ``msa_min``, when their
    communality is below ``communality_min`` and when they are *common* to several
    factors, i.e. their largest absolute loading :math:`|p_{j1}|` exceeds neither
    :math:`|p_{j2}|+c_{\\min}` nor :math:`2|p_{j2}|`. Returns the kept criteria, the
    rotated loadings, the factor assignment and the removal log.
    """
    df = as_frame(X)
    keep = list(df.columns)
    log = []
    for _ in range(max_rounds):
        changed = False
        _, per = msa(df[keep])
        low = per[per < msa_min]
        if len(low) and len(keep) - 1 > n_factors:
            worst = low.idxmin()
            keep.remove(worst)
            log.append((worst, "MSA", float(low.min())))
            continue
        load, comm = principal_factors(df[keep], n_factors)
        lowc = comm[comm < communality_min]
        if len(lowc) and len(keep) - 1 > n_factors:
            worst = lowc.idxmin()
            keep.remove(worst)
            log.append((worst, "communality", float(lowc.min())))
            continue
        a = np.sort(np.abs(load.to_numpy()), axis=1)[:, ::-1]
        common = [c for c, (p1, p2) in zip(load.index, a[:, :2]) if not (p1 > p2 + c_min or p1 > 2 * p2)] if n_factors > 1 else []
        if common and len(keep) - 1 > n_factors:
            keep.remove(common[0])
            log.append((common[0], "common", None))
            changed = True
        if not changed:
            break
    load, comm = principal_factors(df[keep], n_factors)
    assign = load.abs().idxmax(axis=1).rename("factor")
    return {"kept": keep, "loadings": load, "communality": comm, "assignment": assign,
            "removed": pd.DataFrame(log, columns=["criterion", "reason", "value"])}
