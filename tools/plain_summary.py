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

LAY_VERDICT_LEADS: dict[str, str] = {
    "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY": "Two tables in this paper contradict each other, so the reported results cannot come from the paper's own summary numbers.",
    "CONTINGENCY_MARGIN_IMPOSSIBILITY": "Basic counts or percentages in this paper do not add up to the totals the authors report.",
    "TABLE_TOTAL_DIFFERENCE": "Basic counts or totals in a table do not add up to the summary numbers reported in the paper.",
    "DECISION_P_MISMATCH": "When we recheck a statistical test with the paper's own numbers, the result flips whether the effect looks real or could just be chance.",
    "MINOR_NHST_DRIFT": "A reported test result disagrees slightly with the paper's own underlying numbers, though it does not flip whether the result passes the usual cutoff.",
    "REGRESSION_CI_STAT_IMPOSSIBILITY": "A reported estimate and its margin of error in this paper do not mathematically match each other.",
    "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY": "Group averages, risk ranges, or subgroup numbers in this paper do not add up mathematically when combined.",
    "SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY": "Numbers in the paper's extra tables do not match the main paper's counts, or a reported trend reverses direction without explanation.",
    "ARITHMETIC_IMPOSSIBILITY": "An average or spread printed in this paper is mathematically impossible given the number of people or items studied.",
    "BOUNDED_DISTRIBUTION_INFEASIBLE": "The spread of scores reported in this paper is wider than mathematically possible on the scale the authors used.",
    "DF_SAMPLE_SIZE_MISMATCH": "The sample size implied by a test in this paper does not match the number of people or items the authors say they studied.",
    "UNDECLARED_SUBSET_DEPENDENCE": "Re-running the authors' analysis on their shared dataset does not match the paper's reported result unless unspecified data are left out.",
    "PLOT_GEOMETRY_STAT_MISMATCH": "The bars, error bars, or points drawn in a chart disagree with the numbers or claims reported in the paper.",
    "SEEDED_RNG_DATA_GENERATION": "Numbers published as experimental measurements closely match computer-generated random numbers from a standard software seed, with no note saying they were simulated.",
    "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY": "The raw spreadsheet or participant data shared with this paper shows altered formulas, repeated rows, or unnatural number patterns.",
    "SUBPANEL_DUPLICATION_MATCH": "Parts of an image labeled as separate experiments appear to be copied from the same picture.",
    "BLOT_SPLICE_OR_SCALE_CONTRADICTION": "Lab gel images or microscope scale bars show signs of copied strips, unmarked cuts, or mismatched measurements.",
    "VECTOR_CURVE_OR_MASKING_ANOMALY": "A figure contains duplicated or hidden image elements, or plotted lines that repeat or flatten unnaturally.",
    "REGISTERED_ENDPOINT_DIVERGENCE": "What this clinical trial reported as its main goal or participant count differs from what the researchers registered beforehand, with no disclosure.",
    "CURRENT_REGISTRY_DIFFERENCE": "What this paper reports differs from the current public trial registry record for the same study.",
    "REGISTRATION_AFTER_COMPLETION": "This study was entered into a public trial registry only after participant enrollment or data collection had already finished.",
    "PHANTOM_OR_MISMATCHED_CITATION": "A reference link in this paper points to a completely different study and different authors than the paper claims.",
    "UNDISCLOSED_FUNDING_OR_COI": "The authors stated they had no conflicts of interest, but public funding or disclosure records show relevant ties that were not mentioned.",
    "PREPROCESSING_DATA_LEAKAGE": "Test data used to grade this computer model leaked into its training step, making its accuracy look better than it really is.",
    "ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY": "The model accuracy scores reported in this paper do not mathematically add up, or the shared code notebook contradicts the printed results.",
    "PAPER_CODE_IMPLEMENTATION_DRIFT": "What the authors' own shared code actually runs contradicts the methods or settings described in the paper.",
    "BASELINE_DISTRIBUTION_ANOMALY": "The starting groups in this randomized study look far more alike or more different than random assignment would normally produce.",
    "EVIDENTIAL_FRAGILITY_ANOMALY": "The paper's main positive results sit barely past the usual cutoff and would disappear if one or two participants had a different outcome.",
    "META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY": "Combined study totals or patient survival counts in this paper do not match when recalculated from the paper's own numbers.",
    "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY": "Survey quality scores reported in this paper break basic math limits, or the raw survey responses show impossible answer patterns.",
    "NUCLEOTIDE_REAGENT_MISMATCH": "Lab DNA or RNA sequences printed in this paper do not match the genes the authors say they targeted.",
    "MISIDENTIFIED_CELL_LINE_OR_ACCESSION": "This study uses cells known to be mislabeled or contaminated without noting it, or its public data links do not match the claimed samples.",
    "PHYSICAL_OR_CHEMICAL_CONSERVATION_VIOLATION": "Measurements reported in this paper break basic physical or chemical limits, such as getting more energy or mass out than is physically possible.",
    "LLM_GENERATION_RESIDUE_ARTIFACT": "The published text still contains leftover phrases from an AI chatbot that were never edited out.",
    "GRANT_OR_ETHICS_RECORD_CONTRADICTION": "The grant or ethics approval numbers listed in this paper do not match public records or appear recycled from an unrelated study.",
    "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY": "The paper's review timeline is impossible or unusually compressed, or its citations heavily favor the handling editor.",
    "DISGUISED_PLAGIARISM_SPINBOT": "An uncredited passage in this paper mirrors an earlier study sentence by sentence with words swapped for synonyms.",
    "UNATTRIBUTED_VERBATIM_OVERLAP": "Passages in this paper copy an earlier work word for word without quotation marks or credit.",
    "UNQUOTED_PAWN_SACRIFICE_OVERLAP": "Long word-for-word passages from an earlier work appear without quotation marks even though a nearby footnote mentions the source.",
    "FOOTNOTE_STRING_LAUNDERING": "The paper's footnotes copy the same chain of references and mistakes from an earlier work without crediting it.",
    "CITATION_SEQUENCE_PARAPHRASE_OVERLAP": "The order of references cited in this paper mirrors an earlier uncited study across many consecutive citations.",
    "UNDISCLOSED_DUPLICATE_PUBLICATION": "This article reuses substantial unquoted text from the same author's earlier work without telling readers.",
    "CROSS_LANGUAGE_OVERLAP_ANOMALY": "Names, dates, numbers, and references in this paper closely mirror an earlier uncited foreign-language study.",
    "LEGAL_AUTHORITY_MISQUOTATION": "A court quotation or page reference in this paper does not match the actual published court opinion.",
    "PRIMARY_SOURCE_MISQUOTATION": "A quotation or date attributed to a historical document does not match the actual archival record.",
    "UNDISCLOSED_CASE_COUNSEL_COI": "An author discusses a court case in this article without disclosing that they served as a lawyer in that case.",
    "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY": "This paper cites an earlier study that had already been retracted without telling readers it was retracted.",
    "CITATION_CLAIM_CONTRADICTION": "This paper describes a cited study's findings or size in a way that contradicts what that study actually reported.",
    "UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT": "Between the early preprint and the published journal article, key outcomes, group sizes, or conclusions changed without explanation.",
    "SYNTHETIC_DATA_DISPERSION_ANOMALY": "Summary tables in this paper show repeated multi-decimal numbers or unusually uniform patterns rarely seen in real measurements.",
    "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY": "Separate papers or groups share repeated multi-decimal summary rows or copied figure panels.",
    "TABLE_SKELETON_TEMPLATE_CLONE": "An unusual multi-part table layout and number pattern match an unrelated paper claiming a different group of participants.",
    "PANEL_OR_DID_DATA_ANOMALY": "Time-series or before-and-after numbers in this paper show exact artificial patterns or unexplained shifts in sample counts across tables.",
    "HISTORICAL_OR_ADMINISTRATIVE_CONTRADICTION": "Sample counts, program dates, or eligibility rules stated in this paper contradict official public or historical records.",
    "DOCUMENT_PROVENANCE_ANACHRONISM": "A file presented as an older document contains modern fonts or software traces that did not exist on its claimed date.",
    "CLAIM_CONSISTENCY_MISMATCH": "Numbers or claims reported in one part of this paper disagree with another part of the published record.",
    "INCONSISTENT_REPORTING": "Numbers or details reported in one part of this paper disagree with what is printed elsewhere in the same study.",
}

