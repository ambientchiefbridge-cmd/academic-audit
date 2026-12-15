#!/usr/bin/env python3
"""Plain-English 1-5 line summary resolver and validator for academic-audit bundles."""
from __future__ import annotations

import re
from typing import Any

RAW_ENUM_RE = re.compile(r"\b[A-Z]{3,}(?:_[A-Z0-9]{2,})+\b")
PLACEHOLDER_RE = re.compile(
    r"\b(?:TODO|TBD|FIXME|lorem\s+ipsum)\b|\[(?:insert|placeholder)[^\]]*\]",
    re.IGNORECASE,
)

PLAIN_VERDICT_EXPLANATIONS: dict[str, str] = {
    "ARITHMETIC_IMPOSSIBILITY": "one or more reported averages or standard deviations cannot arise from any valid whole-number sample of the stated size",
    "BOUNDED_DISTRIBUTION_INFEASIBLE": "reported spread exceeds the mathematical maximum possible for scores inside the stated scale range",
    "CLAIM_CONSISTENCY_MISMATCH": "matched results or analysis specifications disagree across the checked sources",
    "DECISION_P_MISMATCH": "a reported p-value crosses the statistical significance threshold opposite to what the paper's own test statistic gives",
    "MINOR_NHST_DRIFT": "a reported p-value differs from the exact value implied by the paper's test statistic without changing statistical significance",
    "DF_SAMPLE_SIZE_MISMATCH": "reported degrees of freedom do not match the paper's stated sample size and model structure",
    "CONTINGENCY_MARGIN_IMPOSSIBILITY": "table counts, totals, or percentages fail basic arithmetic conservation",
    "REGISTERED_ENDPOINT_DIVERGENCE": "published primary outcomes or enrollment diverge from the study's ClinicalTrials.gov registration without disclosure",
    "UNDECLARED_SUBSET_DEPENDENCE": "re-running the stated methods on the deposited dataset fails to reproduce the headline statistic without undocumented exclusions",
    "PREPROCESSING_DATA_LEAKAGE": "preprocessing or feature selection leaks test-set information into training",
    "BASELINE_DISTRIBUTION_ANOMALY": "baseline group differences across randomized arms are incompatible with random assignment",
    "SUBPANEL_DUPLICATION_MATCH": "distinct experimental figure panels show duplicated image regions",
    "REGRESSION_CI_STAT_IMPOSSIBILITY": "published regression estimates, standard errors, or confidence intervals contradict one another",
    "DISGUISED_PLAGIARISM_SPINBOT": "an unattributed passage matches an earlier paper sentence-for-sentence after automated synonym replacement",
    "UNDISCLOSED_FUNDING_OR_COI": "a declaration of no competing interests is contradicted by public funding or author disclosure records",
    "UNATTRIBUTED_VERBATIM_OVERLAP": "unquoted analytical text matches an earlier work by different authors without attribution",
    "UNQUOTED_PAWN_SACRIFICE_OVERLAP": "extended verbatim text from an earlier work appears without quotation marks or block-quote framing despite a nearby footnote citation",
    "FOOTNOTE_STRING_LAUNDERING": "ordered footnote string citations, explanatory parentheticals, or shared citation errors mirror an earlier uncredited work",
    "LEGAL_AUTHORITY_MISQUOTATION": "a cited court pin page falls outside the opinion's reporter page range or an enclosed court quotation alters or fabricates the canonical opinion text",
    "UNDISCLOSED_CASE_COUNSEL_COI": "an author listed as counsel of record in a canonical court opinion substantively discusses that case without disclosing the representation",
    "UNDISCLOSED_DUPLICATE_PUBLICATION": "an article reuses substantial unquoted analytical text from the same author's earlier publication or brief without disclosing the prior work",
    "SYNTHETIC_DATA_DISPERSION_ANOMALY": "summary tables show cloned multi-decimal values, overly uniform spreads, or non-uniform trailing digits",
    "PHANTOM_OR_MISMATCHED_CITATION": "a cited DOI resolves to an unrelated article and different authors",
    "EVIDENTIAL_FRAGILITY_ANOMALY": "headline significant findings rest on p-values clustered just below 0.05 that fail p-curve power tests, or on 1 to 2 participant outcomes outnumbered by dropouts",
    "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY": "deposited spreadsheet XML or raw participant rows show overridden formula cells, cloned or constant-offset rows, arm-specific digit heaping, or single-arm covariate correlation collapse",
    "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY": "a published correlation matrix cannot arise from any real dataset within rounding bounds, or reported regression estimates contradict the paper's own correlation matrix",
    "SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY": "supplemental subgroup counts do not sum to the main-text sample size, or a bivariate-to-adjusted covariate sign reversal contradicts correlation bounds without disclosure",
    "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY": "distinct papers or cohorts share reused multi-decimal summary rows, extreme multi-trial baseline patterns, or duplicated figure panels",
    "PLOT_GEOMETRY_STAT_MISMATCH": "calibrated bar or dot-plot geometry contradicts the stated sample size, plots standard error as standard deviation, or disagrees with a starred significance claim",
    "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY": "the bibliography cites a paper that was already retracted before publication without noting its retraction status",
    "CITATION_CLAIM_CONTRADICTION": "an in-text citation attributes statistical significance, sample size, or study design contradicted by the cited work's canonical record",
    "UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT": "the published article switches primary outcomes, drops sample size or arms, or flips significance relative to its earlier preprint without disclosure",
    "CITATION_SEQUENCE_PARAPHRASE_OVERLAP": "the ordered sequence of cited references mirrors an earlier uncited work by different authors across seven or more densely aligned citations",
    "TABLE_SKELETON_TEMPLATE_CLONE": "a non-standard multi-section table layout and cell-ratio profile match an unrelated paper from purportedly different cohorts",
    "PAPER_CODE_IMPLEMENTATION_DRIFT": "published experimental claims, model lists, parameters, or scoring logic contradict the authors' linked code repository at its pinned commit",
    "PANEL_OR_DID_DATA_ANOMALY": "panel or difference-in-differences pre-trend estimates are impossibly close to zero, raw entity series follow exact constant-growth or cloned trajectories, or sample counts shift across tables without disclosure",
    "HISTORICAL_OR_ADMINISTRATIVE_CONTRADICTION": "claimed sample counts, program start dates, or geographic eligibility boundaries contradict an official historical, statutory, or census record",
    "DOCUMENT_PROVENANCE_ANACHRONISM": "a purported archival PDF or image contains visible post-dated digital fonts, modern word-processor metadata, or raster editor traces incompatible with its claimed origin date",
    "VECTOR_CURVE_OR_MASKING_ANOMALY": "vector figure curves or spectral traces are cloned or mirrored, embedded raster images are duplicated or covered with opaque white masking boxes, or spectra exhibit zero-noise flatlines",
    "NUCLEOTIDE_REAGENT_MISMATCH": "reported PCR primer, siRNA, shRNA, or sgRNA sequences fail to bind the claimed target gene or match a real coding gene while labeled as a non-targeting control",
    "MISIDENTIFIED_CELL_LINE_OR_ACCESSION": "the study relies on a known misidentified or cross-contaminated cell line under its debunked tissue origin without disclosure, or cited GEO/SRA accessions contradict claimed samples",
    "META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY": "recomputed meta-analysis pooled estimates contradict reported values or flip when retracted trials are removed, CONSORT flows fail arithmetic conservation, or Kaplan-Meier risk counts contradict survival monotonicity",
    "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY": "reported SEM fit indices or Cronbach's alpha contradict closed-form mathematical bounds, or raw survey data shows impossible completion speeds or single-column independent sorting",
    "ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY": "reported classification metrics violate exact confusion-matrix or F1 algebra, deposited notebooks or train-test splits show execution or row leakage anomalies, or copied baseline scores contradict the cited paper",
    "PHYSICAL_OR_CHEMICAL_CONSERVATION_VIOLATION": "reported elemental analysis, exact mass spectroscopy, crystal structure coordinates, solar-cell efficiency, Faradaic efficiency, or battery capacity violate physical or stoichiometric laws",
    "CROSS_LANGUAGE_OVERLAP_ANOMALY": "ordered proper nouns, dates, numbers, and citations mirror an earlier uncited foreign-language work across seven or more aligned anchors",
    "PRIMARY_SOURCE_MISQUOTATION": "a claimed verbatim quotation or date attributed to a digitized historical primary source is absent from, negation-reversed relative to, or date-contradicted by the archival record",
    "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY": "reported ratio confidence intervals violate log-scale symmetry, pooled subgroup statistics violate exact ANOVA weighted mean or SD identities, or rare-disease sample counts exceed catchment incidence limits",
    "LLM_GENERATION_RESIDUE_ARTIFACT": "the manuscript body outside quotation marks retains unedited conversational AI assistant boilerplate or refusal text",
    "GRANT_OR_ETHICS_RECORD_CONTRADICTION": "a claimed federal grant record fails public PI, institution, or timeline verification, or an identical ethics approval number appears across unrelated cohorts or incompatible species",
    "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY": "peer-review chronology shows inverted dates or zero-to-two-day empirical acceptance, or citations concentrate disproportionately on the handling editor or reviewer",
    "BLOT_SPLICE_OR_SCALE_CONTRADICTION": "loading-control blot strips are duplicated across conditions, gel lanes contain unmarked vertical splices, or scale bars contradict stated microscopy dimensions",
    "SEEDED_RNG_DATA_GENERATION": "a published numeric column or plot sequence matches a deterministic seeded pseudorandom stream within rounding tolerance without a simulation or jitter disclosure",
    "REPRODUCED_CLEAN": "all checked numbers, tables, or attributions matched canonical public records with zero discrepancies",
}


