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

VALID_SEVERITY_TIERS: tuple[str, ...] = (
    "tier1_headline_structural",
    "tier2_table_arithmetic",
    "tier3_minor_rounding",
)

SEVERITY_TIER_LABELS: dict[str, str] = {
    "tier1_headline_structural": "Tier 1: Headline / Structural / Integrity",
    "tier2_table_arithmetic": "Tier 2: Table / Statistical Arithmetic",
    "tier3_minor_rounding": "Tier 3: Minor Rounding / NHST Drift",
}

SEVERITY_TIER_SHORT_LABELS: dict[str, str] = {
    "tier1_headline_structural": "Tier 1 · Headline/Structural",
    "tier2_table_arithmetic": "Tier 2 · Table/Arithmetic",
    "tier3_minor_rounding": "Tier 3 · Minor Rounding",
}

SEVERITY_TIER_CSS: dict[str, str] = {
    "tier1_headline_structural": "is-tier1",
    "tier2_table_arithmetic": "is-tier2",
    "tier3_minor_rounding": "is-tier3",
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

TIER1_STRUCTURAL_CODES: frozenset[str] = DIRECT_HEADLINE_CODES | frozenset(
    {
        "UNDISCLOSED_FUNDING_OR_COI",
        "UNDISCLOSED_CASE_COUNSEL_COI",
        "GRANT_OR_ETHICS_RECORD_CONTRADICTION",
        "PHANTOM_OR_MISMATCHED_CITATION",
        "NUCLEOTIDE_REAGENT_MISMATCH",
        "MISIDENTIFIED_CELL_LINE_OR_ACCESSION",
        "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY",
        "BOUNDED_DISTRIBUTION_INFEASIBLE",
        "EVIDENTIAL_FRAGILITY_ANOMALY",
        "FOOTNOTE_STRING_LAUNDERING",
        "LEGAL_AUTHORITY_MISQUOTATION",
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
    # A category or an automatically generated manifest is not evidence of impact.
    raw_val = proof.get("headline_finding_impact")
    evidence = proof.get("headline_evidence") or {}
    if raw_val == "affects_headline":
        cid = evidence.get("check_id")
        supported = any(c.get("id") == cid and c.get("claimed_verdict") not in (None,"","REPRODUCED_CLEAN")
                        for c in proof.get("checks", []))
        quotes = [loc.get("verbatim_quote","") for c in proof.get("checks",[]) if c.get("id")==cid
                  for loc in [c.get("source_locator") or {},*c.get("additional_locators",[])]]
        if not (cid and supported and any(evidence.get("primary_claim","") in q for q in quotes) and all(str(evidence.get(k, "")).strip() for k in
                                          ("primary_claim","corrected_result","reason","reviewed_by"))):
            return _make_result("unclear", "Main result requires a documented impact review.", "unconfirmed")
    if raw_val in VALID_HEADLINE_IMPACTS:
        return _make_result(raw_val, str(proof.get("headline_finding_note") or ""), "explicit")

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
        return _make_result("unclear", "", "unconfirmed")
    if intact_primary and not overturned_primary:
        return _make_result("does_not_affect_headline", "", "inferred")
    if finding_codes and finding_codes <= NON_HEADLINE_ONLY_CODES:
        return _make_result("does_not_affect_headline", "", "inferred")
    if finding_codes & DIRECT_HEADLINE_CODES:
        return _make_result("unclear", "", "unconfirmed")
    if overturned_primary:
        return _make_result("unclear", "", "unconfirmed")
    if has_clean_sibling and _SECONDARY_TABLE_RE.search(plain_summary):
        return _make_result("does_not_affect_headline", "", "inferred")
    return _make_result("unclear", "", "inferred")


def validate_severity_tier(value: Any, *, overall_verdict: str = "") -> list[str]:
    """Validate optional severity_tier field on proof.json and manifest.json."""
    errors: list[str] = []
    if value is not None and value != "":
        if not isinstance(value, str) or value not in VALID_SEVERITY_TIERS:
            errors.append(
                f"severity_tier must be one of {list(VALID_SEVERITY_TIERS)}, got {value!r}"
            )
        elif str(overall_verdict or "").strip().upper() == "REPRODUCED_CLEAN":
            errors.append("severity_tier cannot be set when overall_verdict is 'REPRODUCED_CLEAN'")
    return errors


def _make_tier_result(tier: str, source: str) -> dict[str, str]:
    if not tier:
        return {"tier": "", "label": "", "short_label": "", "css_class": "", "source": "none"}
    return {
        "tier": tier,
        "label": SEVERITY_TIER_LABELS[tier],
        "short_label": SEVERITY_TIER_SHORT_LABELS[tier],
        "css_class": SEVERITY_TIER_CSS[tier],
        "source": source,
    }


def _is_minor_rounding_only_contingency(checks: list[dict[str, Any]], plain_summary: str) -> bool:
    """Return True only when confirmed contingency defects are pure <=1.5 pp rounding slips."""
    finding_checks = [
        c for c in checks
        if str(c.get("claimed_verdict") or "").strip() not in ("", "REPRODUCED_CLEAN")
    ]
    if not finding_checks:
        return False

    saw_pct_mismatch = False
    for c in finding_checks:
        p = c.get("params") or {}
        if not isinstance(p, dict):
            return False
        table = p.get("table")
        row_tots = p.get("reported_row_totals")
        col_tots = p.get("reported_col_totals")
        subj_n = p.get("stated_subject_n")
        if isinstance(table, list) and table:
            try:
                r_sums = [sum(float(x) for x in r) for r in table if isinstance(r, list)]
                if isinstance(row_tots, list) and len(row_tots) == len(r_sums):
                    if any(abs(rs - float(rt)) > 1e-6 for rs, rt in zip(r_sums, row_tots)):
                        return False
                if isinstance(col_tots, list) and col_tots:
                    ncols = max((len(r) for r in table if isinstance(r, list)), default=0)
                    if len(col_tots) == ncols:
                        c_sums = [sum(float(r[j]) for r in table if isinstance(r, list) and j < len(r)) for j in range(ncols)]
                        if any(abs(cs - float(ct)) > 1e-6 for cs, ct in zip(c_sums, col_tots)):
                            return False
                if isinstance(subj_n, (int, float)) and abs(sum(r_sums) - float(subj_n)) > 1e-6:
                    return False
            except (TypeError, ValueError):
                return False

        rps = p.get("reported_percentages")
        if isinstance(rps, list) and rps:
            for item in rps:
                if not isinstance(item, dict):
                    continue
                cnt = item.get("count")
                den = item.get("denominator")
                rep = item.get("reported_pct")
                dec = int(item.get("decimals") or 0)
                if not isinstance(cnt, (int, float)) or not isinstance(den, (int, float)) or den <= 0 or not isinstance(rep, (int, float)):
                    continue
                exact = 100.0 * float(cnt) / float(den)
                gap = abs(exact - float(rep))
                tol = 0.5 * (10.0 ** (-dec)) + 1e-6
                if gap > tol:
                    if float(cnt) == 0.0 and float(rep) > 0.0:
                        return False
                    if gap > 1.55:
                        return False
                    saw_pct_mismatch = True

    if saw_pct_mismatch:
        return True

    low = plain_summary.lower()
    if re.search(r"round|1 percentage point|1-percentage-point|1 pp|0\.\d+\s*pp|off by 1%", low) and not re.search(
        r"\b(?:sum|margin|denominator|exceed|unaccounted|missing|swap|inverted|0 \(|0%\)|contradict)\b",
        low,
    ):
        return True
    return False


def resolve_severity_tier(
    proof: dict[str, Any],
    manifest: dict[str, Any] | None = None,
    *,
    superseded: bool = False,
    impact_info: dict[str, str] | None = None,
) -> dict[str, str]:
    """Classify confirmed discrepancies into Tier 1 (headline/structural), Tier 2 (table/arithmetic), or Tier 3 (minor rounding)."""
    verdict = str(proof.get("overall_verdict") or "").strip().upper()
    if superseded or verdict != "FINDING_CONFIRMED":
        return _make_tier_result("", "none")

    mf = manifest or {}
    for container in (proof, mf):
        raw_tier = container.get("severity_tier")
        if isinstance(raw_tier, str) and raw_tier.strip() in VALID_SEVERITY_TIERS:
            return _make_tier_result(raw_tier.strip(), "explicit")

    imp = impact_info if isinstance(impact_info, dict) else resolve_headline_impact(proof, mf, superseded=superseded)
    checks = [c for c in (proof.get("checks") or []) if isinstance(c, dict)]
    finding_codes = {
        str(c.get("claimed_verdict") or "").strip()
        for c in checks
        if str(c.get("claimed_verdict") or "").strip() not in ("", "REPRODUCED_CLEAN")
    }
    plain_summary = resolve_plain_summary(proof, mf)

    if imp.get("status") == "affects_headline" or bool(finding_codes & TIER1_STRUCTURAL_CODES):
        return _make_tier_result("tier1_headline_structural", "inferred")
    if finding_codes == {"MINOR_NHST_DRIFT"} or (
        finding_codes == {"CONTINGENCY_MARGIN_IMPOSSIBILITY"}
        and _is_minor_rounding_only_contingency(checks, plain_summary)
    ):
        return _make_tier_result("tier3_minor_rounding", "inferred")
    return _make_tier_result("tier2_table_arithmetic", "inferred")