_LAY_LEAD_PRIORITY: tuple[str, ...] = (
    "SEEDED_RNG_DATA_GENERATION",
    "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY",
    "SUBPANEL_DUPLICATION_MATCH",
    "BLOT_SPLICE_OR_SCALE_CONTRADICTION",
    "VECTOR_CURVE_OR_MASKING_ANOMALY",
    "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY",
    "SYNTHETIC_DATA_DISPERSION_ANOMALY",
    "TABLE_SKELETON_TEMPLATE_CLONE",
    "DISGUISED_PLAGIARISM_SPINBOT",
    "UNATTRIBUTED_VERBATIM_OVERLAP",
    "UNQUOTED_PAWN_SACRIFICE_OVERLAP",
    "FOOTNOTE_STRING_LAUNDERING",
    "CROSS_LANGUAGE_OVERLAP_ANOMALY",
    "CITATION_SEQUENCE_PARAPHRASE_OVERLAP",
    "UNDISCLOSED_DUPLICATE_PUBLICATION",
    "REGISTERED_ENDPOINT_DIVERGENCE",
    "REGISTRATION_AFTER_COMPLETION",
    "CURRENT_REGISTRY_DIFFERENCE",
    "UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT",
    "PHYSICAL_OR_CHEMICAL_CONSERVATION_VIOLATION",
    "DOCUMENT_PROVENANCE_ANACHRONISM",
    "HISTORICAL_OR_ADMINISTRATIVE_CONTRADICTION",
    "NUCLEOTIDE_REAGENT_MISMATCH",
    "MISIDENTIFIED_CELL_LINE_OR_ACCESSION",
    "PREPROCESSING_DATA_LEAKAGE",
    "ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY",
    "PAPER_CODE_IMPLEMENTATION_DRIFT",
    "PANEL_OR_DID_DATA_ANOMALY",
    "UNDECLARED_SUBSET_DEPENDENCE",
    "DECISION_P_MISMATCH",
    "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY",
    "REGRESSION_CI_STAT_IMPOSSIBILITY",
    "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY",
    "META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY",
    "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY",
    "BASELINE_DISTRIBUTION_ANOMALY",
    "EVIDENTIAL_FRAGILITY_ANOMALY",
    "ARITHMETIC_IMPOSSIBILITY",
    "BOUNDED_DISTRIBUTION_INFEASIBLE",
    "CONTINGENCY_MARGIN_IMPOSSIBILITY",
    "TABLE_TOTAL_DIFFERENCE",
    "DF_SAMPLE_SIZE_MISMATCH",
    "SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY",
    "PLOT_GEOMETRY_STAT_MISMATCH",
    "UNDISCLOSED_FUNDING_OR_COI",
    "UNDISCLOSED_CASE_COUNSEL_COI",
    "GRANT_OR_ETHICS_RECORD_CONTRADICTION",
    "LEGAL_AUTHORITY_MISQUOTATION",
    "PRIMARY_SOURCE_MISQUOTATION",
    "PHANTOM_OR_MISMATCHED_CITATION",
    "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY",
    "CITATION_CLAIM_CONTRADICTION",
    "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY",
    "LLM_GENERATION_RESIDUE_ARTIFACT",
    "CLAIM_CONSISTENCY_MISMATCH",
    "INCONSISTENT_REPORTING",
    "MINOR_NHST_DRIFT",
)


