r"""One-call SRD analysis and report.

:func:`analyze` runs the complete SRD procedure — SRD values, the exact
randomization test, cross-validation with paired tests, the compact letter
display of indistinguishable solutions and optional diagnostics — and returns an
:class:`SRDReport` that can be printed, exported to Markdown or HTML, or plotted.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from .core import SRDResult, srd
from .validation import CRRNResult, CVResult, cross_validate, crrn


def summarize(result: SRDResult, crrn_result: CRRNResult | None = None, cv: CVResult | None = None, test: str = "wilcoxon",
              alpha: float = 0.05) -> pd.DataFrame:
    """Summary table: SRD, SRD%, CRRN probabilities and verdict, CV median and IQR, group letters."""
    tab = result.to_frame()
    if crrn_result is not None:
        tab = tab.join(crrn_result.table[["p_lower", "p_upper", "verdict"]])
    if cv is not None:
        s = cv.summary()
        tab["CV_median%"] = 100 * s["median"]
        tab["CV_IQR%"] = 100 * (s["Q3"] - s["Q1"])
        if len(result.srd) >= 2 and cv.n_folds >= 5:
            try:
                tab["group"] = cv.groups(test=test, alpha=alpha)
            except ValueError:
                pass
    return tab


@dataclass
class SRDReport:
    """Everything an SRD analysis produces (see :func:`analyze`)."""

    result: SRDResult
    crrn: CRRNResult
    cv: CVResult | None
    table: pd.DataFrame
    tests: pd.DataFrame | None = None
    extras: dict = field(default_factory=dict)

    def to_markdown(self, digits: int = 3) -> str:
        """The summary table and the tests as Markdown (no extra dependency)."""
        lines = [f"## SRD analysis (n = {self.result.n} objects, m = {len(self.result.srd)} solutions, "
                 f"reference = {self.result.reference_method})", ""]
        p = self.crrn.percentiles
        lines.append(f"Random-ranking limits (normalized): XX1 = {p['XX1']:.3f}, Med = {p['Med']:.3f}, XX19 = {p['XX19']:.3f}")
        lines.append("")
        lines += _md_table(self.table.reset_index(), digits)
        if self.tests is not None and len(self.tests):
            lines += ["", f"Paired tests ({self.tests.attrs.get('test', '')}):", ""]
            lines += _md_table(self.tests, digits)
        return "\n".join(lines)

    def to_html(self, digits: int = 3) -> str:
        head = f"<h2>SRD analysis</h2><p>n = {self.result.n}, reference = {self.result.reference_method}</p>"
        body = self.table.round(digits).to_html()
        tests = self.tests.round(digits).to_html(index=False) if self.tests is not None else ""
        return head + body + tests

    def plot(self, **kwargs):
        from .viz import plot_report

        return plot_report(self, **kwargs)

    def __repr__(self) -> str:
        return self.to_markdown()


def _md_table(df: pd.DataFrame, digits: int) -> list[str]:
    def fmt(v):
        if isinstance(v, (float, np.floating)):
            return f"{v:.{digits}g}" if abs(v) < 1e-3 and v != 0 else f"{v:.{digits}f}"
        return str(v)

    cols = list(df.columns)
    out = ["| " + " | ".join(map(str, cols)) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, row in df.iterrows():
        out.append("| " + " | ".join(fmt(row[c]) for c in cols) + " |")
    return out


def analyze(X, reference="mean", ties: str = "average", alpha: float = 0.05, cv_scheme: str = "random", n_folds: int = 8,
            test: str = "wilcoxon", diagnostics: bool = False, random_state=0, **srd_kwargs) -> SRDReport:
    """The complete SRD procedure in one call.

    Wilcoxon tests with eight random folds are the default, the variant found most
    effective overall by Sziklai, Baranyi and Héberger (2025).
    """
    res = srd(X, reference=reference, ties=ties, **srd_kwargs)
    val = crrn(res, alpha=alpha)
    cv = None
    tests = None
    if res.n >= 5:
        scheme_folds = 5 if cv_scheme == "5x2" else n_folds
        cv = cross_validate(res.data, reference=res.meta.get("reference_spec", reference), scheme=cv_scheme,
                            n_folds=scheme_folds, ties=ties, random_state=random_state, **srd_kwargs)
        if len(res.srd) >= 2:
            tests = cv.test(test=test, pairs="consecutive", alpha=alpha)
    table = summarize(res, val, cv, test=test, alpha=alpha)
    extras = {}
    if diagnostics:
        from .diagnostics import object_influence, reference_sensitivity

        extras["influence"] = object_influence(res.data, reference=res.meta.get("reference_spec", reference), ties=ties)
        extras["references"] = reference_sensitivity(res.data, ties=ties)
    return SRDReport(result=res, crrn=val, cv=cv, table=table, tests=tests, extras=extras)
