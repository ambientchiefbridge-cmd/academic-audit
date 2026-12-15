#!/usr/bin/env python3
"""Resolver and validator for whether a confirmed discrepancy affects a paper's headline finding."""
from __future__ import annotations

from pathlib import Path
import re
import sys
from typing import Any

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from plain_summary import resolve_plain_summary  # noqa: E402

VALID_HEADLINE_IMPACTS: tuple[str, ...] = (
    "affects_headline",
    "does_not_affect_headline",
    "unclear",
)

HEADLINE_IMPACT_LABELS: dict[str, str] = {
    "affects_headline": "Affects the headline finding",
    "does_not_affect_headline": "Does not affect the headline finding",
    "unclear": "Impact on headline finding not established",
}

HEADLINE_IMPACT_SHORT_LABELS: dict[str, str] = {
    "affects_headline": "Affects headline",
    "does_not_affect_headline": "Headline intact",
    "unclear": "Headline impact unclear",
}

HEADLINE_IMPACT_CSS: dict[str, str] = {
    "affects_headline": "is-affects",
    "does_not_affect_headline": "is-contained",
    "unclear": "is-unclear",
}

FABRICATION_OR_TAMPER_CODES: frozenset[str] = frozenset(
    {
        "SEEDED_RNG_DATA_GENERATION",
        "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY",
        "SYNTHETIC_DATA_DISPERSION_ANOMALY",
        "SUBPANEL_DUPLICATION_MATCH",
        "VECTOR_CURVE_OR_MASKING_ANOMALY",
        "BLOT_SPLICE_OR_SCALE_CONTRADICTION",
        "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY",
    }
)

DIRECT_HEADLINE_CODES: frozenset[str] = FABRICATION_OR_TAMPER_CODES | frozenset(
    {
        "DECISION_P_MISMATCH",
        "UNDECLARED_SUBSET_DEPENDENCE",
        "PREPROCESSING_DATA_LEAKAGE",
        "REGISTERED_ENDPOINT_DIVERGENCE",
        "UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT",
        "PLOT_GEOMETRY_STAT_MISMATCH",
        "META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY",
        "BASELINE_DISTRIBUTION_ANOMALY",
        "PAPER_CODE_IMPLEMENTATION_DRIFT",
        "PANEL_OR_DID_DATA_ANOMALY",
        "DISGUISED_PLAGIARISM_SPINBOT",
        "UNATTRIBUTED_VERBATIM_OVERLAP",
    }
)

NON_HEADLINE_ONLY_CODES: frozenset[str] = frozenset(
    {
        "MINOR_NHST_DRIFT",
        "PHANTOM_OR_MISMATCHED_CITATION",
        "GRANT_OR_ETHICS_RECORD_CONTRADICTION",
        "UNDISCLOSED_FUNDING_OR_COI",
        "UNDISCLOSED_CASE_COUNSEL_COI",
        "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY",
        "LLM_GENERATION_RESIDUE_ARTIFACT",
        "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY",
    }
)

_PLACEHOLDER_RE = re.compile(
    r"\b(?:TODO|TBD|FIXME|lorem\s+ipsum)\b|\[(?:insert|placeholder)[^\]]*\]",
    re.IGNORECASE,
)

_PRIMARY_INTACT_RE = re.compile(
    r"(?:"
    r"\b(?:the\s+)?(?:study(?:'s)?|trial(?:'s)?|meta-analysis(?:'s)?|review(?:'s)?)?\s*"
    r"(?:co-?primary|primary|main|headline|pooled|overall)\s+"
    r"(?:clinical\s+|trial\s+|study\s+|efficacy\s+|safety\s+|survival\s+|mortality\s+|non-inferiority\s+|composite\s+|outcome\s+|endpoint\s+)?"
    r"(?:finding|findings|result|results|outcome|outcomes|endpoint|endpoints|efficacy|survival|mortality|effect|estimate|estimates|finding\s+\([^)]+\)|risk\s+ratio|hazard\s+ratio|odds\s+ratio|analysis|analyses|conclusion|conclusions|forest\s+plots?)\b"
    r"[^.]{0,120}\b(?:stands?|intact|unaffected|unchanged|reproduc\w*\s+cleanly|comput\w*\s+cleanly|check\w*\s+cleanly|match\w*\s+cleanly|confirmed\s+clean)\b"
    r"|\b(?:all\s+)?(?:primary|main|headline|pooled)\s+(?:and\s+secondary\s+)?(?:efficacy\s+)?(?:outcomes?|endpoints?|results?|findings?|forest\s+plots?|analyses?)\b[^.]{0,90}\breproduc\w*\s+cleanly\b"
    r"|\b(?:does\s+not|do\s+not|did\s+not)\s+(?:change|alter|affect|overturn|flip)\s+(?:the\s+)?(?:primary|main|headline|overall|study)\s+(?:finding|findings|conclusion|conclusions|result|results|outcome|outcomes|significance)\b"
    r"|\bwithout\s+(?:changing|altering|flipping)\s+(?:the\s+)?(?:statistical\s+significance|primary|main|headline|conclusion)\b"
    r"|\b(?:localized|isolated|minor)\s+(?:copy[- ]editing|count[- ]transcription|transcription|typographical|table\s+1|baseline|adverse[- ]event)\s+(?:discrepanc\w*|errors?)\b"
    r")",
    re.IGNORECASE,
)