def _strip_raw_enums(text: str) -> str:
    def _repl(match: re.Match[str]) -> str:
        tok = match.group(0)
        return PLAIN_VERDICT_EXPLANATIONS.get(tok, tok.lower().replace("_", " "))

    cleaned = RAW_ENUM_RE.sub(_repl, text)
    return " ".join(cleaned.split()).strip()


def _truncate_sentence(text: str, max_chars: int = 220) -> str:
    s = " ".join(text.split()).strip()
    if len(s) <= max_chars:
        return s
    cut = s[:max_chars]
    last_dot = cut.rfind(". ")
    if last_dot >= max_chars // 2:
        return cut[: last_dot + 1].strip()
    last_space = cut.rfind(" ")
    if last_space > 40:
        cut = cut[:last_space]
    return cut.rstrip(" ,;:") + "."


def synthesize_plain_summary(proof: dict[str, Any]) -> str:
    """Deterministically build a readable 2-4 line plain-English summary from proof.json."""
    verdict = str(proof.get("overall_verdict") or "").strip().upper()
    checks = proof.get("checks") or []
    work_meta = proof.get("work_meta") or {}
    journal = str(work_meta.get("journal_name") or "").strip()

    if verdict == "REPRODUCED_CLEAN":
        n_chk = len(checks)
        line1 = (
            f"We ran {n_chk} deterministic verification check{'s' if n_chk != 1 else ''} "
            f"against the published source record"
            + (f" in {journal}" if journal else "")
            + "."
        )
        details: list[str] = []
        for chk in checks[:2]:
            cf = _strip_raw_enums(str(chk.get("counterfactual_summary") or ""))
            if cf:
                details.append(_truncate_sentence(cf, 190))
        if details:
            line2 = details[0]
            line3 = "All checked numbers and source records matched with zero discrepancies."
            return "\n".join([line1, line2, line3])
        return "\n".join(
            [
                line1,
                "All checked numbers, tables, or source attributions matched canonical public records with zero discrepancies.",
            ]
        )

    finding_checks = [c for c in checks if str(c.get("claimed_verdict") or "") not in ("", "REPRODUCED_CLEAN")]
    clean_checks = [c for c in checks if str(c.get("claimed_verdict") or "") == "REPRODUCED_CLEAN"]
    codes = sorted({str(c.get("claimed_verdict") or "") for c in finding_checks if c.get("claimed_verdict")})

    lines: list[str] = []
    if codes:
        reasons = [PLAIN_VERDICT_EXPLANATIONS.get(c, c.lower().replace("_", " ")) for c in codes[:2]]
        joined = " and ".join(reasons)
        lines.append(f"This audit found that {joined}.")

    for chk in finding_checks[:2]:
        cf = _strip_raw_enums(str(chk.get("counterfactual_summary") or ""))
        if cf:
            lines.append(_truncate_sentence(cf, 210))

    if clean_checks and len(lines) < 4:
        lines.append(
            f"{len(clean_checks)} other check{'s' if len(clean_checks) != 1 else ''} in the same paper reproduced cleanly."
        )

    if not lines:
        lines.append("Deterministic checks against the published source record identified a verifiable discrepancy.")

    return "\n".join(lines[:5])