def build_lay_lead_sentence(
    proof: dict[str, Any],
    *,
    verdict_codes: list[str] | None = None,
    superseded: bool = False,
) -> str:
    """Return a single jargon-free opening sentence for confirmed findings."""
    verdict = str(proof.get("overall_verdict") or "").strip().upper()
    if superseded or verdict in {"REPRODUCED_CLEAN", "INCONCLUSIVE", "REVIEW_REQUIRED"}:
        return ""
    raw_codes: list[str] = []
    if verdict_codes is not None:
        raw_codes = [str(c or "").strip() for c in verdict_codes]
    else:
        for chk in proof.get("checks") or []:
            if isinstance(chk, dict):
                raw_codes.append(str(chk.get("claimed_verdict") or "").strip())
    non_clean = [c for c in raw_codes if c and c != "REPRODUCED_CLEAN"]
    if not non_clean and verdict != "FINDING_CONFIRMED":
        return ""
    code_set = set(non_clean)
    for pref in _LAY_LEAD_PRIORITY:
        if pref in code_set:
            return LAY_VERDICT_LEADS[pref]
    if non_clean:
        return LAY_VERDICT_LEADS.get(
            non_clean[0],
            "Numbers or details in this paper contradict each other when rechecked against the published source.",
        )
    return "Numbers or details in this paper contradict each other when rechecked against the published source."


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