_PRIMARY_OVERTURNED_RE = re.compile(
    r"(?:"
    r"\b(?:overturn|flip|revers|invalidat|undermin|contradict)\w*\s+(?:the\s+)?(?:primary|main|headline|focal|claimed|stated|published)\s+"
    r"(?:finding|findings|conclusion|conclusions|result|results|outcome|outcomes|significance|claim|claims|effect|effects)\b"
    r"|\b(?:primary|main|headline|focal)\s+(?:outcome|endpoint|finding|result|claim|effect|interaction|analysis)\b[^.]{0,70}"
    r"\b(?:fail\w*|flip\w*|revers\w*|diverg\w*|cannot\s+arise|impossible|contradict\w*|non-significant|not\s+significant)\b"
    r"|\breverses?\s+the\s+stated\s+statistical\s+significance\b"
    r")",
    re.IGNORECASE,
)

_SECONDARY_TABLE_RE = re.compile(
    r"\b(?:table\s*1|baseline\s+(?:characteristics?|demographics?|table|counts?|balance)|"
    r"adverse\s+events?|serious\s+adverse|safety\s+table|supplementary\s+table|appendix\s+table|"
    r"regional\s+participant\s+counts|hospital\s+funding|descriptive\s+counts?)\b",
    re.IGNORECASE,
)


def validate_headline_impact(
    value: Any,
    *,
    overall_verdict: str = "",
    note: Any = None,
) -> list[str]:
    """Validate optional headline_finding_impact and headline_finding_note fields."""
    errors: list[str] = []
    if value is not None and value != "":
        if not isinstance(value, str) or value not in VALID_HEADLINE_IMPACTS:
            errors.append(
                f"headline_finding_impact must be one of {list(VALID_HEADLINE_IMPACTS)}, got {value!r}"
            )
        elif str(overall_verdict or "").strip().upper() == "REPRODUCED_CLEAN" and value == "affects_headline":
            errors.append("headline_finding_impact cannot be 'affects_headline' when overall_verdict is 'REPRODUCED_CLEAN'")

    if note is not None and note != "":
        if not isinstance(note, str):
            errors.append("headline_finding_note must be a string")
        else:
            if "\r" in note or "\n" in note:
                errors.append("headline_finding_note must be a single line without newlines")
            if len(note.strip()) > 220:
                errors.append(f"headline_finding_note exceeds 220 characters ({len(note.strip())})")
            if _PLACEHOLDER_RE.search(note):
                errors.append("headline_finding_note contains placeholder text")

    return errors


def _make_result(status: str, note: str, source: str) -> dict[str, str]:
    if not status:
        return {
            "status": "",
            "label": "",
            "short_label": "",
            "css_class": "",
            "note": "",
            "source": "none",
        }
    return {
        "status": status,
        "label": HEADLINE_IMPACT_LABELS[status],
        "short_label": HEADLINE_IMPACT_SHORT_LABELS[status],
        "css_class": HEADLINE_IMPACT_CSS[status],
        "note": note.strip(),
        "source": source,
    }


def resolve_headline_impact(
    proof: dict[str, Any],
    manifest: dict[str, Any] | None = None,
    *,
    superseded: bool = False,
) -> dict[str, str]:
    """Resolve explicit or deterministically inferred headline-finding impact for an audit bundle."""
    verdict = str(proof.get("overall_verdict") or "").strip().upper()
    if superseded or verdict != "FINDING_CONFIRMED":
        return _make_result("", "", "none")

    mf = manifest or {}
    for container in (proof, mf):
        raw_val = container.get("headline_finding_impact")
        if isinstance(raw_val, str) and raw_val.strip() in VALID_HEADLINE_IMPACTS:
            raw_note = proof.get("headline_finding_note") or mf.get("headline_finding_note") or ""
            return _make_result(raw_val.strip(), str(raw_note), "explicit")

    checks = [c for c in (proof.get("checks") or []) if isinstance(c, dict)]
    finding_codes = {
        str(c.get("claimed_verdict") or "").strip()
        for c in checks
        if str(c.get("claimed_verdict") or "").strip() not in ("", "REPRODUCED_CLEAN")
    }
    has_clean_sibling = any(str(c.get("claimed_verdict") or "").strip() == "REPRODUCED_CLEAN" for c in checks)

    plain_summary = resolve_plain_summary(proof, mf)
    what_still_stands = str(proof.get("what_still_stands") or "").strip()
    combined_prose = f"{what_still_stands}\n{plain_summary}".strip()

    overturned_primary = bool(_PRIMARY_OVERTURNED_RE.search(plain_summary))
    intact_primary = bool(_PRIMARY_INTACT_RE.search(combined_prose))

    if finding_codes & FABRICATION_OR_TAMPER_CODES:
        return _make_result("affects_headline", "", "inferred")
    if intact_primary and not overturned_primary:
        return _make_result("does_not_affect_headline", "", "inferred")
    if finding_codes and finding_codes <= NON_HEADLINE_ONLY_CODES:
        return _make_result("does_not_affect_headline", "", "inferred")
    if finding_codes & DIRECT_HEADLINE_CODES:
        return _make_result("affects_headline", "", "inferred")
    if overturned_primary:
        return _make_result("affects_headline", "", "inferred")
    if has_clean_sibling and _SECONDARY_TABLE_RE.search(plain_summary):
        return _make_result("does_not_affect_headline", "", "inferred")
    return _make_result("unclear", "", "inferred")