def resolve_plain_summary(proof: dict[str, Any], manifest: dict[str, Any] | None = None) -> str:
    """Return explicit plain_summary from proof.json or manifest.json, falling back to synthesis."""
    for src in (proof, manifest or {}):
        val = src.get("plain_summary")
        if isinstance(val, str) and val.strip():
            lines = [ln.strip() for ln in val.replace("\r\n", "\n").splitlines() if ln.strip()]
            if lines:
                return "\n".join(lines)
    return synthesize_plain_summary(proof)


def validate_plain_summary(text: str) -> list[str]:
    """Validate an explicit 1-5 line plain-English summary."""
    errors: list[str] = []
    if "\r" in text:
        errors.append("plain_summary contains CR (\\r) line endings; LF required")
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if not lines:
        return ["plain_summary must be a non-empty 1-5 line plain-English explanation"]
    if len(lines) > 5:
        errors.append(f"plain_summary has {len(lines)} lines; maximum is 5 lines")
    words = re.findall(r"[A-Za-z0-9'-]+", " ".join(lines))
    if len(words) < 12:
        errors.append(f"plain_summary has {len(words)} words; minimum is 12 words")
    if len(words) > 160:
        errors.append(f"plain_summary has {len(words)} words; maximum is 160 words")
    m_enum = RAW_ENUM_RE.search(text)
    if m_enum:
        errors.append(
            f"plain_summary contains raw taxonomy code {m_enum.group(0)!r}; explain the finding in plain everyday English"
        )
    if PLACEHOLDER_RE.search(text):
        errors.append("plain_summary contains placeholder text")
    return errors
