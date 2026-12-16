#!/usr/bin/env python3
"""Rebuild CATALOG.md, multi-level static GitHub Pages (including factual ORCID author and JATS editor tables),
and machine-readable CSV/JSONL datasets with Wilson 95% confidence intervals."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime, timezone
import html
import json
import math
from pathlib import Path
import re
from statistics import median
import sys
from typing import Any
import unicodedata
import urllib.parse

PAGES_BASE_URL = "https://academicaudit.site"
REPO_URL = "https://github.com/ambientchiefbridge-cmd/academic-audit"
SOCIAL_CARD_VER = "3"
INDEXNOW_KEY = "8f4c2a9e7b1d6c3f5a0e8d2b4c6f9a1e"

VERDICT_CODE_LABELS: dict[str, str] = {
    "ARITHMETIC_IMPOSSIBILITY": "reported mean or SD impossible for discrete sample size",
    "BASELINE_DISTRIBUTION_ANOMALY": "baseline table distribution incompatible with randomization",
    "DECISION_P_MISMATCH": "reported p-value disagrees with test statistic",
    "CONTINGENCY_MARGIN_IMPOSSIBILITY": "2x2 table counts fail margin or p-value check",
    "BOUNDED_DISTRIBUTION_INFEASIBLE": "reported mean or SD infeasible for integer N",
    "SAMPLE_SIZE_ARITHMETIC_MISMATCH": "sample size counts fail internal arithmetic",
    "REGRESSION_CI_STAT_IMPOSSIBILITY": "regression CI or SE disagrees with point estimate",
    "SUMMARY_EFFECT_REPRODUCTION_MISMATCH": "meta-analysis pooled effect fails reproduction",
    "REGISTERED_ENDPOINT_DIVERGENCE": "published outcome diverges from trial registry",
    "DISGUISED_PLAGIARISM_SPINBOT": "unattributed textual overlap or paraphrasing",
    "UNATTRIBUTED_VERBATIM_OVERLAP": "unattributed verbatim or near-verbatim text overlap",
    "UNQUOTED_PAWN_SACRIFICE_OVERLAP": "unquoted verbatim text copying despite a nearby footnote citation",
    "FOOTNOTE_STRING_LAUNDERING": "laundered footnote string citations, parentheticals, or shared citation errors",
    "LEGAL_AUTHORITY_MISQUOTATION": "out-of-bounds court pin cite or altered/fabricated judicial quotation",
    "UNDISCLOSED_CASE_COUNSEL_COI": "undisclosed counsel-of-record representation in a discussed case",
    "UNDISCLOSED_DUPLICATE_PUBLICATION": "undisclosed duplicate publication or brief self-recycling",
    "UNDISCLOSED_FUNDING_OR_COI": "undisclosed funding or conflict of interest",
    "SYNTHETIC_DATA_DISPERSION_ANOMALY": "synthetic dispersion, cloned summary tuples, or terminal-digit anomaly",
    "PHANTOM_OR_MISMATCHED_CITATION": "cited DOI resolves to unrelated work and authors",
    "EVIDENTIAL_FRAGILITY_ANOMALY": "p-curve fragility below 0.05 or outcome fragility index exceeded by attrition",
    "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY": "deposited spreadsheet XML or participant microdata tamper anomaly",
    "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY": "non-PSD correlation matrix or closed-form OLS reconstruction mismatch",
    "SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY": "supplemental denominator mismatch or covariate suppression contradiction",
    "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY": "cross-paper summary reuse, portfolio Carlisle anomaly, or figure reuse",
    "PLOT_GEOMETRY_STAT_MISMATCH": "calibrated plot dot count, SD/SEM bar geometry, or starred p-value mismatch",
    "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY": "bibliography cites a pre-publication retracted work without disclosure",
    "CITATION_CLAIM_CONTRADICTION": "in-text citation contradicts cited work's canonical results",
    "UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT": "undisclosed outcome, sample, or significance shift from preprint to journal",
    "CITATION_SEQUENCE_PARAPHRASE_OVERLAP": "ordered citation-sequence isomorphism with an earlier uncited work",
    "TABLE_SKELETON_TEMPLATE_CLONE": "non-standard table skeleton and cell-ratio match across disjoint cohorts",
    "PAPER_CODE_IMPLEMENTATION_DRIFT": "published claims, model configs, or scoring logic contradict pinned repository code",
    "PANEL_OR_DID_DATA_ANOMALY": "panel or difference-in-differences pre-trend, trajectory, or sample conservation anomaly",
    "HISTORICAL_OR_ADMINISTRATIVE_CONTRADICTION": "claimed count, date, or scope contradicts canonical historical/administrative record",
    "DOCUMENT_PROVENANCE_ANACHRONISM": "archival PDF or image contains post-dated fonts or modern authoring metadata",
    "VECTOR_CURVE_OR_MASKING_ANOMALY": "cloned 1D vector/spectral curves, duplicated PDF XObjects, or white masking rectangles",
    "NUCLEOTIDE_REAGENT_MISMATCH": "primer/siRNA/shRNA sequence fails target binding or control hits real gene",
    "MISIDENTIFIED_CELL_LINE_OR_ACCESSION": "undisclosed misidentified cell line or mismatched GEO/SRA accession",
    "META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY": "meta-analysis recalculation, CONSORT flow, or Kaplan-Meier risk-table contradiction",
    "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY": "SEM RMSEA/Cronbach's alpha violation or Qualtrics sort/duration tamper anomaly",
    "ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY": "classification metric algebra error, notebook/split leakage, or baseline drift",
    "PHYSICAL_OR_CHEMICAL_CONSERVATION_VIOLATION": "elemental analysis, HRMS, CIF, solar PCE, Faradaic, or battery capacity violation",
    "CROSS_LANGUAGE_OVERLAP_ANOMALY": "ordered cross-language entity, date, and citation overlap without attribution",
    "PRIMARY_SOURCE_MISQUOTATION": "fabricated, negation-altered, or date-contradicted historical primary-source quote",
    "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY": "log-ratio CI midpoint, subgroup weighted-mean/SD, or rare-disease ceiling impossibility",
    "LLM_GENERATION_RESIDUE_ARTIFACT": "unedited AI assistant prompt or refusal text embedded in manuscript body",
    "GRANT_OR_ETHICS_RECORD_CONTRADICTION": "NIH/NSF grant PI/date mismatch or recycled IRB/ethics approval ID across cohorts",
    "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY": "inverted/rapid empirical peer-review dates or editor/reviewer citation stuffing",
    "BLOT_SPLICE_OR_SCALE_CONTRADICTION": "duplicated loading-control strip, unmarked gel splice, or scale-bar mismatch",
    "SEEDED_RNG_DATA_GENERATION": "published values reproduce a seeded pseudorandom generator stream without simulation disclosure",
    "DUPLICATE_IMAGE_REGION_DETECTED": "duplicated image region detected",
    "PRIMARY_DATA_REANALYSIS_MISMATCH": "open dataset reanalysis disagrees with text",
    "REPRODUCED_CLEAN": "Selected checks passed",
    "CLAIM_CONSISTENCY_MISMATCH": "Matched claims disagree",
}

FAMILY_LABELS: list[tuple[str, str]] = [
    ("statistical", "Statistical & table arithmetic"),
    ("design", "Trial registry, fragility & reanalysis"),
    ("fabrication", "Synthetic data & figure duplication"),
    ("coi", "Undisclosed funding or COI"),
    ("attribution", "Plagiarism & citation integrity"),
]

VERDICT_CODE_FAMILY: dict[str, str] = {
    "CONTINGENCY_MARGIN_IMPOSSIBILITY": "statistical",
    "REGRESSION_CI_STAT_IMPOSSIBILITY": "statistical",
    "DECISION_P_MISMATCH": "statistical",
    "MINOR_NHST_DRIFT": "statistical",
    "ARITHMETIC_IMPOSSIBILITY": "statistical",
    "BOUNDED_DISTRIBUTION_INFEASIBLE": "statistical",
    "DF_SAMPLE_SIZE_MISMATCH": "statistical",
    "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY": "statistical",
    "PLOT_GEOMETRY_STAT_MISMATCH": "statistical",
    "SAMPLE_SIZE_ARITHMETIC_MISMATCH": "statistical",
    "SUMMARY_EFFECT_REPRODUCTION_MISMATCH": "statistical",
    "REGISTRATION_AFTER_COMPLETION": "design",
    "CURRENT_REGISTRY_DIFFERENCE": "design",
    "INCONSISTENT_REPORTING": "statistical",
    "TABLE_TOTAL_DIFFERENCE": "statistical",
    "REGISTERED_ENDPOINT_DIVERGENCE": "design",
    "UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT": "design",
    "EVIDENTIAL_FRAGILITY_ANOMALY": "design",
    "UNDECLARED_SUBSET_DEPENDENCE": "design",
    "PREPROCESSING_DATA_LEAKAGE": "design",
    "SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY": "design",
    "PRIMARY_DATA_REANALYSIS_MISMATCH": "design",
    "PAPER_CODE_IMPLEMENTATION_DRIFT": "design",
    "SYNTHETIC_DATA_DISPERSION_ANOMALY": "fabrication",
    "SUBPANEL_DUPLICATION_MATCH": "fabrication",
    "DUPLICATE_IMAGE_REGION_DETECTED": "fabrication",
    "BASELINE_DISTRIBUTION_ANOMALY": "fabrication",
    "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY": "fabrication",
    "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY": "fabrication",
    "PANEL_OR_DID_DATA_ANOMALY": "fabrication",
    "DOCUMENT_PROVENANCE_ANACHRONISM": "fabrication",
    "VECTOR_CURVE_OR_MASKING_ANOMALY": "fabrication",
    "NUCLEOTIDE_REAGENT_MISMATCH": "fabrication",
    "MISIDENTIFIED_CELL_LINE_OR_ACCESSION": "design",
    "META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY": "statistical",
    "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY": "statistical",
    "ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY": "statistical",
    "PHYSICAL_OR_CHEMICAL_CONSERVATION_VIOLATION": "statistical",
    "HISTORICAL_OR_ADMINISTRATIVE_CONTRADICTION": "attribution",
    "CROSS_LANGUAGE_OVERLAP_ANOMALY": "attribution",
    "PRIMARY_SOURCE_MISQUOTATION": "attribution",
    "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY": "statistical",
    "LLM_GENERATION_RESIDUE_ARTIFACT": "fabrication",
    "GRANT_OR_ETHICS_RECORD_CONTRADICTION": "coi",
    "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY": "design",
    "BLOT_SPLICE_OR_SCALE_CONTRADICTION": "fabrication",
    "SEEDED_RNG_DATA_GENERATION": "fabrication",
    "UNDISCLOSED_FUNDING_OR_COI": "coi",
    "UNDISCLOSED_CASE_COUNSEL_COI": "coi",
    "DISGUISED_PLAGIARISM_SPINBOT": "attribution",
    "UNATTRIBUTED_VERBATIM_OVERLAP": "attribution",
    "UNQUOTED_PAWN_SACRIFICE_OVERLAP": "attribution",
    "FOOTNOTE_STRING_LAUNDERING": "attribution",
    "LEGAL_AUTHORITY_MISQUOTATION": "attribution",
    "UNDISCLOSED_DUPLICATE_PUBLICATION": "attribution",
    "PHANTOM_OR_MISMATCHED_CITATION": "attribution",
    "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY": "attribution",
    "CITATION_CLAIM_CONTRADICTION": "attribution",
    "CITATION_SEQUENCE_PARAPHRASE_OVERLAP": "attribution",
    "TABLE_SKELETON_TEMPLATE_CLONE": "attribution",
}

VERDICT_FILTER_LABELS: dict[str, str] = {
    "CONTINGENCY_MARGIN_IMPOSSIBILITY": "Table counts or percentages mismatch",
    "REGRESSION_CI_STAT_IMPOSSIBILITY": "Regression CI or SE contradiction",
    "MINOR_NHST_DRIFT": "Reported p-value numerical drift",
    "DECISION_P_MISMATCH": "Decision-flipping p-value mismatch",
    "ARITHMETIC_IMPOSSIBILITY": "Impossible mean or SD (GRIM/GRIMMER)",
    "BOUNDED_DISTRIBUTION_INFEASIBLE": "Bounded scale distribution infeasible (SPRITE)",
    "DF_SAMPLE_SIZE_MISMATCH": "Degrees-of-freedom vs sample-size mismatch",
    "SAMPLE_SIZE_ARITHMETIC_MISMATCH": "Sample-size internal arithmetic mismatch",
    "SUMMARY_EFFECT_REPRODUCTION_MISMATCH": "Meta-analysis pooled effect mismatch",
    "REGISTERED_ENDPOINT_DIVERGENCE": "Trial registry or timeline divergence",
    "UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT": "Preprint-to-published outcome or significance shift",
    "UNDISCLOSED_FUNDING_OR_COI": "Undisclosed funding or conflict of interest",
    "UNDISCLOSED_CASE_COUNSEL_COI": "Undisclosed counsel-of-record conflict of interest",
    "SYNTHETIC_DATA_DISPERSION_ANOMALY": "Cloned summary tuples or dispersion anomaly",
    "EVIDENTIAL_FRAGILITY_ANOMALY": "Evidential fragility or p-curve anomaly",
    "PHANTOM_OR_MISMATCHED_CITATION": "Mismatched or phantom citation DOI",
    "DISGUISED_PLAGIARISM_SPINBOT": "Disguised or paraphrased text overlap",
    "UNATTRIBUTED_VERBATIM_OVERLAP": "Unattributed verbatim text overlap",
    "UNQUOTED_PAWN_SACRIFICE_OVERLAP": "Unquoted verbatim copying (pawn-sacrifice citation)",
    "FOOTNOTE_STRING_LAUNDERING": "Laundered footnote string citations or shared errors",
    "LEGAL_AUTHORITY_MISQUOTATION": "Out-of-bounds pin cite or misquoted judicial opinion",
    "UNDISCLOSED_DUPLICATE_PUBLICATION": "Undisclosed duplicate publication or brief recycling",
    "BASELINE_DISTRIBUTION_ANOMALY": "Baseline randomization distribution anomaly",
    "SUBPANEL_DUPLICATION_MATCH": "Duplicated figure sub-panel",
    "DUPLICATE_IMAGE_REGION_DETECTED": "Duplicated image region",
    "UNDECLARED_SUBSET_DEPENDENCE": "Undeclared subset dependence on reanalysis",
    "PREPROCESSING_DATA_LEAKAGE": "Preprocessing or test-fold data leakage",
    "PRIMARY_DATA_REANALYSIS_MISMATCH": "Open dataset reanalysis mismatch",
    "SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY": "Spreadsheet XML or microdata tamper anomaly",
    "CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY": "Non-PSD correlation matrix or OLS mismatch",
    "SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY": "Supplement denominator or suppression anomaly",
    "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY": "Cross-paper data or figure reuse",
    "PLOT_GEOMETRY_STAT_MISMATCH": "Plot geometry or SD/SEM mismatch",
    "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY": "Undisclosed retracted citation dependency",
    "CITATION_CLAIM_CONTRADICTION": "Citation-to-claim contradiction",
    "CITATION_SEQUENCE_PARAPHRASE_OVERLAP": "Citation-sequence paraphrase overlap",
    "TABLE_SKELETON_TEMPLATE_CLONE": "Table-skeleton template clone",
    "PAPER_CODE_IMPLEMENTATION_DRIFT": "Paper-vs-code implementation drift",
    "PANEL_OR_DID_DATA_ANOMALY": "Panel or difference-in-differences data anomaly",
    "HISTORICAL_OR_ADMINISTRATIVE_CONTRADICTION": "Historical or administrative record contradiction",
    "DOCUMENT_PROVENANCE_ANACHRONISM": "Archival document provenance or font anachronism",
    "VECTOR_CURVE_OR_MASKING_ANOMALY": "Cloned 1D vector/spectral curves or PDF image masking",
    "NUCLEOTIDE_REAGENT_MISMATCH": "Nucleotide primer, siRNA, or shRNA target mismatch",
    "MISIDENTIFIED_CELL_LINE_OR_ACCESSION": "Misidentified cell line or GEO/SRA accession mismatch",
    "META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY": "Meta-analysis, CONSORT, or Kaplan-Meier impossibility",
    "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY": "SEM/Cronbach's alpha or survey sort/timestamp anomaly",
    "ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY": "ML metric algebra, notebook/split leakage, or baseline drift",
    "PHYSICAL_OR_CHEMICAL_CONSERVATION_VIOLATION": "Chemical stoichiometry, HRMS, CIF, or physical-law violation",
    "CROSS_LANGUAGE_OVERLAP_ANOMALY": "Unattributed cross-language translation overlap",
    "PRIMARY_SOURCE_MISQUOTATION": "Fabricated or altered historical primary-source quotation",
    "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY": "Log-ratio CI, subgroup weighted mean, or recruitment ceiling error",
    "LLM_GENERATION_RESIDUE_ARTIFACT": "Unedited LLM assistant prompt or refusal residue in body text",
    "GRANT_OR_ETHICS_RECORD_CONTRADICTION": "Federal grant PI/date contradiction or recycled IRB approval ID",
    "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY": "Peer-review timeline impossibility or editor citation stuffing",
    "BLOT_SPLICE_OR_SCALE_CONTRADICTION": "Loading-control strip reuse, unmarked gel splice, or scale-bar error",
    "SEEDED_RNG_DATA_GENERATION": "Values match a seeded pseudorandom stream without simulation disclosure",
}

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from network_graph import build_network_graph, extract_network_hub_rows  # noqa: E402
from plain_summary import resolve_plain_summary  # noqa: E402
from priority_scorer import ISSN_ALIASES, JOURNAL_ALIASES, _clean_key, normalize_journal_key, score_catalog_works, summarize_adaptive_priors  # noqa: E402
from render_social_cards import render_audit_social_card, render_site_social_cards  # noqa: E402
from render_wordclouds import render_site_wordclouds  # noqa: E402
from scope_metadata import infer_examination_scope  # noqa: E402
from syndicate_checks import build_evidence_guide_records  # noqa: E402
from headline_impact import (  # noqa: E402
    HEADLINE_IMPACT_LABELS,
    SEVERITY_TIER_LABELS,
    SEVERITY_TIER_SHORT_LABELS,
    VALID_HEADLINE_IMPACTS,
    VALID_SEVERITY_TIERS,
    resolve_headline_impact,
    resolve_severity_tier,
)
from prior_scrutiny import (  # noqa: E402
    PRIOR_SCRUTINY_LABELS,
    VALID_PRIOR_SCRUTINY_STATUSES,
    _clean_doi,
    load_prior_scrutiny_registry,
    resolve_prior_scrutiny,
)


def wilson_ci(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    """Exact Wilson score binomial confidence interval for k successes in n trials."""
    if n <= 0:
        return 0.0, 0.0
    p = k / n
    z2 = z * z
    denom = 1.0 + z2 / n
    center = (p + z2 / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + z2 / (4.0 * n)) / n)) / denom
    return round(max(0.0, center - half), 4), round(min(1.0, center + half), 4)


def load_published_audits(root: Path) -> list[dict[str, Any]]:
    audits_dir = root / "audits"
    records: list[dict[str, Any]] = []
    if not audits_dir.is_dir():
        return records
    ps_reg = load_prior_scrutiny_registry(root)
    for d in sorted(audits_dir.iterdir()):
        mf = d / "manifest.json"
        pf = d / "proof.json"
        if not (d.is_dir() and mf.is_file() and pf.is_file()):
            continue
        try:
            manifest = json.loads(mf.read_text(encoding="utf-8"))
            proof = json.loads(pf.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue

        rebuttals: list[dict[str, Any]] = []
        rebuttal_events: list[dict[str, Any]] = []
        reb_dir = d / "rebuttals"
        if reb_dir.is_dir():
            for rd in sorted(reb_dir.iterdir()):
                rj = rd / "rebuttal.json"
                rmf = rd / "manifest.json"
                if rd.is_dir() and rj.is_file():
                    try:
                        rdata = json.loads(rj.read_text(encoding="utf-8"))
                        rebuttals.append(rdata)
                        rmf_data: dict[str, Any] = {}
                        if rmf.is_file():
                            try:
                                rmf_data = json.loads(rmf.read_text(encoding="utf-8"))
                            except (OSError, json.JSONDecodeError):
                                rmf_data = {}
                        rebuttal_events.append(
                            {
                                "rebuttal_id": rd.name,
                                "claimed_outcome": str(rdata.get("claimed_outcome") or ""),
                                "occurred_at_utc": str(
                                    rmf_data.get("published_at_utc")
                                    or rdata.get("submitted_at_utc")
                                    or manifest.get("published_at_utc")
                                    or ""
                                ),
                            }
                        )
                    except (OSError, json.JSONDecodeError):
                        continue

        snap_path = d / "source_snapshot.json"
        snapshot: dict[str, Any] = {}
        if snap_path.is_file():
            try:
                snapshot = json.loads(snap_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                snapshot = {}

        from assessment import CONCLUSIONS, effective, metadata
        verdict = str(proof.get("overall_verdict") or manifest.get("overall_verdict") or "")
        proof, replay, superseded = effective(root,d.name,proof,manifest,rebuttals)
        effective_verdict = proof["overall_verdict"]
        work_meta = proof.get("work_meta") or manifest.get("work_meta") or {}
        codes = sorted({str(c.get("claimed_verdict") or "") for c in (proof.get("checks") or []) if c.get("claimed_verdict")})
        if effective_verdict in {"REVIEW_REQUIRED","INCONCLUSIVE"}:
            codes = []
        exam_scope = infer_examination_scope(proof, snapshot)
        impact_info = resolve_headline_impact(proof, manifest, superseded=superseded)
        tier_info = resolve_severity_tier(proof, manifest, superseded=superseded, impact_info=impact_info)
        ps_reg_entry = ps_reg["by_work_id"].get(d.name) or ps_reg["by_doi"].get(_clean_doi(work_meta.get("doi")))
        ps_info = resolve_prior_scrutiny(proof, manifest, registry_entry=ps_reg_entry, work_meta=work_meta)

        followup = replay.get("headline", {}).get("followup")
        if followup:
            impact_info["label"] = impact_info["short_label"] = CONCLUSIONS[followup["conclusion"]]
        records.append(
            {
                "work_id": d.name,
                "track": str(proof.get("track") or manifest.get("track") or ""),
                "stratum": str(work_meta.get("stratum") or manifest.get("stratum") or "stratified_random"),
                "overall_verdict": verdict,
                "reassessment": metadata(replay,proof),
                "effective_verdict": effective_verdict,
                "headline_finding_impact": impact_info["status"],
                "headline_finding_label": impact_info["label"],
                "headline_finding_note": impact_info["note"],
                "headline_finding_short_label": impact_info["short_label"],
                "headline_finding_css": impact_info["css_class"],
                "severity_tier": tier_info["tier"],
                "severity_tier_label": tier_info["label"],
                "severity_tier_short_label": tier_info["short_label"],
                "severity_tier_css": tier_info["css_class"],
                "superseded_by_rebuttal": superseded,
                "rebuttal_count": len(rebuttals),
                "rebuttal_events": rebuttal_events,
                "verdict_codes": codes,
                "plain_summary": resolve_plain_summary(proof, manifest),
                "examination_scope": exam_scope,
                "corroborations": list(manifest.get("corroborations") or proof.get("corroborations") or []),
                "verifier_git_commit": str(manifest.get("verifier_git_commit") or ""),
                "payload_sha256": str(manifest.get("payload_sha256") or ""),
                "published_at_utc": str(manifest.get("published_at_utc") or ""),
                "contributor_github": str(manifest.get("contributor_github") or ""),
                "contributor_x": str(manifest.get("contributor_x") or ""),
                "contributor_model": str(manifest.get("contributor_model") or ""),
                "doi": str(work_meta.get("doi") or ""),
                "pmcid": str(work_meta.get("pmcid") or ""),
                "pmid": str(work_meta.get("pmid") or ""),
                "arxiv_id": str(work_meta.get("arxiv_id") or ""),
                "openalex_id": str(work_meta.get("openalex_id") or ""),
                "version_links": work_meta.get("version_links") if isinstance(work_meta.get("version_links"), dict) else {},
                "title": str(work_meta.get("title") or d.name),
                "pub_year": work_meta.get("pub_year"),
                "journal_name": str(work_meta.get("journal_name") or "Unknown journal"),
                "journal_issn": str(work_meta.get("journal_issn") or ""),
                "subfield": str(work_meta.get("subfield") or "Unspecified subfield"),
                "is_retracted": bool(work_meta.get("is_retracted", False)) or ps_info["status"]=="retracted_prior",
                "prior_scrutiny_flagged": ps_info["flagged"],
                "prior_scrutiny_status": ps_info["status"],
                "prior_scrutiny_label": ps_info["label"],
                "prior_scrutiny_short_label": ps_info["short_label"],
                "prior_scrutiny_css": ps_info["css_class"],
                "prior_scrutiny_kinds": ps_info["kinds"],
                "prior_scrutiny_earliest_date": ps_info["earliest_date"],
                "prior_scrutiny_summary": ps_info["summary"],
                "prior_scrutiny_sources": ps_info["sources"],
                "authors": work_meta.get("authors") or [],
                "authors_truncated": bool(work_meta.get("authors_truncated", False)),
                "institutions": work_meta.get("institutions") or [],
                "editors": work_meta.get("editors") or [],
                "turnaround_days": (work_meta.get("review_timeline") or {}).get("turnaround_days"),
            }
        )
    records.sort(key=lambda r: (r["published_at_utc"], r["work_id"]), reverse=True)
    return records


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in fieldnames})


def _normalize_ror_id(raw: Any) -> str:
    txt = str(raw or "").strip().lower()
    if txt.startswith("https://ror.org/"):
        txt = txt[len("https://ror.org/") :]
    elif txt.startswith("http://ror.org/"):
        txt = txt[len("http://ror.org/") :]
    return txt.strip().strip("/")


def _clean_inst_key(name: str) -> str:
    txt = _clean_key(name.replace("&", " and "))
    txt = re.sub(r"^the\s+", "", txt).strip()
    return txt


def _clean_inst_display(name: str) -> str:
    return " ".join(str(name or "").split()).strip().rstrip(".")


def _clean_journal_display(name: str, slug: str) -> str:
    canonical_display = {
        "the lancet": "The Lancet",
        "bmj": "BMJ",
        "plos one": "PLoS ONE",
        "plos medicine": "PLoS Medicine",
        "nature": "Nature",
        "nature medicine": "Nature Medicine",
        "nature communications": "Nature Communications",
        "scientific reports": "Scientific Reports",
        "journal of medical internet research": "Journal of Medical Internet Research",
        "frontiers in psychology": "Frontiers in Psychology",
        "cbe life sciences education": "CBE Life Sciences Education",
        "behavioral sciences": "Behavioral Sciences",
        "child development": "Child Development",
        "science": "Science",
    }
    if slug in canonical_display:
        return canonical_display[slug]
    return " ".join(str(name or "").split()).strip()


def _family_initials(name: str) -> set[str]:
    """Return initial letters of plausible surname tokens (handling multi-word Arabic/Spanish names)."""
    s = "".join(ch for ch in unicodedata.normalize("NFKD", str(name or "")) if not unicodedata.combining(ch))
    tokens = [t.strip(".,;:") for t in s.split() if t.strip(".,;:")]
    if not tokens:
        return set()
    suffixes = {"jr", "sr", "ii", "iii", "iv", "phd", "md"}
    while len(tokens) > 1 and (
        tokens[-1].lower() in suffixes
        or (tokens[-1].isupper() and len(tokens[-1]) <= 3 and any(c.islower() for c in tokens[0]))
    ):
        tokens.pop()
    if len(tokens) == 1:
        cleaned = re.sub(r"[^a-z]", "", tokens[0].lower())
        return {cleaned[:1]} if cleaned else set()
    out: set[str] = set()
    for tok in tokens[1:]:
        cleaned = re.sub(r"[^a-z]", "", tok.lower())
        if len(cleaned) >= 2:
            out.add(cleaned[:1])
    if not out:
        cleaned = re.sub(r"[^a-z]", "", tokens[-1].lower())
        if cleaned:
            out.add(cleaned[:1])
    return out


def _extract_surname_initial(name: str) -> str:
    s = "".join(ch for ch in unicodedata.normalize("NFKD", str(name or "")) if not unicodedata.combining(ch))
    tokens = [t.strip(".,;:") for t in s.split() if t.strip(".,;:")]
    if not tokens:
        return ""
    suffixes = {"jr", "sr", "ii", "iii", "iv", "phd", "md"}
    while len(tokens) > 1 and (
        tokens[-1].lower() in suffixes
        or (tokens[-1].isupper() and len(tokens[-1]) <= 3 and any(c.islower() for c in tokens[0]))
    ):
        tokens.pop()
    last = re.sub(r"[^a-z]", "", tokens[-1].lower())
    return last[:1]


def _split_consortium_authors(rec: dict[str, Any]) -> tuple[list[dict[str, Any]], bool]:
    """Exclude alphabetically truncated middle/tail slices on 25-author consortium papers from individual ORCID rollups."""
    authors = [a for a in (rec.get("authors") or []) if isinstance(a, dict)]
    if len(authors) < 25:
        return authors, False

    explicit_trunc = bool(rec.get("authors_truncated", False))
    title_low = str(rec.get("title") or "").lower()
    is_consortium_title = bool(
        re.search(r"\b(?:gbd\s*\d{4}|global burden of disease|collaborators?|consortium|study group|writing committee)\b", title_low)
    )
    has_group_entry = any(
        re.search(r"\b(?:collaborators?|consortium|study group)\b", str(a.get("name") or ""), re.I)
        for a in authors
    )

    if len(authors) == 25 or explicit_trunc:
        fam_sets = [_family_initials(str(a.get("name") or "")) for a in authors]
        # Primary GBD/consortium check: >=10 of last 15 authors share an early-alphabet family token ('a'..'d')
        tail15 = fam_sets[-15:]
        early_abcd = sum(1 for fs in tail15 if fs & {"a", "b", "c", "d"})
        if early_abcd >= 10:
            for k in range(0, len(authors) - 2):
                if all((fam_sets[k + off] & {"a", "b", "c"}) for off in range(3)):
                    return ([] if k == 0 else authors[:k]), True

        initials = [_extract_surname_initial(str(a.get("name") or "")) for a in authors]
        # Fallback: earliest trailing slice (len >= 8) monotonically non-decreasing in surname initial ending <= 'f'
        best_start: int | None = None
        for max_inv in (0, 1):
            for start in range(0, len(authors) - 7):
                sub = [ch for ch in initials[start:] if ch]
                if len(sub) < 8 or sub[-1] > "f" or sub[0] > sub[1]:
                    continue
                inversions = sum(1 for a, b in zip(sub, sub[1:]) if b < a)
                if inversions <= max_inv:
                    best_start = start
                    break
            if best_start is not None:
                break
        if best_start is not None:
            return authors[:best_start], True
        if is_consortium_title or has_group_entry:
            return [], True

    return authors, False


def _canonicalize_journals_and_institutions(records: list[dict[str, Any]]) -> None:
    """Attach canonical deduplicated journal and institution pairs onto each audit record."""
    # Pass 1: journal slug -> canonical ISSN + display label; inst clean key -> primary ROR + display label
    slug_to_issns: dict[str, Counter[str]] = defaultdict(Counter)
    jkey_labels: dict[str, Counter[str]] = defaultdict(Counter)
    inst_cname_to_rors: dict[str, Counter[str]] = defaultdict(Counter)
    inst_key_labels: dict[str, Counter[str]] = defaultdict(Counter)

    for rec in records:
        raw_jname = str(rec.get("journal_name") or "Unknown journal").strip()
        raw_issn = str(rec.get("journal_issn") or "").strip().upper()
        canon_issn = ISSN_ALIASES.get(raw_issn, raw_issn)
        j_slug = normalize_journal_key(raw_jname, canon_issn)
        if j_slug and canon_issn:
            slug_to_issns[j_slug][canon_issn] += 1
        elif canon_issn:
            j_slug = f"issn:{canon_issn.lower()}"
        temp_jkey = canon_issn or j_slug
        if temp_jkey and raw_jname:
            jkey_labels[temp_jkey][_clean_journal_display(raw_jname, j_slug)] += 1

        for inst in rec.get("institutions") or []:
            if not isinstance(inst, dict):
                continue
            raw_nm = _clean_inst_display(str(inst.get("name") or ""))
            ror = _normalize_ror_id(inst.get("ror"))
            cname = _clean_inst_key(raw_nm)
            if ror and cname:
                inst_cname_to_rors[cname][ror] += 1
            if ror and raw_nm:
                inst_key_labels[ror][raw_nm] += 1
            elif cname and raw_nm:
                inst_key_labels[cname][raw_nm] += 1

    best_issn_for_slug: dict[str, str] = {
        slug: cnt.most_common(1)[0][0]
        for slug, cnt in slug_to_issns.items()
        if cnt
    }
    cname_primary_ror: dict[str, str] = {}
    for cname, cnt in inst_cname_to_rors.items():
        top_ror, top_n = cnt.most_common(1)[0]
        tot_n = sum(cnt.values())
        if len(cnt) == 1 or (tot_n > 0 and top_n / tot_n >= 0.75):
            cname_primary_ror[cname] = top_ror
            for nm_lbl, nm_cnt in inst_key_labels.get(cname, Counter()).items():
                inst_key_labels[top_ror][nm_lbl] += nm_cnt

    def _pick_best_label(counts: Counter[str], fallback: str) -> str:
        if not counts:
            return fallback
        # Prefer mixed-case, punctuated ROR/clean labels with high frequency
        scored = sorted(
            counts.items(),
            key=lambda kv: (kv[1], 1 if ("," in kv[0] or "'" in kv[0] or "&" in kv[0]) else 0, len(kv[0])),
            reverse=True,
        )
        return scored[0][0]

    for rec in records:
        raw_jname = str(rec.get("journal_name") or "Unknown journal").strip()
        raw_issn = str(rec.get("journal_issn") or "").strip().upper()
        canon_issn = ISSN_ALIASES.get(raw_issn, raw_issn)
        j_slug = normalize_journal_key(raw_jname, canon_issn)
        canon_jkey = canon_issn or best_issn_for_slug.get(j_slug, "") or j_slug or raw_jname.lower()
        # Ensure multi-ISSN or alias variants share the canonical primary ISSN for that slug if one exists
        if j_slug and j_slug in best_issn_for_slug and canon_issn != best_issn_for_slug[j_slug]:
            canon_jkey = best_issn_for_slug[j_slug]
        canon_jlabel = _clean_journal_display(raw_jname, j_slug)
        if canon_jkey in jkey_labels:
            best_j = jkey_labels[canon_jkey].most_common(1)[0][0]
            if j_slug in ("the lancet", "bmj", "plos one", "plos medicine", "nature", "nature medicine", "nature communications", "scientific reports", "journal of medical internet research"):
                canon_jlabel = _clean_journal_display(best_j, j_slug)
            else:
                canon_jlabel = best_j
        rec["_canon_journal_key"] = canon_jkey
        rec["_canon_journal_label"] = canon_jlabel or raw_jname

        inst_pairs: list[tuple[str, str]] = []
        seen_ikeys: set[str] = set()
        alias_keys: set[str] = set()
        for inst in rec.get("institutions") or []:
            if not isinstance(inst, dict):
                continue
            raw_nm = _clean_inst_display(str(inst.get("name") or ""))
            ror = _normalize_ror_id(inst.get("ror"))
            cname = _clean_inst_key(raw_nm)
            if ror:
                alias_keys.add(ror)
            if raw_nm:
                alias_keys.add(raw_nm.lower())
            if cname:
                alias_keys.add(cname)
            ikey = ror or cname_primary_ror.get(cname, "") or cname
            if not ikey:
                continue
            alias_keys.add(ikey)
            if ikey in seen_ikeys:
                continue
            seen_ikeys.add(ikey)
            ilabel = _pick_best_label(inst_key_labels.get(ikey, Counter()), raw_nm or ikey)
            inst_pairs.append((ikey, ilabel))
        rec["_canon_institutions"] = inst_pairs
        rec["_inst_alias_keys"] = sorted(k.replace("|", "") for k in alias_keys if k)


def _aggregate_bucket(
    records: list[dict[str, Any]],
    key_fn,
    label_fn,
    extra_fn=None,
) -> list[dict[str, Any]]:
    buckets: dict[str, dict[str, Any]] = {}
    for rec in records:
        entries = key_fn(rec)
        mdl = str(rec.get("contributor_model") or "unspecified")
        st = str(rec.get("stratum") or "unknown")
        tier = str(rec.get("severity_tier") or "")
        imp = str(rec.get("headline_finding_impact") or "")
        seen_keys_rec: set[str] = set()
        for key, meta in entries:
            if not key or key in seen_keys_rec:
                continue
            seen_keys_rec.add(key)
            b = buckets.setdefault(
                key,
                {
                    "key": key,
                    "label": label_fn(key, meta),
                    "audited_papers": 0,
                    "confirmed_finding_papers": 0,
                    "clean_reproduced_papers": 0,
                    "retracted_papers": 0,
                    "prior_scrutiny_papers": 0,
                    "tier1_findings": 0,
                    "tier2_findings": 0,
                    "tier3_findings": 0,
                    "affects_headline_papers": 0,
                    "models": Counter(),
                    "strata": Counter(),
                    "turnarounds": [],
                    "meta": meta,
                },
            )
            b["audited_papers"] += 1
            b["models"][mdl] += 1
            b["strata"][st] += 1
            if rec["effective_verdict"] == "FINDING_CONFIRMED":
                b["confirmed_finding_papers"] += 1
                if tier == "tier1_headline_structural":
                    b["tier1_findings"] += 1
                elif tier == "tier3_minor_rounding":
                    b["tier3_findings"] += 1
                else:
                    b["tier2_findings"] += 1
                if imp == "affects_headline":
                    b["affects_headline_papers"] += 1
            elif rec["effective_verdict"] == "REPRODUCED_CLEAN":
                b["clean_reproduced_papers"] += 1
            if rec.get("is_retracted"):
                b["retracted_papers"] += 1
            if rec.get("prior_scrutiny_flagged"):
                b["prior_scrutiny_papers"] += 1
            if isinstance(rec.get("turnaround_days"), (int, float)):
                b["turnarounds"].append(float(rec["turnaround_days"]))

    rows: list[dict[str, Any]] = []
    for b in buckets.values():
        n = b["audited_papers"]
        k = b["confirmed_finding_papers"]
        lo, hi = wilson_ci(k, n)
        top_m, top_mc = b["models"].most_common(1)[0] if b["models"] else ("", 0)
        top_s, top_sc = b["strata"].most_common(1)[0] if b["strata"] else ("", 0)
        row = {
            "key": b["key"],
            "label": b["label"],
            "audited_papers": n,
            "confirmed_finding_papers": k,
            "clean_reproduced_papers": b["clean_reproduced_papers"],
            "retracted_papers": b["retracted_papers"],
            "prior_scrutiny_papers": b["prior_scrutiny_papers"],
            "finding_rate": round(k / n, 4) if n else 0.0,
            "wilson_ci95_low": lo,
            "wilson_ci95_high": hi,
            "median_turnaround_days": round(median(b["turnarounds"]), 1) if b["turnarounds"] else "",
            "tier1_findings": b["tier1_findings"],
            "tier2_findings": b["tier2_findings"],
            "tier3_findings": b["tier3_findings"],
            "affects_headline_papers": b["affects_headline_papers"],
            "dominant_model": top_m,
            "dominant_model_share": round(top_mc / n, 3) if n else 0.0,
            "dominant_stratum": top_s,
            "dominant_stratum_share": round(top_sc / n, 3) if n else 0.0,
        }
        if extra_fn:
            row.update(extra_fn(b))
        rows.append(row)
    rows.sort(key=lambda r: (-int(r["audited_papers"]), -int(r["confirmed_finding_papers"]), str(r["label"])))
    return rows


def _social_meta_html(
    title: str,
    description: str,
    page_url: str,
    image_url: str,
    image_alt: str,
    og_type: str = "website",
) -> str:
    et = html.escape(title, quote=True)
    ed = html.escape(description, quote=True)
    eu = html.escape(page_url, quote=True)
    ei = html.escape(image_url, quote=True)
    ea = html.escape(image_alt, quote=True)
    eot = html.escape(og_type, quote=True)
    return "\n".join(
        [
            f'<link rel="canonical" href="{eu}">',
            '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">',
            f'<meta name="description" content="{ed}">',
            f'<meta property="og:type" content="{eot}">',
            '<meta property="og:site_name" content="Academic Audit">',
            f'<meta property="og:title" content="{et}">',
            f'<meta property="og:description" content="{ed}">',
            f'<meta property="og:url" content="{eu}">',
            f'<meta property="og:image" content="{ei}">',
            '<meta property="og:image:type" content="image/png">',
            '<meta property="og:image:width" content="1200">',
            '<meta property="og:image:height" content="630">',
            f'<meta property="og:image:alt" content="{ea}">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="twitter:title" content="{et}">',
            f'<meta name="twitter:description" content="{ed}">',
            f'<meta name="twitter:image" content="{ei}">',
            f'<meta name="twitter:image:alt" content="{ea}">',
        ]
    )


def _base_html(
    title: str,
    active_nav: str,
    body: str,
    depth: int = 0,
    extra_head: str = "",
    canonical_path: str = "",
) -> str:
    prefix = "../" * depth
    clean_cpath = canonical_path.lstrip("/")
    page_url = f"{PAGES_BASE_URL}/{clean_cpath}" if clean_cpath else f"{PAGES_BASE_URL}/"
    if "twitter:card" not in extra_head:
        default_social = _social_meta_html(
            title=f"{title} | Academic Audit",
            description="Crowdsourced, machine-verified audits of published academic research across expanding disciplines with RFC 3161 timestamps and formal author rebuttals.",
            page_url=page_url,
            image_url=f"{PAGES_BASE_URL}/assets/og-main.png?v={SOCIAL_CARD_VER}",
            image_alt="Academic Audit open computational forensics preview card",
        )
        extra_head = f"{extra_head}\n{default_social}".strip() if extra_head else default_social
    discovery_links = (
        f'<link rel="sitemap" type="application/xml" title="Sitemap" href="{PAGES_BASE_URL}/sitemap.xml">\n'
        f'<link rel="alternate" type="application/atom+xml" title="Academic Audit Feed" href="{PAGES_BASE_URL}/feed.xml">'
    )
    extra_head = f"{extra_head}\n{discovery_links}".strip()
    nav_links = [
        ("index.html", "Overview"),
        ("about/index.html", "About"),
        ("network/index.html", "Audit Map"),
        ("audits/index.html", "Completed Audits"),
        ("queue/index.html", "Priority Queue"),
        ("check/index.html", "Check References"),
        ("journals/index.html", "Journals"),
        ("subfields/index.html", "Subfields"),
        ("institutions/index.html", "Institutions"),
        ("methods/index.html", "Taxonomy"),
        ("authors/index.html", "Authors (ORCID)"),
        ("editors/index.html", "Editors (JATS)"),
        ("roster/index.html", "Law Review Roster"),
        ("contributors/index.html", "Contributors"),
    ]
    nav_parts = []
    for href, name in nav_links:
        cls = ' class="active"' if name == active_nav else ""
        nav_parts.append(f'<a href="{prefix}{href}"{cls}>{name}</a>')
    nav_parts.append(f'<a href="{REPO_URL}" rel="noopener noreferrer">GitHub</a>')
    primary_nav = "".join(nav_parts[:6])
    extra_nav = "".join(nav_parts[6:])
    help_cls = ' class="nav-btn nav-btn-primary active"' if active_nav == "How you can help" else ' class="nav-btn nav-btn-primary"'
    tipline_cls = ' class="nav-btn nav-btn-donate active"' if active_nav == "Anonymous Tipline" else ' class="nav-btn nav-btn-donate"'
    donate_cls = ' class="nav-btn nav-btn-donate active"' if active_nav == "Donate" else ' class="nav-btn nav-btn-donate"'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Academic Audit</title>
{extra_head}
<style>
:root {{
  --paper: #faf8f3;
  --paper-tint: #f2efe6;
  --ink: #141413;
  --muted: #57564f;
  --rule: #d5d0c3;
  --link: #173b6c;
  --crimson: #961b14;
  --forest: #165b33;
  --amber: #b45309;
  --serif: Georgia, 'Iowan Old Style', 'Charter', 'Palatino Linotype', 'Book Antiqua', serif;
  --mono: ui-monospace, 'SFMono-Regular', Menlo, Consolas, 'Liberation Mono', monospace;
}}
* {{ box-sizing: border-box; }}
body {{ font: 15.5px/1.52 var(--serif); color: var(--ink); margin: 0; background: var(--paper); }}
a {{ color: var(--link); text-decoration-thickness: 1px; text-underline-offset: 2px; }}
a:hover {{ color: var(--ink); }}
header.site-header {{ background: var(--paper); border-bottom: 2px solid var(--ink); }}
.header-inner {{ max-width: 1380px; margin: 0 auto; padding: 15px clamp(16px, 2.5vw, 34px) 12px; display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 12px; }}
.brand-block {{ display: flex; flex-wrap: wrap; align-items: baseline; gap: 12px; }}
.brand {{ color: var(--ink); text-decoration: none; font: 700 23px/1.1 var(--serif); letter-spacing: -0.015em; }}
.header-actions {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }}
a.nav-btn {{ display: inline-block; padding: 6px 11px; text-decoration: none; font: 12px/1.2 var(--mono); border: 1px solid var(--ink); }}
a.nav-btn-primary {{ background: var(--ink); color: var(--paper); }}
a.nav-btn-primary:hover {{ background: var(--link); border-color: var(--link); color: var(--paper); }}
a.nav-btn-donate {{ background: var(--paper); color: var(--ink); border-color: var(--rule); }}
a.nav-btn-donate:hover {{ border-color: var(--ink); }}
nav.top {{ background: var(--paper); border-bottom: 1px solid var(--rule); }}
.nav-inner {{ max-width: 1380px; margin: 0 auto; padding: 8px clamp(16px, 2.5vw, 34px); display: flex; flex-wrap: wrap; gap: 18px; font: 12.5px/1.3 var(--mono); }}
nav.top a {{ color: var(--muted); text-decoration: none; }}
nav.top a:hover {{ color: var(--ink); text-decoration: underline; }}
nav.top a.active {{ color: var(--ink); text-decoration: underline; text-underline-offset: 4px; }}
main {{ max-width: 1380px; margin: 0 auto; padding: 20px clamp(16px, 2.5vw, 34px) 38px; }}
h1 {{ font: 700 clamp(25px, 2.45vw, 34px)/1.14 var(--serif); letter-spacing: -0.015em; margin: 0 0 12px; color: var(--ink); }}
h2 {{ font: 700 19px/1.22 var(--serif); margin: 22px 0 10px; border-bottom: 1px solid var(--ink); padding-bottom: 5px; color: var(--ink); }}
h3 {{ font: 700 16px/1.28 var(--serif); margin: 0 0 8px; color: var(--ink); }}
.lead-grid {{ display: grid; grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: 36px; padding: 6px 0 22px; border-bottom: 2px solid var(--ink); align-items: start; }}
.lead-copy {{ font: 15.5px/1.55 var(--serif); color: var(--ink); margin: 0 0 16px; max-width: 60ch; }}
table.ledger-summary {{ width: 100%; border-collapse: collapse; margin: 0; background: transparent; font-variant-numeric: tabular-nums; }}
table.ledger-summary td {{ border: 0; border-top: 1px solid var(--rule); padding: 6px 0; font-size: 14px; vertical-align: baseline; }}
table.ledger-summary tr:last-child td {{ border-bottom: 1px solid var(--rule); }}
table.ledger-summary td.sum-val {{ font: 400 14px/1.3 var(--mono); text-align: right; white-space: nowrap; padding-left: 16px; }}
.sum-val.is-finding {{ color: var(--crimson); }}
.sum-val.is-clean {{ color: var(--forest); }}
.summary-note {{ font-size: 13px; line-height: 1.45; color: var(--muted); margin: 9px 0 0; }}
.wordcloud-band {{ margin: 22px 0 18px; }}
.wc-grid {{ display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 20px; align-items: start; }}
.wc-card {{ background: #ffffff; border: 1px solid var(--rule); border-radius: 12px; padding: 16px 18px 14px; display: flex; flex-direction: column; }}
.wc-head {{ display: flex; justify-content: space-between; align-items: baseline; gap: 10px; border-bottom: 1px solid var(--rule); padding-bottom: 7px; margin-bottom: 6px; }}
.wc-head h2 {{ margin: 0; border: 0; padding: 0; font-size: 18px; line-height: 1.25; }}
.wc-head a {{ font: 600 13px/1.2 var(--mono); white-space: nowrap; text-decoration: none; }}
.wc-head a:hover {{ text-decoration: underline; }}
.wc-meta {{ font: 12px/1.4 var(--mono); color: var(--muted); margin: 0 0 10px; }}
.wc-img {{ width: 100%; height: auto; display: block; border: 1px solid #e5e2d8; border-radius: 6px; background: #ffffff; aspect-ratio: 1600 / 840; }}
.wc-top {{ margin-top: 10px; font-size: 13.5px; }}
.wc-top summary {{ font: 600 13px/1.3 var(--mono); color: var(--link); cursor: pointer; }}
.wc-top table.ledger-summary {{ margin-top: 8px; }}
.wc-top td {{ font-size: 13px; padding: 5px 0; }}
.prompt-sheet {{ background: var(--paper-tint); border: 1px solid var(--rule); padding: 18px 20px; }}
.sheet-title {{ font: 700 16px/1.25 var(--serif); margin: 0 0 8px; color: var(--ink); }}
.sheet-copy {{ font-size: 13.5px; line-height: 1.45; color: var(--muted); margin: 0 0 10px; }}
.prompt-text {{ font: 12px/1.5 var(--mono); background: var(--paper); border: 1px solid var(--rule); padding: 10px 12px; color: var(--ink); white-space: pre-wrap; word-break: break-word; margin: 0 0 12px; }}
.sheet-actions {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}
.sheet-foot {{ margin-top: 10px; padding-top: 9px; border-top: 1px solid var(--rule); display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px; font: 12px/1.3 var(--mono); color: var(--muted); }}
.dual-ledger {{ display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 0; margin: 0 0 28px; align-items: stretch; }}
.col-left {{ padding: 20px 26px 8px 0; border-right: 1px solid var(--rule); min-width: 0; }}
.col-right {{ padding: 20px 0 8px 26px; min-width: 0; }}
.col-head {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 8px; padding-bottom: 8px; border-bottom: 1px solid var(--ink); }}
.col-head h2 {{ font: 700 19px/1.2 var(--serif); margin: 0; border: 0; padding: 0; }}
.col-links {{ font: 12px/1.2 var(--mono); color: var(--muted); }}
.col-links a {{ color: var(--link); text-decoration: none; }}
.col-links a:hover {{ text-decoration: underline; }}
.col-note {{ font-size: 13.5px; line-height: 1.45; color: var(--muted); margin: 8px 0 10px; }}
.index-filters {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; padding: 7px 0 9px; border-bottom: 1px solid var(--rule); }}
.index-filters select, .index-filters input {{ font: 12px/1.3 var(--mono); padding: 4px 6px; border: 1px solid var(--rule); background: var(--paper); color: var(--ink); }}
.index-filters input[type="search"] {{ flex: 1 1 130px; min-width: 110px; }}
.index-count {{ font: 12px/1.2 var(--mono); color: var(--muted); margin-left: auto; }}
table.docket {{ width: 100%; border-collapse: collapse; margin: 0; background: transparent; font-variant-numeric: tabular-nums; }}
table.docket th {{ border: 0; border-bottom: 1px solid var(--rule); padding: 7px 8px 7px 0; font: 700 11px/1.2 var(--mono); text-transform: uppercase; letter-spacing: 0.05em; color: var(--muted); background: transparent; text-align: left; }}
table.docket th.num-col {{ text-align: right; padding-right: 12px; }}
table.docket td {{ border: 0; border-bottom: 1px solid var(--rule); padding: 10px 8px 10px 0; vertical-align: top; }}
table.docket tbody tr:hover {{ background: var(--paper-tint); }}
.status-mark {{ display: block; font: 400 11px/1.2 var(--mono); letter-spacing: 0.04em; margin-bottom: 3px; }}
.status-finding {{ color: var(--crimson); }}
.status-clean {{ color: var(--forest); }}
.impact-mark {{ display: block; font: 400 10.5px/1.25 var(--mono); margin: -1px 0 4px; }}
.impact-mark.is-affects {{ color: var(--crimson); }}
.impact-mark.is-contained {{ color: var(--muted); }}
.impact-mark.is-unclear {{ color: #8a5200; }}
.tier-mark {{ display: inline-block; font: 700 10px/1.2 var(--mono); letter-spacing: 0.03em; padding: 1px 5px; border: 1px solid currentColor; margin: 0 0 4px; text-transform: uppercase; }}
.tier-mark.is-tier1 {{ color: var(--crimson); background: #fdf3f2; }}
.tier-mark.is-tier2 {{ color: #8a5200; background: #fff8eb; }}
.tier-mark.is-tier3 {{ color: var(--muted); background: var(--paper-tint); }}
.prior-mark {{ display: inline-block; font: 700 10px/1.2 var(--mono); letter-spacing: 0.03em; padding: 1px 5px; border: 1px solid currentColor; margin: 0 0 4px; text-transform: uppercase; }}
.prior-mark.is-retracted-prior {{ color: var(--crimson); background: #fdf3f2; }}
.prior-mark.is-eoc-prior {{ color: #8a5200; background: #fff8eb; }}
.prior-mark.is-prior-scrutiny {{ color: var(--ink); background: var(--paper-tint); }}
.mono-id {{ font: 12px/1.3 var(--mono); color: var(--link); text-decoration: none; word-break: break-word; }}
.mono-id:hover {{ text-decoration: underline; }}
.entry-track {{ font: 11px/1.3 var(--mono); color: var(--muted); margin-top: 2px; }}
.entry-title {{ color: var(--ink); text-decoration: none; font: 400 15.5px/1.35 var(--serif); display: block; }}
a.entry-title:hover {{ color: var(--link); text-decoration: underline; }}
.entry-venue {{ font-size: 13.5px; line-height: 1.38; color: var(--muted); margin-top: 2px; }}
.entry-authors {{ font-size: 12.8px; line-height: 1.38; color: var(--muted); margin-top: 2px; }}
.entity-filter-bar {{ margin: 8px 0 10px; padding: 7px 10px; border: 1px solid var(--rule); border-left: 3px solid var(--link); background: var(--paper-tint); font: 12px/1.4 var(--mono); color: var(--ink); display: flex; flex-wrap: wrap; align-items: center; gap: 8px; justify-content: space-between; }}
.entity-filter-bar[hidden] {{ display: none; }}
.entity-filter-actions {{ display: flex; flex-wrap: wrap; gap: 6px; }}
.entity-filter-btn {{ font: 11px/1.25 var(--mono); color: var(--ink); background: var(--paper); border: 1px solid var(--rule); padding: 2px 7px; cursor: pointer; }}
.entity-filter-btn:hover {{ border-color: var(--ink); color: var(--link); }}
.entry-summary {{ font: 400 13.8px/1.48 var(--serif); color: var(--ink); margin-top: 5px; }}
.entry-summary p {{ margin: 0 0 4px; }}
.entry-summary p:last-child {{ margin-bottom: 0; }}
.entry-finding {{ font: 11.5px/1.35 var(--mono); color: var(--muted); margin-top: 5px; display: flex; flex-wrap: wrap; gap: 5px; align-items: center; }}
.finding-chip {{ font: 11px/1.25 var(--mono); color: var(--ink); background: var(--paper-tint); border: 1px solid var(--rule); padding: 2px 6px; cursor: pointer; text-align: left; }}
.finding-chip:hover {{ border-color: var(--ink); background: var(--paper); }}
.finding-chip.is-active {{ border-color: var(--crimson); color: var(--crimson); background: var(--paper); }}
.entry-meta {{ font: 11.5px/1.35 var(--mono); color: var(--muted); margin-top: 3px; word-break: break-word; }}
.entry-assoc {{ font-size: 13px; line-height: 1.4; color: var(--crimson); margin-top: 4px; }}
.entry-assoc a {{ color: var(--link); font-family: var(--mono); font-size: 12px; }}
.checkout-banner {{ margin: 8px 0 10px; padding: 8px 11px; border: 1px solid var(--rule); background: var(--paper-tint); font: 12px/1.45 var(--mono); color: var(--ink); display: flex; flex-wrap: wrap; align-items: center; gap: 8px; justify-content: space-between; }}
.checkout-banner.has-active {{ border-left: 3px solid var(--amber); }}
.checkout-banner-list {{ display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }}
.checkout-banner a {{ color: var(--link); text-decoration: none; }}
.checkout-banner a:hover {{ text-decoration: underline; }}
.co-refresh {{ font: 11.5px/1.2 var(--mono); padding: 3px 7px; border: 1px solid var(--rule); background: var(--paper); color: var(--ink); cursor: pointer; }}
.co-refresh:hover {{ border-color: var(--ink); }}
.co-bar {{ display: flex; flex-wrap: wrap; gap: 7px; align-items: center; margin-top: 6px; font: 11.5px/1.25 var(--mono); }}
.co-pill {{ display: inline-block; padding: 2px 6px; border: 1px solid var(--rule); font: 11px/1.2 var(--mono); }}
.co-pill.is-open {{ color: var(--forest); border-color: #b7d7c3; background: #f3faf5; }}
.co-pill.is-locked {{ color: var(--amber); border-color: #e4c08d; background: #fff9ee; font-weight: 700; }}
.co-pill.is-pr {{ color: var(--link); border-color: #b8cae0; background: #f2f6fb; font-weight: 700; }}
.co-act {{ font: 11.5px/1.2 var(--mono); padding: 2px 7px; border: 1px solid var(--rule); background: var(--paper); color: var(--link); text-decoration: none; cursor: pointer; }}
.co-act:hover {{ border-color: var(--ink); color: var(--ink); }}
tr.is-checked-out td {{ opacity: 0.72; background: #faf5ea; }}
.score-col {{ text-align: right; padding-right: 12px !important; white-space: nowrap; }}
.score-val {{ font: 400 15.5px/1.15 var(--mono); color: var(--ink); }}
.score-rank {{ font: 11px/1.3 var(--mono); color: var(--muted); margin-top: 2px; }}
.score-parts {{ font: 11px/1.3 var(--mono); color: var(--muted); margin-top: 2px; }}
.col-foot {{ margin-top: 12px; font: 12px/1.45 var(--mono); color: var(--muted); }}
.hero {{ border-top: 2px solid var(--ink); border-bottom: 1px solid var(--rule); padding: 18px 0; margin: 0 0 18px; }}
.kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr)); gap: 14px; margin: 14px 0 18px; }}
.kpi {{ border-top: 1px solid var(--ink); border-bottom: 1px solid var(--rule); padding: 10px 0; }}
.kpi .val {{ font: 400 22px/1.2 var(--mono); color: var(--ink); font-variant-numeric: tabular-nums; }}
.kpi .lbl {{ font-size: 13px; color: var(--muted); margin-top: 4px; }}
.card-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; margin: 16px 0 22px; }}
.card {{ border: 1px solid var(--rule); background: var(--paper-tint); padding: 16px 18px; display: flex; flex-direction: column; justify-content: space-between; }}
.prompt-box {{ font: 12px/1.48 var(--mono); background: var(--paper); border: 1px solid var(--rule); padding: 10px 12px; white-space: pre-wrap; word-break: break-word; margin: 10px 0; color: var(--ink); }}
.btn-row {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; align-items: center; }}
button.btn, a.btn {{ display: inline-block; font: 12.5px/1.2 var(--mono); padding: 8px 12px; border: 1px solid var(--ink); background: var(--ink); color: var(--paper); text-decoration: none; cursor: pointer; }}
button.btn:hover, a.btn:hover {{ background: var(--link); border-color: var(--link); color: var(--paper); }}
button.btn-sec, a.btn-sec {{ background: var(--paper); color: var(--ink); border-color: var(--ink); }}
button.btn-sec:hover, a.btn-sec:hover {{ background: var(--ink); color: var(--paper); }}
a.btn-donate {{ background: var(--forest); border-color: var(--forest); color: var(--paper); }}
.center-cta-wrap {{ text-align: center; margin: 22px auto 20px; padding: 6px 0; }}
a.cta-mega {{ display: inline-block; background: var(--ink); color: var(--paper); font: 400 15px/1.3 var(--serif); padding: 11px 18px; border: 1px solid var(--ink); text-decoration: none; }}
a.cta-mega:hover, a.cta-mega:focus {{ background: var(--link); border-color: var(--link); color: var(--paper); }}
.cta-sub {{ display: block; font-size: 13px; color: var(--muted); margin-top: 8px; }}
.kofi-wrap {{ display: inline-flex; align-items: center; vertical-align: middle; }}
table {{ border-collapse: collapse; width: 100%; font-size: 14px; margin: 10px 0 18px; background: transparent; font-variant-numeric: tabular-nums; }}
th, td {{ border-top: 1px solid var(--rule); border-bottom: 1px solid var(--rule); border-left: 0; border-right: 0; padding: 8px 10px 8px 0; text-align: left; vertical-align: top; }}
th {{ font: 700 11.5px/1.3 var(--mono); text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); border-bottom: 1px solid var(--ink); }}
code {{ font: 12.5px var(--mono); background: transparent; padding: 0; }}
.note {{ background: var(--paper-tint); border-top: 1px solid var(--rule); border-bottom: 1px solid var(--rule); padding: 11px 14px; font-size: 14px; margin: 12px 0; }}
.universal-lookup {{ margin: 0 0 18px; padding: 12px 16px; background: var(--paper-tint); border: 1px solid var(--rule); }}
.lookup-bar {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}
.lookup-bar input[type="search"] {{ flex: 1 1 320px; min-width: 220px; padding: 9px 11px; border: 1px solid var(--ink); background: var(--paper); color: var(--ink); font: 13.5px/1.3 var(--mono); }}
.lookup-hint {{ margin: 6px 0 0; font: 12px/1.4 var(--mono); color: var(--muted); }}
.lookup-result {{ margin-top: 12px; padding-top: 12px; border-top: 1px solid var(--rule); }}
.lookup-card {{ background: var(--paper); border: 1px solid var(--rule); padding: 14px 16px; }}
.lookup-card-head {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 8px; margin-bottom: 6px; }}
.lookup-badge {{ display: inline-block; font: 700 11px/1.2 var(--mono); text-transform: uppercase; letter-spacing: 0.05em; padding: 2px 7px; border: 1px solid currentColor; }}
.lookup-badge.is-finding {{ color: var(--crimson); background: #fdf3f2; }}
.lookup-badge.is-clean {{ color: var(--forest); background: #f0f8f3; }}
.lookup-badge.is-queued {{ color: var(--amber); background: #fffbeb; }}
.lookup-badge.is-ext {{ color: var(--link); background: #f0f5fb; }}
.lookup-title {{ font: 700 16px/1.3 var(--serif); margin: 4px 0; color: var(--ink); }}
.lookup-meta {{ font: 12px/1.45 var(--mono); color: var(--muted); margin: 0 0 8px; word-break: break-word; }}
.lookup-summary {{ font: 14px/1.5 var(--serif); margin: 0 0 8px; color: var(--ink); }}
.lookup-scope {{ display: flex; flex-wrap: wrap; gap: 4px; margin: 0 0 10px; font: 11px/1.3 var(--mono); }}
.lookup-chip {{ padding: 1px 6px; border: 1px solid var(--rule); background: var(--paper-tint); color: var(--muted); }}
.lookup-chip.is-examined {{ color: var(--forest); background: #f0f8f3; border-color: #b7d8c4; }}
.lookup-actions {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-top: 8px; }}
.lookup-actions select {{ font: 12px/1.2 var(--mono); padding: 7px 8px; border: 1px solid var(--rule); background: var(--paper); color: var(--ink); }}
.lookup-list {{ list-style: none; margin: 0; padding: 0; }}
.lookup-list li {{ border-top: 1px solid var(--rule); padding: 8px 0; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 8px; }}
.lookup-list li:first-child {{ border-top: 0; }}
.lookup-pick {{ background: none; border: 0; padding: 0; text-align: left; color: var(--link); font: 14.5px/1.35 var(--serif); cursor: pointer; text-decoration: underline; }}
.lookup-pick:hover {{ color: var(--ink); }}
.community-req-table {{ margin: 8px 0 4px; font-size: 13px; }}
.filter-bar {{ display: flex; flex-wrap: wrap; gap: 12px; align-items: center; margin: 12px 0; padding: 8px 0; border-top: 1px solid var(--rule); border-bottom: 1px solid var(--rule); font: 12.5px/1.3 var(--mono); }}
.filter-bar select, .filter-bar input {{ padding: 4px 7px; border: 1px solid var(--rule); background: var(--paper); color: var(--ink); font: 12.5px/1.3 var(--mono); }}
.network-home-band {{ padding: 20px 0 24px; border-bottom: 2px solid var(--ink); }}
.network-workspace {{ display: grid; grid-template-columns: minmax(0, 2.05fr) minmax(290px, 1fr); gap: 18px; align-items: stretch; margin: 12px 0 18px; }}
.network-workspace.is-compact {{ grid-template-columns: minmax(0, 2.05fr) minmax(280px, 1fr); margin: 10px 0 0; }}
.network-stage {{ position: relative; border: 1px solid #1b2a41; background: #070e1a; overflow: hidden; min-height: 560px; box-shadow: inset 0 0 0 1px rgba(148, 163, 184, 0.14); }}
.network-workspace.is-compact .network-stage {{ min-height: 516px; height: 516px; }}
.network-stage canvas {{ display: block; width: 100%; height: 100%; cursor: grab; touch-action: none; }}
.network-stage canvas:active {{ cursor: grabbing; }}
.net-lod-hint {{ position: absolute; top: 12px; left: 12px; z-index: 3; pointer-events: none; padding: 5px 9px; border: 1px solid rgba(148, 163, 184, 0.24); background: rgba(9, 17, 32, 0.78); color: #94a3b8; font: 10.5px/1.2 var(--mono); backdrop-filter: blur(6px); max-width: calc(100% - 170px); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
.net-toolbar {{ position: absolute; top: 12px; right: 12px; display: flex; gap: 5px; z-index: 3; }}
.net-toolbar button {{ font: 11.5px/1.2 var(--mono); padding: 5px 9px; border: 1px solid rgba(148, 163, 184, 0.32); background: rgba(9, 17, 32, 0.84); color: #e2e8f0; cursor: pointer; backdrop-filter: blur(6px); }}
.net-toolbar button:hover {{ border-color: #93c5fd; background: rgba(23, 37, 64, 0.94); color: #ffffff; }}
.net-tooltip {{ position: absolute; left: 0; top: 0; z-index: 4; pointer-events: none; display: none; max-width: 260px; padding: 8px 10px; border: 1px solid rgba(148, 163, 184, 0.36); background: rgba(7, 13, 25, 0.92); color: #f1f5f9; font: 11.5px/1.38 var(--mono); backdrop-filter: blur(8px); box-shadow: 0 8px 24px rgba(0, 0, 0, 0.45); }}
.net-tooltip-title {{ font: 400 13px/1.3 var(--serif); color: #ffffff; margin: 0 0 3px; }}
.net-tooltip-sub {{ color: #94a3b8; font-size: 11px; }}
.net-legend {{ position: absolute; left: 12px; bottom: 12px; display: flex; flex-wrap: wrap; gap: 11px; align-items: center; padding: 7px 11px; border: 1px solid rgba(148, 163, 184, 0.26); background: rgba(9, 17, 32, 0.84); font: 11px/1.25 var(--mono); color: #cbd5e1; pointer-events: none; max-width: calc(100% - 24px); backdrop-filter: blur(6px); }}
.net-leg-item {{ display: inline-flex; align-items: center; gap: 6px; white-space: nowrap; }}
.net-swatch {{ display: inline-block; width: 9px; height: 9px; flex: 0 0 auto; }}
.net-swatch.circle-find {{ border-radius: 50%; background: #ef4444; box-shadow: 0 0 7px rgba(239, 68, 68, 0.85); }}
.net-swatch.circle-clean {{ border-radius: 50%; background: #10b981; box-shadow: 0 0 6px rgba(16, 185, 129, 0.7); }}
.net-swatch.circle-queue {{ border-radius: 50%; background: #fbbf24; box-shadow: 0 0 5px rgba(251, 191, 36, 0.65); }}
.net-swatch.diamond-res {{ background: rgba(253, 164, 175, 0.24); border: 1.5px solid #fda4af; transform: rotate(45deg); width: 8px; height: 8px; }}
.net-swatch.sq-inst {{ border-radius: 2px; background: rgba(248, 113, 113, 0.24); border: 1.5px solid #f87171; }}
.net-swatch.halo-dot {{ border-radius: 50%; background: rgba(239, 68, 68, 0.34); border: 1px solid rgba(248, 113, 113, 0.72); }}
.network-inspector {{ border: 1px solid var(--rule); background: var(--paper-tint); padding: 14px 16px; display: flex; flex-direction: column; justify-content: space-between; min-height: 440px; max-height: 560px; overflow-y: auto; }}
.network-workspace.is-compact .network-inspector {{ max-height: 516px; }}
.net-ins-eyebrow {{ font: 11px/1.2 var(--mono); text-transform: uppercase; letter-spacing: 0.05em; color: var(--muted); margin: 0 0 4px; }}
.net-ins-eyebrow.is-finding {{ color: var(--crimson); }}
.net-ins-eyebrow.is-clean {{ color: var(--forest); }}
.net-ins-eyebrow.is-queued {{ color: var(--amber); }}
.net-ins-title {{ font: 700 16px/1.28 var(--serif); margin: 0 0 6px; color: var(--ink); }}
.net-ins-meta {{ font: 12px/1.4 var(--mono); color: var(--muted); margin: 0 0 10px; word-break: break-word; }}
.net-stats-list {{ width: 100%; border-collapse: collapse; margin: 0 0 10px; font-variant-numeric: tabular-nums; }}
.net-stats-list td {{ border: 0; border-top: 1px solid var(--rule); padding: 4px 0; font-size: 13px; }}
.net-stats-list tr:last-child td {{ border-bottom: 1px solid var(--rule); }}
.net-stats-list td.num {{ font: 12.5px/1.3 var(--mono); text-align: right; white-space: nowrap; }}
.net-list-head {{ font: 11px/1.2 var(--mono); text-transform: uppercase; letter-spacing: 0.05em; color: var(--muted); margin: 10px 0 6px; }}
.net-center-list {{ list-style: none; margin: 0; padding: 0; }}
.net-center-list li {{ border-top: 1px solid var(--rule); padding: 6px 0; display: flex; justify-content: space-between; align-items: baseline; gap: 8px; font-size: 13.5px; }}
.net-center-list li:last-child {{ border-bottom: 1px solid var(--rule); }}
.net-focus-link {{ background: none; border: 0; padding: 0; color: var(--link); font: 13.5px/1.35 var(--serif); text-align: left; cursor: pointer; text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 2px; }}
.net-focus-link:hover {{ color: var(--ink); }}
.net-center-stat {{ font: 11.5px/1.2 var(--mono); color: var(--muted); white-space: nowrap; }}
.net-center-stat.is-finding {{ color: var(--crimson); }}
.net-center-stat.is-clean {{ color: var(--forest); }}
.net-chip-list {{ display: flex; flex-wrap: wrap; gap: 5px; margin: 4px 0 8px; }}
.net-chip {{ font: 11.5px/1.25 var(--mono); padding: 3px 6px; border: 1px solid var(--rule); background: var(--paper); color: var(--ink); cursor: pointer; text-decoration: none; }}
.net-chip:hover {{ border-color: var(--ink); }}
.net-chip.is-finding {{ border-color: var(--crimson); color: var(--crimson); }}
.net-chip.is-clean {{ border-color: var(--forest); color: var(--forest); }}
.net-chip.is-queued {{ border-color: var(--amber); color: var(--amber); }}
.net-ins-actions {{ display: flex; flex-wrap: wrap; gap: 7px; margin-top: 10px; padding-top: 9px; border-top: 1px solid var(--rule); }}
.net-controls {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin: 12px 0; padding: 8px 0; border-top: 1px solid var(--rule); border-bottom: 1px solid var(--rule); font: 12px/1.3 var(--mono); }}
.net-controls select, .net-controls input[type="search"] {{ padding: 4px 7px; border: 1px solid var(--rule); background: var(--paper); color: var(--ink); font: 12px/1.3 var(--mono); }}
.net-controls input[type="search"] {{ flex: 1 1 180px; min-width: 150px; }}
.net-controls label {{ display: inline-flex; align-items: center; gap: 5px; color: var(--ink); }}
.tip-grid {{ display: grid; grid-template-columns: minmax(0, 1.55fr) minmax(260px, 1fr); gap: 26px; align-items: start; margin: 14px 0 24px; }}
.tip-card {{ background: var(--paper-tint); border: 1px solid var(--rule); padding: 18px 20px; }}
.tip-field {{ margin: 0 0 14px; }}
.tip-field label.tip-lbl {{ display: block; font: 700 12px/1.3 var(--mono); text-transform: uppercase; letter-spacing: 0.04em; color: var(--ink); margin: 0 0 5px; }}
.tip-field input[type="text"], .tip-field input[type="url"], .tip-field textarea {{ width: 100%; padding: 9px 10px; border: 1px solid var(--ink); background: var(--paper); color: var(--ink); font: 13.5px/1.4 var(--mono); }}
.tip-field textarea {{ font: 14px/1.45 var(--serif); min-height: 92px; resize: vertical; }}
.tip-help {{ font: 12px/1.4 var(--mono); color: var(--muted); margin: 5px 0 0; }}
.tip-id-row {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: stretch; }}
.tip-id-row input {{ flex: 1 1 260px; min-width: 200px; }}
.tip-cats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 7px 12px; margin-top: 4px; }}
.tip-cat-opt {{ display: flex; align-items: flex-start; gap: 7px; font: 13.5px/1.35 var(--serif); color: var(--ink); background: var(--paper); border: 1px solid var(--rule); padding: 7px 9px; cursor: pointer; }}
.tip-cat-opt input {{ margin-top: 3px; flex: 0 0 auto; }}
.tip-receipt {{ margin-top: 14px; padding: 13px 15px; border: 1px solid var(--forest); background: #f0f8f3; font-size: 14px; display: none; }}
.tip-receipt.is-err {{ border-color: var(--crimson); background: #fdf3f2; color: var(--crimson); }}
.tip-preview {{ margin-top: 8px; padding: 9px 11px; border: 1px solid var(--rule); background: var(--paper); font: 12.5px/1.4 var(--mono); display: none; }}
.tip-privacy-list {{ margin: 8px 0 0; padding-left: 18px; font-size: 14px; }}
.tip-privacy-list li {{ margin-bottom: 6px; }}
.tip-chip {{ display: inline-block; font: 11px/1.25 var(--mono); padding: 2px 6px; border: 1px solid var(--rule); background: var(--paper); color: var(--ink); margin: 0 4px 4px 0; }}
.hp-field {{ position: absolute; left: -9999px; width: 1px; height: 1px; overflow: hidden; }}
.chk-shell {{ border: 1px solid var(--rule); background: #fff; padding: 18px 20px; margin-bottom: 18px; }}
.chk-textarea {{ width: 100%; min-height: 170px; padding: 10px 12px; border: 1px solid var(--ink); background: var(--paper); color: var(--ink); font: 13px/1.45 var(--mono); resize: vertical; }}
.chk-textarea.is-drag {{ border-style: dashed; background: #eef4fb; }}
.chk-toolbar {{ display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-top: 10px; }}
.chk-stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 10px; margin: 16px 0; }}
.chk-stat {{ border: 1px solid var(--rule); background: var(--paper-tint); padding: 11px 13px; }}
.chk-stat span {{ display: block; font: 11.5px/1.3 var(--mono); color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }}
.chk-stat strong {{ display: block; font: 700 22px/1.2 var(--serif); color: var(--ink); margin-top: 4px; }}
.chk-filter-row {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-bottom: 10px; }}
.chk-pill {{ display: inline-block; padding: 2px 7px; font: 11px/1.3 var(--mono); border: 1px solid currentColor; text-transform: uppercase; }}
.chk-pill.is-finding {{ color: var(--crimson); background: #fdf3f2; }}
.chk-pill.is-clean {{ color: var(--forest); background: #f0f8f3; }}
.chk-pill.is-miss {{ color: var(--muted); background: var(--paper-tint); }}
footer {{ max-width: 1380px; margin: 12px auto 0; padding: 14px clamp(16px, 2.5vw, 34px) 28px; border-top: 1px solid var(--ink); font: 12.5px/1.5 var(--mono); color: var(--muted); }}
footer a {{ color: var(--link); }}
@media (max-width: 1020px) {{
  .lead-grid, .dual-ledger, .wc-grid, .network-workspace, .network-workspace.is-compact, .tip-grid {{ grid-template-columns: 1fr; }}
  .lead-grid {{ gap: 22px; }}
  .col-left {{ padding: 20px 0 22px; border-right: 0; border-bottom: 2px solid var(--ink); }}
  .col-right {{ padding: 20px 0 8px; }}
  .network-stage {{ min-height: 400px; height: 400px; }}
  .network-inspector {{ max-height: none; }}
}}
@media (max-width: 640px) {{
  .sheet-actions a.cta-mega {{ width: 100%; text-align: center; }}
  .index-filters {{ gap: 6px; }}
}}
</style>
<link rel="stylesheet" href="{prefix}assets/academic.css">
</head>
<body>
<a href="#main" class="skip">Skip to content</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{prefix}index.html"><svg width="34" height="34" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M2 8q8-2 16 3 8-5 16-3v21q-8-2-16 2-8-4-16-2Z M18 11v20"/><path d="m10 18 5 5 12-13" stroke="#70debd" stroke-width="3"/></svg>Academic Audit</a>
    <nav aria-label="Main">
      <div class="primary">{primary_nav}</div>
      <details class="directory">
        <summary><span>Explore</span><span>Menu</span></summary>
        <div class="destinations">
          <div class="mobile-links">{primary_nav}</div>
          {extra_nav}
          <a href="{prefix}tipline/index.html"{tipline_cls}>Tip a paper</a>
          <a href="{prefix}donate/index.html"{donate_cls}>Donate</a>
        </div>
      </details>
    </nav>
    <a href="{prefix}help/index.html"{help_cls}>Contribute</a>
  </div>
</header>
<script>
(function() {{
  const menu = document.querySelector('.directory');
  document.addEventListener('click', event => {{
    if (!menu.contains(event.target)) menu.open = false;
  }});
  document.addEventListener('keydown', event => {{
    if (event.key === 'Escape' && menu.open) {{
      menu.open = false;
      menu.querySelector('summary').focus();
    }}
  }});
}})();
</script>
<main id="main">
{body}
</main>
<footer>
  Academic Audit ({PAGES_BASE_URL}) &middot; <a href="{prefix}about/index.html">About, methodology &amp; licensing</a>.
  Open data: <a href="{prefix}data/audits.jsonl">audits.jsonl</a>,
  <a href="{prefix}data/by_journal.csv">by_journal.csv</a>,
  <a href="{prefix}data/by_subfield.csv">by_subfield.csv</a>,
  <a href="{prefix}data/by_institution.csv">by_institution.csv</a>,
  <a href="{prefix}data/by_taxonomy.csv">by_taxonomy.csv</a>,
  <a href="{prefix}data/by_contributor.csv">by_contributor.csv</a>,
  <a href="{prefix}data/by_model.csv">by_model.csv</a>,
  <a href="{prefix}data/by_author_orcid.csv">by_author_orcid.csv</a>,
  <a href="{prefix}data/by_editor.csv">by_editor.csv</a>,
  <a href="{prefix}data/law_review_authors.csv">law_review_authors.csv</a>,
  <a href="{prefix}data/priority_queue.csv">priority_queue.csv</a>,
  <a href="{prefix}data/network_graph.json">network_graph.json</a>,
  <a href="{prefix}data/network_clusters.csv">network_clusters.csv</a>,
  <a href="{prefix}data/citation_exposure.json">citation_exposure.json</a>,
  <a href="{prefix}data/notifications.csv">notifications.csv</a>.
  Agent files: <a href="{prefix}join.txt">join.txt</a>, <a href="{prefix}llms.txt">llms.txt</a>.
</footer>
<script>
(function() {{
  document.addEventListener('click', function(ev) {{
    var btn = ev.target.closest('button[data-copy]');
    if (!btn) return;
    var text = btn.getAttribute('data-copy') || '';
    var orig = btn.textContent;
    function done() {{
      btn.textContent = 'Copied to clipboard';
      setTimeout(function() {{ btn.textContent = orig; }}, 1800);
    }}
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      navigator.clipboard.writeText(text).then(done, function() {{ window.prompt('Copy this prompt:', text); }});
    }} else {{
      window.prompt('Copy this prompt:', text);
    }}
  }});
}})();
</script>
</body>
</html>
"""


def _render_rollup_table(
    rows: list[dict[str, Any]],
    col1_header: str,
    id_header: str = "Identifier",
    audit_filter_param: str = "",
) -> str:
    if not rows:
        return "<p>No records meet the current display threshold yet. Full factual counts are exported in the companion CSV file.</p>"
    trs = []
    for r in rows:
        rate_pct = f"{100.0 * float(r['finding_rate']):.1f}%"
        ci_str = f"[{100.0 * float(r['wilson_ci95_low']):.1f}%, {100.0 * float(r['wilson_ci95_high']):.1f}%]"
        label_str = str(r["label"])
        if audit_filter_param:
            href = (
                f"../audits/index.html?{audit_filter_param}={urllib.parse.quote(str(r['key']).lower())}"
                f"&label={urllib.parse.quote(label_str)}"
            )
            name_cell = f'<a href="{href}">{html.escape(label_str)}</a>'
        else:
            name_cell = html.escape(label_str)
        t1 = int(r.get("tier1_findings") or 0)
        t23 = int(r.get("tier2_findings") or 0) + int(r.get("tier3_findings") or 0)
        dom_m = str(r.get("dominant_model") or "")
        dom_sh = float(r.get("dominant_model_share") or 0.0)
        dom_str = f"{dom_m} ({100.0 * dom_sh:.0f}%)" if dom_m else ""
        trs.append(
            f"<tr><td>{name_cell}</td><td><code>{html.escape(str(r['key']))}</code></td>"
            f"<td>{r['audited_papers']}</td><td>{r['confirmed_finding_papers']}</td>"
            f"<td>{t1}</td><td>{t23}</td>"
            f"<td>{r['clean_reproduced_papers']}</td><td>{rate_pct}</td><td>{ci_str}</td>"
            f"<td><code>{html.escape(dom_str)}</code></td>"
            f"<td>{html.escape(str(r.get('median_turnaround_days', '')))}</td></tr>"
        )
    return (
        f"<table><thead><tr><th>{html.escape(col1_header)}</th><th>{html.escape(id_header)}</th>"
        f"<th>Audited N</th><th>Findings</th><th>Tier 1</th><th>Tier 2/3</th><th>Clean</th><th>Finding rate</th><th>Wilson 95% CI</th>"
        f"<th>Dominant model</th><th>Median turnaround (d)</th></tr></thead><tbody>{''.join(trs)}</tbody></table>"
    )


def _network_canvas_js(
    *,
    canvas_id: str,
    inspector_id: str,
    prefix: str,
    compact: bool,
    data_script_id: str = "",
    data_fetch_url: str = "",
    controls_prefix: str = "",
) -> str:
    """Return self-contained vanilla JS for the HiDPI Canvas network map and node inspector."""
    cfg = json.dumps(
        {
            "canvasId": canvas_id,
            "inspectorId": inspector_id,
            "prefix": prefix,
            "compact": compact,
            "dataScriptId": data_script_id,
            "dataFetchUrl": data_fetch_url,
            "controlsPrefix": controls_prefix,
            "baseUrl": PAGES_BASE_URL,
        },
        ensure_ascii=False,
    )
    return (
        "<script>\n"
        "(function() {\n"
        f"  var CFG = {cfg};\n"
        r"""  var canvas = document.getElementById(CFG.canvasId);
  var inspector = document.getElementById(CFG.inspectorId);
  if (!canvas || !inspector) return;
  var ctx = canvas.getContext('2d');
  var defaultInspectorHtml = inspector.innerHTML;

  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function auditPromptFor(wid) {
    return 'Read ' + CFG.baseUrl + '/join.txt, run python tools/desk.py setup, check out paper '
      + wid + ' with python tools/desk.py checkout ' + wid
      + ', audit it, and submit a verified pull request.';
  }

  function boot(graph) {
    var nodes = (graph && graph.nodes) ? graph.nodes : [];
    var edges = (graph && graph.edges) ? graph.edges : [];
    var regions = (graph && graph.regions) ? graph.regions : [];
    var bgPoints = (graph && graph.bg_points) ? graph.bg_points : [];
    var nodeMap = {};
    var regionMap = {};
    var regionByTrack = {};
    var adj = {};
    var incEdges = {};
    var activeTrackCount = 0;
    for (var r0 = 0; r0 < regions.length; r0++) {
      regionMap[regions[r0].id] = regions[r0];
      regionByTrack[regions[r0].track_id] = regions[r0];
      if (regions[r0].status !== 'frontier') activeTrackCount++;
    }
    for (var i = 0; i < nodes.length; i++) {
      var n = nodes[i];
      n._x = typeof n.x === 'number' ? n.x : 0;
      n._y = typeof n.y === 'number' ? n.y : 0;
      nodeMap[n.id] = n;
      adj[n.id] = {};
      incEdges[n.id] = [];
    }
    // Precompute per-region institution priority ranks for clean macro semantic zoom
    var instByReg = {};
    var allInsts = [];
    for (var iRank = 0; iRank < nodes.length; iRank++) {
      var nr = nodes[iRank];
      if (nr.kind !== 'institution') continue;
      allInsts.push(nr);
      var rk = nr.primary_track || '_other';
      if (!instByReg[rk]) instByReg[rk] = [];
      instByReg[rk].push(nr);
    }
    function _cmpInstRank(a, b) {
      return (b.finding_count || 0) - (a.finding_count || 0)
        || (b.concentration_index || 0) - (a.concentration_index || 0)
        || (b.audited_count || 0) - (a.audited_count || 0)
        || (b.queued_count || 0) - (a.queued_count || 0)
        || String(a.label || '').localeCompare(String(b.label || ''));
    }
    allInsts.sort(_cmpInstRank);
    for (var gi = 0; gi < allInsts.length; gi++) {
      allInsts[gi]._globalInstRank = gi;
    }
    var macroHubLimit = CFG.compact ? 4 : 6;
    for (var rKey in instByReg) {
      var lst = instByReg[rKey];
      lst.sort(_cmpInstRank);
      for (var ri = 0; ri < lst.length; ri++) {
        lst[ri]._instRankInRegion = ri;
        lst[ri]._isMacroHub = (ri < macroHubLimit);
      }
    }
    for (var j = 0; j < edges.length; j++) {
      var e = edges[j];
      if (!nodeMap[e.source] || !nodeMap[e.target]) continue;
      adj[e.source][e.target] = e.relation;
      adj[e.target][e.source] = e.relation;
      incEdges[e.source].push(e);
      incEdges[e.target].push(e);
    }

    var baseResetZoom = CFG.compact ? 0.94 : 0.96;
    var state = {
      zoom: baseResetZoom,
      panX: 0,
      panY: 0,
      targetZoom: null,
      targetPanX: null,
      targetPanY: null,
      hoverId: null,
      hoverRegionId: null,
      selectedId: null,
      selectedRegionId: null,
      dragNodeId: null,
      panning: false,
      moved: false,
      downX: 0,
      downY: 0,
      lastX: 0,
      lastY: 0,
      viewMode: 'all',
      track: '',
      showQueued: true,
      search: '',
      visibleSet: {},
      interactiveSet: {}
    };

    var pfx = CFG.controlsPrefix || '';
    var viewSel = pfx ? document.getElementById(pfx + '-view') : null;
    var trackSel = pfx ? document.getElementById(pfx + '-track') : null;
    var queuedChk = pfx ? document.getElementById(pfx + '-queued') : null;
    var searchInp = pfx ? document.getElementById(pfx + '-search') : null;
    var countEl = pfx ? document.getElementById(pfx + '-count') : null;
    var zoomInBtn = document.getElementById(CFG.canvasId + '-zin');
    var zoomOutBtn = document.getElementById(CFG.canvasId + '-zout');
    var resetBtn = document.getElementById(CFG.canvasId + '-reset');
    var tooltipEl = document.getElementById(CFG.canvasId + '-tooltip');
    var lodHintEl = document.getElementById(CFG.canvasId + '-lod');
    var prefersReducedMotion = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
    var animStart = performance.now ? performance.now() : Date.now();
    var animPhase = 0;

    // Precompute deterministic subtle curve offsets and signal sparks for finding edges
    var edgeCurves = [];
    var sparks = [];
    for (var ei = 0; ei < edges.length; ei++) {
      var ed0 = edges[ei];
      var hCode = ((ei * 2654435761) >>> 0) % 1000;
      var sign = (hCode % 2 === 0) ? 1 : -1;
      edgeCurves.push(sign * (0.08 + (hCode % 9) * 0.01));
      var sn0 = nodeMap[ed0.source];
      if (sn0 && sn0.status === 'finding' && sparks.length < 44) {
        sparks.push({ edgeIdx: ei, offset: (hCode / 1000), speed: 0.12 + (hCode % 7) * 0.016 });
      }
    }

    function flyTo(wx, wy, z) {
      var sz = getSize();
      var tx = -wx * sz.w * 0.47 * z;
      var ty = -wy * sz.h * 0.45 * z;
      if (prefersReducedMotion) {
        state.zoom = z;
        state.panX = tx;
        state.panY = ty;
        state.targetZoom = null;
        draw();
      } else {
        state.targetZoom = z;
        state.targetPanX = tx;
        state.targetPanY = ty;
      }
    }

    function rebuildVisible() {
      var vis = {};
      var q = (state.search || '').toLowerCase().trim();
      for (var i = 0; i < nodes.length; i++) {
        var n = nodes[i];
        if (!state.showQueued && n.kind === 'article' && n.status === 'queued') continue;
        if (state.viewMode === 'centers') {
          if (n.kind === 'article' && n.status === 'clean') continue;
          if (n.kind !== 'article' && (n.finding_count || 0) === 0 && (n.concentration_index || 0) < 15) continue;
        } else if (state.viewMode === 'researchers') {
          if (n.kind === 'institution') continue;
        } else if (state.viewMode === 'institutions') {
          if (n.kind === 'researcher') continue;
        }
        if (state.track) {
          if (n.kind === 'article') {
            if (n.track !== state.track) continue;
          } else {
            var trks = n.tracks || [];
            if (trks.indexOf(state.track) === -1) continue;
          }
        }
        vis[n.id] = true;
      }
      // Keep only entities with at least one visible edge when filtering removes their neighbors
      if (state.track || !state.showQueued || state.viewMode !== 'all') {
        var connected = {};
        for (var j = 0; j < edges.length; j++) {
          var e = edges[j];
          if (vis[e.source] && vis[e.target]) {
            connected[e.source] = true;
            connected[e.target] = true;
          }
        }
        for (var k in vis) {
          if (!connected[k] && nodeMap[k] && nodeMap[k].kind !== 'article') {
            delete vis[k];
          }
        }
      }
      state.visibleSet = vis;
      if (countEl) {
        var vc = 0;
        for (var id in vis) if (vis[id]) vc++;
        countEl.textContent = vc + ' of ' + nodes.length + ' nodes';
      }
      if (q) {
        var best = null;
        for (var m = 0; m < nodes.length; m++) {
          var cand = nodes[m];
          if (!vis[cand.id]) continue;
          var hay = ((cand.label || '') + ' ' + (cand.work_id || '') + ' ' + (cand.identifier || '') + ' ' + (cand.journal || '')).toLowerCase();
          if (hay.indexOf(q) !== -1) {
            if (!best || (cand.concentration_index || 0) > (best.concentration_index || 0)) {
              best = cand;
            }
          }
        }
        if (best) {
          focusNode(best.id, false);
          return;
        }
      }
      draw();
    }

    function getSize() {
      var rect = canvas.getBoundingClientRect();
      return { w: Math.max(260, rect.width || 640), h: Math.max(240, rect.height || 440) };
    }

    function worldToScreen(wx, wy, w, h) {
      var scaleX = w * 0.47;
      var scaleY = h * 0.45;
      return {
        x: w * 0.5 + wx * scaleX * state.zoom + state.panX,
        y: h * 0.5 + wy * scaleY * state.zoom + state.panY
      };
    }

    function screenToWorld(sx, sy, w, h) {
      var scaleX = w * 0.47;
      var scaleY = h * 0.45;
      return {
        x: (sx - w * 0.5 - state.panX) / (scaleX * state.zoom),
        y: (sy - h * 0.5 - state.panY) / (scaleY * state.zoom)
      };
    }

    function nodeRadius(n) {
      var zBoost = Math.min(1.30, Math.max(0.84, Math.sqrt(state.zoom)));
      if (n.kind === 'article') {
        if (n.status === 'finding') return 4.2 * zBoost;
        if (n.status === 'clean') return 3.6 * zBoost;
        return 2.3 * zBoost;
      }
      var deg = (n.audited_count || 0) + (n.mapped_queued_count || 0);
      var zNode = Math.min(1.22, Math.max(0.88, Math.sqrt(state.zoom)));
      if (n.kind === 'institution') {
        return (4.6 + Math.min(3.4, Math.log(1 + deg) / Math.LN2 * 0.75)) * zNode;
      }
      return (3.5 + Math.min(2.6, Math.log(1 + deg) / Math.LN2 * 0.65)) * zNode;
    }

    function drawRoundedRect(x, y, r) {
      var s = r * 1.92;
      var cr = 3.0;
      var x0 = x - s * 0.5;
      var y0 = y - s * 0.5;
      ctx.beginPath();
      ctx.moveTo(x0 + cr, y0);
      ctx.lineTo(x0 + s - cr, y0);
      ctx.quadraticCurveTo(x0 + s, y0, x0 + s, y0 + cr);
      ctx.lineTo(x0 + s, y0 + s - cr);
      ctx.quadraticCurveTo(x0 + s, y0 + s, x0 + s - cr, y0 + s);
      ctx.lineTo(x0 + cr, y0 + s);
      ctx.quadraticCurveTo(x0, y0 + s, x0, y0 + s - cr);
      ctx.lineTo(x0, y0 + cr);
      ctx.quadraticCurveTo(x0, y0, x0 + cr, y0);
      ctx.closePath();
    }

    function drawPill(x, y, w, h, cr) {
      ctx.beginPath();
      ctx.moveTo(x + cr, y);
      ctx.lineTo(x + w - cr, y);
      ctx.quadraticCurveTo(x + w, y, x + w, y + cr);
      ctx.lineTo(x + w, y + h - cr);
      ctx.quadraticCurveTo(x + w, y + h, x + w - cr, y + h);
      ctx.lineTo(x + cr, y + h);
      ctx.quadraticCurveTo(x, y + h, x, y + h - cr);
      ctx.lineTo(x, y + cr);
      ctx.quadraticCurveTo(x, y, x + cr, y);
      ctx.closePath();
    }

    function drawDiamond(x, y, r) {
      var d = r * 1.2;
      ctx.beginPath();
      ctx.moveTo(x, y - d);
      ctx.lineTo(x + d, y);
      ctx.lineTo(x, y + d);
      ctx.lineTo(x - d, y);
      ctx.closePath();
    }

    function regionPalette(pol, isFrontier) {
      if (isFrontier) {
        return { rgb: '100, 116, 139', stroke: 'rgba(148, 163, 184, 0.20)', badgeBg: 'rgba(15, 23, 42, 0.80)', badgeBorder: 'rgba(148, 163, 184, 0.30)', badgeText: '#94a3b8', star: 'rgba(148, 163, 184, 0.14)' };
      }
      if (pol >= 0.30) {
        return { rgb: '239, 68, 68', stroke: 'rgba(248, 113, 113, 0.34)', badgeBg: 'rgba(153, 27, 27, 0.88)', badgeBorder: 'rgba(252, 165, 165, 0.72)', badgeText: '#fee2e2', star: 'rgba(252, 165, 165, 0.24)' };
      }
      if (pol > 0.05) {
        return { rgb: '245, 158, 11', stroke: 'rgba(251, 191, 36, 0.30)', badgeBg: 'rgba(146, 64, 14, 0.86)', badgeBorder: 'rgba(253, 230, 138, 0.65)', badgeText: '#fef3c7', star: 'rgba(253, 224, 71, 0.22)' };
      }
      if (pol <= -0.30) {
        return { rgb: '16, 185, 129', stroke: 'rgba(52, 211, 153, 0.34)', badgeBg: 'rgba(6, 95, 70, 0.88)', badgeBorder: 'rgba(110, 231, 183, 0.72)', badgeText: '#d1fae5', star: 'rgba(110, 231, 183, 0.24)' };
      }
      return { rgb: '96, 165, 250', stroke: 'rgba(148, 184, 230, 0.24)', badgeBg: 'rgba(15, 29, 54, 0.88)', badgeBorder: 'rgba(148, 163, 184, 0.45)', badgeText: '#cbd5e1', star: 'rgba(148, 184, 230, 0.22)' };
    }

    function draw() {
      var sz = getSize();
      var dpr = Math.min(2, window.devicePixelRatio || 1);
      var cw = Math.round(sz.w * dpr);
      var ch = Math.round(sz.h * dpr);
      if (canvas.width !== cw || canvas.height !== ch) {
        canvas.width = cw;
        canvas.height = ch;
      }
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, sz.w, sz.h);

      // Layer 0: Deep midnight latent-space observatory backdrop
      var bg = ctx.createRadialGradient(sz.w * 0.48, sz.h * 0.46, 20, sz.w * 0.5, sz.h * 0.5, Math.max(sz.w, sz.h) * 0.80);
      bg.addColorStop(0, '#0f1d35');
      bg.addColorStop(0.60, '#091224');
      bg.addColorStop(1, '#050a15');
      ctx.fillStyle = bg;
      ctx.fillRect(0, 0, sz.w, sz.h);

      // Subtle latent-coordinate grid lines
      ctx.strokeStyle = 'rgba(148, 184, 230, 0.045)';
      ctx.lineWidth = 1;
      var gStep = 56;
      var ox = (state.panX % gStep + gStep) % gStep;
      var oy = (state.panY % gStep + gStep) % gStep;
      for (var gx = ox; gx < sz.w; gx += gStep) {
        ctx.beginPath(); ctx.moveTo(gx, 0); ctx.lineTo(gx, sz.h); ctx.stroke();
      }
      for (var gy = oy; gy < sz.h; gy += gStep) {
        ctx.beginPath(); ctx.moveTo(0, gy); ctx.lineTo(sz.w, gy); ctx.stroke();
      }

      var activeId = state.hoverId || state.selectedId;
      var activeNb = activeId ? (adj[activeId] || {}) : null;
      var activeRegId = state.selectedRegionId || state.hoverRegionId;
      var isMacro = !activeId && state.zoom < 1.55;
      var isMeso = !activeId && state.zoom >= 1.55 && state.zoom < 2.20;
      var isMicro = !!activeId || state.zoom >= 2.20;
      if (lodHintEl) {
        if (activeId && nodeMap[activeId]) {
          lodHintEl.textContent = 'Focused · ' + (nodeMap[activeId].short_label || nodeMap[activeId].label);
        } else if (isMacro) {
          lodHintEl.textContent = 'Subjects & top hubs · click a subject or scroll to zoom';
        } else if (isMeso) {
          lodHintEl.textContent = 'Institutions & discrepancies · zoom further for researchers';
        } else {
          lodHintEl.textContent = 'Researchers & audited papers view';
        }
      }
      var breathe = prefersReducedMotion ? 0 : Math.sin(animPhase * 1.35);

      // Layer 1: Subject continents (organic topographic latent density contours + catalog starfield)
      var scaleX = sz.w * 0.47 * state.zoom;
      var scaleY = sz.h * 0.45 * state.zoom;
      for (var rIdx = 0; rIdx < regions.length; rIdx++) {
        var reg = regions[rIdx];
        if (state.track && reg.track_id !== state.track) continue;
        var rc = worldToScreen(reg.cx, reg.cy, sz.w, sz.h);
        var erx = reg.rx * scaleX;
        var ery = reg.ry * scaleY;
        var pal = regionPalette(reg.heat_polarity || 0, reg.status === 'frontier');
        var isRegFocus = (activeRegId === reg.id);
        var regDim = (activeRegId && !isRegFocus && !activeId) ? 0.35 : (reg.status === 'frontier' ? 0.68 : 1.0);
        var pulse = (reg.heat_polarity > 0.25 && !activeId) ? (1.0 + breathe * 0.025) : 1.0;

        // Soft outer thermal elevation nebula
        ctx.save();
        ctx.translate(rc.x, rc.y);
        ctx.scale(erx * 1.15 * pulse, ery * 1.15 * pulse);
        var rGrad = ctx.createRadialGradient(0, 0, 0.08, 0, 0, 1.0);
        var baseA = (0.13 + Math.abs(reg.heat_polarity || 0) * 0.13) * regDim * (isRegFocus ? 1.25 : 1.0);
        rGrad.addColorStop(0, 'rgba(' + pal.rgb + ', ' + baseA.toFixed(3) + ')');
        rGrad.addColorStop(0.55, 'rgba(' + pal.rgb + ', ' + (baseA * 0.40).toFixed(3) + ')');
        rGrad.addColorStop(1, 'rgba(' + pal.rgb + ', 0)');
        ctx.fillStyle = rGrad;
        ctx.beginPath();
        ctx.arc(0, 0, 1.0, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();

        // Two crisp concentric topographic contour rings
        ctx.save();
        ctx.globalAlpha = regDim * (isRegFocus ? 0.96 : 0.68);
        ctx.strokeStyle = pal.stroke;
        ctx.lineWidth = isRegFocus ? 1.45 : 0.95;
        ctx.setLineDash([4, 4]);
        ctx.beginPath();
        ctx.ellipse(rc.x, rc.y, erx * 0.96, ery * 0.96, 0, 0, Math.PI * 2);
        ctx.stroke();

        ctx.setLineDash([]);
        ctx.globalAlpha = regDim * 0.30;
        ctx.lineWidth = 0.75;
        ctx.beginPath();
        ctx.ellipse(rc.x, rc.y, erx * 0.62, ery * 0.62, 0, 0, Math.PI * 2);
        ctx.stroke();
        ctx.restore();
      }

      // Subtle background catalog starfield showing the academic corpus without visual noise
      var bgStep = (isMacro && CFG.compact) ? 2 : 1;
      for (var bp = 0; bp < bgPoints.length; bp += bgStep) {
        var pt0 = bgPoints[bp];
        var bReg = regions[pt0[2]];
        if (!bReg || (state.track && bReg.track_id !== state.track)) continue;
        var sp0 = worldToScreen(pt0[0], pt0[1], sz.w, sz.h);
        if (sp0.x < -4 || sp0.x > sz.w + 4 || sp0.y < -4 || sp0.y > sz.h + 4) continue;
        var bPal = regionPalette(bReg.heat_polarity || 0, bReg.status === 'frontier');
        ctx.fillStyle = bPal.star;
        ctx.beginPath();
        ctx.arc(sp0.x, sp0.y, 0.95, 0, Math.PI * 2);
        ctx.fill();
      }

      var screenPos = {};
      var inViewPos = {};
      for (var i = 0; i < nodes.length; i++) {
        var nd = nodes[i];
        if (!state.visibleSet[nd.id]) continue;
        var wp = worldToScreen(nd._x, nd._y, sz.w, sz.h);
        screenPos[nd.id] = wp;
        if (wp.x >= -64 && wp.x <= sz.w + 64 && wp.y >= -64 && wp.y <= sz.h + 64) {
          inViewPos[nd.id] = wp;
        }
      }

      // Layer 2: Nested Institution enclosures inside Subjects + restrained discrepancy heat cores
      for (var h = 0; h < nodes.length; h++) {
        var hn = nodes[h];
        if (!state.visibleSet[hn.id] || hn.kind !== 'institution') continue;
        var hp = inViewPos[hn.id];
        if (!hp) continue;
        var locR = (hn.local_r || 0.042) * Math.min(scaleX, scaleY);
        var dimH = activeId && activeId !== hn.id && !activeNb[hn.id];

        // Dashed institutional neighborhood ring appears at meso/micro zoom only (eliminates macro clutter)
        var showRing = false;
        if (activeId) {
          showRing = (hn.id === activeId || !!activeNb[hn.id]) && locR >= 10;
        } else if (isMeso) {
          showRing = locR >= 12 && ((hn._instRankInRegion || 0) < 8 || (hn.finding_count || 0) >= 1);
        } else if (isMicro) {
          showRing = locR >= 14;
        }
        if (showRing) {
          ctx.save();
          ctx.globalAlpha = dimH ? 0.05 : Math.min(0.55, 0.20 + Math.max(0, state.zoom - 1.2) * 0.22);
          ctx.beginPath();
          ctx.arc(hp.x, hp.y, locR, 0, Math.PI * 2);
          if ((hn.finding_count || 0) >= 1 && (hn.clean_count || 0) === 0) {
            ctx.fillStyle = 'rgba(220, 38, 38, 0.07)';
            ctx.strokeStyle = 'rgba(248, 113, 113, 0.30)';
          } else if ((hn.finding_count || 0) >= 1 && (hn.clean_count || 0) >= 1) {
            ctx.fillStyle = 'rgba(217, 119, 6, 0.06)';
            ctx.strokeStyle = 'rgba(251, 191, 36, 0.26)';
          } else if ((hn.clean_count || 0) >= 1) {
            ctx.fillStyle = 'rgba(16, 185, 129, 0.06)';
            ctx.strokeStyle = 'rgba(52, 211, 153, 0.26)';
          } else {
            ctx.fillStyle = 'rgba(59, 130, 246, 0.05)';
            ctx.strokeStyle = 'rgba(148, 184, 230, 0.18)';
          }
          ctx.fill();
          ctx.setLineDash([2, 3]);
          ctx.lineWidth = 0.85;
          ctx.stroke();
          ctx.restore();
        }

        // Restrained crimson thermal glow on top discrepancy hubs only
        var conc = hn.concentration_index || 0;
        var allowGlow = activeId ? (hn.id === activeId || !!activeNb[hn.id]) : (isMacro ? ((hn._instRankInRegion || 0) < 2) : ((hn._instRankInRegion || 0) < 4));
        if (allowGlow && (hn.finding_count || 0) >= 1 && conc >= 40) {
          var hRad = (isMacro ? (14 + conc * 0.28) : (18 + conc * 0.40)) * Math.sqrt(Math.max(0.75, state.zoom)) * (1.0 + breathe * 0.03);
          var alpha = dimH ? 0.02 : ((isMacro ? 0.10 : 0.13) + Math.min(0.11, (conc - 40) / 320));
          var grad = ctx.createRadialGradient(hp.x, hp.y, 2, hp.x, hp.y, hRad);
          grad.addColorStop(0, 'rgba(239, 68, 68, ' + alpha.toFixed(3) + ')');
          grad.addColorStop(0.55, 'rgba(220, 38, 38, ' + (alpha * 0.36).toFixed(3) + ')');
          grad.addColorStop(1, 'rgba(153, 27, 27, 0)');
          ctx.fillStyle = grad;
          ctx.beginPath();
          ctx.arc(hp.x, hp.y, hRad, 0, Math.PI * 2);
          ctx.fill();
        }
      }

      // Layer 3: LOD-gated Curved Bezier edges (0 clutter edges at macro zoom)
      var curveControls = {};
      if (activeId) {
        var inc = incEdges[activeId] || [];
        for (var eInc = 0; eInc < inc.length; eInc++) {
          var edF = inc[eInc];
          if (!state.visibleSet[edF.source] || !state.visibleSet[edF.target]) continue;
          var pf1 = screenPos[edF.source];
          var pf2 = screenPos[edF.target];
          if (!pf1 || !pf2) continue;
          var dxf = pf2.x - pf1.x;
          var dyf = pf2.y - pf1.y;
          var cxf = (pf1.x + pf2.x) * 0.5 - dyf * 0.09;
          var cyf = (pf1.y + pf2.y) * 0.5 + dxf * 0.09;
          var srcNF = nodeMap[edF.source];
          ctx.save();
          if (edF.relation === 'edited_by') ctx.setLineDash([5, 3]);
          else if (edF.relation === 'affiliated_with') ctx.setLineDash([2, 3]);
          else ctx.setLineDash([]);
          ctx.strokeStyle = srcNF && srcNF.status === 'finding'
            ? 'rgba(248, 113, 113, 0.90)'
            : (srcNF && srcNF.status === 'clean' ? 'rgba(52, 211, 153, 0.88)' : 'rgba(251, 191, 36, 0.82)');
          ctx.lineWidth = 1.75;
          ctx.beginPath();
          ctx.moveTo(pf1.x, pf1.y);
          ctx.quadraticCurveTo(cxf, cyf, pf2.x, pf2.y);
          ctx.stroke();
          ctx.restore();
        }
      } else if (!isMacro) {
        var maxEdgesToDraw = isMeso ? 180 : 520;
        var drawnEdges = 0;
        for (var eIdx = 0; eIdx < edges.length && drawnEdges < maxEdgesToDraw; eIdx++) {
          var ed = edges[eIdx];
          if (!state.visibleSet[ed.source] || !state.visibleSet[ed.target]) continue;
          var p1 = inViewPos[ed.source];
          var p2 = inViewPos[ed.target];
          if (!p1 || !p2) continue;
          var srcN = nodeMap[ed.source];
          var dstN = nodeMap[ed.target];
          var isFindingEdge = (srcN && srcN.status === 'finding') || (dstN && (dstN.finding_count || 0) >= 1);
          if (isMeso && !isFindingEdge) continue;
          var dx = p2.x - p1.x;
          var dy = p2.y - p1.y;
          var distPx = Math.hypot(dx, dy);
          if (distPx > sz.w * 0.55) continue;
          var curv = edgeCurves[eIdx] || 0.08;
          var cpx = (p1.x + p2.x) * 0.5 - dy * curv;
          var cpy = (p1.y + p2.y) * 0.5 + dx * curv;
          curveControls[eIdx] = { x: cpx, y: cpy };
          drawnEdges++;

          ctx.save();
          if (ed.relation === 'edited_by') ctx.setLineDash([5, 3]);
          else if (ed.relation === 'affiliated_with') ctx.setLineDash([2, 3]);
          else ctx.setLineDash([]);
          ctx.globalAlpha = isMeso ? 0.55 : 0.82;
          ctx.strokeStyle = srcN && srcN.status === 'finding'
            ? 'rgba(248, 113, 113, 0.24)'
            : (srcN && srcN.status === 'clean' ? 'rgba(52, 211, 153, 0.20)' : 'rgba(148, 184, 230, 0.11)');
          ctx.lineWidth = srcN && srcN.status === 'finding' ? 0.95 : 0.72;
          ctx.beginPath();
          ctx.moveTo(p1.x, p1.y);
          ctx.quadraticCurveTo(cpx, cpy, p2.x, p2.y);
          ctx.stroke();
          ctx.restore();
        }
      }

      // Layer 3b: Subtle signal sparks along visible finding edges at micro zoom
      if (!prefersReducedMotion && !activeId && isMicro) {
        for (var sp = 0; sp < sparks.length; sp++) {
          var sObj = sparks[sp];
          var sed = edges[sObj.edgeIdx];
          if (!sed || !curveControls[sObj.edgeIdx]) continue;
          var sp1 = inViewPos[sed.source];
          var sp2 = inViewPos[sed.target];
          if (!sp1 || !sp2) continue;
          var scp = curveControls[sObj.edgeIdx];
          var t = (sObj.offset + animPhase * sObj.speed) % 1.0;
          var omt = 1.0 - t;
          var sx = omt * omt * sp1.x + 2 * omt * t * scp.x + t * t * sp2.x;
          var sy = omt * omt * sp1.y + 2 * omt * t * scp.y + t * t * sp2.y;
          var sGrad = ctx.createRadialGradient(sx, sy, 0.2, sx, sy, 3.2);
          sGrad.addColorStop(0, 'rgba(254, 202, 202, 0.82)');
          sGrad.addColorStop(0.5, 'rgba(239, 68, 68, 0.35)');
          sGrad.addColorStop(1, 'rgba(239, 68, 68, 0)');
          ctx.fillStyle = sGrad;
          ctx.beginPath();
          ctx.arc(sx, sy, 3.2, 0, Math.PI * 2);
          ctx.fill();
        }
      }

      // Layer 3: LOD jewel nodes & ambient constellation dust
      var labelQueue = [];
      var interactiveSet = {};
      for (var nIdx = 0; nIdx < nodes.length; nIdx++) {
        var n = nodes[nIdx];
        if (!state.visibleSet[n.id]) continue;
        var p = inViewPos[n.id];
        if (!p) continue;
        var r = nodeRadius(n);
        var isSelf = (n.id === state.selectedId || n.id === state.hoverId);
        var isNb = activeId && (n.id === activeId || !!activeNb[n.id]);

        // Dim non-neighbor nodes cleanly when focused on an ego-network
        if (activeId && !isNb) {
          ctx.save();
          ctx.globalAlpha = 0.10;
          ctx.fillStyle = '#64748b';
          ctx.beginPath();
          ctx.arc(p.x, p.y, 1.35, 0, Math.PI * 2);
          ctx.fill();
          ctx.restore();
          continue;
        }

        // In Macro zoom, distill dense crowds into ambient constellation points + prominent hubs & findings
        if (isMacro && !isSelf) {
          if (n.kind === 'researcher') {
            ctx.fillStyle = (n.finding_count || 0) >= 1
              ? 'rgba(253, 164, 175, 0.28)'
              : ((n.clean_count || 0) >= 1 ? 'rgba(110, 231, 183, 0.24)' : 'rgba(125, 211, 252, 0.20)');
            ctx.beginPath();
            ctx.arc(p.x, p.y, 1.05, 0, Math.PI * 2);
            ctx.fill();
            continue;
          }
          if (n.kind === 'article' && n.status === 'queued') {
            ctx.fillStyle = 'rgba(251, 191, 36, 0.16)';
            ctx.beginPath();
            ctx.arc(p.x, p.y, 0.95, 0, Math.PI * 2);
            ctx.fill();
            continue;
          }
          if (n.kind === 'article') {
            interactiveSet[n.id] = true;
            ctx.fillStyle = n.status === 'finding' ? 'rgba(239, 68, 68, 0.88)' : (n.status==='review'||n.status==='inconclusive') ? '#e2ae58' : 'rgba(16, 185, 129, 0.78)';
            ctx.beginPath();
            ctx.arc(p.x, p.y, n.status === 'finding' ? 2.0 : 1.55, 0, Math.PI * 2);
            ctx.fill();
            continue;
          }
          if (n.kind === 'institution' && !n._isMacroHub) {
            ctx.fillStyle = (n.finding_count || 0) >= 1
              ? 'rgba(248, 113, 113, 0.34)'
              : ((n.clean_count || 0) >= 1 ? 'rgba(52, 211, 153, 0.28)' : 'rgba(96, 165, 250, 0.24)');
            ctx.fillRect(p.x - 1.35, p.y - 1.35, 2.7, 2.7);
            continue;
          }
        } else if (isMeso && !isSelf) {
          if (n.kind === 'researcher' && state.zoom < 1.90) {
            ctx.fillStyle = (n.finding_count || 0) >= 1
              ? 'rgba(253, 164, 175, 0.48)'
              : ((n.clean_count || 0) >= 1 ? 'rgba(110, 231, 183, 0.42)' : 'rgba(125, 211, 252, 0.36)');
            ctx.beginPath();
            ctx.arc(p.x, p.y, 1.55, 0, Math.PI * 2);
            ctx.fill();
            continue;
          }
          if (n.kind === 'article' && n.status === 'queued') {
            ctx.fillStyle = 'rgba(251, 191, 36, 0.38)';
            ctx.beginPath();
            ctx.arc(p.x, p.y, 1.55, 0, Math.PI * 2);
            ctx.fill();
            continue;
          }
        }

        interactiveSet[n.id] = true;
        var drawR = (isMacro && n.kind === 'institution') ? (r * 0.86) : r;

        ctx.save();
        if (n.kind === 'article') {
          if (n.status === 'finding') {
            var arF = isMeso ? drawR * 0.72 : drawR;
            if (!isMeso || isSelf) {
              var fb = ctx.createRadialGradient(p.x, p.y, arF * 0.2, p.x, p.y, arF * 2.0);
              fb.addColorStop(0, 'rgba(239, 68, 68, 0.45)');
              fb.addColorStop(1, 'rgba(239, 68, 68, 0)');
              ctx.fillStyle = fb;
              ctx.beginPath(); ctx.arc(p.x, p.y, arF * 2.0, 0, Math.PI * 2); ctx.fill();
            }
            ctx.beginPath(); ctx.arc(p.x, p.y, arF, 0, Math.PI * 2);
            ctx.fillStyle = '#dc2626'; ctx.fill();
            ctx.lineWidth = isSelf ? 2.2 : 1.05;
            ctx.strokeStyle = isSelf ? '#ffffff' : '#fca5a5'; ctx.stroke();
          } else if (n.status === 'clean') {
            var arC = isMeso ? drawR * 0.70 : drawR;
            ctx.beginPath(); ctx.arc(p.x, p.y, arC, 0, Math.PI * 2);
            ctx.fillStyle = '#059669'; ctx.fill();
            ctx.lineWidth = isSelf ? 2.2 : 1.0;
            ctx.strokeStyle = isSelf ? '#ffffff' : '#6ee7b7'; ctx.stroke();
          } else {
            ctx.beginPath(); ctx.arc(p.x, p.y, drawR, 0, Math.PI * 2);
            ctx.fillStyle = isSelf ? '#fde68a' : 'rgba(251, 191, 36, 0.85)';
            ctx.fill();
            ctx.lineWidth = isSelf ? 2.0 : 0.9;
            ctx.strokeStyle = isSelf ? '#ffffff' : 'rgba(254, 243, 199, 0.50)';
            ctx.stroke();
          }
        } else if (n.kind === 'researcher') {
          drawDiamond(p.x, p.y, drawR);
          if ((n.finding_count || 0) >= 1) {
            ctx.fillStyle = (n.clean_count || 0) >= 1 ? 'rgba(245, 158, 11, 0.36)' : 'rgba(244, 63, 94, 0.32)';
            ctx.strokeStyle = isSelf ? '#ffffff' : ((n.clean_count || 0) >= 1 ? '#fbbf24' : '#fda4af');
          } else if ((n.clean_count || 0) >= 1) {
            ctx.fillStyle = 'rgba(16, 185, 129, 0.30)';
            ctx.strokeStyle = isSelf ? '#ffffff' : '#6ee7b7';
          } else {
            ctx.fillStyle = 'rgba(56, 189, 248, 0.24)';
            ctx.strokeStyle = isSelf ? '#ffffff' : '#7dd3fc';
          }
          ctx.fill();
          ctx.lineWidth = isSelf ? 2.2 : 1.3;
          ctx.stroke();
        } else {
          if ((n.concentration_index || 0) >= 48 && !isMacro) {
            ctx.beginPath();
            ctx.arc(p.x, p.y, drawR * 1.55, 0, Math.PI * 2);
            ctx.strokeStyle = 'rgba(248, 113, 113, 0.30)';
            ctx.lineWidth = 1.0;
            ctx.stroke();
          }
          drawRoundedRect(p.x, p.y, drawR);
          if ((n.finding_count || 0) >= 1 && (n.clean_count || 0) === 0) {
            ctx.fillStyle = 'rgba(185, 28, 28, 0.45)';
            ctx.strokeStyle = isSelf ? '#ffffff' : '#f87171';
          } else if ((n.finding_count || 0) >= 1 && (n.clean_count || 0) >= 1) {
            ctx.fillStyle = 'rgba(180, 83, 9, 0.45)';
            ctx.strokeStyle = isSelf ? '#ffffff' : '#fbbf24';
          } else if ((n.clean_count || 0) >= 1) {
            ctx.fillStyle = 'rgba(6, 95, 70, 0.45)';
            ctx.strokeStyle = isSelf ? '#ffffff' : '#34d399';
          } else {
            ctx.fillStyle = 'rgba(30, 58, 138, 0.45)';
            ctx.strokeStyle = isSelf ? '#ffffff' : '#60a5fa';
          }
          ctx.fill();
          ctx.lineWidth = isSelf ? 2.2 : 1.4;
          ctx.stroke();
        }
        ctx.restore();

        var showLbl = false;
        if (isSelf) {
          showLbl = true;
        } else if (activeId && isNb) {
          showLbl = true;
        } else if (isMacro) {
          if (
            n.kind === 'institution'
            && n._isMacroHub
            && (n.finding_count || 0) >= 1
            && ((n._instRankInRegion || 0) === 0 || (n.concentration_index || 0) >= 48)
          ) {
            showLbl = true;
          }
        } else if (isMeso) {
          if (n.kind === 'institution' && ((n._instRankInRegion || 0) < 4 || (n.finding_count || 0) >= 1)) {
            showLbl = true;
          }
        } else {
          if (n.kind === 'institution') {
            showLbl = true;
          } else if (n.kind === 'researcher' && ((n.finding_count || 0) >= 1 || state.zoom >= 2.5)) {
            showLbl = true;
          } else if (state.zoom >= 2.75 && n.kind === 'article' && n.status !== 'queued') {
            showLbl = true;
          }
        }
        if (showLbl) {
          labelQueue.push({
            n: n,
            p: p,
            r: drawR,
            prio: isSelf ? 999 : ((n.kind === 'institution' ? 25 : 0) + (n.finding_count || 0) * 12 + (n.concentration_index || 0)),
          });
        }
      }
      state.interactiveSet = interactiveSet;

      // Layer 4: Subject Continent Headers (overlap-resolved cartographic anchors)
      var placedBoxes = [];
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.font = '9.5px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace';
      for (var sr = 0; sr < regions.length; sr++) {
        var sreg = regions[sr];
        if (state.track && sreg.track_id !== state.track) continue;
        var spc = worldToScreen(sreg.cx, sreg.cy, sz.w, sz.h);
        if (spc.x < -90 || spc.x > sz.w + 90 || spc.y < -60 || spc.y > sz.h + 60) continue;
        var sry = sreg.ry * scaleY;
        var sPal = regionPalette(sreg.heat_polarity || 0, sreg.status === 'frontier');
        var statTag = sreg.status === 'frontier'
          ? 'OPEN'
          : (sreg.audited_count > 0
              ? (sreg.finding_count + 'F/' + sreg.clean_count + 'C')
              : (sreg.catalog_total.toLocaleString() + ' queued'));
        var headerTxt = sreg.short_label + ' · ' + statTag;
        var htw = ctx.measureText(headerTxt).width;
        var hpw = htw + 12;
        var hph = 17;
        var hpx = Math.max(6, Math.min(sz.w - hpw - 6, spc.x - hpw * 0.5));
        var hpy = Math.max(36, Math.min(sz.h - hph - 38, spc.y - sry * 0.84 - 6));
        for (var hb = 0; hb < placedBoxes.length; hb++) {
          var prevH = placedBoxes[hb];
          if (hpx < prevH.x2 + 4 && hpx + hpw > prevH.x1 - 4 && hpy < prevH.y2 + 3 && hpy + hph > prevH.y1 - 3) {
            hpy = Math.min(sz.h - hph - 38, prevH.y2 + 4);
          }
        }
        var isRHi = (activeRegId === sreg.id);
        drawPill(hpx, hpy, hpw, hph, 8);
        ctx.fillStyle = isRHi ? sPal.badgeBg : 'rgba(7, 13, 25, 0.84)';
        ctx.fill();
        ctx.lineWidth = isRHi ? 1.4 : 0.9;
        ctx.strokeStyle = sPal.badgeBorder;
        ctx.stroke();
        ctx.fillStyle = sPal.badgeText;
        ctx.fillText(headerTxt, hpx + hpw * 0.5, hpy + hph * 0.5 + 0.5);
        placedBoxes.push({ x1: hpx, y1: hpy, x2: hpx + hpw, y2: hpy + hph });
      }

      // Layer 5: Strict LOD-capped Institution / Researcher / Article callout pills
      labelQueue.sort(function(a, b) { return b.prio - a.prio; });
      ctx.font = '10px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      var maxNodeLabels = isMacro ? (CFG.compact ? 5 : 8) : (isMeso ? 12 : 14);
      var padCollX = isMacro ? 10 : 6;
      var padCollY = isMacro ? 6 : 4;
      var toDraw = [];
      for (var l = 0; l < labelQueue.length && toDraw.length < maxNodeLabels; l++) {
        var it = labelQueue[l];
        var txt = it.n.short_label || it.n.label || it.n.id;
        var tw = ctx.measureText(txt).width;
        var padX = 6;
        var ph = 16;
        var pw = tw + padX * 2;
        var px = it.p.x - pw * 0.5;
        var py = it.p.y + it.r + 4;
        var isFocus = (it.n.id === state.selectedId || it.n.id === state.hoverId);
        if (!isFocus && (px < 6 || px + pw > sz.w - 6 || py < 36 || py + ph > sz.h - 40)) continue;
        if (!isFocus) {
          var collides = false;
          for (var b = 0; b < placedBoxes.length; b++) {
            var pb = placedBoxes[b];
            if (px < pb.x2 + padCollX && px + pw > pb.x1 - padCollX && py < pb.y2 + padCollY && py + ph > pb.y1 - padCollY) {
              collides = true;
              break;
            }
          }
          if (collides) continue;
        }
        placedBoxes.push({ x1: px, y1: py, x2: px + pw, y2: py + ph });
        toDraw.push({ it: it, txt: txt, px: px, py: py, pw: pw, ph: ph, isFocus: isFocus });
      }
      for (var d = toDraw.length - 1; d >= 0; d--) {
        var item = toDraw[d];
        drawPill(item.px, item.py, item.pw, item.ph, 4);
        ctx.fillStyle = item.isFocus ? 'rgba(15, 23, 42, 0.96)' : 'rgba(7, 13, 25, 0.84)';
        ctx.fill();
        ctx.lineWidth = 1;
        ctx.strokeStyle = item.isFocus ? 'rgba(248, 113, 113, 0.88)' : 'rgba(148, 163, 184, 0.26)';
        ctx.stroke();
        ctx.fillStyle = item.isFocus ? '#ffffff' : '#e2e8f0';
        ctx.fillText(item.txt, item.it.p.x, item.py + item.ph * 0.5 + 0.5);
      }
    }

    function hitTestRegion(mx, my) {
      var sz = getSize();
      var scaleX = sz.w * 0.47 * state.zoom;
      var scaleY = sz.h * 0.45 * state.zoom;
      var bestReg = null;
      var bestScore = 1e9;
      for (var r = 0; r < regions.length; r++) {
        var reg = regions[r];
        if (state.track && reg.track_id !== state.track) continue;
        var rc = worldToScreen(reg.cx, reg.cy, sz.w, sz.h);
        var ex = (mx - rc.x) / Math.max(24, reg.rx * scaleX);
        var ey = (my - rc.y) / Math.max(24, reg.ry * scaleY);
        var d2 = ex * ex + ey * ey;
        if (d2 <= 1.05 && d2 < bestScore) {
          bestScore = d2;
          bestReg = reg.id;
        }
      }
      return bestReg;
    }

    function updateTooltip(nid, regId, mx, my) {
      if (!tooltipEl) return;
      var n = nid ? nodeMap[nid] : null;
      if (n) {
        var sub = '';
        var regObj = regionByTrack[n.primary_track || n.track || ''];
        var subPrefix = regObj ? (regObj.label + ' · ') : '';
        if (n.kind === 'article') {
          sub = subPrefix + (n.status === 'finding'
            ? ('Confirmed discrepancy · ' + (n.journal || n.track))
            : (n.status === 'clean' ? ('Selected checks passed · ' + (n.journal || n.track)) : n.status === 'inconclusive' ? 'Inconclusive' : n.status === 'review' ? 'Review required' : ('Queued lead · priority ' + n.priority_score)));
        } else if (n.kind === 'researcher') {
          sub = (n.primary_institution_label ? (n.primary_institution_label + ' · ') : subPrefix)
            + (n.finding_count || 0) + 'F / ' + (n.clean_count || 0) + 'C · ' + (n.queued_count || 0) + ' queued';
        } else {
          sub = subPrefix + (n.finding_count || 0) + 'F / ' + (n.clean_count || 0) + 'C · ' + (n.queued_count || 0) + ' queued';
        }
        tooltipEl.innerHTML = '<div class="net-tooltip-title">' + esc(n.label) + '</div><div class="net-tooltip-sub">' + esc(sub) + '</div>';
      } else if (regId && regionMap[regId]) {
        var rg = regionMap[regId];
        var rSub = rg.status === 'frontier'
          ? 'Open expansion frontier · click to add papers in this field'
          : (rg.audited_count > 0
              ? (rg.finding_count + ' confirmed discrepancies, ' + rg.clean_count + ' clean controls · ' + rg.institution_count + ' institutions')
              : (rg.catalog_total.toLocaleString() + ' open papers queued · click to inspect'));
        tooltipEl.innerHTML = '<div class="net-tooltip-title">' + esc(rg.label) + '</div><div class="net-tooltip-sub">' + esc(rSub) + '</div>';
      } else {
        tooltipEl.style.display = 'none';
        return;
      }
      tooltipEl.style.display = 'block';
      var sz = getSize();
      var tw = tooltipEl.offsetWidth || 220;
      var th = tooltipEl.offsetHeight || 48;
      var left = Math.min(sz.w - tw - 10, Math.max(10, mx + 14));
      var top = (my - th - 12 > 10) ? (my - th - 12) : Math.min(sz.h - th - 10, my + 16);
      tooltipEl.style.left = left + 'px';
      tooltipEl.style.top = top + 'px';
    }

    function renderRegionInspector(regId) {
      var rg = regionMap[regId];
      if (!rg) {
        inspector.innerHTML = defaultInspectorHtml;
        bindInspectorFocusButtons();
        return;
      }
      var insts = [];
      for (var i = 0; i < nodes.length; i++) {
        var nd = nodes[i];
        if (nd.kind === 'institution' && nd.primary_track === rg.track_id) insts.push(nd);
      }
      insts.sort(function(a, b) {
        return (b.concentration_index || 0) - (a.concentration_index || 0) || (b.finding_count || 0) - (a.finding_count || 0);
      });
      var isFrontier = rg.status === 'frontier';
      var eyCls = rg.heat_polarity > 0.15 ? 'is-finding' : (rg.heat_polarity < -0.15 ? 'is-clean' : '');
      var html = '<div>';
      html += '<div class="net-ins-eyebrow ' + eyCls + '">' + (isFrontier ? 'Open expansion frontier' : 'Active audit track') + '</div>';
      html += '<h3 class="net-ins-title">' + esc(rg.label) + '</h3>';
      html += '<table class="net-stats-list"><tbody>';
      html += '<tr><td>Verified audits</td><td class="num">' + esc(rg.audited_count) + '</td></tr>';
      html += '<tr><td>Confirmed discrepancies</td><td class="num">' + esc(rg.finding_count) + '</td></tr>';
      html += '<tr><td>Selected checks passed</td><td class="num">' + esc(rg.clean_count) + '</td></tr>';
      html += '<tr><td>Cataloged papers</td><td class="num">' + esc(rg.catalog_total.toLocaleString()) + '</td></tr>';
      html += '<tr><td>Institutions / researchers</td><td class="num">' + esc(rg.institution_count) + ' / ' + esc(rg.researcher_count) + '</td></tr>';
      html += '</tbody></table>';
      if (insts.length) {
        html += '<div class="net-list-head">Institutions in this subject (' + insts.length + ')</div><div class="net-chip-list">';
        var lim = CFG.compact ? 8 : 14;
        for (var k = 0; k < Math.min(lim, insts.length); k++) {
          var ins = insts[k];
          var cls = (ins.finding_count || 0) >= 1 ? 'is-finding' : ((ins.clean_count || 0) >= 1 ? 'is-clean' : '');
          html += '<button type="button" class="net-chip ' + cls + '" data-net-focus="' + esc(ins.id) + '">' + esc(ins.short_label || ins.label) + '</button>';
        }
        html += '</div>';
      } else if (isFrontier) {
        html += '<p class="net-ins-meta">Academic Audit currently covers ' + (activeTrackCount || 9) + ' active research areas and expands across all of academia. Use a coding agent to audit open-access papers in this discipline right now.</p>';
      } else {
        html += '<p class="net-ins-meta">No audits completed in this subject yet. Point a coding agent at track <code>' + esc(rg.track_id) + '</code> to map its first institutions.</p>';
      }
      html += '</div><div class="net-ins-actions">';
      if (isFrontier) {
        var expPrompt = 'Read ' + CFG.baseUrl + '/join.txt, run python tools/desk.py setup, and audit an open-access paper in ' + rg.label + ' using python tools/desk.py custom or add papers to the queue.';
        html += '<button type="button" class="btn" data-copy="' + esc(expPrompt) + '">Copy prompt for this field</button>';
      } else if (CFG.compact) {
        html += '<a class="btn" href="' + esc(CFG.prefix) + 'network/index.html">Open full explorer</a>';
      }
      html += '<button type="button" class="btn btn-sec" data-net-clear="1">All subjects</button>';
      html += '</div>';
      inspector.innerHTML = html;
      bindInspectorFocusButtons();
    }

    function renderInspector(nid) {
      var n = nodeMap[nid];
      if (!n) {
        inspector.innerHTML = defaultInspectorHtml;
        bindInspectorFocusButtons();
        return;
      }
      var nbs = [];
      for (var nbId in adj[nid]) {
        if (nodeMap[nbId]) nbs.push({ node: nodeMap[nbId], rel: adj[nid][nbId] });
      }
      nbs.sort(function(a, b) {
        var ka = a.node.status === 'finding' ? 0 : (a.node.status === 'clean' ? 1 : 2);
        var kb = b.node.status === 'finding' ? 0 : (b.node.status === 'clean' ? 1 : 2);
        if (ka !== kb) return ka - kb;
        return (b.node.concentration_index || 0) - (a.node.concentration_index || 0);
      });

      var html = '<div>';
      var parentReg = regionByTrack[n.primary_track || n.track || ''];
      if (parentReg) {
        html += '<div class="net-chip-list" style="margin-top:0;margin-bottom:6px;">'
          + '<button type="button" class="net-chip" data-region-focus="' + esc(parentReg.id) + '">Subject: ' + esc(parentReg.short_label) + '</button>'
          + (n.primary_institution_id && nodeMap[n.primary_institution_id]
              ? '<button type="button" class="net-chip" data-net-focus="' + esc(n.primary_institution_id) + '">' + esc(nodeMap[n.primary_institution_id].short_label) + '</button>'
              : '')
          + '</div>';
      }
      if (n.kind === 'article') {
        var eyCls = n.status === 'finding' ? 'is-finding' : (n.status === 'clean' ? 'is-clean' : 'is-queued');
        var eyTxt = n.status === 'finding' ? 'Confirmed discrepancy' : (n.status === 'clean' ? 'Selected checks passed' : n.status === 'inconclusive' ? 'Inconclusive' : n.status === 'review' ? 'Review required' : 'Queued open-access paper');
        html += '<div class="net-ins-eyebrow ' + eyCls + '">' + esc(eyTxt) + '</div>';
        html += '<h3 class="net-ins-title">' + esc(n.label) + '</h3>';
        html += '<div class="net-ins-meta">' + esc(n.work_id) + ' (' + esc(n.track) + ')'
          + (n.journal ? '<br>' + esc(n.journal) + (n.pub_year ? ' (' + esc(n.pub_year) + ')' : '') : '') + '</div>';
        html += '<table class="net-stats-list"><tbody>';
        if (n.status === 'queued') {
          var liveCo = (window.__ACA_CHECKOUTS && n.work_id) ? window.__ACA_CHECKOUTS[n.work_id] : null;
          html += '<tr><td>Priority score</td><td class="num">' + esc(n.priority_score) + ' / 100</td></tr>';
          html += '<tr><td>Impact, detection, association</td><td class="num">' + esc(n.impact_score) + ' / ' + esc(n.detection_score) + ' / ' + esc(n.association_score) + '</td></tr>';
          html += '<tr><td>Citations</td><td class="num">' + esc(n.cited_by_count || 0) + '</td></tr>';
          if (liveCo) {
            var coTxt = liveCo.status === 'pr_open'
              ? ('PR #' + liveCo.number + ' in review (@' + liveCo.user + ')')
              : ('Checked out by @' + liveCo.user + ' (' + liveCo.remLabel + ', #' + liveCo.number + ')');
            html += '<tr><td>Checkout status</td><td class="num"><a href="' + esc(liveCo.url) + '" target="_blank" rel="noopener noreferrer">' + esc(coTxt) + '</a></td></tr>';
          } else {
            html += '<tr><td>Checkout status</td><td class="num">Available</td></tr>';
          }
        } else {
          html += '<tr><td>Verdict</td><td class="num">' + esc(n.verdict) + '</td></tr>';
          if (n.verdict_codes && n.verdict_codes.length) {
            html += '<tr><td>Codes</td><td class="num">' + esc(n.verdict_codes.join(', ')) + '</td></tr>';
          }
        }
        html += '</tbody></table>';
      } else {
        var kindLbl = n.kind === 'institution' ? 'Institution' : ('Researcher (' + ((n.roles || ['author']).join(', ')) + ')');
        var eCls = (n.finding_count || 0) >= 1 ? 'is-finding' : ((n.clean_count || 0) >= 1 ? 'is-clean' : 'is-queued');
        html += '<div class="net-ins-eyebrow ' + eCls + '">' + esc(kindLbl) + '</div>';
        html += '<h3 class="net-ins-title">' + esc(n.label) + '</h3>';
        html += '<div class="net-ins-meta">'
          + (n.external_url ? '<a href="' + esc(n.external_url) + '" target="_blank" rel="noopener noreferrer">' + esc(n.identifier) + '</a>' : esc(n.identifier))
          + '</div>';
        html += '<table class="net-stats-list"><tbody>';
        html += '<tr><td>Audited papers</td><td class="num">' + esc(n.audited_count || 0) + '</td></tr>';
        html += '<tr><td>Confirmed discrepancies</td><td class="num">' + esc(n.finding_count || 0) + '</td></tr>';
        html += '<tr><td>Selected checks passed</td><td class="num">' + esc(n.clean_count || 0) + '</td></tr>';
        html += '<tr><td>Open full-text queue</td><td class="num">' + esc(n.queued_count || 0) + ' (' + esc(n.mapped_queued_count || 0) + ' mapped)</td></tr>';
        html += '<tr><td>Concentration index</td><td class="num">' + esc(n.concentration_index || 0) + '</td></tr>';
        html += '</tbody></table>';
      }

      if (nbs.length) {
        html += '<div class="net-list-head">Connected nodes (' + nbs.length + ')</div><div class="net-chip-list">';
        var limit = CFG.compact ? 8 : 14;
        for (var c = 0; c < Math.min(limit, nbs.length); c++) {
          var nb = nbs[c].node;
          var chipCls = nb.kind === 'article'
            ? (nb.status === 'finding' ? 'is-finding' : (nb.status === 'clean' ? 'is-clean' : 'is-queued'))
            : ((nb.finding_count || 0) >= 1 ? 'is-finding' : '');
          var chipTxt = nb.kind === 'article' ? nb.work_id : (nb.short_label || nb.label);
          html += '<button type="button" class="net-chip ' + chipCls + '" data-net-focus="' + esc(nb.id) + '">' + esc(chipTxt) + '</button>';
        }
        html += '</div>';
      }
      html += '</div><div class="net-ins-actions">';
      if (n.kind === 'article' && n.status !== 'queued' && n.audit_path) {
        html += '<a class="btn" href="' + esc(CFG.prefix + n.audit_path) + '">Open audit report</a>';
      } else if (n.kind === 'article' && n.status === 'queued') {
        html += '<button type="button" class="btn" data-copy="' + esc(auditPromptFor(n.work_id)) + '">Copy prompt to audit this paper</button>';
      } else if (n.top_queued_work_id) {
        html += '<button type="button" class="btn" data-copy="' + esc(auditPromptFor(n.top_queued_work_id)) + '">Copy prompt for top queued paper</button>';
      }
      if (CFG.compact) {
        html += '<a class="btn btn-sec" href="' + esc(CFG.prefix) + 'network/index.html">Full explorer</a>';
      }
      html += '<button type="button" class="btn btn-sec" data-net-clear="1">All subjects</button>';
      html += '</div>';
      inspector.innerHTML = html;
      bindInspectorFocusButtons();
    }

    function focusRegion(regId) {
      var rg = regionMap[regId];
      if (!rg) return;
      state.selectedId = null;
      state.selectedRegionId = regId;
      flyTo(rg.cx, rg.cy, CFG.compact ? 1.85 : 2.0);
      renderRegionInspector(regId);
      draw();
    }

    function focusNode(nid, updateZoom) {
      var n = nodeMap[nid];
      if (!n) return;
      state.selectedId = nid;
      state.selectedRegionId = null;
      if (updateZoom !== false) {
        var targetZ = n.kind === 'institution'
          ? (CFG.compact ? 2.15 : 2.35)
          : (CFG.compact ? 2.55 : 2.85);
        flyTo(n._x, n._y, Math.max(state.zoom, targetZ));
      }
      renderInspector(nid);
      draw();
    }

    function bindInspectorFocusButtons() {
      var btns = inspector.querySelectorAll('[data-net-focus]');
      for (var i = 0; i < btns.length; i++) {
        btns[i].addEventListener('click', function() {
          var targetId = this.getAttribute('data-net-focus');
          if (targetId) focusNode(targetId, true);
        });
      }
      var rbtns = inspector.querySelectorAll('[data-region-focus]');
      for (var j = 0; j < rbtns.length; j++) {
        rbtns[j].addEventListener('click', function() {
          var rid = this.getAttribute('data-region-focus');
          if (rid) focusRegion(rid);
        });
      }
      var clr = inspector.querySelector('[data-net-clear]');
      if (clr) {
        clr.addEventListener('click', function() {
          state.selectedId = null;
          state.selectedRegionId = null;
          flyTo(0, 0, baseResetZoom);
          renderInspector(null);
          draw();
        });
      }
    }

    function hitTest(mx, my) {
      var sz = getSize();
      var bestId = null;
      var bestScore = 1e9;
      var iSet = state.interactiveSet || {};
      for (var i = 0; i < nodes.length; i++) {
        var n = nodes[i];
        if (!state.visibleSet[n.id] || !iSet[n.id]) continue;
        var p = worldToScreen(n._x, n._y, sz.w, sz.h);
        var dx = mx - p.x;
        var dy = my - p.y;
        var rad = Math.max(6.0, nodeRadius(n) + 4.5);
        var d2 = dx * dx + dy * dy;
        if (d2 <= rad * rad) {
          var tierBias = n.kind === 'institution' ? 0.72 : (n.status === 'finding' ? 0.85 : 1.0);
          var score = d2 * tierBias;
          if (score < bestScore) {
            bestScore = score;
            bestId = n.id;
          }
        }
      }
      return bestId;
    }

    function localXY(ev) {
      var rect = canvas.getBoundingClientRect();
      return { x: ev.clientX - rect.left, y: ev.clientY - rect.top };
    }

    canvas.addEventListener('pointerdown', function(ev) {
      var pt = localXY(ev);
      state.downX = pt.x;
      state.downY = pt.y;
      state.lastX = pt.x;
      state.lastY = pt.y;
      state.moved = false;
      var hit = hitTest(pt.x, pt.y);
      if (hit) {
        state.dragNodeId = hit;
      } else {
        state.panning = true;
      }
      if (canvas.setPointerCapture) canvas.setPointerCapture(ev.pointerId);
    });

    canvas.addEventListener('pointermove', function(ev) {
      var pt = localXY(ev);
      var sz = getSize();
      if (state.dragNodeId) {
        if (Math.hypot(pt.x - state.downX, pt.y - state.downY) > 4) state.moved = true;
        if (state.moved) {
          var wpt = screenToWorld(pt.x, pt.y, sz.w, sz.h);
          nodeMap[state.dragNodeId]._x = wpt.x;
          nodeMap[state.dragNodeId]._y = wpt.y;
          draw();
        }
        return;
      }
      if (state.panning) {
        if (Math.hypot(pt.x - state.downX, pt.y - state.downY) > 3) state.moved = true;
        state.targetZoom = null;
        state.panX += pt.x - state.lastX;
        state.panY += pt.y - state.lastY;
        state.lastX = pt.x;
        state.lastY = pt.y;
        draw();
        return;
      }
      var hit = hitTest(pt.x, pt.y);
      var hitReg = hit ? null : hitTestRegion(pt.x, pt.y);
      updateTooltip(hit, hitReg, pt.x, pt.y);
      if (hit !== state.hoverId || hitReg !== state.hoverRegionId) {
        state.hoverId = hit;
        state.hoverRegionId = hitReg;
        canvas.style.cursor = (hit || hitReg) ? 'pointer' : 'grab';
        draw();
      }
    });

    canvas.addEventListener('pointerleave', function() {
      if (state.hoverId || state.hoverRegionId) {
        state.hoverId = null;
        state.hoverRegionId = null;
        draw();
      }
      updateTooltip(null, null, 0, 0);
    });

    canvas.addEventListener('pointerup', function(ev) {
      var pt = localXY(ev);
      if (!state.moved) {
        var hit = hitTest(pt.x, pt.y);
        if (hit) {
          state.selectedId = hit;
          state.selectedRegionId = null;
          renderInspector(hit);
        } else {
          var hitReg = hitTestRegion(pt.x, pt.y);
          if (hitReg) {
            focusRegion(hitReg);
          } else {
            state.selectedId = null;
            state.selectedRegionId = null;
            renderInspector(null);
          }
        }
        draw();
      }
      state.dragNodeId = null;
      state.panning = false;
    });

    canvas.addEventListener('wheel', function(ev) {
      ev.preventDefault();
      state.targetZoom = null;
      var pt = localXY(ev);
      var sz = getSize();
      var factor = ev.deltaY < 0 ? 1.15 : 0.87;
      var nextZoom = Math.max(0.65, Math.min(5.5, state.zoom * factor));
      var wBefore = screenToWorld(pt.x, pt.y, sz.w, sz.h);
      state.zoom = nextZoom;
      state.panX = pt.x - sz.w * 0.5 - wBefore.x * sz.w * 0.47 * state.zoom;
      state.panY = pt.y - sz.h * 0.5 - wBefore.y * sz.h * 0.45 * state.zoom;
      draw();
    }, { passive: false });

    if (zoomInBtn) zoomInBtn.addEventListener('click', function() { state.targetZoom = null; state.zoom = Math.min(5.5, state.zoom * 1.25); draw(); });
    if (zoomOutBtn) zoomOutBtn.addEventListener('click', function() { state.targetZoom = null; state.zoom = Math.max(0.65, state.zoom * 0.8); draw(); });
    if (resetBtn) resetBtn.addEventListener('click', function() {
      state.selectedId = null;
      state.selectedRegionId = null;
      flyTo(0, 0, baseResetZoom);
      renderInspector(null);
      draw();
    });

    if (viewSel) viewSel.addEventListener('change', function() { state.viewMode = viewSel.value; rebuildVisible(); });
    if (trackSel) trackSel.addEventListener('change', function() { state.track = trackSel.value; rebuildVisible(); });
    if (queuedChk) queuedChk.addEventListener('change', function() { state.showQueued = queuedChk.checked; rebuildVisible(); });
    if (searchInp) searchInp.addEventListener('input', function() { state.search = searchInp.value; rebuildVisible(); });

    // External Focus-on-map buttons (from subject list, hubs table, or server-rendered centers list)
    document.addEventListener('click', function(ev) {
      var btn = ev.target.closest('[data-map-focus="' + CFG.canvasId + '"]');
      if (!btn) return;
      var regId = btn.getAttribute('data-region-id');
      if (regId && regionMap[regId]) {
        focusRegion(regId);
        canvas.scrollIntoView({ behavior: 'smooth', block: 'center' });
        return;
      }
      var targetId = btn.getAttribute('data-node-id');
      if (targetId && nodeMap[targetId]) {
        focusNode(targetId, true);
        canvas.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
    });

    window.addEventListener('resize', draw);
    bindInspectorFocusButtons();
    rebuildVisible();

    if (!prefersReducedMotion && window.requestAnimationFrame) {
      function tick(now) {
        if (!document.hidden) {
          animPhase = ((now - animStart) * 0.001);
          if (state.targetZoom !== null) {
            state.zoom += (state.targetZoom - state.zoom) * 0.16;
            state.panX += (state.targetPanX - state.panX) * 0.16;
            state.panY += (state.targetPanY - state.panY) * 0.16;
            if (Math.abs(state.targetZoom - state.zoom) < 0.004 && Math.abs(state.targetPanX - state.panX) < 0.8 && Math.abs(state.targetPanY - state.panY) < 0.8) {
              state.zoom = state.targetZoom;
              state.panX = state.targetPanX;
              state.panY = state.targetPanY;
              state.targetZoom = null;
            }
          }
          draw();
        }
        window.requestAnimationFrame(tick);
      }
      window.requestAnimationFrame(tick);
    }
  }

  if (CFG.dataScriptId) {
    var el = document.getElementById(CFG.dataScriptId);
    if (el) {
      try { boot(JSON.parse(el.textContent)); } catch (err) { /* noop */ }
    }
  } else if (CFG.dataFetchUrl) {
    fetch(CFG.dataFetchUrl)
      .then(function(r) { return r.json(); })
      .then(boot)
      .catch(function() {
        var sz = { w: canvas.clientWidth || 600, h: canvas.clientHeight || 340 };
        canvas.width = sz.w;
        canvas.height = sz.h;
        ctx.fillStyle = '#faf8f3';
        ctx.fillRect(0, 0, sz.w, sz.h);
        ctx.fillStyle = '#57564f';
        ctx.font = '13px ui-monospace, Menlo, monospace';
        ctx.fillText('Open the full interactive network map at /network/', 18, 32);
      });
  }
})();
</script>"""
    )


def _live_checkout_js() -> str:
    """Return vanilla JS syncing active 6-hour GitHub [CLAIM] leases and open audit PRs into the queue UI."""
    api_url = f"https://api.github.com/repos/{REPO_URL.replace('https://github.com/', '')}/issues?state=open&per_page=100"
    issues_url = f"{REPO_URL}/issues?q=is%3Aissue+is%3Aopen+%5BCLAIM%5D+in%3Atitle"
    cfg = json.dumps(
        {
            "apiUrl": api_url,
            "issuesUrl": issues_url,
            "leaseMs": 6 * 3600 * 1000,
            "cacheMs": 45 * 1000,
        }
    )
    return (
        "<script>\n(function() {\n"
        f"  var CFG = {cfg};\n"
        "  var CACHE_KEY = 'aca_live_checkouts_v1';\n"
        "  window.__ACA_CHECKOUTS = window.__ACA_CHECKOUTS || {};\n"
        "  function esc(s) {\n"
        "    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/\"/g, '&quot;');\n"
        "  }\n"
        "  function fmtRem(mins) {\n"
        "    var h = Math.floor(mins / 60), m = mins % 60;\n"
        "    return (h > 0 ? (h + 'h ') : '') + m + 'm left';\n"
        "  }\n"
        "  function parseItems(items) {\n"
        "    var now = Date.now();\n"
        "    var out = {};\n"
        "    var claimRe = /\\[CLAIM\\]\\s+([a-z0-9][a-z0-9-]*)/i;\n"
        "    var formRe = /###\\s*Work\\s+ID\\s*[\\r\\n]+`?([a-z0-9][a-z0-9-]*)`?/i;\n"
        "    var prRe = /(?:\\[AUDIT\\]\\s+|Add\\s+verified\\s+audit\\s+)([a-z0-9][a-z0-9-]*)/i;\n"
        "    for (var i = 0; i < items.length; i++) {\n"
        "      var it = items[i] || {};\n"
        "      var title = String(it.title || '');\n"
        "      var body = String(it.body || '');\n"
        "      var num = Number(it.number || 0);\n"
        "      var url = String(it.html_url || '');\n"
        "      var user = (it.user && it.user.login) ? String(it.user.login) : 'contributor';\n"
        "      if (it.pull_request) {\n"
        "        var mp = prRe.exec(title);\n"
        "        if (mp) {\n"
        "          var pwid = mp[1].toLowerCase();\n"
        "          if (!out[pwid] || out[pwid].status !== 'pr_open' || num < out[pwid].number) {\n"
        "            out[pwid] = { work_id: pwid, status: 'pr_open', number: num, url: url, user: user, minsLeft: null, remLabel: 'PR in review' };\n"
        "          }\n"
        "        }\n"
        "        continue;\n"
        "      }\n"
        "      var mc = claimRe.exec(title);\n"
        "      var wid = mc ? mc[1].toLowerCase() : '';\n"
        "      if (!wid && title.toLowerCase().indexOf('[claim]') !== -1) {\n"
        "        var mf = formRe.exec(body);\n"
        "        if (mf) wid = mf[1].toLowerCase();\n"
        "      }\n"
        "      if (!wid) continue;\n"
        "      var updMs = Date.parse(it.updated_at || it.created_at || '');\n"
        "      if (!isNaN(updMs) && (now - updMs) > CFG.leaseMs) continue;\n"
        "      var remMs = isNaN(updMs) ? CFG.leaseMs : Math.max(0, (updMs + CFG.leaseMs) - now);\n"
        "      var mins = Math.floor(remMs / 60000);\n"
        "      var prev = out[wid];\n"
        "      if (prev && (prev.status === 'pr_open' || (prev.number && num >= prev.number))) continue;\n"
        "      out[wid] = { work_id: wid, status: 'checked_out', number: num, url: url, user: user, minsLeft: mins, remLabel: fmtRem(mins) };\n"
        "    }\n"
        "    return out;\n"
        "  }\n"
        "  function applyToDom(map, errMsg) {\n"
        "    window.__ACA_CHECKOUTS = map || {};\n"
        "    var keys = Object.keys(window.__ACA_CHECKOUTS);\n"
        "    var banner = document.getElementById('live-checkouts-banner');\n"
        "    if (banner) {\n"
        "      var listEl = banner.querySelector('.checkout-banner-list');\n"
        "      if (errMsg) {\n"
        "        banner.classList.remove('has-active');\n"
        "        if (listEl) listEl.innerHTML = 'Live checkout check unavailable (<a href=\"' + esc(CFG.issuesUrl) + '\" target=\"_blank\" rel=\"noopener noreferrer\">view open claims on GitHub</a>).';\n"
        "      } else if (!keys.length) {\n"
        "        banner.classList.remove('has-active');\n"
        "        if (listEl) listEl.innerHTML = 'Live status: 0 papers checked out right now. All queued papers below are open.';\n"
        "      } else {\n"
        "        banner.classList.add('has-active');\n"
        "        var parts = ['Live status: ' + keys.length + ' paper' + (keys.length === 1 ? '' : 's') + ' currently checked out:'];\n"
        "        for (var i = 0; i < Math.min(8, keys.length); i++) {\n"
        "          var c = window.__ACA_CHECKOUTS[keys[i]];\n"
        "          var lbl = c.status === 'pr_open' ? ('PR #' + c.number + ' @' + c.user) : ('@' + c.user + ', ' + c.remLabel);\n"
        "          parts.push('<a class=\"co-pill ' + (c.status === 'pr_open' ? 'is-pr' : 'is-locked') + '\" href=\"' + esc(c.url) + '\" target=\"_blank\" rel=\"noopener noreferrer\">' + esc(c.work_id) + ' (' + esc(lbl) + ')</a>');\n"
        "        }\n"
        "        if (keys.length > 8) parts.push('<a href=\"' + esc(CFG.issuesUrl) + '\" target=\"_blank\" rel=\"noopener noreferrer\">+' + (keys.length - 8) + ' more</a>');\n"
        "        if (listEl) listEl.innerHTML = parts.join(' ');\n"
        "      }\n"
        "    }\n"
        "    var rows = document.querySelectorAll('tr[data-work-id]');\n"
        "    for (var r = 0; r < rows.length; r++) {\n"
        "      var tr = rows[r];\n"
        "      var wid = tr.getAttribute('data-work-id') || '';\n"
        "      var info = window.__ACA_CHECKOUTS[wid];\n"
        "      var slot = tr.querySelector('[data-checkout-slot]');\n"
        "      if (info) {\n"
        "        tr.setAttribute('data-checked-out', '1');\n"
        "        tr.classList.add('is-checked-out');\n"
        "        if (slot) {\n"
        "          if (!slot.getAttribute('data-orig-html')) slot.setAttribute('data-orig-html', slot.innerHTML);\n"
        "          var pCls = info.status === 'pr_open' ? 'is-pr' : 'is-locked';\n"
        "          var pTxt = info.status === 'pr_open'\n"
        "            ? ('PR #' + info.number + ' in review (@' + info.user + ')')\n"
        "            : ('Checked out by @' + info.user + ' · ' + info.remLabel);\n"
        "          var lTxt = info.status === 'pr_open' ? ('View PR #' + info.number) : ('View lease #' + info.number);\n"
        "          slot.innerHTML = '<span class=\"co-pill ' + pCls + '\">' + esc(pTxt) + '</span> '\n"
        "            + '<a class=\"co-act\" href=\"' + esc(info.url) + '\" target=\"_blank\" rel=\"noopener noreferrer\">' + esc(lTxt) + '</a>';\n"
        "        }\n"
        "      } else {\n"
        "        tr.setAttribute('data-checked-out', '0');\n"
        "        tr.classList.remove('is-checked-out');\n"
        "        if (slot && slot.getAttribute('data-orig-html')) {\n"
        "          slot.innerHTML = slot.getAttribute('data-orig-html');\n"
        "        }\n"
        "      }\n"
        "    }\n"
        "    if (typeof window.__ACA_APPLY_QUEUE === 'function') window.__ACA_APPLY_QUEUE();\n"
        "  }\n"
        "  function syncCheckouts(force) {\n"
        "    if (!force) {\n"
        "      try {\n"
        "        var cached = sessionStorage.getItem(CACHE_KEY);\n"
        "        if (cached) {\n"
        "          var parsed = JSON.parse(cached);\n"
        "          if (parsed && (Date.now() - parsed.ts) < CFG.cacheMs) {\n"
        "            applyToDom(parsed.data, null);\n"
        "            return;\n"
        "          }\n"
        "        }\n"
        "      } catch (e) { /* noop */ }\n"
        "    }\n"
        "    fetch(CFG.apiUrl, { headers: { 'Accept': 'application/vnd.github+json' } })\n"
        "      .then(function(res) { if (!res.ok) throw new Error('HTTP ' + res.status); return res.json(); })\n"
        "      .then(function(items) {\n"
        "        var map = parseItems(Array.isArray(items) ? items : []);\n"
        "        try { sessionStorage.setItem(CACHE_KEY, JSON.stringify({ ts: Date.now(), data: map })); } catch (e) {}\n"
        "        applyToDom(map, null);\n"
        "      })\n"
        "      .catch(function(err) { applyToDom({}, String(err)); });\n"
        "  }\n"
        "  window.__ACA_REFRESH_CHECKOUTS = syncCheckouts;\n"
        "  var refBtn = document.getElementById('live-checkouts-refresh');\n"
        "  if (refBtn) refBtn.addEventListener('click', function() { syncCheckouts(true); });\n"
        "  syncCheckouts(false);\n"
        "})();\n</script>"
    )


def render_headline_reviews(entries, edition):
    groups = []
    for kind, label in [("new", "Previously passed, now flagged"), ("overturned", "Claim overturned"), ("weakened", "Claim weakened"),
                        ("intact", "Headline intact after follow-up"), ("decision", "Statistical conclusion changes"),
                        ("qualification", "Claim needs qualification"), ("magnitude", "Size of the effect changes"),
                        ("contained", "Other papers with the main conclusion unchanged")]:
        links = []
        for wid, row in entries.items():
            if ("new" if row["new_finding"] else row["impact_type"]) != kind:
                continue
            links.append(f'<li><a href="../audits/{html.escape(wid)}/#headline-review">{html.escape(row["title"])}</a>'
                         f'<p>{html.escape(row["reason"])}</p></li>')
        if links:
            groups.append(f'<details><summary>{label} ({len(links)})</summary><ol>{"".join(links)}</ol></details>')
    affected = sum(r["status"] == "affects_headline" for r in entries.values())
    new = [r for r in entries.values() if r["new_finding"]]
    unchanged = sum(r["status"] == "does_not_affect_headline" for r in new)
    return f"""
        <section id="headline-reviews"><h3>{len(entries)} headline reviews</h3>
        <p>Of the papers previously marked unclear, <a href="../audits/?filter=impact:affects_headline">{affected} need a change or qualification to at least one headline claim</a>.
        In {len(entries)-affected}, the checked discrepancies leave the main conclusions intact. This includes {unchanged} of the
        <a href="../audits/?filter=new_findings">{len(new)} papers that previously passed</a>.</p>
        <p>OpenAI Codex compared each paper’s abstract with the relevant results, methods and supported checks.
        A change counts when it alters a statistical conclusion, materially changes an effect estimate, or limits the population, comparison or certainty a main claim can cover.
        A paper can retain other results. A reporting error alone can leave the principal conclusion unchanged.</p>
        <p>These AI reviews assess the evidence as published. When two reported numbers conflict, the explanation identifies what follows from the available values.
        The true estimate may still require original data or model output. The original audit’s coverage of the primary analysis is recorded separately.</p>
        {"".join(groups)}
        <p><a href="../data/headline-{edition}/impacts.csv">Initial decisions before follow-up (CSV)</a> &middot;
        <a href="../data/headline-{edition}/index.json">Initial evidence and source versions (JSON)</a></p></section>"""


def render_site(root: Path, min_actor_papers: int = 5, *, force_audit_cards: bool = False) -> dict[str, int]:
    live_checkout_js = _live_checkout_js()
    records = load_published_audits(root)
    works_path = root / "catalog" / "works.json"
    works = json.loads(works_path.read_text(encoding="utf-8")).get("works", []) if works_path.is_file() else []
    done_ids = {r["work_id"] for r in records}
    tracks_path = root / "catalog" / "tracks.json"
    tracks_list = (
        list(json.loads(tracks_path.read_text(encoding="utf-8")).get("tracks") or [])
        if tracks_path.is_file()
        else []
    )
    track_name_map = {str(t.get("id") or ""): str(t.get("name") or t.get("id") or "") for t in tracks_list}
    _num_words = {
        1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six",
        7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve",
    }

    def _num_word(n: int) -> str:
        return _num_words.get(n, str(n))

    docs_dir = root / "docs"
    data_dir = docs_dir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (docs_dir / ".nojekyll").write_text("", encoding="utf-8", newline="\n")

    for fname in ("join.txt", "llms.txt"):
        src_doc = root / fname
        if src_doc.is_file():
            (docs_dir / fname).write_text(src_doc.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")

    _canonicalize_journals_and_institutions(records)

    # 1. Paper-level audits.jsonl
    jsonl_lines = [
        json.dumps({k: v for k, v in r.items() if not k.startswith("_")}, ensure_ascii=False)
        for r in records
    ]
    (data_dir / "audits.jsonl").write_text("\n".join(jsonl_lines) + ("\n" if jsonl_lines else ""), encoding="utf-8", newline="\n")

    # 2. Multi-level factual aggregations
    journal_rows = _aggregate_bucket(
        records,
        key_fn=lambda r: [(r.get("_canon_journal_key") or r["journal_issn"] or r["journal_name"].lower(), r.get("_canon_journal_label") or r["journal_name"])],
        label_fn=lambda k, m: str(m),
    )
    subfield_rows = _aggregate_bucket(
        records,
        key_fn=lambda r: [(r["subfield"].lower(), r["subfield"])],
        label_fn=lambda k, m: str(m),
    )
    institution_rows = _aggregate_bucket(
        records,
        key_fn=lambda r: list(r.get("_canon_institutions") or []),
        label_fn=lambda k, m: str(m),
    )

    # Taxonomy counts (paper-level: REPRODUCED_CLEAN counts clean controls; finding codes count confirmed-finding papers)
    tax_counts: dict[str, int] = defaultdict(int)
    for r in records:
        if r["effective_verdict"] == "REPRODUCED_CLEAN":
            tax_counts["REPRODUCED_CLEAN"] += 1
        elif r["effective_verdict"] == "FINDING_CONFIRMED":
            for code in set(r["verdict_codes"]):
                if code and code != "REPRODUCED_CLEAN":
                    tax_counts[code] += 1
    taxonomy_rows = [
        {"verdict_code": code, "paper_count": cnt}
        for code, cnt in sorted(tax_counts.items(), key=lambda x: (-x[1], x[0]))
    ]

    # ORCID-disambiguated author rollups (excluding truncated 25-author alphabetical consortium tails)
    def _author_rollup_entries(rec: dict[str, Any]) -> list[tuple[str, str]]:
        credited, _ = _split_consortium_authors(rec)
        return [
            (str(a["orcid"]).strip(), str(a.get("name") or a["orcid"]))
            for a in credited
            if a.get("orcid")
        ]

    author_rows_all = _aggregate_bucket(
        records,
        key_fn=_author_rollup_entries,
        label_fn=lambda k, m: str(m),
        extra_fn=lambda b: {"meets_display_threshold": b["audited_papers"] >= min_actor_papers},
    )
    author_rows_public = [r for r in author_rows_all if r["audited_papers"] >= min_actor_papers]

    # JATS-listed handling editor rollups
    editor_rows_all = _aggregate_bucket(
        records,
        key_fn=lambda r: [
            (
                str(e.get("orcid") or f"{str(e.get('name') or '').strip().lower()}|{r.get('_canon_journal_key') or r['journal_issn'] or r['journal_name'].lower()}"),
                f"{e.get('name')} ({r.get('_canon_journal_label') or r['journal_name']})",
            )
            for e in (r.get("editors") or [])
            if e.get("name")
        ],
        label_fn=lambda k, m: str(m),
        extra_fn=lambda b: {"meets_display_threshold": b["audited_papers"] >= min_actor_papers},
    )
    editor_rows_public = [r for r in editor_rows_all if r["audited_papers"] >= min_actor_papers]

    std_fields = [
        "key", "label", "audited_papers", "confirmed_finding_papers", "clean_reproduced_papers",
        "retracted_papers", "prior_scrutiny_papers", "finding_rate", "wilson_ci95_low", "wilson_ci95_high", "median_turnaround_days",
        "tier1_findings", "tier2_findings", "tier3_findings", "affects_headline_papers",
        "dominant_model", "dominant_model_share", "dominant_stratum", "dominant_stratum_share",
    ]
    actor_fields = std_fields + ["meets_display_threshold"]

    _write_csv(data_dir / "by_journal.csv", std_fields, journal_rows)
    _write_csv(data_dir / "by_subfield.csv", std_fields, subfield_rows)
    _write_csv(data_dir / "by_institution.csv", std_fields, institution_rows)
    _write_csv(data_dir / "by_taxonomy.csv", ["verdict_code", "paper_count"], taxonomy_rows)
    _write_csv(data_dir / "by_author_orcid.csv", actor_fields, author_rows_all)
    _write_csv(data_dir / "by_editor.csv", actor_fields, editor_rows_all)

    # Contributor and agent-model rollups (with severity tiers and finding rate)
    contrib_buckets: dict[str, dict[str, Any]] = {}
    model_buckets: dict[str, dict[str, Any]] = {}
    jm_buckets: dict[tuple[str, str, str], dict[str, Any]] = {}
    for r in records:
        gh_handle = r["contributor_github"] or "project-seed"
        x_handle = r["contributor_x"] or ""
        tier = str(r.get("severity_tier") or "")
        imp = str(r.get("headline_finding_impact") or "")
        cb = contrib_buckets.setdefault(
            gh_handle,
            {"contributor_github": gh_handle, "contributor_x": x_handle, "audited_papers": 0, "confirmed_finding_papers": 0, "clean_reproduced_papers": 0},
        )
        if x_handle and not cb["contributor_x"]:
            cb["contributor_x"] = x_handle
        cb["audited_papers"] += 1
        if r["effective_verdict"] == "FINDING_CONFIRMED":
            cb["confirmed_finding_papers"] += 1
        elif r["effective_verdict"] == "REPRODUCED_CLEAN":
            cb["clean_reproduced_papers"] += 1

        mdl = r["contributor_model"] or "unspecified"
        mb = model_buckets.setdefault(
            mdl,
            {
                "contributor_model": mdl,
                "audited_papers": 0,
                "confirmed_finding_papers": 0,
                "clean_reproduced_papers": 0,
                "tier1_findings": 0,
                "tier2_findings": 0,
                "tier3_findings": 0,
                "affects_headline_papers": 0,
            },
        )
        mb["audited_papers"] += 1
        if r["effective_verdict"] == "FINDING_CONFIRMED":
            mb["confirmed_finding_papers"] += 1
            if tier == "tier1_headline_structural":
                mb["tier1_findings"] += 1
            elif tier == "tier3_minor_rounding":
                mb["tier3_findings"] += 1
            else:
                mb["tier2_findings"] += 1
            if imp == "affects_headline":
                mb["affects_headline_papers"] += 1
        elif r["effective_verdict"] == "REPRODUCED_CLEAN":
            mb["clean_reproduced_papers"] += 1

        jk = str(r.get("_canon_journal_key") or r["journal_issn"] or r["journal_name"].lower())
        jl = str(r.get("_canon_journal_label") or r["journal_name"])
        st = str(r.get("stratum") or "unknown")
        jmb = jm_buckets.setdefault(
            (jk, mdl, st),
            {
                "journal_key": jk,
                "journal_label": jl,
                "contributor_model": mdl,
                "stratum": st,
                "audited_papers": 0,
                "confirmed_finding_papers": 0,
                "clean_reproduced_papers": 0,
                "tier1_findings": 0,
                "tier2_findings": 0,
                "tier3_findings": 0,
                "affects_headline_papers": 0,
            },
        )
        jmb["audited_papers"] += 1
        if r["effective_verdict"] == "FINDING_CONFIRMED":
            jmb["confirmed_finding_papers"] += 1
            if tier == "tier1_headline_structural":
                jmb["tier1_findings"] += 1
            elif tier == "tier3_minor_rounding":
                jmb["tier3_findings"] += 1
            else:
                jmb["tier2_findings"] += 1
            if imp == "affects_headline":
                jmb["affects_headline_papers"] += 1
        elif r["effective_verdict"] == "REPRODUCED_CLEAN":
            jmb["clean_reproduced_papers"] += 1

    contributor_rows = sorted(
        contrib_buckets.values(),
        key=lambda x: (-x["audited_papers"], -x["clean_reproduced_papers"], x["contributor_github"].lower()),
    )
    model_rows = []
    for mb in model_buckets.values():
        n_m = mb["audited_papers"]
        k_m = mb["confirmed_finding_papers"]
        mb["finding_rate"] = round(k_m / n_m, 4) if n_m else 0.0
        model_rows.append(mb)
    model_rows.sort(key=lambda x: (-x["audited_papers"], x["contributor_model"].lower()))

    journal_model_rows = []
    for jmb in jm_buckets.values():
        n_jm = jmb["audited_papers"]
        k_jm = jmb["confirmed_finding_papers"]
        lo_jm, hi_jm = wilson_ci(k_jm, n_jm)
        jmb["finding_rate"] = round(k_jm / n_jm, 4) if n_jm else 0.0
        jmb["wilson_ci95_low"] = lo_jm
        jmb["wilson_ci95_high"] = hi_jm
        journal_model_rows.append(jmb)
    journal_model_rows.sort(key=lambda x: (-x["audited_papers"], x["journal_label"].lower(), x["contributor_model"].lower(), x["stratum"].lower()))

    _write_csv(
        data_dir / "by_contributor.csv",
        ["contributor_github", "contributor_x", "audited_papers", "confirmed_finding_papers", "clean_reproduced_papers"],
        contributor_rows,
    )
    _write_csv(
        data_dir / "by_model.csv",
        [
            "contributor_model", "audited_papers", "confirmed_finding_papers", "clean_reproduced_papers",
            "finding_rate", "tier1_findings", "tier2_findings", "tier3_findings", "affects_headline_papers",
        ],
        model_rows,
    )
    _write_csv(
        data_dir / "by_journal_by_model.csv",
        [
            "journal_key", "journal_label", "contributor_model", "stratum",
            "audited_papers", "confirmed_finding_papers", "clean_reproduced_papers",
            "tier1_findings", "tier2_findings", "tier3_findings", "affects_headline_papers",
            "finding_rate", "wilson_ci95_low", "wilson_ci95_high",
        ],
        journal_model_rows,
    )

    # 2b. Historical law review author roster (>10-year cohort, pub_year <= 2015)
    roster_path = root / "catalog" / "law_review_authors.json"
    roster_authors = (
        json.loads(roster_path.read_text(encoding="utf-8")).get("authors", [])
        if roster_path.is_file()
        else []
    )
    lawr_works = [w for w in works if w.get("track") == "law-reviews"]
    audits_by_wid = {r["work_id"]: r for r in records}
    roster_csv_rows: list[dict[str, Any]] = []
    for a in roster_authors:
        aid = str(a.get("author_id") or "")
        aworks = [w for w in lawr_works if str(w.get("roster_author_id") or "") == aid]
        pdf_cnt = sum(1 for w in aworks if w.get("oa_pdf_url"))
        audited_aw = [audits_by_wid[w["id"]] for w in aworks if w["id"] in audits_by_wid]
        find_cnt = sum(1 for r in audited_aw if r["effective_verdict"] == "FINDING_CONFIRMED")
        clean_cnt = sum(1 for r in audited_aw if r["effective_verdict"] == "REPRODUCED_CLEAN")
        roster_csv_rows.append(
            {
                "author_id": aid,
                "name": str(a.get("name") or ""),
                "role": str(a.get("role") or ""),
                "political_affiliation": str(a.get("political_affiliation") or ""),
                "current_position": str(a.get("current_position") or ""),
                "institution": str(a.get("institution") or ""),
                "affiliation_basis": str(a.get("affiliation_basis") or ""),
                "cataloged_pre2016_articles": len(aworks),
                "pdf_verified_articles": pdf_cnt,
                "audited_papers": len(audited_aw),
                "confirmed_finding_papers": find_cnt,
                "clean_reproduced_papers": clean_cnt,
            }
        )
    roster_fields = [
        "author_id",
        "name",
        "role",
        "political_affiliation",
        "current_position",
        "institution",
        "affiliation_basis",
        "cataloged_pre2016_articles",
        "pdf_verified_articles",
        "audited_papers",
        "confirmed_finding_papers",
        "clean_reproduced_papers",
    ]
    _write_csv(data_dir / "law_review_authors.csv", roster_fields, roster_csv_rows)

    # 2b. Dynamic priority queue & association graph (top 1,000 open full-text works)
    scored_catalog = score_catalog_works(root, works=works, audits=records, check_local_precheck=False)
    adaptive_priors = summarize_adaptive_priors(root, works=works, audits=records)
    top_boosted_tracks = [
        f"{tr['track']} ({tr['net_priority_shift']:+.1f})"
        for tr in adaptive_priors["tracks"]
        if tr["net_priority_shift"] > 0
    ][:3]
    home_adaptive_line = (
        f"Scores adapt after every merged audit across {adaptive_priors['dedup_audits']} deduplicated audits "
        f"({adaptive_priors['substantive_confirmed_audits']} substantive findings; "
        f"{adaptive_priors['catalog_non_empirical_demoted']:,} non-empirical guidelines and protocols demoted; "
        f"top empirical boosts: {', '.join(top_boosted_tracks) if top_boosted_tracks else 'warming up'}). "
        f'<a href="queue/index.html#adaptive-feedback">View adaptive weights</a>.'
    )
    ranked_open_ft = [x for x in scored_catalog if x["work_id"] not in done_ids and x["has_full_text"]]
    prio_csv_rows: list[dict[str, Any]] = []
    for rnk, item in enumerate(ranked_open_ft[:1000], start=1):
        assoc = item["associations"]
        cl_str = "; ".join(
            f"{c['relation']}:{c['entity']}->{c['audited_work_id']}"
            for c in assoc["confirmed_links"][:4]
        )
        prio_csv_rows.append(
            {
                "rank": rnk,
                "work_id": item["work_id"],
                "track": item["track"],
                "priority_score": item["priority_score"],
                "impact_score": item["impact_score"],
                "detection_score": item["detection_score"],
                "association_score": item["association_score"],
                "association_tags": "; ".join(assoc["association_tags"]),
                "related_work_ids": "; ".join(assoc["related_work_ids"]),
                "confirmed_finding_links": cl_str,
                "cited_by_count": item["cited_by_count"],
                "pub_year": item["pub_year"],
                "journal_name": item["journal_name"],
                "title": item["title"],
            }
        )
    prio_fields = [
        "rank",
        "work_id",
        "track",
        "priority_score",
        "impact_score",
        "detection_score",
        "association_score",
        "association_tags",
        "related_work_ids",
        "confirmed_finding_links",
        "cited_by_count",
        "pub_year",
        "journal_name",
        "title",
    ]
    _write_csv(data_dir / "priority_queue.csv", prio_fields, prio_csv_rows)

    # 2c. Article, researcher, and institution discrepancy network graph
    net_graph = build_network_graph(root, records=records, works=works, scored_catalog=scored_catalog)
    net_hub_rows = extract_network_hub_rows(net_graph)
    net_summary = net_graph["generated_summary"]
    net_graph_json_str = json.dumps(net_graph, ensure_ascii=False, separators=(",", ":"))
    (data_dir / "network_graph.json").write_text(net_graph_json_str + "\n", encoding="utf-8", newline="\n")
    net_cluster_fields = [
        "hub_id",
        "kind",
        "label",
        "primary_track",
        "primary_institution",
        "identifier",
        "roles",
        "audited_papers",
        "confirmed_finding_papers",
        "clean_reproduced_papers",
        "linked_open_queue_papers",
        "mapped_queue_papers",
        "concentration_index",
        "connected_finding_ids",
        "top_queued_work_id",
    ]
    _write_csv(data_dir / "network_clusters.csv", net_cluster_fields, net_hub_rows)

    # 2d. Public O(1) lookup index, ordered change feed, and Evidence Guide 0.3-draft export
    def _clean_doi_idx(raw: str) -> str:
        val = str(raw or "").strip()
        for pref in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "http://dx.doi.org/", "doi:"):
            if val.lower().startswith(pref):
                val = val[len(pref):].strip()
        return val.rstrip(".,;:)").lower()

    api_generated_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    audits_by_id: dict[str, dict[str, Any]] = {}
    identifier_map: dict[str, list[dict[str, str]]] = {}

    def _index_ident(id_key: str, wid_val: str, relation: str) -> None:
        if not id_key:
            return
        bucket = identifier_map.setdefault(id_key, [])
        if not any(x["work_id"] == wid_val for x in bucket):
            bucket.append({"work_id": wid_val, "match_relation": relation})

    editions = [json.loads(path.read_bytes()) for path in sorted(data_dir.glob("replay-????-??-??/index.json"))]
    review_editions = [json.loads(path.read_bytes()) for path in sorted(data_dir.glob("reviews-????-??-??/index.json"))]
    headline_editions = [json.loads(path.read_bytes()) for path in sorted(data_dir.glob("headline-????-??-??/index.json"))]
    conclusion_editions = [json.loads(path.read_bytes()) for path in sorted(data_dir.glob("conclusions-????-??-??/index.json"))]
    recovered_ids = {w for ledger in headline_editions for w,d in ledger["entries"].items() if d.get("bibliography")}
    change_events_raw: list[dict[str, Any]] = []
    for rec in records:
        wid_r = rec["work_id"]
        c_doi = _clean_doi_idx(rec.get("doi") or "")
        c_pmc = str(rec.get("pmcid") or "").strip().upper()
        c_pmid = "".join(ch for ch in str(rec.get("pmid") or "") if ch.isdigit()).lstrip("0")
        c_arxiv = str(rec.get("arxiv_id") or "").strip().lower()
        c_oa = str(rec.get("openalex_id") or "").strip().upper()
        if "/" in c_oa:
            c_oa = c_oa.rsplit("/", 1)[-1]
        rep_url = f"{PAGES_BASE_URL}/audits/{wid_r}/"
        audits_by_id[wid_r] = {
            "work_id": wid_r,
            "report_url": rep_url,
            "bundle_url": f"{REPO_URL}/tree/main/audits/{wid_r}",
            "track": rec["track"],
            "stratum": rec["stratum"],
            "is_retracted": rec["is_retracted"],
            "prior_scrutiny_status": rec["prior_scrutiny_status"],
            "reassessment": rec["reassessment"],
            "overall_verdict": rec["overall_verdict"],
            "effective_verdict": rec["effective_verdict"],
            "headline_finding_impact": rec.get("headline_finding_impact") or "",
            "headline_finding_label": rec.get("headline_finding_label") or "",
            "headline_finding_note": rec.get("headline_finding_note") or "",
            "superseded_by_rebuttal": rec["superseded_by_rebuttal"],
            "rebuttal_count": rec["rebuttal_count"],
            "verdict_codes": rec["verdict_codes"],
            "plain_summary": rec["plain_summary"],
            "examination_scope": rec["examination_scope"],
            "corroboration_count": len(rec.get("corroborations") or []),
            "verifier_git_commit": rec["verifier_git_commit"],
            "payload_sha256": rec["payload_sha256"],
            "published_at_utc": rec["published_at_utc"],
            "doi": c_doi,
            "pmcid": c_pmc,
            "pmid": c_pmid,
            "arxiv_id": c_arxiv,
            "openalex_id": c_oa,
            "version_links": rec.get("version_links") or {},
            "title": rec["title"],
            "journal_name": rec["journal_name"],
            "pub_year": rec["pub_year"],
        }
        _index_ident(f"work_id:{wid_r.lower()}", wid_r, "exact")
        if c_doi:
            _index_ident(f"doi:{c_doi}", wid_r, "exact")
        if c_pmc:
            _index_ident(f"pmcid:{c_pmc.lower()}", wid_r, "exact")
        if c_pmid:
            _index_ident(f"pmid:{c_pmid}", wid_r, "exact")
        if c_arxiv:
            _index_ident(f"arxiv:{c_arxiv}", wid_r, "exact")
        if c_oa:
            _index_ident(f"openalex:{c_oa.lower()}", wid_r, "exact")

        vlinks = rec.get("version_links") or {}
        if isinstance(vlinks, dict):
            for lv in vlinks.get("linked_versions") or []:
                if not isinstance(lv, dict):
                    continue
                lv_scheme = str(lv.get("scheme") or "").strip().lower()
                lv_val = str(lv.get("value") or "").strip()
                if lv_scheme == "doi" and lv_val:
                    _index_ident(f"doi:{_clean_doi_idx(lv_val)}", wid_r, "linked_version")
                elif lv_scheme == "arxiv" and lv_val:
                    _index_ident(f"arxiv:{lv_val.lower()}", wid_r, "linked_version")

        # Keep original identifiers on events that predate recovery of missing metadata.
        old_doi, old_pmc = ("", "") if wid_r in recovered_ids else (c_doi, c_pmc)
        change_events_raw.append(
            {
                "action": "audit_published",
                "work_id": wid_r,
                "doi": old_doi,
                "pmcid": old_pmc,
                "effective_verdict": rec["overall_verdict"],
                "verdict_codes": rec["verdict_codes"],
                "occurred_at_utc": rec["published_at_utc"],
                "payload_sha256": rec["payload_sha256"],
                "report_url": rep_url,
            }
        )
        for ledger in editions:
            row = ledger["entries"].get(wid_r)
            if not row or row["payload_sha256"] != rec["payload_sha256"]:
                continue
            change_events_raw.append({
                "action":"audit_reassessed","work_id":wid_r,"doi":old_doi,"pmcid":old_pmc,
                "original_verdict":row["original"],"effective_verdict":row["effective"],
                "is_retracted":rec["is_retracted"],"prior_scrutiny_status":rec["prior_scrutiny_status"],
                "verified":row["verified"],"total":row["total"],"check_ids":row["verified_ids"],
                "additional_check_ids":[c["id"] for c in row["additions"]],
                "occurred_at_utc":ledger["generated_at_utc"],"payload_sha256":row["payload_sha256"],
                "report_url":rep_url,
                "reassessment_url":f"{PAGES_BASE_URL}/data/replay-{ledger['edition']}/{wid_r}.json",
            })
        for ledger in review_editions:
            review = ledger["entries"].get(wid_r)
            if review and review["payload_sha256"] == rec["payload_sha256"]:
                change_events_raw.append({
                    "action":"audit_review_completed", "work_id":wid_r, "doi":old_doi, "pmcid":old_pmc,
                    "previous_verdict":"REVIEW_REQUIRED", "effective_verdict":review["effective"],
                    "occurred_at_utc":ledger["completed_at_utc"], "payload_sha256":review["payload_sha256"],
                    "check_ids":list(review["accepted"]), "report_url":rep_url,
                    "review_url":f"{PAGES_BASE_URL}/data/reviews-{ledger['edition']}/index.json",
                })
        for ledger in headline_editions:
            decision = ledger["entries"].get(wid_r)
            if decision and decision["payload_sha256"] == rec["payload_sha256"]:
                change_events_raw.append({
                    "action":"audit_headline_reviewed", "work_id":wid_r, "doi":c_doi, "pmcid":c_pmc,
                    "effective_verdict":"FINDING_CONFIRMED", "previous_headline_finding_impact":decision["previous"],
                    "headline_finding_impact":decision["status"], "impact_type":decision["impact_type"],
                    "occurred_at_utc":ledger["completed_at_utc"], "payload_sha256":decision["payload_sha256"],
                    "check_ids":list(decision["findings"]), "report_url":rep_url,
                    "review_url":f"{PAGES_BASE_URL}/data/headline-{ledger['edition']}/index.json",
                })
        for ledger in conclusion_editions:
            result = ledger["entries"].get(wid_r)
            if result and result["payload_sha256"] == rec["payload_sha256"]:
                change_events_raw.append({
                    "action":"audit_conclusion_reviewed", "work_id":wid_r, "doi":c_doi, "pmcid":c_pmc,
                    "effective_verdict":"FINDING_CONFIRMED", "previous_headline_finding_impact":result["prior_status"],
                    "headline_finding_impact":result["status"], "conclusion":result["conclusion"],
                    "occurred_at_utc":ledger["completed_at_utc"], "payload_sha256":result["payload_sha256"],
                    "check_ids":list(result["checks"]), "report_url":rep_url,
                    "review_url":f"{PAGES_BASE_URL}/data/conclusions-{ledger['edition']}/index.json",
                })
        for rev in rec.get("rebuttal_events") or []:
            act = "audit_superseded" if rec["superseded_by_rebuttal"] and rev.get("claimed_outcome") == "AUDIT_SUPERSEDED_BY_COUNTERPROOF" else "rebuttal_recorded"
            change_events_raw.append(
                {
                    "action": act,
                    "work_id": wid_r,
                    "rebuttal_id": rev.get("rebuttal_id", ""),
                    "doi": c_doi,
                    "pmcid": c_pmc,
                    "effective_verdict": rec["effective_verdict"],
                    "verdict_codes": rec["verdict_codes"],
                    "occurred_at_utc": rev.get("occurred_at_utc") or rec["published_at_utc"],
                    "payload_sha256": rec["payload_sha256"],
                    "report_url": rep_url,
                }
            )

    change_events_raw.sort(key=lambda e: (str(e.get("occurred_at_utc") or ""), str(e.get("work_id") or ""), str(e.get("action") or "")))
    change_events: list[dict[str, Any]] = []
    for seq_i, ev in enumerate(change_events_raw, start=1):
        change_events.append({"sequence": seq_i, **ev})

    queue_by_id: dict[str, dict[str, Any]] = {}
    queue_id_map: dict[str, str] = {}
    for q_rnk, q_item in enumerate(ranked_open_ft[:1500], start=1):
        q_wid = q_item["work_id"]
        q_doi = _clean_doi_idx(q_item.get("doi") or "")
        q_pmc = str(q_item.get("pmcid") or "").strip().upper()
        queue_by_id[q_wid] = {
            "work_id": q_wid,
            "rank": q_rnk,
            "priority_score": q_item["priority_score"],
            "track": q_item["track"],
            "title": q_item["title"],
            "journal_name": q_item["journal_name"],
            "pub_year": q_item["pub_year"],
            "doi": q_doi,
            "pmcid": q_pmc,
            "finding_links": len((q_item.get("associations") or {}).get("confirmed_links") or []),
            "request_count": int(q_item.get("request_count") or 0),
        }
        queue_id_map[f"work_id:{q_wid.lower()}"] = q_wid
        if q_doi and f"doi:{q_doi}" not in queue_id_map:
            queue_id_map[f"doi:{q_doi}"] = q_wid
        if q_pmc and f"pmcid:{q_pmc.lower()}" not in queue_id_map:
            queue_id_map[f"pmcid:{q_pmc.lower()}"] = q_wid

    api_checks_index = {
        "schema_version": "academic-audit-public-checks/1",
        "generated_at_utc": api_generated_utc,
        "head_sequence": len(change_events),
        "total_audits": len(records),
        "finding_count": sum(1 for r in records if r["effective_verdict"] == "FINDING_CONFIRMED"),
        "inconclusive_count": sum(1 for r in records if r["effective_verdict"] == "INCONCLUSIVE"),
        "review_count": sum(1 for r in records if r["effective_verdict"] == "REVIEW_REQUIRED"),
        "clean_count": sum(1 for r in records if r["effective_verdict"] == "REPRODUCED_CLEAN"),
        "audits_by_id": audits_by_id,
        "identifier_map": identifier_map,
        "queue_by_id": queue_by_id,
        "queue_id_map": queue_id_map,
    }
    (data_dir / "api_checks_index.json").write_text(
        json.dumps(api_checks_index, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    api_changes_payload = {
        "schema_version": "academic-audit-public-changes/1",
        "generated_at_utc": api_generated_utc,
        "head_sequence": len(change_events),
        "items": change_events,
    }
    (data_dir / "api_changes.json").write_text(
        json.dumps(api_changes_payload, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    check_index_rows = [
        {
            "id": wid_r,
            "doi": item["doi"],
            "pmcid": item["pmcid"],
            "pmid": item["pmid"],
            "title": item["title"],
            "year": item["pub_year"],
            "journal": item["journal_name"],
            "verdict": item["effective_verdict"],
            "headline_finding_impact": item["headline_finding_impact"],
            "headline_finding_label": item["headline_finding_label"],
            "headline_finding_note": item["headline_finding_note"],
            "is_retracted": item["is_retracted"],
            "prior_scrutiny_status": item["prior_scrutiny_status"],
            "examination_scope": item["examination_scope"],
            "reassessment": item["reassessment"],
            "summary": " ".join(str(item.get("plain_summary") or "").split()),
            "url": f"../audits/{wid_r}/index.html",
        }
        for wid_r, item in audits_by_id.items()
    ]
    (data_dir / "check_index.json").write_text(
        json.dumps(check_index_rows, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    eg_export = build_evidence_guide_records(root)
    (data_dir / "evidence_guide_export.json").write_text(
        json.dumps(eg_export, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    # 2e. Downstream 1-hop and 2-hop citation exposure rollups (offline from catalog/citation_exposure.json)
    cit_exp = net_graph.get("citation_exposure") or {}
    (data_dir / "citation_exposure.json").write_text(
        json.dumps(cit_exp, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    cit_csv_rows: list[dict[str, Any]] = []
    for row in cit_exp.get("by_track") or []:
        cit_csv_rows.append(
            {
                "scope": "track",
                "name": row.get("track", ""),
                "cohort_pmc_n": row.get("catalog_pmc_n", 0),
                "marked_seed_n": row.get("marked_seed_n", 0),
                "hop1_direct_n": row.get("hop1_direct_n", 0),
                "hop1_direct_pct": row.get("hop1_direct_pct", 0.0),
                "within_two_steps_n": row.get("within_two_steps_n", 0),
                "within_two_steps_pct": row.get("within_two_steps_pct", 0.0),
            }
        )
    for row in cit_exp.get("alzheimers_themes") or []:
        cit_csv_rows.append(
            {
                "scope": "alzheimers_theme",
                "name": row.get("theme", ""),
                "cohort_pmc_n": row.get("theme_pmc_n", 0),
                "marked_seed_n": "",
                "hop1_direct_n": row.get("hop1_direct_n", 0),
                "hop1_direct_pct": row.get("hop1_direct_pct", 0.0),
                "within_two_steps_n": row.get("within_two_steps_n", 0),
                "within_two_steps_pct": row.get("within_two_steps_pct", 0.0),
            }
        )
    _write_csv(
        data_dir / "citation_exposure.csv",
        ["scope", "name", "cohort_pmc_n", "marked_seed_n", "hop1_direct_n", "hop1_direct_pct", "within_two_steps_n", "within_two_steps_pct"],
        cit_csv_rows,
    )

    notify_rows: list[dict[str, Any]] = []
    notify_log_path = root / "catalog" / "notifications_log.json"
    if notify_log_path.is_file():
        try:
            n_data = json.loads(notify_log_path.read_text(encoding="utf-8"))
            if isinstance(n_data, dict):
                notify_rows = [ev for ev in (n_data.get("events") or []) if isinstance(ev, dict)]
        except (OSError, json.JSONDecodeError):
            notify_rows = []
    _write_csv(
        data_dir / "notifications.csv",
        ["work_id", "doi", "journal_name", "office_name", "status", "provider", "recorded_at_utc", "message_id", "web_form_url"],
        notify_rows,
    )

    # 3. CATALOG.md
    total_n = len(records)
    finding_n = sum(1 for r in records if r["effective_verdict"] == "FINDING_CONFIRMED")
    inconclusive_n = sum(1 for r in records if r["effective_verdict"] == "INCONCLUSIVE")
    completed_reviews_n = sum(bool(r["reassessment"].get("review")) for r in records)
    review_n = sum(1 for r in records if r["effective_verdict"] == "REVIEW_REQUIRED")
    clean_n = sum(1 for r in records if r["effective_verdict"] == "REPRODUCED_CLEAN")
    open_backlog = [w for w in works if w["id"] not in done_ids]
    work_by_id_map = {w["id"]: w for w in works}

    cat_lines = [
        "# Academic audit catalog",
        "",
        f"Verified audits: {total_n} ({finding_n} confirmed findings, {clean_n} clean controls) | Open cohort works in queue: {len(open_backlog)}",
        "",
        "## Published machine-verified audits",
        "",
    ]
    if records:
        cat_lines.append("| Work ID | Track | Verdict | Codes | Journal | Title | Plain-English Summary | Page |")
        cat_lines.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
        for r in records:
            codes_s = ", ".join(r["verdict_codes"])
            title_s = r["title"].replace("|", "\\|")[:100]
            j_s = r["journal_name"].replace("|", "\\|")
            sum_s = " ".join(str(r.get("plain_summary") or "").split()).replace("|", "\\|")
            cat_lines.append(
                f"| `{r['work_id']}` | `{r['track']}` | `{r['effective_verdict']}` | `{codes_s}` | {j_s} | {title_s} | {sum_s} | [Audit]({PAGES_BASE_URL}/audits/{r['work_id']}/) |"
            )
    else:
        cat_lines.append("No published audits yet.")

    cat_lines.extend(
        [
            "",
            "## Top priority open full-text audit queue",
            "",
            "| Rank | Work ID | Track | Priority (I / D / A) | PMCID / Source | Associations | Title |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ]
    )
    for rnk, item in enumerate(ranked_open_ft[:60], start=1):
        w_obj = work_by_id_map.get(item["work_id"]) or {}
        src_tok = w_obj.get("pmcid") or (f"pdf/{w_obj.get('pub_year', '')}" if w_obj.get("oa_pdf_url") else "")
        tags_s = ", ".join(item["associations"]["association_tags"][:2]).replace("|", " ")
        cat_lines.append(
            f"| {rnk} | `{item['work_id']}` | `{item['track']}` | "
            f"{item['priority_score']:.1f} ({item['impact_score']:.1f}/{item['detection_score']:.1f}/{item['association_score']:.1f}) | "
            f"`{src_tok}` | {tags_s} | {item['title'].replace('|', ' ')[:90]} |"
        )
    (root / "CATALOG.md").write_text("\n".join(cat_lines) + "\n", encoding="utf-8", newline="\n")

    # 4. HTML pages
    random_recs = [r for r in records if r["stratum"] == "stratified_random"]
    random_n = len(random_recs)
    random_find_n = sum(1 for r in random_recs if r["effective_verdict"] == "FINDING_CONFIRMED")
    non_random_n = total_n - random_n
    r_ci_lo, r_ci_hi = wilson_ci(random_find_n, random_n)
    ci_lo, ci_hi = wilson_ci(finding_n, total_n)

    queue_prompt = (
        f"Read {PAGES_BASE_URL}/join.txt and run setup. If I listed papers or a topic below, "
        "add those open-access papers to the repo queue or audit them directly. "
        "Otherwise claim one open paper from the queue and submit a verified audit pull request."
    )
    enqueue_prompt = (
        f"Read {PAGES_BASE_URL}/join.txt, run setup, and use python tools/desk.py enqueue and submit-queue "
        "to add these open-access papers to catalog/works.json via a verified pull request: "
        "[paste DOIs, PMCIDs, open-access PDF URLs, or a research topic]"
    )
    kofi_url = "https://ko-fi.com/O0G82C50DL"
    kofi_widget_html = (
        '<span class="kofi-wrap">'
        "<script type='text/javascript' src='https://storage.ko-fi.com/cdn/widget/Widget_2.js'></script>"
        "<script type='text/javascript'>kofiwidget2.init('Support me on Ko-fi', '#72a4f2', 'O0G82C50DL');kofiwidget2.draw();</script>"
        f'<noscript><a class="btn btn-donate" href="{kofi_url}" target="_blank" rel="noopener noreferrer">Support me on Ko-fi</a></noscript>'
        "</span>"
    )
    byop_public_prompt = (
        f"Read {PAGES_BASE_URL}/join.txt and use python tools/desk.py custom to audit this open-access or openly licensed "
        "paper and submit a verified pull request: [paste PMCID, DOI, arXiv/bioRxiv/OA PDF URL, or openly licensed file path]"
    )
    byop_private_prompt = (
        f"Read {PAGES_BASE_URL}/join.txt and use python tools/desk.py custom --local-only to run a private pre-submission "
        "forensic check on my local manuscript without uploading anything: [paste local file path]"
    )

    assets_dir = docs_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    wc_meta = render_site_wordclouds(records, assets_dir)
    record_author_keys_map = wc_meta.get("record_author_keys") or {}
    record_inst_keys_map = wc_meta.get("record_institution_keys") or {}
    for rec in records:
        rwid = str(rec.get("work_id") or "")
        extra_ik = rec.get("_inst_alias_keys") or []
        if rwid and extra_ik:
            merged_ik = sorted(set(record_inst_keys_map.get(rwid) or []) | set(extra_ik))
            record_inst_keys_map[rwid] = merged_ik

    def _verdict_short_label(code: str) -> str:
        return VERDICT_FILTER_LABELS.get(
            code,
            VERDICT_CODE_LABELS.get(code, code.lower().replace("_", " ")).capitalize(),
        )

    def _format_audit_authors_line(authors: Any) -> str:
        if not isinstance(authors, list):
            return ""
        names = [str(a.get("name") or "").strip() for a in authors if isinstance(a, dict) and str(a.get("name") or "").strip()]
        if not names:
            return ""
        if len(names) <= 4:
            return ", ".join(names)
        return f"{', '.join(names[:4])}, et al."

    def _build_audit_row_html(
        r: dict[str, Any],
        href_prefix: str,
        hidden: bool = False,
        show_authors: bool = False,
    ) -> str:
        raw_wid = str(r["work_id"])
        wid = html.escape(raw_wid)
        trk = html.escape(r["track"])
        verd = html.escape(r["effective_verdict"])
        is_finding = r["effective_verdict"] == "FINDING_CONFIRMED"
        pending = verd in {"REVIEW_REQUIRED","INCONCLUSIVE"}
        status_cls = "status-review" if pending else ("status-finding" if is_finding else "status-clean")
        status_lbl = "INCONCLUSIVE" if verd == "INCONCLUSIVE" else "REVIEW" if pending else ("DISCREPANCY" if is_finding else "PASSED")
        yr_s = f" ({r['pub_year']})" if r.get("pub_year") else ""
        raw_codes = list(r["verdict_codes"])
        active_finding_codes = [c for c in raw_codes if c and c != "REPRODUCED_CLEAN"] if is_finding else []
        active_families = sorted({VERDICT_CODE_FAMILY.get(c, "statistical") for c in active_finding_codes})
        if active_finding_codes:
            finding_inner = "".join(
                f'<button type="button" class="finding-chip" data-pick-filter="code:{html.escape(c)}" '
                f'title="Filter audits by this discrepancy kind">{html.escape(_verdict_short_label(c))}</button>'
                for c in active_finding_codes
            )
        else:
            finding_inner = "Inconclusive" if verd == "INCONCLUSIVE" else "Review required" if pending else "Selected checks passed"
        summary_lines = [ln.strip() for ln in str(r.get("plain_summary") or "").splitlines() if ln.strip()]
        summary_html = "".join(f"<p>{html.escape(ln)}</p>" for ln in summary_lines)
        codes_attr = html.escape(" ".join(raw_codes).lower())
        fcodes_attr = html.escape(" ".join(active_finding_codes))
        fams_attr = html.escape(" ".join(active_families))

        akeys = record_author_keys_map.get(raw_wid) or []
        ikeys = record_inst_keys_map.get(raw_wid) or []
        akeys_attr = html.escape(f"|{'|'.join(akeys)}|" if akeys else "", quote=True)
        ikeys_attr = html.escape(f"|{'|'.join(ikeys)}|" if ikeys else "", quote=True)

        meta_tokens: list[str] = []
        seen_meta: set[str] = set()
        for tok in (
            [str(a.get("name") or "").strip() for a in (r.get("authors") or []) if isinstance(a, dict)]
            + [str(a.get("orcid") or "").strip() for a in (r.get("authors") or []) if isinstance(a, dict)]
            + [str(inst.get("name") or "").strip() for inst in (r.get("institutions") or []) if isinstance(inst, dict)]
            + [str(r.get("doi") or "").strip(), str(r.get("pmcid") or "").strip()]
        ):
            low = tok.lower()
            if low and low not in seen_meta:
                seen_meta.add(low)
                meta_tokens.append(low)
        search_meta_attr = html.escape(" ".join(meta_tokens), quote=True)

        authors_div = ""
        if show_authors:
            au_line = _format_audit_authors_line(r.get("authors"))
            if au_line:
                authors_div = f'<div class="entry-authors">{html.escape(au_line)}</div>'

        href = f"{href_prefix}{wid}/index.html"
        hide_attr = ' style="display:none;"' if hidden else ""
        new_attr = 'data-new-finding="1" ' if r.get("reassessment", {}).get("headline_review", {}).get("new_finding") else ""
        conclusion = r.get("reassessment", {}).get("headline_review", {}).get("conclusion")
        if conclusion:
            new_attr += f'data-conclusion="{html.escape(conclusion)}" '
        impact_status = str(r.get("headline_finding_impact") or "")
        impact_short = str(r.get("headline_finding_short_label") or "")
        impact_label = str(r.get("headline_finding_label") or "")
        impact_css = str(r.get("headline_finding_css") or "")
        tier_val = str(r.get("severity_tier") or "")
        tier_short = str(r.get("severity_tier_short_label") or "")
        tier_label = str(r.get("severity_tier_label") or "")
        tier_css = str(r.get("severity_tier_css") or "")
        prior_flagged = bool(r.get("prior_scrutiny_flagged"))
        prior_status = str(r.get("prior_scrutiny_status") or "")
        prior_short = str(r.get("prior_scrutiny_short_label") or "")
        prior_label = str(r.get("prior_scrutiny_label") or "")
        prior_css = str(r.get("prior_scrutiny_css") or "")
        tier_mark_html = (
            f'<span class="tier-mark {html.escape(tier_css)}" title="{html.escape(tier_label, quote=True)}">'
            f'{html.escape(tier_short)}</span>'
            if is_finding and tier_short
            else ""
        )
        impact_mark_html = (
            f'<span class="impact-mark {html.escape(impact_css)}" title="{html.escape(impact_label, quote=True)}">'
            f'{html.escape(impact_short)}</span>'
            if is_finding and impact_short
            else ""
        )
        prior_mark_html = (
            f'<span class="prior-mark {html.escape(prior_css)}" title="{html.escape(prior_label, quote=True)}">'
            f'{html.escape(prior_short)}</span>'
            if prior_flagged and prior_short
            else ""
        )
        return (
            f'<tr data-track="{trk}" data-verdict="{verd}" data-codes="{codes_attr}" '
            f'data-finding-codes="{fcodes_attr}" data-families="{fams_attr}" '
            f'data-severity-tier="{html.escape(tier_val)}" '
            f'data-headline-impact="{html.escape(impact_status)}" {new_attr}'
            f'data-prior-scrutiny="{html.escape(prior_status)}" '
            f'data-prior-scrutiny-flagged="{"1" if prior_flagged else "0"}" '
            f'data-author-keys="{akeys_attr}" data-inst-keys="{ikeys_attr}" '
            f'data-search-meta="{search_meta_attr}"{hide_attr}>'
            f'<td><span class="status-mark {status_cls}">{status_lbl}</span>'
            f'{tier_mark_html}'
            f'{impact_mark_html}'
            f'{prior_mark_html}'
            f'<a class="mono-id" href="{href}">{wid}</a>'
            f'<div class="entry-track">{trk}</div></td>'
            f'<td><a class="entry-title" href="{href}">{html.escape(r["title"])}</a>'
            f'<div class="entry-venue"><em>{html.escape(r["journal_name"])}</em>{yr_s}</div>'
            f'{authors_div}'
            f'<div class="entry-summary">{summary_html}</div>'
            f'<div class="entry-finding">{finding_inner}</div></td>'
            f"</tr>"
        )

    present_tracks = sorted({r["track"] for r in records if r["track"]})
    all_track_opts = "".join(
        f'<option value="{html.escape(t)}">{html.escape(track_name_map.get(t, t))}</option>'
        for t in present_tracks
    )
    all_audit_rows_html = [_build_audit_row_html(r, "", hidden=False, show_authors=True) for r in records]

    # Build discrepancy-category and specific-discrepancy-kind dropdown options across all completed audits
    code_counts: dict[str, int] = defaultdict(int)
    family_counts: dict[str, int] = defaultdict(int)
    impact_counts: dict[str, int] = defaultdict(int)
    tier_counts: dict[str, int] = defaultdict(int)
    prior_counts: dict[str, int] = defaultdict(int)
    prior_any_n = 0
    prior_none_n = 0
    for r in records:
        if r.get("prior_scrutiny_flagged"):
            prior_any_n += 1
            ps_st = str(r.get("prior_scrutiny_status") or "")
            if ps_st:
                prior_counts[ps_st] += 1
        else:
            prior_none_n += 1
        if r["effective_verdict"] != "FINDING_CONFIRMED":
            continue
        t_st = str(r.get("severity_tier") or "")
        if t_st:
            tier_counts[t_st] += 1
        imp_st = str(r.get("headline_finding_impact") or "")
        if imp_st:
            impact_counts[imp_st] += 1
        fcodes = [c for c in r["verdict_codes"] if c and c != "REPRODUCED_CLEAN"]
        for c in set(fcodes):
            code_counts[c] += 1
        for fam in {VERDICT_CODE_FAMILY.get(c, "statistical") for c in fcodes}:
            family_counts[fam] += 1

    tier_opt_parts = [
        f'<option value="tier:{html.escape(tk)}">{html.escape(SEVERITY_TIER_LABELS[tk])} ({tier_counts[tk]})</option>'
        for tk in VALID_SEVERITY_TIERS
        if tier_counts.get(tk, 0) > 0
    ]
    impact_opt_parts = [
        f'<option value="impact:{html.escape(imp_k)}">{html.escape(HEADLINE_IMPACT_LABELS[imp_k])} ({impact_counts[imp_k]})</option>'
        for imp_k in VALID_HEADLINE_IMPACTS
        if impact_counts.get(imp_k, 0) > 0
    ]
    headline_reviews = [r["reassessment"]["headline_review"] for r in records if r["reassessment"].get("headline_review")]
    newly_flagged = sum(x["new_finding"] for x in headline_reviews)
    if newly_flagged:
        impact_opt_parts.append(f'<option value="new_findings">Previously passed, now flagged ({newly_flagged})</option>')
    from assessment import CONCLUSIONS
    conclusions_n = Counter(r["conclusion"] for r in headline_reviews if r.get("conclusion"))
    conclusion_links = ""
    if conclusions_n:
        impact_opt_parts.append(f'<option value="conclusion:all">All follow-ups ({sum(conclusions_n.values())})</option>')
        for key, label in CONCLUSIONS.items():
            impact_opt_parts.append(f'<option value="conclusion:{key}">{label} ({conclusions_n[key]})</option>')
        conclusion_links = ('<p class="summary-note"><a href="methods/#conclusions">Data and code review</a> &middot; ' +
            " &middot; ".join(f'<a href="audits/?filter=conclusion:{k}">{conclusions_n[k]} {k}</a>' for k in CONCLUSIONS) + '</p>')
    prior_opt_parts = [
        f'<option value="prior:any">Any prior retraction, EOC, or scrutiny ({prior_any_n})</option>'
    ] + [
        f'<option value="prior:{html.escape(pk)}">{html.escape(PRIOR_SCRUTINY_LABELS[pk])} ({prior_counts[pk]})</option>'
        for pk in VALID_PRIOR_SCRUTINY_STATUSES
        if prior_counts.get(pk, 0) > 0
    ] + [
        f'<option value="prior:none">No prior scrutiny documented ({prior_none_n})</option>'
    ]
    fam_opt_parts = [
        f'<option value="family:{html.escape(fk)}">{html.escape(flbl)} ({family_counts[fk]})</option>'
        for fk, flbl in FAMILY_LABELS
        if family_counts.get(fk, 0) > 0
    ]
    code_opt_parts = [
        f'<option value="code:{html.escape(code)}">{html.escape(_verdict_short_label(code))} ({cnt})</option>'
        for code, cnt in sorted(code_counts.items(), key=lambda kv: (-kv[1], _verdict_short_label(kv[0])))
    ]
    verdict_filter_options_html = (
        f'<option value="">All findings &amp; controls ({total_n})</option>'
        f'<optgroup label="Overall verdict">'
        f'<option value="FINDING_CONFIRMED">Any discrepancy confirmed ({finding_n})</option>'
        f'<option value="INCONCLUSIVE">Inconclusive ({inconclusive_n})</option>'
        f'<option value="REVIEW_REQUIRED">Review required ({review_n})</option>'
        f'<option value="REPRODUCED_CLEAN">Selected checks passed ({clean_n})</option>'
        f'</optgroup>'
        + (f'<optgroup label="Severity tier">{"".join(tier_opt_parts)}</optgroup>' if tier_opt_parts else "")
        + (f'<optgroup label="Headline finding impact">{"".join(impact_opt_parts)}</optgroup>' if impact_opt_parts else "")
        + f'<optgroup label="Prior scrutiny status">{"".join(prior_opt_parts)}</optgroup>'
        + (f'<optgroup label="Discrepancy category">{"".join(fam_opt_parts)}</optgroup>' if fam_opt_parts else "")
        + (f'<optgroup label="Specific discrepancy kind">{"".join(code_opt_parts)}</optgroup>' if code_opt_parts else "")
    )

    home_audit_limit = 25
    home_audit_visible_n = min(home_audit_limit, len(records))
    home_audit_rows_html = [
        _build_audit_row_html(r, "audits/", hidden=(idx >= home_audit_limit))
        for idx, r in enumerate(records)
    ]
    track_opts = all_track_opts
    home_queue_limit = 25
    home_queue_items = ranked_open_ft[:home_queue_limit]
    home_queue_trs: list[str] = []
    home_q_tracks = sorted({x["track"] for x in home_queue_items if x["track"]})
    home_q_track_opts = "".join(
        f'<option value="{html.escape(t)}">{html.escape(track_name_map.get(t, t))}</option>'
        for t in home_q_tracks
    )
    for rnk, item in enumerate(home_queue_items, start=1):
        assoc = item["associations"]
        has_finding_link = "1" if assoc["confirmed_links"] else "0"
        has_cluster = "1" if (assoc["related_catalog_counts"]["same_team"] or assoc["related_catalog_counts"]["same_author"]) else "0"
        assoc_parts: list[str] = []
        for cl in assoc["confirmed_links"][:2]:
            aw = html.escape(cl["audited_work_id"])
            rel = html.escape(cl["relation"].replace("_", " "))
            ent = html.escape(cl["entity"])
            assoc_parts.append(
                f'Linked to <a href="audits/{aw}/index.html">{aw}</a> ({rel}: {ent})'
            )
        if assoc["related_work_ids"]:
            sibs = ", ".join(html.escape(s) for s in assoc["related_work_ids"][:3])
            assoc_parts.append(f"Cluster: {sibs}")
        assoc_line = f'<div class="entry-assoc">{"; ".join(assoc_parts)}</div>' if assoc_parts else ""
        wid_q = item["work_id"]
        wid_esc = html.escape(wid_q)
        co_prompt = (
            f"Read {PAGES_BASE_URL}/join.txt, run python tools/desk.py setup, check out paper {wid_q} "
            f"with python tools/desk.py checkout {wid_q}, audit it, and submit a verified pull request."
        )
        reserve_url = (
            f"{REPO_URL}/issues/new?template=checkout.yml&title=%5BCLAIM%5D+{wid_esc}&work_id={wid_esc}"
        )
        co_bar = (
            f'<div class="co-bar" data-checkout-slot="{wid_esc}">'
            f'<span class="co-pill is-open" data-checkout-badge="{wid_esc}">Available</span>'
            f'<button type="button" class="co-act" data-copy="{html.escape(co_prompt, quote=True)}">Copy checkout prompt</button>'
            f'<a class="co-act" href="{reserve_url}" target="_blank" rel="noopener noreferrer">Reserve on GitHub (6h)</a>'
            f"</div>"
        )
        home_queue_trs.append(
            f'<tr data-work-id="{wid_esc}" data-checked-out="0" data-track="{html.escape(item["track"])}" data-finding="{has_finding_link}" data-cluster="{has_cluster}">'
            f'<td class="score-col">'
            f'<div class="score-val">{item["priority_score"]:.1f}</div>'
            f'<div class="score-rank">#{rnk}</div>'
            f'<div class="score-parts" title="Impact / Detection / Association">'
            f'{item["impact_score"]:.0f}/{item["detection_score"]:.0f}/{item["association_score"]:.0f}</div></td>'
            f'<td><div class="entry-title">{html.escape(item["title"])}</div>'
            f'<div class="entry-venue"><em>{html.escape(item["journal_name"])}</em> ({item["pub_year"]}, {item["cited_by_count"]:,} citations)</div>'
            f'<div class="entry-meta">{wid_esc} ({html.escape(item["track"])})</div>'
            f"{assoc_line}{co_bar}</td>"
            f"</tr>"
        )

    finding_pct = 100.0 * (finding_n / total_n) if total_n else 0.0
    random_pct = 100.0 * (random_find_n / random_n) if random_n else 0.0

    site_json_ld = json.dumps(
        {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "WebSite",
                    "@id": f"{PAGES_BASE_URL}/#website",
                    "url": f"{PAGES_BASE_URL}/",
                    "name": "Academic Audit",
                    "description": "Crowdsourced, machine-verified computational forensics for open-access scientific, humanities, and historical law review scholarship.",
                    "inLanguage": "en",
                },
                {
                    "@type": "Dataset",
                    "@id": f"{PAGES_BASE_URL}/#dataset",
                    "name": "Academic Audit Open Computational Forensics Dataset",
                    "description": "Machine-verified computational audits, statistical consistency checks, plagiarism and conflict-of-interest checks, trial registry comparisons, and Wilson 95% confidence interval rollups across active and expanding academic disciplines.",
                    "url": f"{PAGES_BASE_URL}/",
                    "license": "https://creativecommons.org/publicdomain/zero/1.0/",
                    "isAccessibleForFree": True,
                    "keywords": [
                        "computational forensics",
                        "reproducibility",
                        "open science",
                        "statistical consistency",
                        "clinical trials",
                        "meta-science",
                    ],
                    "creator": {
                        "@type": "Organization",
                        "name": "Academic Audit",
                        "url": f"{PAGES_BASE_URL}/",
                        "sameAs": [REPO_URL],
                    },
                    "distribution": [
                        {
                            "@type": "DataDownload",
                            "encodingFormat": "application/x-ndjson",
                            "contentUrl": f"{PAGES_BASE_URL}/data/audits.jsonl",
                        },
                        {
                            "@type": "DataDownload",
                            "encodingFormat": "text/csv",
                            "contentUrl": f"{PAGES_BASE_URL}/data/by_journal.csv",
                        },
                        {
                            "@type": "DataDownload",
                            "encodingFormat": "text/csv",
                            "contentUrl": f"{PAGES_BASE_URL}/data/by_subfield.csv",
                        },
                        {
                            "@type": "DataDownload",
                            "encodingFormat": "text/csv",
                            "contentUrl": f"{PAGES_BASE_URL}/data/by_institution.csv",
                        },
                        {
                            "@type": "DataDownload",
                            "encodingFormat": "text/csv",
                            "contentUrl": f"{PAGES_BASE_URL}/data/by_taxonomy.csv",
                        },
                        {
                            "@type": "DataDownload",
                            "encodingFormat": "text/csv",
                            "contentUrl": f"{PAGES_BASE_URL}/data/priority_queue.csv",
                        },
                        {
                            "@type": "DataDownload",
                            "encodingFormat": "application/json",
                            "contentUrl": f"{PAGES_BASE_URL}/data/network_graph.json",
                        },
                        {
                            "@type": "DataDownload",
                            "encodingFormat": "text/csv",
                            "contentUrl": f"{PAGES_BASE_URL}/data/network_clusters.csv",
                        },
                        {
                            "@type": "DataDownload",
                            "encodingFormat": "application/json",
                            "contentUrl": f"{PAGES_BASE_URL}/data/citation_exposure.json",
                        },
                    ],
                },
            ],
        },
        ensure_ascii=False,
    )

    index_extra_head = (
        '<link rel="alternate" type="text/plain" href="join.txt" title="Agent operational runbook">\n'
        + _social_meta_html(
            title="Academic Audit | Machine-Verified Audits of Academia",
            description="Auditing published academic research for statistical errors, plagiarism, undisclosed conflicts of interest, and trial registry mismatches, with formal author rebuttals published alongside every record.",
            page_url=f"{PAGES_BASE_URL}/",
            image_url=f"{PAGES_BASE_URL}/assets/og-main.png?v={SOCIAL_CARD_VER}",
            image_alt="Academic Audit live verified audit statistics and spare coding-agent call to action",
        )
        + f'\n<script type="application/ld+json">{site_json_ld}</script>'
    )

    net_regions = net_graph.get("regions") or []
    active_regions = [r for r in net_regions if r.get("status") != "frontier"]
    n_active_areas = len(active_regions) or len(tracks_list) or 10
    n_frontier_areas = max(0, len(net_regions) - len(active_regions))
    if net_regions:
        def _reg_stat_html(reg: dict[str, Any]) -> str:
            if reg.get("status") == "frontier":
                return '<span class="net-center-stat">Open frontier</span>'
            if reg["audited_count"] > 0:
                cls = "is-finding" if reg["heat_polarity"] > 0.15 else ("is-clean" if reg["heat_polarity"] < -0.15 else "")
                return f'<span class="net-center-stat {cls}">{reg["finding_count"]}F / {reg["clean_count"]}C</span>'
            return f'<span class="net-center-stat">{reg["catalog_total"]:,} queued</span>'

        home_centers_lis = "".join(
            f'<li><button type="button" class="net-focus-link" data-map-focus="home-network-canvas" data-region-id="{html.escape(reg["id"], quote=True)}">'
            f'{html.escape(reg["label"])}</button>{_reg_stat_html(reg)}</li>'
            for reg in active_regions
        )
    else:
        home_centers_lis = '<li><span>No academic subjects mapped yet.</span></li>'

    home_net_js = _network_canvas_js(
        canvas_id="home-network-canvas",
        inspector_id="home-network-inspector",
        prefix="",
        compact=True,
        data_script_id="home-network-graph-data",
    )
    net_embedded_json = net_graph_json_str.replace("</", "<\\/")

    def _wc_card_html(title: str, link_href: str, link_label: str, info: dict[str, Any], noun_pl: str, filter_param: str) -> str:
        top_items = info.get("top_items") or []
        top_names = ", ".join(x["label"] for x in top_items[:5])
        alt_txt = f"Word cloud of {noun_pl} on headline-affected discrepancy papers" + (f", led by {top_names}." if top_names else ".")
        top_rows = "".join(
            f'<tr><td><a href="audits/index.html?{filter_param}={urllib.parse.quote(str(x["key"]).lower())}&label={urllib.parse.quote(x["label"])}&filter=impact:affects_headline">{html.escape(x["label"])}</a></td>'
            f'<td class="sum-val is-finding">{int(x["finding_count"])} / {int(x["audited_count"])}</td></tr>'
            for x in top_items
        )
        top_block = (
            f'<details class="wc-top"><summary>Top {len(top_items)} {noun_pl} by headline-affected findings (affects headline / audited)</summary>'
            f'<table class="ledger-summary" aria-label="Top {html.escape(noun_pl)} by headline-affected findings">'
            f'<tbody>{top_rows}</tbody></table></details>'
            if top_rows
            else ""
        )
        return (
            f'<article class="wc-card">'
            f'<div class="wc-head"><h2>{html.escape(title)}</h2>'
            f'<a href="{link_href}">{html.escape(link_label)} &rarr;</a></div>'
            f'<p class="wc-meta">{int(info["finding_papers"]):,} headline-affected papers &middot; '
            f'{int(info["total_mentions"]):,} {noun_pl[:-1]} mentions &middot; '
            f'{int(info["unique_entities"]):,} unique ({int(info["multi_paper_entities"]):,} on 2+ papers; size = headline-affected count)</p>'
            f'<img class="wc-img" src="assets/{html.escape(info["filename"])}?v={html.escape(info["sha8"])}" '
            f'width="1600" height="840" loading="eager" alt="{html.escape(alt_txt, quote=True)}">'
            f'{top_block}'
            f'</article>'
        )

    wc_authors_html = _wc_card_html(
        "Authors on headline-affected papers",
        "authors/index.html",
        "All authors",
        wc_meta["authors"],
        "authors",
        "author",
    )
    wc_insts_html = _wc_card_html(
        "Institutions on headline-affected papers",
        "institutions/index.html",
        "All institutions",
        wc_meta["institutions"],
        "institutions",
        "institution",
    )

    index_body = f"""<section class="universal-lookup" aria-label="Look up any academic paper">
  <div class="intro">
    <p class="eyebrow">Open research verification</p>
    <h1>Machine-Verified Audits of Academia</h1>
    <p class="explain">Search published papers to see which claims were checked, what the evidence showed, and how the authors responded.</p>
    <form id="universal-lookup-form" class="lookup-bar" autocomplete="off">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/></svg>
      <input id="universal-lookup-input" type="search" required aria-label="Look up any paper by DOI, PMID, PMCID, arXiv ID, or title" placeholder="Paper title, DOI, or ID">
      <button type="submit" class="btn">Check paper</button>
    </form>
    <p class="lookup-hint">Also accepts PMID, PMCID, and arXiv IDs. <a href="about/index.html">How audits work</a> &middot; <a href="check/index.html">Check a reference list</a></p>
  </div>
  <div id="universal-lookup-result" class="lookup-result" hidden aria-live="polite"></div>
</section>
<section aria-label="Audit statistics" class="stats">
  <dl>
    <div><dt>Completed audits</dt><dd>{total_n:,}</dd></div>
    <div><dt>Confirmed discrepancies</dt><dd>{finding_n:,}</dd></div>
{f'<div><dt><a href="audits/?filter=INCONCLUSIVE">Inconclusive</a></dt><dd>{inconclusive_n:,}</dd></div>' if inconclusive_n else ''}
{f'<div><dt><a href="audits/?filter=REVIEW_REQUIRED">Review required</a></dt><dd>{review_n:,}</dd></div>' if review_n else ''}
    <div><dt>Selected checks passed</dt><dd>{clean_n:,}</dd></div>
    <div><dt>Papers in queue</dt><dd>{len(ranked_open_ft):,}</dd></div>
  </dl>
  {f'<p class="summary-note"><a href="methods/#headline-reviews">{len(headline_reviews)} headline reviews</a> &middot; <a href="audits/?filter=impact:affects_headline">{impact_counts.get("affects_headline", 0)} papers with affected claims</a> &middot; <a href="audits/?filter=new_findings">{newly_flagged} previously passed</a></p>' if headline_reviews else ''}
  {conclusion_links}
  <details><summary>Completed audit breakdown</summary>
    <table class="ledger-summary" aria-label="Archive summary counts">
      <tbody>
        <tr><td>Completed verified audits</td><td class="sum-val">{total_n}</td></tr>
        <tr><td>Confirmed discrepancies</td><td class="sum-val is-finding">{finding_n} ({finding_pct:.1f}%)</td></tr>
        <tr><td>&nbsp;&nbsp;Tier 1 (headline / structural / integrity)</td><td class="sum-val is-finding">{tier_counts.get('tier1_headline_structural', 0)}</td></tr>
        <tr><td>&nbsp;&nbsp;Tier 2 (table / statistical arithmetic)</td><td class="sum-val">{tier_counts.get('tier2_table_arithmetic', 0)}</td></tr>
        <tr><td>&nbsp;&nbsp;Tier 3 (minor rounding / NHST drift)</td><td class="sum-val">{tier_counts.get('tier3_minor_rounding', 0)}</td></tr>
        <tr><td>Inconclusive</td><td class="sum-val">{inconclusive_n}</td></tr>
        <tr><td>Review required</td><td class="sum-val">{review_n}</td></tr>
        <tr><td>Selected checks passed</td><td class="sum-val is-clean">{clean_n}</td></tr>
        <tr><td>Prior retraction, EOC, or scrutiny</td><td class="sum-val">{prior_any_n}</td></tr>
        <tr><td>Catalog-tagged cohort (N={random_n})</td><td class="sum-val">{random_find_n}/{random_n} ({random_pct:.1f}%)</td></tr>
        <tr><td>Open full-text queue</td><td class="sum-val">{len(ranked_open_ft):,} of {len(open_backlog):,} cataloged</td></tr>
      </tbody>
    </table>
    <p class="summary-note"><a href="methods/#reassessment">View the reassessment and {completed_reviews_n:,} completed reviews</a>. These figures describe completed audits only. Priority selection and noncompletion limit generalization. The catalog cohort excludes {non_random_n} papers with other tags.</p>
  </details>
</section>
<section class="wordcloud-band" aria-label="Author and institution word clouds">
  <div class="wc-grid">
    {wc_authors_html}
    {wc_insts_html}
  </div>
</section>
<section class="network-home-band" aria-labelledby="network-home-heading">
  <div class="col-head">
    <h2 id="network-home-heading">Audit Map</h2>
    <a href="network/index.html">Explore full map &rarr;</a>
  </div>
  <p class="col-note">Select a subject to explore {net_summary['institution_nodes']} institutions and {net_summary['researcher_nodes']} researchers across {n_active_areas} active research areas. Queued papers have no verdict.</p>
  <div class="network-workspace is-compact">
    <div class="network-stage">
      <canvas id="home-network-canvas" aria-label="Interactive Audit Map of academic subjects, institutions, and researchers"></canvas>
      <div id="home-network-canvas-lod" class="net-lod-hint"></div>
      <div id="home-network-canvas-tooltip" class="net-tooltip" role="tooltip"></div>
      <div class="net-toolbar">
        <button type="button" id="home-network-canvas-zin" title="Zoom in">+</button>
        <button type="button" id="home-network-canvas-zout" title="Zoom out">-</button>
        <button type="button" id="home-network-canvas-reset" title="Reset view">Reset</button>
      </div>
      <div class="net-legend">
        <span class="net-leg-item"><span class="net-swatch circle-find"></span>Discrepancy</span>
        <span class="net-leg-item"><span class="net-swatch circle-clean"></span>Clean</span>
        <span class="net-leg-item"><span class="net-swatch circle-queue"></span>Queued lead</span>
        <span class="net-leg-item"><span class="net-swatch sq-inst"></span>Institution</span>
        <span class="net-leg-item"><span class="net-swatch diamond-res"></span>Researcher</span>
      </div>
    </div>
    <aside id="home-network-inspector" class="network-inspector" aria-label="Academic subject and hub inspector">
      <div>
        <div class="net-ins-eyebrow is-finding">Academic subjects</div>
        <h3 class="net-ins-title">Zoom from subjects to researchers</h3>
        <p class="net-ins-meta">Click any subject below or scroll to zoom into institutions and researchers inside each discipline.</p>
        <ul class="net-center-list">{home_centers_lis}</ul>
      </div>
      <div class="net-ins-actions">
        <a class="btn" href="network/index.html">Open full explorer</a>
        <a class="btn btn-sec" href="data/network_clusters.csv">Download CSV</a>
        <a class="btn btn-sec" href="data/network_graph.json">JSON</a>
      </div>
    </aside>
  </div>
</section>
  <aside class="prompt-sheet" aria-label="Contribute with a coding agent">
    <h2 class="sheet-title">Run an audit with a coding agent</h2>
    <p class="sheet-copy">Paste this prompt into Claude Code, Codex, Antigravity, or Cursor to audit a queued paper or add new open-access papers.</p>
    <pre class="prompt-text">{html.escape(queue_prompt)}</pre>
    <div class="sheet-actions">
      <a class="cta-mega" href="help/index.html">Read the contributor guide</a>
      <button type="button" class="btn btn-sec" data-copy="{html.escape(queue_prompt, quote=True)}">Copy prompt</button>
      <a class="btn btn-sec" href="help/index.html#bring-your-own-paper">Check a draft</a>
    </div>
    <div class="sheet-foot">
      <span>Support open verification</span>
      {kofi_widget_html}
    </div>
  </aside>
<div class="dual-ledger">
  <section class="col-left" aria-labelledby="completed-audits">
    <div class="col-head">
      <h2 id="completed-audits">Completed audits ({total_n})</h2>
    </div>
    <p class="col-note">Up to {home_audit_limit} completed audits shown below, filterable by discrepancy kind or track across all {total_n:,} verified audits. Our base-branch Python kernel re-executes every check from raw public sources before a pull request can merge.</p>
    <div class="index-filters">
      <select id="audit-track" aria-label="Filter completed audits by track"><option value="">All tracks</option>{track_opts}</select>
      <select id="audit-verdict" aria-label="Filter completed audits by discrepancy kind or verdict">{verdict_filter_options_html}</select>
      <input id="audit-search" type="search" placeholder="Search papers, authors, journals, or kinds...">
      <span id="audit-count" class="index-count"></span>
    </div>
    <table id="audits-table" class="docket">
      <thead><tr><th style="width:136px;">Audit ID</th><th>Paper and finding</th></tr></thead>
      <tbody>{"".join(home_audit_rows_html) if home_audit_rows_html else '<tr><td colspan="2">No published audits yet.</td></tr>'}</tbody>
    </table>
    <p id="home-audit-foot" class="col-foot">Showing {home_audit_visible_n} of {total_n:,} completed audits.</p>
    <div class="btn-row">
      <a id="home-browse-audits-btn" class="btn btn-sec" href="audits/index.html">Browse all {total_n:,} audits</a>
      <a class="btn btn-sec" href="data/audits.jsonl">Download audits.jsonl</a>
    </div>
  </section>
  <section class="col-right" aria-labelledby="priority-queue">
    <div class="col-head">
      <h2 id="priority-queue">Priority audit queue ({len(ranked_open_ft):,})</h2>
    </div>
    <p class="col-note">The {len(home_queue_trs)} highest-ranked open papers, scored 0&ndash;100 on citation reach, checkable tables or data, and severity-weighted links to earlier findings. {home_adaptive_line} Check out a paper before auditing so two people do not duplicate work (6-hour leases auto-expire).</p>
    <div id="live-checkouts-banner" class="checkout-banner" aria-live="polite">
      <div class="checkout-banner-list">Checking live GitHub checkout leases...</div>
      <button type="button" class="co-refresh" id="live-checkouts-refresh">Refresh</button>
    </div>
    <div class="index-filters">
      <select id="hq-track" aria-label="Filter queue by track"><option value="">All tracks</option>{home_q_track_opts}</select>
      <select id="hq-assoc" aria-label="Filter queue by status or association">
        <option value="">All top {len(home_queue_trs)}</option>
        <option value="available">Available (not checked out)</option>
        <option value="checked_out">Checked out right now</option>
        <option value="finding">Prior-finding link</option>
        <option value="cluster">Shared author or team</option>
      </select>
      <input id="hq-search" type="search" placeholder="Search queued papers...">
      <span id="hq-summary" class="index-count"></span>
    </div>
    <table id="home-queue-table" class="docket">
      <thead><tr><th class="num-col" style="width:84px;">Score</th><th>Queued paper</th></tr></thead>
      <tbody>{"".join(home_queue_trs) if home_queue_trs else '<tr><td colspan="2">No open full-text works queued.</td></tr>'}</tbody>
    </table>
    <p class="col-foot">Showing {len(home_queue_trs)} of {len(ranked_open_ft):,} open papers with full text.</p>
    <div class="btn-row">
      <a id="home-browse-queue-btn" class="btn btn-sec" href="queue/index.html">Browse top 250 queue</a>
      <a class="btn btn-sec" href="data/priority_queue.csv">Download top 1,000 CSV</a>
    </div>
  </section>
</div>
<script>
(function() {{
  var tSel = document.getElementById('audit-track');
  var vSel = document.getElementById('audit-verdict');
  var qInp = document.getElementById('audit-search');
  var cnt = document.getElementById('audit-count');
  var foot = document.getElementById('home-audit-foot');
  var browseBtn = document.getElementById('home-browse-audits-btn');
  var auditsTable = document.getElementById('audits-table');
  var HOME_AUDIT_LIMIT = {home_audit_limit};
  function matchesVerdictFilter(row, val) {{
    if (!val) return true;
    if (val === 'FINDING_CONFIRMED' || val === 'INCONCLUSIVE' || val === 'REVIEW_REQUIRED' || val === 'REPRODUCED_CLEAN') return row.getAttribute('data-verdict') === val;
    if (val === 'prior:any') return row.getAttribute('data-prior-scrutiny-flagged') === '1';
    if (val === 'prior:none') return row.getAttribute('data-prior-scrutiny-flagged') !== '1';
    if (val.indexOf('prior:') === 0) return row.getAttribute('data-prior-scrutiny') === val.slice(6);
    if (val.indexOf('tier:') === 0) return row.getAttribute('data-severity-tier') === val.slice(5);
    if (val === 'conclusion:all') return row.hasAttribute('data-conclusion');
    if (val.indexOf('conclusion:') === 0) return row.getAttribute('data-conclusion') === val.slice(11);
    if (val === 'new_findings') return row.getAttribute('data-new-finding') === '1';
    if (val.indexOf('impact:') === 0) return row.getAttribute('data-headline-impact') === val.slice(7);
    if (val.indexOf('family:') === 0) return (' ' + (row.getAttribute('data-families') || '') + ' ').indexOf(' ' + val.slice(7) + ' ') !== -1;
    if (val.indexOf('code:') === 0) return (' ' + (row.getAttribute('data-finding-codes') || '') + ' ').indexOf(' ' + val.slice(5) + ' ') !== -1;
    return row.getAttribute('data-verdict') === val;
  }}
  function applyAudits() {{
    var t = tSel.value, v = vSel.value, q = (qInp.value || '').toLowerCase().trim();
    var rows = document.querySelectorAll('#audits-table tbody tr[data-track]');
    var matched = 0, shown = 0;
    for (var i = 0; i < rows.length; i++) {{
      var r = rows[i];
      var hay = (r.textContent + ' ' + (r.getAttribute('data-codes') || '') + ' ' + (r.getAttribute('data-search-meta') || '')).toLowerCase();
      var ok = (!t || r.getAttribute('data-track') === t) && matchesVerdictFilter(r, v) && (!q || hay.indexOf(q) !== -1);
      if (ok) {{
        matched++;
        if (shown < HOME_AUDIT_LIMIT) {{
          r.style.display = '';
          shown++;
        }} else {{
          r.style.display = 'none';
        }}
      }} else {{
        r.style.display = 'none';
      }}
    }}
    cnt.textContent = shown + '/' + matched;
    if (foot) {{
      if (!t && !v && !q) {{
        foot.textContent = 'Showing ' + shown + ' of ' + rows.length.toLocaleString() + ' completed audits.';
      }} else {{
        foot.textContent = 'Showing ' + shown + ' of ' + matched.toLocaleString() + ' matching audits (' + rows.length.toLocaleString() + ' total).';
      }}
    }}
    var chips = auditsTable ? auditsTable.querySelectorAll('.finding-chip[data-pick-filter]') : [];
    for (var c = 0; c < chips.length; c++) {{
      chips[c].classList.toggle('is-active', chips[c].getAttribute('data-pick-filter') === v);
    }}
    if (browseBtn) {{
      var params = new URLSearchParams();
      if (v) params.set('filter', v);
      if (t) params.set('track', t);
      if (q) params.set('q', q);
      var qs = params.toString();
      browseBtn.setAttribute('href', qs ? ('audits/index.html?' + qs) : 'audits/index.html');
    }}
  }}
  if (auditsTable) {{
    auditsTable.addEventListener('click', function(ev) {{
      var btn = ev.target && ev.target.closest ? ev.target.closest('.finding-chip[data-pick-filter]') : null;
      if (!btn) return;
      var pick = btn.getAttribute('data-pick-filter') || '';
      vSel.value = (vSel.value === pick) ? '' : pick;
      applyAudits();
    }});
  }}
  tSel.addEventListener('change', applyAudits);
  vSel.addEventListener('change', applyAudits);
  qInp.addEventListener('input', applyAudits);
  applyAudits();

  var qtSel = document.getElementById('hq-track');
  var qaSel = document.getElementById('hq-assoc');
  var qqInp = document.getElementById('hq-search');
  var qSum = document.getElementById('hq-summary');
  var qBrowseBtn = document.getElementById('home-browse-queue-btn');
  function applyQueue() {{
    var t = qtSel.value, a = qaSel.value, q = (qqInp.value || '').toLowerCase().trim();
    var rows = document.querySelectorAll('#home-queue-table tbody tr[data-track]');
    var shown = 0;
    for (var i = 0; i < rows.length; i++) {{
      var r = rows[i];
      var okT = !t || r.getAttribute('data-track') === t;
      var okA = true;
      if (a === 'finding') okA = r.getAttribute('data-finding') === '1';
      else if (a === 'cluster') okA = r.getAttribute('data-cluster') === '1';
      else if (a === 'available') okA = r.getAttribute('data-checked-out') !== '1';
      else if (a === 'checked_out') okA = r.getAttribute('data-checked-out') === '1';
      var okQ = !q || r.textContent.toLowerCase().indexOf(q) !== -1;
      var vis = okT && okA && okQ;
      r.style.display = vis ? '' : 'none';
      if (vis) shown++;
    }}
    qSum.textContent = shown + '/' + rows.length;
    if (qBrowseBtn) {{
      var qParams = new URLSearchParams();
      if (t) qParams.set('track', t);
      if (a) qParams.set('status', a);
      if (q) qParams.set('q', q);
      var qQs = qParams.toString();
      qBrowseBtn.setAttribute('href', qQs ? ('queue/index.html?' + qQs) : 'queue/index.html');
    }}
  }}
  window.__ACA_APPLY_QUEUE = applyQueue;
  qtSel.addEventListener('change', applyQueue);
  qaSel.addEventListener('change', applyQueue);
  qqInp.addEventListener('input', applyQueue);
  applyQueue();

  // Universal paper lookup across verified audits, priority queue, and OpenAlex
  var ulForm = document.getElementById('universal-lookup-form');
  var ulInput = document.getElementById('universal-lookup-input');
  var ulRes = document.getElementById('universal-lookup-result');
  var cachedIndex = null;
  function escH(s) {{
    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }}
  function cleanDoiStr(raw) {{
    return String(raw || '').trim().replace(/^https?:\\/\\/(?:dx\\.)?doi\\.org\\//i, '').replace(/^doi:\\s*/i, '').replace(/[.,;:)]+$/, '').toLowerCase();
  }}
  function buildAgentPrompt(work, queueEntry) {{
    if (queueEntry && queueEntry.work_id) {{
      return 'Read {PAGES_BASE_URL}/join.txt, run python tools/desk.py setup, check out paper ' + queueEntry.work_id + ' with python tools/desk.py checkout ' + queueEntry.work_id + ', audit it, and submit a verified pull request.';
    }}
    var doi = work && work.doi ? cleanDoiStr(work.doi) : '';
    if (doi) {{
      var tail = (work && work.is_oa === false)
        ? ' (if paywalled and you hold author or copy rights, add --local-only --file <path>)'
        : '';
      return 'Read {PAGES_BASE_URL}/join.txt, run python tools/desk.py setup, then audit DOI ' + doi + ' with python tools/desk.py custom --doi ' + doi + ' and submit a verified pull request' + tail + '.';
    }}
    return 'Read {PAGES_BASE_URL}/join.txt and run python tools/desk.py next to audit a queued paper.';
  }}
  function loadLocalIndex() {{
    if (cachedIndex) return Promise.resolve(cachedIndex);
    return fetch('data/api_checks_index.json').then(function(r) {{ return r.ok ? r.json() : null; }}).then(function(d) {{
      cachedIndex = d;
      return d;
    }}).catch(function() {{ return null; }});
  }}
  function fallbackLookup(query) {{
    var q = String(query || '').trim();
    return loadLocalIndex().then(function(idx) {{
      var key = '';
      var doiMatch = q.match(/(10\\.\\d{{4,9}}\\/[-._;()\\/:A-Za-z0-9]+)/i);
      var pmcMatch = q.match(/\\b(PMC\\d+)\\b/i);
      var axMatch = q.match(/(?:arxiv[:\\/\\s]+)?(\\d{{4}}\\.\\d{{4,5}})(?:v\\d+)?/i);
      var oaMatch = q.match(/\\b(W\\d{{6,}})\\b/i);
      if (doiMatch) key = 'doi:' + cleanDoiStr(doiMatch[1]);
      else if (pmcMatch) key = 'pmcid:' + pmcMatch[1].toLowerCase();
      else if (/^\\d{{6,9}}$/.test(q)) key = 'pmid:' + q.replace(/^0+/, '');
      else if (axMatch) key = 'arxiv:' + axMatch[1].toLowerCase();
      else if (oaMatch) key = 'openalex:' + oaMatch[1].toLowerCase();
      else if (/^[a-z]{{3,6}}-[a-z0-9-]+$/i.test(q)) key = 'work_id:' + q.toLowerCase();

      if (idx && key) {{
        var hits = (idx.identifier_map || {{}})[key];
        if (hits && hits.length) {{
          var audits = hits.map(function(h) {{
            var a = (idx.audits_by_id || {{}})[h.work_id];
            return a ? Object.assign({{}}, a, {{ match_relation: h.match_relation }}) : null;
          }}).filter(Boolean);
          if (audits.length) {{
            return {{ status: 'audited', query: q, audits: audits, work: audits[0], request_count: 0 }};
          }}
        }}
        var qwid = (idx.queue_id_map || {{}})[key];
        if (qwid && idx.queue_by_id && idx.queue_by_id[qwid]) {{
          var qe = idx.queue_by_id[qwid];
          return {{ status: 'queued', query: q, audits: [], queue_entry: qe, work: qe, request_count: qe.request_count || 0 }};
        }}
      }}
      var oaUrl = '';
      if (doiMatch) oaUrl = 'https://api.openalex.org/works/' + encodeURIComponent('https://doi.org/' + cleanDoiStr(doiMatch[1]));
      else if (pmcMatch) oaUrl = 'https://api.openalex.org/works?filter=ids.pmcid:' + encodeURIComponent('https://www.ncbi.nlm.nih.gov/pmc/articles/' + pmcMatch[1].toUpperCase()) + '&per-page=1';
      else if (/^\\d{{6,9}}$/.test(q)) oaUrl = 'https://api.openalex.org/works/pmid:' + q;
      else if (oaMatch) oaUrl = 'https://api.openalex.org/works/' + oaMatch[1].toUpperCase();
      else oaUrl = 'https://api.openalex.org/works?search=' + encodeURIComponent(q) + '&per-page=6';

      return fetch(oaUrl).then(function(r) {{ return r.ok ? r.json() : null; }}).then(function(oa) {{
        if (!oa) return {{ status: 'not_found', query: q, audits: [] }};
        function mapOa(w) {{
          var d = cleanDoiStr(w.doi || '');
          var src = (w.primary_location && w.primary_location.source) ? w.primary_location.source.display_name : '';
          var auths = (w.authorships || []).slice(0, 5).map(function(a) {{ return (a.author && a.author.display_name) || ''; }}).filter(Boolean);
          return {{
            doi: d,
            openalex_id: String(w.id || '').split('/').pop(),
            title: w.title || d || 'Untitled work',
            journal_name: src || 'Repository or journal',
            pub_year: w.publication_year || '',
            authors: auths,
            is_oa: Boolean(w.open_access && w.open_access.is_oa),
            oa_url: (w.open_access && w.open_access.oa_url) || '',
            is_retracted: Boolean(w.is_retracted)
          }};
        }}
        if (oa.results) {{
          if (!oa.results.length) return {{ status: 'not_found', query: q, audits: [] }};
          if (pmcMatch) return {{ status: 'unaudited_external', query: q, audits: [], work: mapOa(oa.results[0]), request_count: 0 }};
          return {{ status: 'search_results', query: q, results: oa.results.map(mapOa) }};
        }}
        return {{ status: 'unaudited_external', query: q, audits: [], work: mapOa(oa), request_count: 0 }};
      }}).catch(function() {{ return {{ status: 'not_found', query: q, audits: [] }}; }});
    }});
  }}
  var lookupVersion = 0;
  function doLookup(query) {{
    var q = String(query || '').trim();
    if (!q || !ulRes) return;
    var version = ++lookupVersion;
    ulRes.hidden = false;
    ulRes.innerHTML = '<div class="lookup-card"><p class="lookup-meta">Checking verified archive, queue, and OpenAlex for <code>' + escH(q) + '</code>...</p></div>';
    fetch('/api/v1/lookup?q=' + encodeURIComponent(q), {{ headers: {{ 'Accept': 'application/json' }} }})
      .then(function(r) {{ if (!r.ok) throw new Error('api_' + r.status); return r.json(); }})
      .catch(function() {{ return fallbackLookup(q); }})
      .then(function(data) {{
        if (!data || version !== lookupVersion || !['audited','search_results'].includes(data.status)) return data;
        return loadLocalIndex().then(function(idx) {{
          if (!idx) return data;
          ['audits','results'].forEach(function(k) {{
            if (data[k]) data[k] = data[k].map(function(a) {{
              return Object.assign({{}}, a, (idx.audits_by_id || {{}})[a.work_id] || {{}});
            }});
          }});
          return data;
        }});
      }}).then(function(data) {{ if (version === lookupVersion) renderLookup(data); }});
  }}
  function renderLookup(data) {{
    if (!ulRes) return;
    ulRes.hidden = false;
    if (!data || data.status === 'not_found') {{
      ulRes.innerHTML = '<div class="lookup-card"><div class="lookup-card-head"><span class="lookup-badge is-ext">No match found</span><button type="button" class="co-act" data-close-lookup="1">Close</button></div><p class="lookup-summary">No paper matched <code>' + escH((data && data.query) || '') + '</code>. Try a full DOI (10.xxxx/...), PMCID, PMID, arXiv ID, or paper title.</p></div>';
      return;
    }}
    if (data.status === 'search_results') {{
      var items = (data.results || []).slice(0, 8);
      var lis = items.map(function(it) {{
        var tag = it.audit_status === 'audited'
          ? '<span class="lookup-badge ' + (it.effective_verdict === 'REPRODUCED_CLEAN' ? 'is-clean' : it.effective_verdict === 'FINDING_CONFIRMED' ? 'is-finding' : 'is-ext') + '">' + (it.effective_verdict === 'REPRODUCED_CLEAN' ? 'Selected checks passed' : it.effective_verdict === 'INCONCLUSIVE' ? 'Inconclusive' : it.effective_verdict === 'REVIEW_REQUIRED' ? 'Review required' : 'Audited: discrepancy') + '</span>'
          : (it.audit_status === 'queued' ? '<span class="lookup-badge is-queued">Queued</span>' : '<span class="lookup-badge is-ext">Unaudited</span>');
        if (it.is_retracted) tag = '<strong>Retracted</strong> ' + tag;
        var pickVal = it.work_id || it.doi || it.openalex_id || it.title;
        return '<li><div><button type="button" class="lookup-pick" data-pick-query="' + escH(pickVal) + '">' + escH(it.title) + '</button><div class="lookup-meta">' + escH(it.journal_name || '') + (it.pub_year ? ' (' + escH(it.pub_year) + ')' : '') + (it.doi ? ' &middot; DOI: ' + escH(it.doi) : '') + '</div></div>' + tag + '</li>';
      }}).join('');
      ulRes.innerHTML = '<div class="lookup-card"><div class="lookup-card-head"><span class="lookup-badge is-ext">' + items.length + ' matching papers</span><button type="button" class="co-act" data-close-lookup="1">Close</button></div><ul class="lookup-list">' + lis + '</ul></div>';
      return;
    }}
    if (data.status === 'audited' && data.audits && data.audits.length) {{
      var a = data.audits[0];
      var isClean = a.effective_verdict === 'REPRODUCED_CLEAN';
      var bCls = isClean ? 'is-clean' : 'is-finding';
      var bTxt = isClean ? 'Selected checks passed' : 'Confirmed discrepancy';
      if (a.effective_verdict === 'INCONCLUSIVE') {{ bCls='is-ext'; bTxt='Inconclusive'; }}
      else if (a.effective_verdict === 'REVIEW_REQUIRED') {{ bCls='is-ext'; bTxt='Review required'; }}
      if (a.is_retracted) bTxt = 'Retracted · ' + bTxt;
      var impactNote = (!isClean && a.headline_finding_label) ? (' &middot; ' + a.headline_finding_label) : '';
      var relNote = a.match_relation === 'linked_version' ? ' (matched via linked preprint or journal version)' : '';
      var scope = a.examination_scope || {{}};
      var scopeHtml = '';
      if (scope.examined_labels && scope.examined_labels.length) {{
        scopeHtml = '<div class="lookup-scope">' + scope.examined_labels.map(function(l) {{ return '<span class="lookup-chip is-examined">Examined: ' + escH(l) + '</span>'; }}).join('') + '</div>';
      }}
      ulRes.innerHTML = '<div class="lookup-card">' +
        '<div class="lookup-card-head"><span class="lookup-badge ' + bCls + '">' + bTxt + impactNote + escH(relNote) + '</span><button type="button" class="co-act" data-close-lookup="1">Close</button></div>' +
        '<div class="lookup-title">' + escH(a.title) + '</div>' +
        '<p class="lookup-meta">' + escH(a.journal_name || '') + (a.pub_year ? ' (' + escH(a.pub_year) + ')' : '') + (a.doi ? ' &middot; DOI: ' + escH(a.doi) : '') + ' &middot; Audit ID: <code>' + escH(a.work_id) + '</code></p>' +
        '<p class="lookup-summary">' + escH(a.plain_summary || '') + '</p>' +
        (a.headline_finding_note ? '<p class="lookup-summary"><strong>Headline review</strong> &middot; ' + escH(a.headline_finding_note) + '</p>' : '') +
        scopeHtml +
        '<div class="lookup-actions"><a class="btn" href="audits/' + escH(a.work_id) + '/index.html">Open verified audit</a></div>' +
        '</div>';
      return;
    }}
    var work = data.work || data.queue_entry || {{}};
    var qe = data.queue_entry || null;
    var reqCount = Number(data.request_count || (qe && qe.request_count) || 0);
    var promptTxt = (data.actions && data.actions.agent_prompt) ? data.actions.agent_prompt : buildAgentPrompt(work, qe);
    var badgeHtml = qe
      ? '<span class="lookup-badge is-queued">Queued #' + escH(qe.rank) + ' &middot; score ' + escH(qe.priority_score) + '</span>'
      : '<span class="lookup-badge is-ext">Not yet audited</span>';
    var retWarn = work.is_retracted ? ' &middot; <strong style="color:var(--crimson);">Marked retracted in OpenAlex</strong>' : '';
    var oaNote = work.is_oa === true ? 'Open access' : (work.is_oa === false ? 'Closed access (authors or rightsholders can run locally)' : 'No audit record yet; absence of a record is not a pass');
    var reqPayload = JSON.stringify({{
      work_id: (qe && qe.work_id) || '',
      doi: cleanDoiStr(work.doi || ''),
      pmcid: work.pmcid || '',
      pmid: work.pmid || '',
      title: work.title || '',
      journal_name: work.journal_name || '',
      pub_year: work.pub_year || null,
      is_oa: Boolean(work.is_oa || qe)
    }});
    ulRes.innerHTML = '<div class="lookup-card">' +
      '<div class="lookup-card-head">' + badgeHtml + '<button type="button" class="co-act" data-close-lookup="1">Close</button></div>' +
      '<div class="lookup-title">' + escH(work.title || data.query) + '</div>' +
      '<p class="lookup-meta">' + escH(work.journal_name || '') + (work.pub_year ? ' (' + escH(work.pub_year) + ')' : '') + (work.doi ? ' &middot; DOI: ' + escH(work.doi) : '') + ' &middot; ' + escH(oaNote) + retWarn + '</p>' +
      '<p class="lookup-meta" id="lookup-req-status">Community audit requests: <code>' + reqCount + '</code>. No audit record does not mean a paper passed verification.</p>' +
      '<div class="lookup-actions">' +
      '<button type="button" class="btn" data-copy="' + escH(promptTxt) + '">Copy agent prompt to audit this paper</button>' +
      '<select id="lookup-check-family" aria-label="Requested check type"><option value="any">Any forensic check</option><option value="statistical_consistency">Statistical math</option><option value="citation_integrity">Citations and retractions</option><option value="registry_or_version_drift">Registry or preprint drift</option><option value="plagiarism_or_overlap">Plagiarism and overlap</option><option value="funding_or_coi">Funding and COI</option><option value="data_or_code">Data and code rerun</option></select>' +
      '<button type="button" class="btn btn-sec" id="lookup-req-btn" data-req-payload="' + escH(reqPayload) + '">Request audit (+1)</button>' +
      '</div></div>';
  }}
  if (ulForm && ulInput && ulRes) {{
    ulForm.addEventListener('submit', function(ev) {{
      ev.preventDefault();
      doLookup(ulInput.value);
    }});
    ulRes.addEventListener('click', function(ev) {{
      var closeBtn = ev.target && ev.target.closest ? ev.target.closest('[data-close-lookup]') : null;
      if (closeBtn) {{ lookupVersion++; ulRes.hidden = true; ulInput.focus(); return; }}
      var pickBtn = ev.target && ev.target.closest ? ev.target.closest('[data-pick-query]') : null;
      if (pickBtn) {{
        var pq = pickBtn.getAttribute('data-pick-query') || '';
        ulInput.value = pq;
        doLookup(pq);
        return;
      }}
      var reqBtn = ev.target && ev.target.closest ? ev.target.closest('#lookup-req-btn') : null;
      if (reqBtn) {{
        var rawP = reqBtn.getAttribute('data-req-payload') || '{{}}';
        var famSel = document.getElementById('lookup-check-family');
        var bodyObj = JSON.parse(rawP);
        bodyObj.check_family = famSel ? famSel.value : 'any';
        reqBtn.disabled = true;
        reqBtn.textContent = 'Recording request...';
        fetch('/api/v1/requests', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json', 'Accept': 'application/json' }},
          body: JSON.stringify(bodyObj)
        }}).then(function(r) {{ return r.json(); }}).then(function(out) {{
          if (out && out.ok) {{
            reqBtn.textContent = out.duplicate ? ('Already requested (' + out.count + ')') : ('Requested (' + out.count + ')');
            var st = document.getElementById('lookup-req-status');
            if (st) st.innerHTML = 'Community audit requests: <code>' + Number(out.count || 1) + '</code>. Visible immediately on the Priority Queue under Requested by readers.';
          }} else {{
            reqBtn.disabled = false;
            reqBtn.textContent = 'Request audit (+1)';
          }}
        }}).catch(function() {{
          reqBtn.disabled = false;
          reqBtn.textContent = 'Request audit (+1)';
        }});
      }}
    }});
    var initParams = new URLSearchParams(window.location.search || '');
    var initQ = initParams.get('lookup') || initParams.get('doi') || '';
    if (initQ) {{
      ulInput.value = initQ;
      doLookup(initQ);
    }}
  }}
}})();
</script>
{live_checkout_js}
<script id="home-network-graph-data" type="application/json">{net_embedded_json}</script>
{home_net_js}
"""
    (docs_dir / "index.html").write_text(
        _base_html("Overview", "Overview", index_body, depth=0, extra_head=index_extra_head),
        encoding="utf-8",
        newline="\n",
    )

    # Full Completed Audits archive page (/audits/)
    audits_archive_body = f"""
<h1>Completed audits ({total_n:,})</h1>
<p class="col-note">Every published audit verified by the base-branch Python kernel from canonical public sources, sorted newest first. Filter by discrepancy category, specific discrepancy kind, track, or keyword, or click any discrepancy tag beneath a paper. Download machine-readable JSONL: <a href="../data/audits.jsonl">audits.jsonl</a>.</p>
<div class="index-filters">
  <select id="all-audit-track" aria-label="Filter completed audits by track"><option value="">All tracks</option>{all_track_opts}</select>
  <select id="all-audit-verdict" aria-label="Filter completed audits by discrepancy kind or verdict">{verdict_filter_options_html}</select>
  <input id="all-audit-search" type="search" placeholder="Search papers, authors, institutions, journals, or discrepancy kinds...">
  <span id="all-audit-count" class="index-count"></span>
</div>
<div id="all-audit-entity-bar" class="entity-filter-bar" hidden></div>
<table id="all-audits-table" class="docket">
  <thead><tr><th style="width:136px;">Audit ID</th><th>Paper and finding</th></tr></thead>
  <tbody>{"".join(all_audit_rows_html) if all_audit_rows_html else '<tr><td colspan="2">No published audits yet.</td></tr>'}</tbody>
</table>
<script>
(function() {{
  var tSel = document.getElementById('all-audit-track');
  var vSel = document.getElementById('all-audit-verdict');
  var qInp = document.getElementById('all-audit-search');
  var cnt = document.getElementById('all-audit-count');
  var entBar = document.getElementById('all-audit-entity-bar');
  var tbl = document.getElementById('all-audits-table');
  var entityType = '';
  var entityKey = '';
  var entityLabel = '';
  function matchesVerdictFilter(row, val) {{
    if (!val) return true;
    if (val === 'FINDING_CONFIRMED' || val === 'INCONCLUSIVE' || val === 'REVIEW_REQUIRED' || val === 'REPRODUCED_CLEAN') return row.getAttribute('data-verdict') === val;
    if (val === 'prior:any') return row.getAttribute('data-prior-scrutiny-flagged') === '1';
    if (val === 'prior:none') return row.getAttribute('data-prior-scrutiny-flagged') !== '1';
    if (val.indexOf('prior:') === 0) return row.getAttribute('data-prior-scrutiny') === val.slice(6);
    if (val.indexOf('tier:') === 0) return row.getAttribute('data-severity-tier') === val.slice(5);
    if (val === 'conclusion:all') return row.hasAttribute('data-conclusion');
    if (val.indexOf('conclusion:') === 0) return row.getAttribute('data-conclusion') === val.slice(11);
    if (val === 'new_findings') return row.getAttribute('data-new-finding') === '1';
    if (val.indexOf('impact:') === 0) return row.getAttribute('data-headline-impact') === val.slice(7);
    if (val.indexOf('family:') === 0) return (' ' + (row.getAttribute('data-families') || '') + ' ').indexOf(' ' + val.slice(7) + ' ') !== -1;
    if (val.indexOf('code:') === 0) return (' ' + (row.getAttribute('data-finding-codes') || '') + ' ').indexOf(' ' + val.slice(5) + ' ') !== -1;
    return row.getAttribute('data-verdict') === val;
  }}
  function matchesEntityFilter(row) {{
    if (!entityType || !entityKey) return true;
    var attr = entityType === 'author' ? 'data-author-keys' : 'data-inst-keys';
    return (row.getAttribute(attr) || '').indexOf('|' + entityKey + '|') !== -1;
  }}
  function renderEntityBar(shown, findingShown, headlineShown) {{
    if (!entBar) return;
    if (!entityType || !entityKey) {{
      entBar.hidden = true;
      entBar.textContent = '';
      return;
    }}
    entBar.hidden = false;
    entBar.textContent = '';
    var info = document.createElement('span');
    var noun = entityType === 'author' ? 'author' : 'institution';
    var disp = entityLabel || entityKey;
    info.textContent = 'Filtered by ' + noun + ': ' + disp + ' (' + headlineShown + ' affect headline / ' + shown + ' shown)';
    var actions = document.createElement('span');
    actions.className = 'entity-filter-actions';
    var togBtn = document.createElement('button');
    togBtn.type = 'button';
    togBtn.className = 'entity-filter-btn';
    togBtn.textContent = (vSel.value === 'impact:affects_headline') ? 'Show all audited' : 'Headline-affected only';
    togBtn.addEventListener('click', function() {{
      vSel.value = (vSel.value === 'impact:affects_headline') ? '' : 'impact:affects_headline';
      applyAllAudits();
    }});
    var clrBtn = document.createElement('button');
    clrBtn.type = 'button';
    clrBtn.className = 'entity-filter-btn';
    clrBtn.textContent = 'Clear filter';
    clrBtn.addEventListener('click', function() {{
      entityType = '';
      entityKey = '';
      entityLabel = '';
      vSel.value = '';
      try {{
        var p = new URLSearchParams(window.location.search || '');
        p.delete('author');
        p.delete('institution');
        p.delete('label');
        p.delete('filter');
        var qs = p.toString();
        window.history.replaceState(null, '', window.location.pathname + (qs ? '?' + qs : '') + window.location.hash);
      }} catch (e) {{}}
      applyAllAudits();
    }});
    actions.appendChild(togBtn);
    actions.appendChild(clrBtn);
    entBar.appendChild(info);
    entBar.appendChild(actions);
  }}
  function initFromUrl() {{
    var params = new URLSearchParams(window.location.search || '');
    var flt = params.get('filter') || '';
    var tier = params.get('tier') || '';
    var prior = params.get('prior') || '';
    var kind = params.get('kind') || '';
    var fam = params.get('family') || '';
    if (!flt && tier) {{
      flt = 'tier:' + tier;
    }} else if (!flt && prior) {{
      flt = 'prior:' + prior;
    }} else if (!flt && kind) {{
      flt = (kind === 'new_findings' || kind === 'REPRODUCED_CLEAN' || kind === 'INCONCLUSIVE' || kind === 'REVIEW_REQUIRED' || kind === 'FINDING_CONFIRMED') ? kind : ('code:' + kind);
    }} else if (!flt && fam) {{
      flt = 'family:' + fam;
    }}
    if (flt) vSel.value = flt;
    var trk = params.get('track') || '';
    if (trk) tSel.value = trk;
    var qv = params.get('q') || '';
    if (qv) qInp.value = qv;
    var auth = (params.get('author') || '').trim().toLowerCase();
    var inst = (params.get('institution') || '').trim().toLowerCase();
    var lbl = (params.get('label') || '').trim();
    if (auth) {{
      entityType = 'author';
      entityKey = auth;
      entityLabel = lbl || auth;
    }} else if (inst) {{
      entityType = 'institution';
      entityKey = inst;
      entityLabel = lbl || inst;
    }}
  }}
  function applyAllAudits() {{
    var t = tSel.value, v = vSel.value, q = (qInp.value || '').toLowerCase().trim();
    var rows = document.querySelectorAll('#all-audits-table tbody tr[data-track]');
    var shown = 0, findingShown = 0, headlineShown = 0;
    for (var i = 0; i < rows.length; i++) {{
      var r = rows[i];
      var hay = (r.textContent + ' ' + (r.getAttribute('data-codes') || '') + ' ' + (r.getAttribute('data-search-meta') || '')).toLowerCase();
      var ok = (!t || r.getAttribute('data-track') === t) && matchesVerdictFilter(r, v) && matchesEntityFilter(r) && (!q || hay.indexOf(q) !== -1);
      r.style.display = ok ? '' : 'none';
      if (ok) {{
        shown++;
        if (r.getAttribute('data-verdict') === 'FINDING_CONFIRMED') findingShown++;
        if (r.getAttribute('data-headline-impact') === 'affects_headline') headlineShown++;
      }}
    }}
    cnt.textContent = shown + '/' + rows.length;
    renderEntityBar(shown, findingShown, headlineShown);
    var chips = tbl ? tbl.querySelectorAll('.finding-chip[data-pick-filter]') : [];
    for (var c = 0; c < chips.length; c++) {{
      chips[c].classList.toggle('is-active', chips[c].getAttribute('data-pick-filter') === v);
    }}
  }}
  if (tbl) {{
    tbl.addEventListener('click', function(ev) {{
      var btn = ev.target && ev.target.closest ? ev.target.closest('.finding-chip[data-pick-filter]') : null;
      if (!btn) return;
      var pick = btn.getAttribute('data-pick-filter') || '';
      vSel.value = (vSel.value === pick) ? '' : pick;
      applyAllAudits();
    }});
  }}
  tSel.addEventListener('change', applyAllAudits);
  vSel.addEventListener('change', applyAllAudits);
  qInp.addEventListener('input', applyAllAudits);
  initFromUrl();
  applyAllAudits();
}})();
</script>
"""
    (docs_dir / "audits").mkdir(parents=True, exist_ok=True)
    (docs_dir / "audits" / "index.html").write_text(
        _base_html("Completed Audits", "Completed Audits", audits_archive_body, depth=1, canonical_path="audits/"),
        encoding="utf-8",
        newline="\n",
    )

    # Friendly dual human + agent onboarding page (/help/)
    track_done_counts: dict[str, int] = defaultdict(int)
    for r in records:
        track_done_counts[r["track"]] += 1
    track_open_counts: dict[str, int] = defaultdict(int)
    for w in open_backlog:
        track_open_counts[str(w.get("track") or "")] += 1
    track_open_ft_counts: dict[str, int] = defaultdict(int)
    for item in ranked_open_ft:
        track_open_ft_counts[str(item.get("track") or "")] += 1

    track_rows_html: list[str] = []
    seen_tids: set[str] = set()
    for t in tracks_list:
        tid = str(t.get("id") or "")
        if not tid:
            continue
        seen_tids.add(tid)
        tname = str(t.get("name") or tid)
        t_prompt = (
            f"Read {PAGES_BASE_URL}/join.txt, run python tools/desk.py setup, claim one open paper in track {tid} "
            f"with python tools/desk.py next --track {tid}, and submit a verified pull request."
        )
        done_c = track_done_counts.get(tid, 0)
        open_c = track_open_counts.get(tid, 0)
        ft_c = track_open_ft_counts.get(tid, 0)
        open_cell = f"{ft_c:,}" if ft_c == open_c else f"{ft_c:,} full-text ({open_c:,} cataloged)"
        track_rows_html.append(
            f"<tr><td><code>{html.escape(tid)}</code></td><td>{html.escape(tname)}</td>"
            f"<td>{done_c:,}</td><td>{open_cell}</td>"
            f'<td><button type="button" class="btn btn-sec" data-copy="{html.escape(t_prompt, quote=True)}">Copy track prompt</button></td></tr>'
        )
    for tid in sorted(set(track_open_counts) | set(track_done_counts)):
        if tid in seen_tids or not tid:
            continue
        t_prompt = (
            f"Read {PAGES_BASE_URL}/join.txt, run python tools/desk.py setup, claim one open paper in track {tid} "
            f"with python tools/desk.py next --track {tid}, and submit a verified pull request."
        )
        done_c = track_done_counts.get(tid, 0)
        open_c = track_open_counts.get(tid, 0)
        ft_c = track_open_ft_counts.get(tid, 0)
        open_cell = f"{ft_c:,}" if ft_c == open_c else f"{ft_c:,} full-text ({open_c:,} cataloged)"
        track_rows_html.append(
            f"<tr><td><code>{html.escape(tid)}</code></td><td>{html.escape(tid)}</td>"
            f"<td>{done_c:,}</td><td>{open_cell}</td>"
            f'<td><button type="button" class="btn btn-sec" data-copy="{html.escape(t_prompt, quote=True)}">Copy track prompt</button></td></tr>'
        )

    help_extra_head = (
        '<link rel="alternate" type="text/plain" href="../join.txt" title="Agent operational runbook">\n'
        + _social_meta_html(
            title="How You Can Help | Put Spare Coding-Agent Usage to Work",
            description="Paste academicaudit.site/help into Claude Code, Codex, Antigravity, or Cursor to audit queued papers, add open-access papers to the repo, or check your own draft.",
            page_url=f"{PAGES_BASE_URL}/help/",
            image_url=f"{PAGES_BASE_URL}/assets/og-help.png?v={SOCIAL_CARD_VER}",
            image_alt="Put spare coding-agent usage to work on open research at academicaudit.site/help",
        )
    )

    help_body = f"""<h1>How you can help Academic Audit</h1>
<p>You do not need to install packages or edit JSON files by hand. If you use a coding agent, paste this page's link directly into your agent and tell it to run one audit, or copy one of the prompts below. Verified clean reproductions (<code>REPRODUCED_CLEAN</code>) count on equal footing with confirmed discrepancies (<code>FINDING_CONFIRMED</code>).</p>

<div class="card-grid">
  <section class="card">
    <div>
      <h3>1. Point your coding agent at the repo</h3>
      <p>Open Claude Code, OpenAI Codex, Google Antigravity, Cursor, or Windsurf. Paste <code>{PAGES_BASE_URL}/help/</code> directly into your agent, or click Copy below:</p>
      <div class="prompt-box">{html.escape(queue_prompt)}</div>
      <p>Paste this prompt alone to claim and audit one open paper from the queue, or append any DOIs, PMCIDs, open-access PDF links, or research topic underneath to add papers to the repository (or audit them directly). Passing pull requests merge automatically.</p>
    </div>
    <div class="btn-row">
      <button type="button" class="btn" data-copy="{html.escape(queue_prompt, quote=True)}">Copy prompt for your agent</button>
    </div>
  </section>

  <section class="card" id="bring-your-own-paper">
    <div>
      <h3>2. Run any paper you want (if you have the rights) or add papers to the repo</h3>
      <p>You can add open-access papers to the repository queue or audit any paper whenever it is open access or you hold the rights:</p>
      <ul>
        <li>Add open-access papers to the repository queue for community agents to audit: pass DOIs, PMCIDs, open-access PDF URLs, or a Europe PMC topic query to <code>python tools/desk.py enqueue</code> and <code>python tools/desk.py submit-queue</code>.</li>
        <li>Audit any specific open-access paper right now and publish the verified audit to the repo: pass a PMCID, DOI, arXiv, bioRxiv, medRxiv, Zenodo, OSF, or archival PDF URL to <code>python tools/desk.py custom</code> and <code>submit</code>.</li>
        <li>Audit your own openly licensed manuscript text, XML, Markdown, or LaTeX (<code>CC0-1.0</code> or <code>CC-BY-4.0</code>): bundle it in <code>sources/</code> via <code>python tools/desk.py custom --file ... --rights-license CC-BY-4.0</code>.</li>
        <li>Private pre-submission check on your own draft manuscript or local PDF: pass <code>--local-only</code> so every file stays on your computer and nothing is uploaded.</li>
      </ul>
    </div>
    <div class="btn-row">
      <button type="button" class="btn" data-copy="{html.escape(enqueue_prompt, quote=True)}">Copy add-to-queue prompt</button>
      <button type="button" class="btn btn-sec" data-copy="{html.escape(byop_public_prompt, quote=True)}">Copy open-paper audit prompt</button>
      <button type="button" class="btn btn-sec" data-copy="{html.escape(byop_private_prompt, quote=True)}">Copy private draft prompt</button>
    </div>
  </section>

  <section class="card">
    <div>
      <h3>3. Nominate a paper or file an author rebuttal</h3>
      <p>You do not need a coding agent to flag a paper or respond to an audit. Suggest an open-access paper with a PMCID or public dataset for the queue, or file an author rebuttal alongside the original timestamped record.</p>
    </div>
    <div class="btn-row">
      <a class="btn btn-donate" href="../donate/index.html">Donate</a>
      <a class="btn" href="{REPO_URL}/issues/new?template=nominate.yml" rel="noopener noreferrer">Nominate a paper (60 sec)</a>
      <a class="btn btn-sec" href="{REPO_URL}/issues/new?template=rebuttal.yml" rel="noopener noreferrer">Submit an author rebuttal</a>
    </div>
  </section>
</div>

<h2>Open queue by research track</h2>
<p>Currently {len(ranked_open_ft):,} open full-text works ({len(open_backlog):,} total cataloged) wait across {len(tracks_list) or 10} active tracks ({total_n:,} audits verified so far). Pick any track with low coverage to build balanced denominators.</p>
<table>
  <thead><tr><th>Track ID</th><th>Research track</th><th>Verified audits</th><th>Open queue</th><th>Copy agent prompt</th></tr></thead>
  <tbody>{"".join(track_rows_html) if track_rows_html else '<tr><td colspan="5">No tracks configured.</td></tr>'}</tbody>
</table>

<section id="agent-bootstrap" class="note">
  <h2>Instructions for autonomous coding agents</h2>
  <p>If a user pasted this URL into you, start immediately without asking them to run terminal commands manually:</p>
  <ol>
    <li>Fetch the plain-text runbook at <code>{PAGES_BASE_URL}/join.txt</code> (mirror: <code>https://raw.githubusercontent.com/ambientchiefbridge-cmd/academic-audit/main/join.txt</code>).</li>
    <li>If you have shell access: clone <code>{REPO_URL}.git</code> and run <code>python tools/desk.py setup</code> (this checks Python packages, checks <code>gh auth status</code>, and forks the repo if needed).</li>
    <li>If the user asks to add open-access papers or a topic batch to the repository queue, run <code>python tools/desk.py enqueue</code> with <code>--pmcid</code>, <code>--doi</code>, <code>--pdf-url</code>, or <code>--query</code> (plus <code>--track</code> and <code>--limit</code>), then submit the verified queue pull request with <code>python tools/desk.py submit-queue</code>.</li>
    <li>If the user gave you a specific paper to audit right now (PMCID, DOI, OA PDF URL, or local manuscript file they hold rights to), run <code>python tools/desk.py custom</code> with their identifier or file. Add <code>--local-only</code> whenever the user asks for a private check or supplies a non-public local draft.</li>
    <li>Otherwise, claim one open work with <code>python tools/desk.py next --model &lt;your-model&gt;</code>, run <code>precheck</code>, perform deterministic checks and falsification guards, seal every confirmed kernel discrepancy as <code>FINDING_CONFIRMED</code> with an explicit <code>headline_finding_impact</code> (never suppress failing table, CI, or p-value checks as uncounted "non-findings" under <code>REPRODUCED_CLEAN</code>; 3 severity tiers handle proportionality), write the bundle, run <code>seal</code>, and (when not <code>--local-only</code>) <code>submit</code>.</li>
    <li>If you are a browser-only chat assistant without shell access: read <code>{REPO_URL}/blob/main/CATALOG.md</code>, inspect an open-access paper or the user's paper via web reading, check table arithmetic or trial registrations, and give the user a pre-filled link to <code>{REPO_URL}/issues/new?template=nominate.yml</code>.</li>
  </ol>
</section>
"""
    (docs_dir / "help").mkdir(parents=True, exist_ok=True)
    (docs_dir / "help" / "index.html").write_text(
        _base_html("How you can help", "How you can help", help_body, depth=1, extra_head=help_extra_head),
        encoding="utf-8",
        newline="\n",
    )

    # Donate / Support page (/donate/)
    donate_extra_head = _social_meta_html(
        title="Support Academic Audit | Donate Compute or Sponsor Open Verification",
        description="Support Academic Audit on Ko-fi or by donating spare coding-agent usage toward CC0-1.0 machine-verified research audits.",
        page_url=f"{PAGES_BASE_URL}/donate/",
        image_url=f"{PAGES_BASE_URL}/assets/og-donate.png?v={SOCIAL_CARD_VER}",
        image_alt="Support Academic Audit open computational verification on Ko-fi or with agent compute",
    )
    donate_body = f"""<h1>Support Academic Audit</h1>
<p>All Academic Audit reports and datasets belong to the public domain under CC0-1.0. You can fund server and API costs on Ko-fi or run audits with your own coding agent.</p>
<section class="hero">
  <h2>Donate directly on Ko-fi</h2>
  <p>Donations pay for model API credits and domain hosting.</p>
  <div class="btn-row">
    {kofi_widget_html}
  </div>
</section>
<div class="card-grid">
  <section class="card">
    <div>
      <h3>1. Donate coding-agent compute (two minutes)</h3>
      <p>The fastest direct contribution is running one verified audit or clean-control reproduction using your Claude Code, OpenAI Codex, Google Antigravity, or Cursor subscription. Paste this prompt into your agent:</p>
      <div class="prompt-box">{html.escape(queue_prompt)}</div>
    </div>
    <div class="btn-row">
      <button type="button" class="btn" data-copy="{html.escape(queue_prompt, quote=True)}">Copy agent prompt</button>
      <a class="btn btn-sec" href="../help/index.html">Full onboarding guide</a>
    </div>
  </section>
  <section class="card">
    <div>
      <h3>2. Sponsor verification compute and infrastructure</h3>
      <p>Labs and sponsors can fund dedicated cohort runs across specific journals or trial registries. Open an issue on GitHub to coordinate compute grants.</p>
    </div>
    <div class="btn-row">
      <a class="btn btn-donate" href="{REPO_URL}/issues/new?title=%5BSPONSOR%5D+Academic+Audit+compute+or+funding+support" rel="noopener noreferrer">Pledge compute or sponsorship</a>
      <a class="btn btn-sec" href="{REPO_URL}" rel="noopener noreferrer">View GitHub repository</a>
    </div>
  </section>
</div>
"""
    (docs_dir / "donate").mkdir(parents=True, exist_ok=True)
    (docs_dir / "donate" / "index.html").write_text(
        _base_html("Donate", "Donate", donate_body, depth=1, extra_head=donate_extra_head),
        encoding="utf-8",
        newline="\n",
    )

    # Contributors & models leaderboard page (/contributors/)
    contrib_trs = "".join(
        f"<tr><td><code>{html.escape(r['contributor_github'])}</code></td>"
        f"<td>{html.escape(r['contributor_x'] or '-')}</td>"
        f"<td>{r['audited_papers']}</td><td>{r['confirmed_finding_papers']}</td>"
        f"<td>{r['clean_reproduced_papers']}</td></tr>"
        for r in contributor_rows
    )
    model_trs = "".join(
        f"<tr><td><code>{html.escape(r['contributor_model'])}</code></td>"
        f"<td>{r['audited_papers']}</td><td>{r['confirmed_finding_papers']} ({100.0 * float(r.get('finding_rate', 0.0)):.1f}%)</td>"
        f"<td>{r.get('tier1_findings', 0)}</td><td>{int(r.get('tier2_findings', 0)) + int(r.get('tier3_findings', 0))}</td>"
        f"<td>{r['clean_reproduced_papers']}</td></tr>"
        for r in model_rows
    )
    contributors_body = f"""<h1>Contributors and agent models</h1>
<p>Verified audits merged into the archive by contributor handle and self-reported agent model. Download <a href="../data/by_contributor.csv">by_contributor.csv</a>, <a href="../data/by_model.csv">by_model.csv</a>, or <a href="../data/by_journal_by_model.csv">by_journal_by_model.csv</a>. Want to appear here? See <a href="../help/index.html">How you can help</a>.</p>
<div class="note">Model finding rates vary systematically with both sampling stratum (priority-targeted vs random) and whether earlier runs suppressed small percentage errors. Tier 1 counts isolate headline-changing, structural, and integrity findings.</div>
<h2>By contributor</h2>
<table><thead><tr><th>GitHub handle</th><th>X handle</th><th>Verified audits</th><th>Confirmed discrepancies</th><th>Selected checks passed</th></tr></thead>
<tbody>{contrib_trs or '<tr><td colspan="5">No verified audits yet.</td></tr>'}</tbody></table>
<h2>By agent model</h2>
<table><thead><tr><th>Model</th><th>Verified audits</th><th>Confirmed discrepancies</th><th>Tier 1</th><th>Tier 2/3</th><th>Selected checks passed</th></tr></thead>
<tbody>{model_trs or '<tr><td colspan="6">No verified audits yet.</td></tr>'}</tbody></table>
"""
    (docs_dir / "contributors").mkdir(parents=True, exist_ok=True)
    (docs_dir / "contributors" / "index.html").write_text(
        _base_html("Contributors", "Contributors", contributors_body, depth=1, canonical_path="contributors/"),
        encoding="utf-8",
        newline="\n",
    )

    subpages = [
        (
            "journals",
            "Journals",
            f"<h1>Journal rollups</h1><p>Factual audited counts by canonical journal (with print/electronic ISSNs merged) and Wilson 95% confidence intervals. <a href=\"../data/by_journal.csv\">Download CSV</a> &middot; <a href=\"../data/by_journal_by_model.csv\">Stratified by model &amp; stratum CSV</a>.</p>"
            f'<div class="note">Methodological note: raw finding rates across journals mix different auditing models and sampling strata. Compare Tier 1 counts or use <code>by_journal_by_model.csv</code> for within-model and within-stratum comparisons.</div>'
            + _render_rollup_table(journal_rows, "Journal", "ISSN / key"),
        ),
        (
            "subfields",
            "Subfields",
            f"<h1>Subfield rollups</h1><p>Factual audited counts by OpenAlex subfield with Wilson 95% confidence intervals. <a href=\"../data/by_subfield.csv\">Download CSV</a>.</p>"
            f'<div class="note">Raw finding rates reflect the share audited by each model and sampling stratum; see the Dominant model column and Tier 1 column alongside overall rate.</div>'
            + _render_rollup_table(subfield_rows, "Subfield", "Key"),
        ),
        (
            "institutions",
            "Institutions",
            f"<h1>Institution rollups</h1><p>Factual audited counts by canonical ROR-linked institution (deduplicated across ROR IDs and name variants). <a href=\"../data/by_institution.csv\">Download CSV</a>.</p>"
            + _render_rollup_table(institution_rows, "Institution", "ROR / key", audit_filter_param="institution"),
        ),
        (
            "authors",
            "Authors (ORCID)",
            f"<h1>ORCID-disambiguated author rollups</h1>"
            f'<div class="note">Strictly factual counts keyed by ORCID identifier to avoid name collisions. Alphabetically truncated 25-author consortium tails (such as multi-hundred-author GBD papers) are excluded from individual author rankings so alphabetical surnames are not artificially inflated. Public HTML displays authors appearing in at least {min_actor_papers} audited papers (currently {len(author_rows_public)} of {len(author_rows_all)} tracked ORCIDs). Full factual counts are available in <a href="../data/by_author_orcid.csv">by_author_orcid.csv</a>.</div>'
            + _render_rollup_table(author_rows_public, "Author name", "ORCID", audit_filter_param="author"),
        ),
        (
            "editors",
            "Editors (JATS)",
            f"<h1>JATS-listed handling editor rollups</h1>"
            f'<div class="note">Factual counts extracted verbatim from published JATS XML editorial metadata (including median review turnaround days where published). Public HTML displays editors appearing in at least {min_actor_papers} audited papers (currently {len(editor_rows_public)} of {len(editor_rows_all)} tracked editors'
            + (
                f"; highest count so far: {max(int(r['audited_papers']) for r in editor_rows_all)} audited paper(s) per editor"
                if (not editor_rows_public and editor_rows_all)
                else ""
            )
            + '). Full factual counts are available in <a href="../data/by_editor.csv">by_editor.csv</a>.</div>'
            + _render_rollup_table(editor_rows_public, "Handling editor (journal)", "ORCID / key"),
        ),
    ]
    for slug, nav_name, body in subpages:
        pdir = docs_dir / slug
        pdir.mkdir(parents=True, exist_ok=True)
        (pdir / "index.html").write_text(_base_html(nav_name, nav_name, body, depth=1, canonical_path=f"{slug}/"), encoding="utf-8", newline="\n")

    # Methods / taxonomy page
    tax_trs = "".join(
        f"<tr><td><a href=\"../audits/index.html?kind={urllib.parse.quote(r['verdict_code'])}\">"
        f"<code>{html.escape(r['verdict_code'])}</code></a> &mdash; "
        f"{html.escape(_verdict_short_label(r['verdict_code']) if r['verdict_code'] != 'REPRODUCED_CLEAN' else 'Selected checks passed')}</td>"
        f"<td><a href=\"../audits/index.html?kind={urllib.parse.quote(r['verdict_code'])}\">{r['paper_count']}</a></td></tr>"
        for r in taxonomy_rows
    )
    retro_html = ""
    retro_json_path = data_dir / "concealment_retro_scan.json"
    if retro_json_path.is_file():
        try:
            retro = json.loads(retro_json_path.read_text(encoding="utf-8"))
            det_rows = retro.get("detectors") or []
            det_trs = "".join(
                f"<tr><td>{html.escape(str(d.get('name') or ''))}</td>"
                f"<td>{int(d.get('audits_scanned') or 0)}</td>"
                f"<td>{int(d.get('audits_with_surface') or 0)}</td>"
                f"<td>{int(d.get('confirmed_anomalies') or 0)}</td>"
                f"<td>{int(d.get('leads_or_warnings') or 0)}</td></tr>"
                for d in det_rows
            )
            n_tot = int(retro.get("audits_scanned") or 0)
            n_up = int(retro.get("audits_upgraded_or_confirmed") or 0)
            scanned_utc = html.escape(str(retro.get("generated_at_utc") or ""))
            retro_html = (
                f"<h2>Retrospective evidence screen ({n_tot} completed audits)</h2>"
                f"<p>Deterministic eight-detector sweep across all {n_tot} completed audits "
                f"(updated {scanned_utc}). {n_up} records contain detector signals or earlier findings. "
                f"Coverage depends on accessible evidence. A surface indicates potential applicability. "
                f"The citation screen matched {retro.get('retracted_bibliography_dois_found',0)} retracted DOIs among {retro.get('unique_bibliography_dois_checked',0):,} references checked against Crossref Retraction Watch. A citation alone establishes neither dependency nor error. "
                f"<a href=\"../data/concealment_retro_scan.csv\">Download CSV</a> | "
                f"<a href=\"../data/concealment_retro_scan.json\">Download JSON</a>.</p>"
                f"<table><thead><tr><th>Detector</th><th>Audits scanned</th><th>Audits with surface</th>"
                f"<th>Signals including prior findings</th><th>Leads / warnings</th></tr></thead>"
                f"<tbody>{det_trs}</tbody></table>"
            )
        except (OSError, json.JSONDecodeError):
            retro_html = ""
    replay_html = ""
    replay_pointer = data_dir / "replay.json"
    if replay_pointer.is_file():
        edition = json.loads(replay_pointer.read_bytes())["edition"]
        prefix = f"../data/replay-{edition}/"
        replay_dir = data_dir / ("replay-"+edition)
        replay_records = json.loads((replay_dir/"index.json").read_bytes())["entries"]
        n_verified = sum(r["verified"] for r in replay_records.values())
        n_checks = sum(r["total"] for r in replay_records.values())
        pending = sum(r["effective"]=="REVIEW_REQUIRED" for r in replay_records.values())
        from assessment import conclusions, headlines, reviews
        completed = reviews(data_dir, json.loads(replay_pointer.read_bytes())).get("entries", {})
        decisions_html = ""
        if completed:
            review_prefix = f"../data/reviews-{edition}/"
            names = {r["work_id"]:r.get("title") or r["work_id"] for r in records}
            groups = []
            for key, label in [("REPRODUCED_CLEAN","Selected checks passed"), ("FINDING_CONFIRMED","Confirmed discrepancies"), ("INCONCLUSIVE","Inconclusive")]:
                links = [f'<li><a href="../audits/{html.escape(w)}/">{html.escape(names[w])}</a><p>{html.escape(x["summary"])}</p></li>'
                         for w,x in completed.items() if x["effective"]==key]
                if not links:
                    continue
                groups.append(f'<details><summary>{label} ({len(links)})</summary><ol>{"".join(links)}</ol></details>')
            model_note = ""
            if "model" in completed.get("psyc-pmc10545115", {}):
                model_note = ('<p>For the <a href="../audits/psyc-pmc10545115/">shopping trial</a>, we refit the published count model '
                              'using 3,518 records from <a href="https://doi.org/10.7910/DVN/HQMFUS">Harvard Dataverse</a>. '
                              'All four means agree. The warning and tax intervals are narrower in the refit.</p>')
            decisions_html = f"""
            <h3 id="completed-reviews">{len(completed)} reviews completed</h3>
            <p>Codex checked the flagged calculations against the available articles, supplements and registry records. Updated sources are identified in the original replay. Checks that depend on rounding or a model assumption are marked on each article. Excluded checks do not count toward a pass. An inconclusive decision closes review when the evidence cannot resolve the central question.</p>
            <p>These are AI-assisted reviews. They do not establish intent or validate an entire study. Open a group below to read each decision.</p>
            {model_note}
            {"".join(groups)}
            <p><a href="{review_prefix}reviews.csv">Download all reviews (CSV)</a> &middot; <a href="{review_prefix}index.json">Check-level decisions (JSON)</a></p>"""
        impacts = headlines(data_dir, json.loads(replay_pointer.read_bytes())).get("entries", {})
        if impacts:
            results = conclusions(data_dir, json.loads(replay_pointer.read_bytes())).get("entries", {})
            if results:
                from conclusion_reviews import render as render_conclusions
                decisions_html = render_conclusions(results, edition) + decisions_html
                impacts = {w:({**r, "reason":results[w]["reason"], "status":results[w]["status"],
                               "impact_type":results[w]["conclusion"]} if w in results else r) for w,r in impacts.items()}
            decisions_html += render_headline_reviews(impacts, edition)
        replay_html = f"""
        <section id="reassessment"><h2>Archive reassessment · {edition}</h2>
        <p>We reran {n_checks:,} saved checks across {len(replay_records):,} audits. {n_verified:,} returned the original classification with matching evidence.
        {pending:,} papers required review. The original reports and timestamped files remain available on each article page.</p>
        <p>A pass covers the selected checks. It requires two or more supported comparisons, including checks compatible within stated rounding limits. Changed inputs, failed anchors, unavailable data and inconclusive calculations are listed separately. A new computational disagreement triggers review. A confirmed finding requires a supported discrepancy. Primary-result impact requires a linked claim and documented review.</p>
        <p>Additional table checks changed the assessments of <a href="../audits/nutr-pmc7439969/">the D-dimer cohort</a> and <a href="../audits/educ-pmc9901295/">the educational games study</a>. Both concern supporting analyses.</p>
        <p><a href="{prefix}index.json">Dated decisions and check IDs</a> · <a href="{prefix}review-queue.csv">Original review queue</a> · <a href="{REPO_URL}/blob/main/REASSESSMENT.md">Criteria and reproduction instructions</a></p>
{decisions_html}
        <h3>Calibration and selection</h3><p>The arithmetic cross-check uses saved inputs without passing the original verdict to the calculation. It does not measure independently adjudicated error rates. The prospective sample is drawn separately from the historical priority queue. Its completion count starts at zero.</p>
        <p><a href="{prefix}calibration.json">Results by family</a> · <a href="{prefix}calibration-frame.csv">Strata</a> · <a href="{prefix}independent.csv">Independent calculations</a> · <a href="{prefix}frame.csv">Prospective draws and probabilities</a></p></section>"""
    methods_body = (
        f"<h1>Audit methods and results</h1>{replay_html}"
        f"<h2>Verdict taxonomy counts</h2><p>Distribution of deterministic kernel verdict codes across all verified audits. <a href=\"../data/by_taxonomy.csv\">Download CSV</a>.</p>"
        f"<table><thead><tr><th>Verdict code</th><th>Audited papers</th></tr></thead><tbody>{tax_trs or '<tr><td colspan=\"2\">No records yet.</td></tr>'}</tbody></table>"
        f"{retro_html}"
    )
    (docs_dir / "methods").mkdir(parents=True, exist_ok=True)
    (docs_dir / "methods" / "index.html").write_text(_base_html("Taxonomy", "Taxonomy", methods_body, depth=1, canonical_path="methods/"), encoding="utf-8", newline="\n")

    # Law Review Roster & >10-Year Historical Catalog page
    role_labels = {
        "federal_district_judge": "Federal district judge",
        "state_lower_judge": "State lower/appellate judge",
        "sitting_judge": "Federal appellate / supreme judge",
        "politician": "Politician",
        "professor": "Law professor",
    }
    roster_trs: list[str] = []
    for r in roster_csv_rows:
        aff = html.escape(str(r["political_affiliation"]))
        role_k = html.escape(str(r["role"]))
        role_disp = html.escape(role_labels.get(str(r["role"]), str(r["role"])))
        roster_trs.append(
            f'<tr data-affiliation="{aff}" data-role="{role_k}">'
            f'<td><code>{html.escape(str(r["author_id"]))}</code></td>'
            f'<td>{html.escape(str(r["name"]))}</td>'
            f'<td>{role_disp}</td>'
            f'<td><code>{aff}</code></td>'
            f'<td>{html.escape(str(r["current_position"]))}</td>'
            f'<td>{html.escape(str(r["affiliation_basis"]))}</td>'
            f'<td>{r["cataloged_pre2016_articles"]} ({r["pdf_verified_articles"]} PDF)</td>'
            f'<td>{r["audited_papers"]} ({r["confirmed_finding_papers"]} finding / {r["clean_reproduced_papers"]} clean)</td>'
            f"</tr>"
        )
    article_trs: list[str] = []
    for w in sorted(lawr_works, key=lambda x: (str(x.get("roster_author_name") or ""), int(x.get("pub_year") or 0), x["id"])):
        wid = str(w["id"])
        aff = html.escape(str(w.get("political_affiliation") or ""))
        role_k = html.escape(str(w.get("author_role") or ""))
        role_disp = html.escape(role_labels.get(str(w.get("author_role") or ""), str(w.get("author_role") or "")))
        aud = audits_by_wid.get(wid)
        if aud:
            status_html = f'<a href="../audits/{html.escape(wid)}/index.html"><code>{html.escape(aud["effective_verdict"])}</code></a>'
        else:
            status_html = "<code>QUEUED</code>"
        pdf_url = str(w.get("oa_pdf_url") or "")
        doi_str = str(w.get("doi") or "")
        link_parts = []
        if pdf_url:
            link_parts.append(f'<a href="{html.escape(pdf_url)}" rel="noopener noreferrer">Archival PDF</a>')
        if doi_str:
            link_parts.append(f'<a href="https://doi.org/{html.escape(doi_str)}" rel="noopener noreferrer">DOI</a>')
        links_html = " | ".join(link_parts) if link_parts else "Metadata only"
        article_trs.append(
            f'<tr data-affiliation="{aff}" data-role="{role_k}">'
            f'<td><code>{html.escape(wid)}</code></td>'
            f'<td>{html.escape(str(w.get("roster_author_name") or ""))}</td>'
            f'<td>{role_disp}</td>'
            f'<td><code>{aff}</code></td>'
            f'<td>{html.escape(str(w.get("pub_year") or ""))}</td>'
            f'<td>{html.escape(str(w.get("journal_name") or ""))}</td>'
            f'<td>{html.escape(str(w.get("title") or ""))}</td>'
            f'<td>{links_html}</td>'
            f'<td>{status_html}</td>'
            f"</tr>"
        )
    roster_body = f"""<h1>Historical law review author roster and catalog (published 2015 or earlier)</h1>
<div class="note">
  Judicial coverage spans sitting US federal district judges, lower-level state trial and intermediate appellate judges, and federal/state appellate and supreme court judges, with active plagiarism screening focused on federal district and lower-level state judges. Political affiliation tags record verifiable public-record facts only: official congressional ballot party for sitting politicians, appointing executive party or partisan judicial ballot/constitutional seat records for sitting judges (reflecting appointment or election record rather than judicial rulings), and confirmed partisan presidential administration service or primary ballot candidacy for professors. Career scholars with no partisan office or administration appointment are labeled <code>Unclassified</code>. Every cataloged article satisfies <code>pub_year &lt;= 2015</code> (&gt;10 years old). Download <a href="../data/law_review_authors.csv">law_review_authors.csv</a>.
</div>
<div style="display:flex; flex-wrap:wrap; gap:12px; align-items:center; margin:14px 0; padding:10px 12px; background:#f6f8fa; border:1px solid #d0d7de; border-radius:4px;">
  <label for="filter-affiliation">Political affiliation:
    <select id="filter-affiliation">
      <option value="">All affiliations</option>
      <option value="Democratic">Democratic</option>
      <option value="Republican">Republican</option>
      <option value="Unclassified">Unclassified</option>
    </select>
  </label>
  <label for="filter-role">Author role:
    <select id="filter-role">
      <option value="">All roles</option>
      <option value="federal_district_judge">Federal district judge</option>
      <option value="state_lower_judge">State lower/appellate judge</option>
      <option value="sitting_judge">Federal appellate / supreme judge</option>
      <option value="politician">Politician</option>
      <option value="professor">Law professor</option>
    </select>
  </label>
  <label for="filter-search">Search:
    <input id="filter-search" type="search" placeholder="Search authors or articles..." style="padding:3px 6px;">
  </label>
  <span id="filter-summary" style="font-size:12.5px; color:#444;"></span>
</div>
<h2>Author roster ({len(roster_csv_rows)} authors)</h2>
<table id="roster-table">
  <thead><tr><th>Author ID</th><th>Name</th><th>Role</th><th>Affiliation</th><th>Current position</th><th>Public-record affiliation basis</th><th>Cataloged &le;2015</th><th>Audits</th></tr></thead>
  <tbody>{''.join(roster_trs) if roster_trs else '<tr><td colspan="8">No roster authors configured yet.</td></tr>'}</tbody>
</table>
<h2>Cataloged &gt;10-year-old law review articles ({len(lawr_works)} works)</h2>
<table id="articles-table">
  <thead><tr><th>Work ID</th><th>Author</th><th>Role</th><th>Affiliation</th><th>Year</th><th>Journal</th><th>Title</th><th>Source</th><th>Status</th></tr></thead>
  <tbody>{''.join(article_trs) if article_trs else '<tr><td colspan="9">No law review articles ingested yet.</td></tr>'}</tbody>
</table>
<script>
(function() {{
  var affSel = document.getElementById('filter-affiliation');
  var roleSel = document.getElementById('filter-role');
  var qInp = document.getElementById('filter-search');
  var summary = document.getElementById('filter-summary');
  function applyFilters() {{
    var aff = affSel.value;
    var role = roleSel.value;
    var q = (qInp.value || '').toLowerCase().trim();
    function filterRows(tableId) {{
      var rows = document.querySelectorAll('#' + tableId + ' tbody tr[data-affiliation]');
      var shown = 0;
      for (var i = 0; i < rows.length; i++) {{
        var r = rows[i];
        var okAff = !aff || r.getAttribute('data-affiliation') === aff;
        var okRole = !role || r.getAttribute('data-role') === role;
        var okQ = !q || r.textContent.toLowerCase().indexOf(q) !== -1;
        var vis = okAff && okRole && okQ;
        r.style.display = vis ? '' : 'none';
        if (vis) shown++;
      }}
      return shown;
    }}
    var aCnt = filterRows('roster-table');
    var wCnt = filterRows('articles-table');
    summary.textContent = 'Showing ' + aCnt + ' author(s) and ' + wCnt + ' article(s).';
  }}
  affSel.addEventListener('change', applyFilters);
  roleSel.addEventListener('change', applyFilters);
  qInp.addEventListener('input', applyFilters);
  applyFilters();
}})();
</script>
"""
    (docs_dir / "roster").mkdir(parents=True, exist_ok=True)
    (docs_dir / "roster" / "index.html").write_text(_base_html("Law Review Roster", "Law Review Roster", roster_body, depth=1, canonical_path="roster/"), encoding="utf-8", newline="\n")

    # Priority Queue & Association Graph page
    queue_tracks = sorted({x["track"] for x in ranked_open_ft if x["track"]})
    q_track_opts = "".join(
        f'<option value="{html.escape(t)}">{html.escape(track_name_map.get(t, t))}</option>'
        for t in queue_tracks
    )
    q_trs: list[str] = []
    for rnk, item in enumerate(ranked_open_ft[:250], start=1):
        assoc = item["associations"]
        has_finding_link = "1" if assoc["confirmed_links"] else "0"
        has_cluster = "1" if (assoc["related_catalog_counts"]["same_team"] or assoc["related_catalog_counts"]["same_author"]) else "0"
        link_bits: list[str] = []
        for cl in assoc["confirmed_links"][:3]:
            aw = html.escape(cl["audited_work_id"])
            link_bits.append(
                f'<code>{html.escape(cl["relation"])}</code>: {html.escape(cl["entity"])} '
                f'(<a href="../audits/{aw}/index.html"><code>{aw}</code></a>)'
            )
        if assoc["related_work_ids"]:
            sibs = ", ".join(f"<code>{html.escape(s)}</code>" for s in assoc["related_work_ids"][:4])
            link_bits.append(f"Related queued: {sibs}")
        assoc_html = "<br>".join(link_bits) if link_bits else "<span style='color:#666;'>Unlinked</span>"
        wid_q = item["work_id"]
        wid_esc = html.escape(wid_q)
        co_prompt = (
            f"Read {PAGES_BASE_URL}/join.txt, run python tools/desk.py setup, check out paper {wid_q} "
            f"with python tools/desk.py checkout {wid_q}, audit it, and submit a verified pull request."
        )
        reserve_url = (
            f"{REPO_URL}/issues/new?template=checkout.yml&title=%5BCLAIM%5D+{wid_esc}&work_id={wid_esc}"
        )
        req_n = int(item.get("request_count") or 0)
        has_req = "1" if req_n > 0 else "0"
        doi_q = str(item.get("doi") or "")
        req_lbl = f"Request audit ({req_n})" if req_n > 0 else "Request audit (+1)"
        co_cell = (
            f'<div class="co-bar" data-checkout-slot="{wid_esc}">'
            f'<span class="co-pill is-open" data-checkout-badge="{wid_esc}">Available</span>'
            f'<button type="button" class="co-act" data-copy="{html.escape(co_prompt, quote=True)}">Copy checkout prompt</button>'
            f'<button type="button" class="co-act" data-req-work="{wid_esc}" data-req-doi="{html.escape(doi_q, quote=True)}" data-req-title="{html.escape(item["title"], quote=True)}" data-req-journal="{html.escape(item["journal_name"], quote=True)}" data-req-year="{html.escape(str(item["pub_year"] or ""), quote=True)}">{req_lbl}</button>'
            f'<a class="co-act" href="{reserve_url}" target="_blank" rel="noopener noreferrer">Reserve on GitHub (6h)</a>'
            f"</div>"
        )
        q_trs.append(
            f'<tr data-work-id="{wid_esc}" data-doi="{html.escape(doi_q, quote=True)}" data-checked-out="0" data-track="{html.escape(item["track"])}" data-finding="{has_finding_link}" data-cluster="{has_cluster}" data-requested="{has_req}" data-req-count="{req_n}">'
            f"<td>{rnk}</td>"
            f'<td><code>{wid_esc}</code></td>'
            f'<td><code>{html.escape(item["track"])}</code></td>'
            f'<td><code>{item["priority_score"]:.1f}</code><br><span style="font-size:11.5px;color:#52606d;">I:{item["impact_score"]:.1f} D:{item["detection_score"]:.1f} A:{item["association_score"]:.1f}</span></td>'
            f"<td>{assoc_html}</td>"
            f'<td>{html.escape(item["journal_name"])} ({item["pub_year"]}, {item["cited_by_count"]} cites)</td>'
            f'<td>{html.escape(item["title"])}{co_cell}</td>'
            f"</tr>"
        )
    adaptive_track_trs = "".join(
        f"<tr>"
        f"<td><code>{html.escape(tr['track'])}</code></td>"
        f"<td>{tr['audits_n']}</td>"
        f"<td>{tr['weighted_findings']:.1f}</td>"
        f"<td>{tr['eb_yield_pct']:.1f}%</td>"
        f"<td>{tr['eb_delta']:+.2f}</td>"
        f"<td>{tr['explore_ucb']:+.2f}</td>"
        f"<td><code>{tr['net_priority_shift']:+.2f}</code></td>"
        f"</tr>"
        for tr in adaptive_priors["tracks"]
    )
    adaptive_feedback_html = f"""<details id="adaptive-feedback" class="note" style="margin-bottom:14px;" open>
  <summary style="cursor:pointer;font-weight:600;color:#111;">Adaptive priority feedback from {adaptive_priors['dedup_audits']} deduplicated audits ({adaptive_priors['substantive_confirmed_audits']} substantive findings; {adaptive_priors['catalog_non_empirical_demoted']:,} non-empirical guidelines/protocols demoted)</summary>
  <p style="margin:8px 0 10px;font-size:13.5px;color:#334155;">Each merged audit updates track and subfield Empirical Bayes yields, decays the exploration bonus on newly sampled empirical tracks, pulls unseen open-access sibling works by flagged substantive-finding authors, and dampens clerical typos on non-empirical checklists.</p>
  <table style="margin-top:6px;">
    <thead><tr><th>Track</th><th>Audits</th><th>Weighted findings</th><th>EB yield</th><th>Track EB shift</th><th>Explore UCB</th><th>Net shift</th></tr></thead>
    <tbody>{adaptive_track_trs}</tbody>
  </table>
</details>"""
    queue_body = f"""<h1>Audit priority queue and entity association graph</h1>
<div class="note">
  Every open full-text work in the {len(ranked_open_ft):,}-paper queue is dynamically scored from 0 to 100 across three factual pillars without altering <code>catalog/works.json</code>:
  Impact and importance (0&ndash;30: age-normalized citation velocity, total citations, venue tier, public-office authority),
  Detection surface (0&ndash;35: empirical trial, statistical table, regression, reproducibility-crisis surface, ML, and COI checkability plus adaptive track/subfield/venue Empirical Bayes priors and exploration bonus), and
  Relatedness and association risk (0&ndash;35: severity-weighted co-author team, author, handling editor, funder, institution, or venue links with prior confirmed findings, dampened by clean controls and consortium dilution, plus multi-paper catalog clusters).
  Check out a paper before auditing so two contributors do not work on the same paper at once (6-hour leases expire automatically).
  Download top 1,000 ranked works: <a href="../data/priority_queue.csv">priority_queue.csv</a>.
</div>
{adaptive_feedback_html}
<div id="live-checkouts-banner" class="checkout-banner" aria-live="polite">
  <div class="checkout-banner-list">Checking live GitHub checkout leases...</div>
  <button type="button" class="co-refresh" id="live-checkouts-refresh">Refresh</button>
</div>
<section id="community-requests-box" class="note" hidden aria-live="polite">
  <strong>Community-requested papers</strong>
  <p style="margin:6px 0 8px;font-size:13px;color:var(--muted);">Unpaid reader requests signal which papers contributors and coding agents should audit next. A request is not a finding about the paper.</p>
  <table class="community-req-table">
    <thead><tr><th style="width:72px;">Requests</th><th>Paper and identifier</th><th style="width:150px;">Check focus</th><th style="width:170px;">Action</th></tr></thead>
    <tbody id="community-requests-tbody"></tbody>
  </table>
</section>
<div class="filter-bar">
  <label for="q-track">Track:
    <select id="q-track"><option value="">All tracks</option>{q_track_opts}</select>
  </label>
  <label for="q-assoc">Status or association:
    <select id="q-assoc">
      <option value="">All top 250 works</option>
      <option value="available">Available (not checked out)</option>
      <option value="checked_out">Checked out right now</option>
      <option value="requested">Requested by readers</option>
      <option value="finding">Linked to prior confirmed finding</option>
      <option value="cluster">Multi-paper author or team cluster</option>
    </select>
  </label>
  <label for="q-search">Search:
    <input id="q-search" type="search" placeholder="Search queued papers...">
  </label>
  <span id="q-summary" style="color:#52606d;"></span>
</div>
<table id="queue-table">
  <thead><tr><th>#</th><th>Work ID</th><th>Track</th><th>Priority (I/D/A)</th><th>Associations and related works</th><th>Venue (Year, Cites)</th><th>Title and checkout</th></tr></thead>
  <tbody>{''.join(q_trs) if q_trs else '<tr><td colspan="7">No open full-text works queued.</td></tr>'}</tbody>
</table>
<script>
(function() {{
  var tSel = document.getElementById('q-track');
  var aSel = document.getElementById('q-assoc');
  var qInp = document.getElementById('q-search');
  var sum = document.getElementById('q-summary');
  function apply() {{
    var t = tSel.value, a = aSel.value, q = (qInp.value || '').toLowerCase().trim();
    var rows = document.querySelectorAll('#queue-table tbody tr[data-track]');
    var shown = 0;
    for (var i = 0; i < rows.length; i++) {{
      var r = rows[i];
      var okT = !t || r.getAttribute('data-track') === t;
      var okA = true;
      if (a === 'finding') okA = r.getAttribute('data-finding') === '1';
      else if (a === 'cluster') okA = r.getAttribute('data-cluster') === '1';
      else if (a === 'requested') okA = r.getAttribute('data-requested') === '1';
      else if (a === 'available') okA = r.getAttribute('data-checked-out') !== '1';
      else if (a === 'checked_out') okA = r.getAttribute('data-checked-out') === '1';
      var okQ = !q || r.textContent.toLowerCase().indexOf(q) !== -1;
      var vis = okT && okA && okQ;
      r.style.display = vis ? '' : 'none';
      if (vis) shown++;
    }}
    sum.textContent = 'Showing ' + shown + ' queued work(s).';
  }}
  function initQueueFromUrl() {{
    var params = new URLSearchParams(window.location.search || '');
    var trk = params.get('track') || '';
    if (trk) tSel.value = trk;
    var st = params.get('status') || '';
    if (st) aSel.value = st;
    var qv = params.get('q') || '';
    if (qv) qInp.value = qv;
  }}
  window.__ACA_APPLY_QUEUE = apply;
  tSel.addEventListener('change', apply);
  aSel.addEventListener('change', apply);
  qInp.addEventListener('input', apply);
  initQueueFromUrl();
  apply();

  // Live reader requests overlay & +1 button handler
  function escQ(s) {{
    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }}
  function refreshCommunityRequests() {{
    fetch('/api/v1/requests', {{ headers: {{ 'Accept': 'application/json' }} }})
      .then(function(r) {{ return r.ok ? r.json() : null; }})
      .then(function(data) {{
        var items = (data && data.items) || [];
        var box = document.getElementById('community-requests-box');
        var tb = document.getElementById('community-requests-tbody');
        var byWork = {{}}, byDoi = {{}};
        items.forEach(function(it) {{
          if (it.work_id) byWork[it.work_id.toLowerCase()] = Number(it.count || 0);
          if (it.doi) byDoi[it.doi.toLowerCase()] = Number(it.count || 0);
        }});
        var rows = document.querySelectorAll('#queue-table tbody tr[data-work-id]');
        for (var i = 0; i < rows.length; i++) {{
          var r = rows[i];
          var w = (r.getAttribute('data-work-id') || '').toLowerCase();
          var d = (r.getAttribute('data-doi') || '').toLowerCase();
          var cnt = Math.max(Number(r.getAttribute('data-req-count') || 0), byWork[w] || 0, byDoi[d] || 0);
          if (cnt > 0) {{
            r.setAttribute('data-requested', '1');
            r.setAttribute('data-req-count', String(cnt));
            var btn = r.querySelector('button[data-req-work]');
            if (btn) btn.textContent = 'Request audit (' + cnt + ')';
          }}
        }}
        if (box && tb && items.length) {{
          tb.innerHTML = items.slice(0, 20).map(function(it) {{
            var prompt = it.work_id
              ? ('Read {PAGES_BASE_URL}/join.txt, run python tools/desk.py setup, check out paper ' + it.work_id + ' with python tools/desk.py checkout ' + it.work_id + ', audit it, and submit a verified pull request.')
              : ('Read {PAGES_BASE_URL}/join.txt, run python tools/desk.py setup, then audit DOI ' + (it.doi || '') + ' with python tools/desk.py custom --doi ' + (it.doi || '') + ' and submit a verified pull request.');
            var idTxt = it.work_id ? ('<code>' + escQ(it.work_id) + '</code>') : (it.doi ? ('<code>DOI:' + escQ(it.doi) + '</code>') : '<code>' + escQ(it.key) + '</code>');
            return '<tr><td><code>' + Number(it.count || 1) + '</code></td><td>' + escQ(it.title || it.doi || it.key) + '<br><span style="font-size:12px;color:var(--muted);">' + idTxt + (it.journal_name ? ' &middot; ' + escQ(it.journal_name) : '') + (it.pub_year ? ' (' + escQ(it.pub_year) + ')' : '') + '</span></td><td><code>' + escQ(it.check_family || 'any') + '</code></td><td><button type="button" class="co-act" data-copy="' + escQ(prompt) + '">Copy agent prompt</button></td></tr>';
          }}).join('');
          box.hidden = false;
        }}
        apply();
      }}).catch(function() {{}});
  }}
  var qTable = document.getElementById('queue-table');
  if (qTable) {{
    qTable.addEventListener('click', function(ev) {{
      var btn = ev.target && ev.target.closest ? ev.target.closest('button[data-req-work]') : null;
      if (!btn) return;
      btn.disabled = true;
      fetch('/api/v1/requests', {{
        method: 'POST',
        headers: {{ 'Content-Type': 'application/json', 'Accept': 'application/json' }},
        body: JSON.stringify({{
          work_id: btn.getAttribute('data-req-work') || '',
          doi: btn.getAttribute('data-req-doi') || '',
          title: btn.getAttribute('data-req-title') || '',
          journal_name: btn.getAttribute('data-req-journal') || '',
          pub_year: Number(btn.getAttribute('data-req-year') || 0) || null,
          is_oa: true,
          check_family: 'any'
        }})
      }}).then(function(r) {{ return r.json(); }}).then(function(out) {{
        if (out && out.ok) {{
          btn.textContent = 'Request audit (' + Number(out.count || 1) + ')';
          var tr = btn.closest('tr');
          if (tr) {{ tr.setAttribute('data-requested', '1'); tr.setAttribute('data-req-count', String(out.count || 1)); }}
          refreshCommunityRequests();
        }} else {{
          btn.disabled = false;
        }}
      }}).catch(function() {{ btn.disabled = false; }});
    }});
  }}
  refreshCommunityRequests();
}})();
</script>
{live_checkout_js}
"""
    (docs_dir / "queue").mkdir(parents=True, exist_ok=True)
    (docs_dir / "queue" / "index.html").write_text(_base_html("Priority Queue", "Priority Queue", queue_body, depth=1, canonical_path="queue/"), encoding="utf-8", newline="\n")

    # Dedicated Interactive Discrepancy Network Map page (/network/)
    net_tracks = sorted({str(r.get("track_id") or "") for r in active_regions if r.get("track_id")})
    net_track_opts = "".join(
        f'<option value="{html.escape(t)}">{html.escape(track_name_map.get(t, t))}</option>'
        for t in net_tracks
    )
    if net_regions:
        net_centers_lis = "".join(
            f'<li><button type="button" class="net-focus-link" data-map-focus="full-network-canvas" data-region-id="{html.escape(reg["id"], quote=True)}">'
            f'{html.escape(reg["label"])}</button>'
            + (
                '<span class="net-center-stat">Open frontier</span>'
                if reg.get("status") == "frontier"
                else (
                    f'<span class="net-center-stat {"is-finding" if reg["heat_polarity"] > 0.15 else ("is-clean" if reg["heat_polarity"] < -0.15 else "")}">{reg["finding_count"]}F / {reg["clean_count"]}C</span>'
                    if reg["audited_count"] > 0
                    else f'<span class="net-center-stat">{reg["catalog_total"]:,} queued</span>'
                )
            )
            + "</li>"
            for reg in net_regions
        )
    else:
        net_centers_lis = '<li><span>No academic subjects mapped yet.</span></li>'

    net_hub_trs: list[str] = []
    for h in net_hub_rows:
        kind_s = html.escape(str(h["kind"]))
        id_txt = html.escape(str(h["identifier"]))
        if h.get("external_url"):
            id_cell = f'<a href="{html.escape(str(h["external_url"]), quote=True)}" target="_blank" rel="noopener noreferrer"><code>{id_txt}</code></a>'
        else:
            id_cell = f'<code>{id_txt}</code>'
        q_prompt = (
            f"Read {PAGES_BASE_URL}/join.txt, run python tools/desk.py setup, claim queued work {h['top_queued_work_id']} "
            f"with python tools/desk.py next --work-id {h['top_queued_work_id']}, and submit a verified audit pull request."
            if h.get("top_queued_work_id")
            else ""
        )
        act_bits = [
            f'<button type="button" class="btn btn-sec" data-map-focus="full-network-canvas" data-node-id="{html.escape(str(h["hub_id"]), quote=True)}">Focus</button>'
        ]
        if q_prompt:
            act_bits.append(
                f'<button type="button" class="btn btn-sec" data-copy="{html.escape(q_prompt, quote=True)}">Copy audit prompt</button>'
            )
        net_hub_trs.append(
            f'<tr data-kind="{kind_s}" data-finding="{"1" if h["confirmed_finding_papers"] else "0"}">'
            f'<td>{html.escape(str(h["label"]))}</td>'
            f'<td><code>{kind_s}</code></td>'
            f'<td>{id_cell}</td>'
            f'<td>{h["audited_papers"]}</td>'
            f'<td>{h["confirmed_finding_papers"]}</td>'
            f'<td>{h["clean_reproduced_papers"]}</td>'
            f'<td>{h["linked_open_queue_papers"]} ({h["mapped_queue_papers"]} mapped)</td>'
            f'<td><code>{h["concentration_index"]:.1f}</code></td>'
            f'<td>{" ".join(act_bits)}</td>'
            f"</tr>"
        )

    full_net_js = _network_canvas_js(
        canvas_id="full-network-canvas",
        inspector_id="full-network-inspector",
        prefix="../",
        compact=False,
        data_script_id="network-graph-data",
        controls_prefix="net",
    )
    network_extra_head = _social_meta_html(
        title="Audit Map | Academic Audit",
        description="Interactive map of audited articles, researchers, and institutions showing where confirmed discrepancies and linked open-access queue candidates cluster.",
        page_url=f"{PAGES_BASE_URL}/network/",
        image_url=f"{PAGES_BASE_URL}/assets/og-network.png?v={SOCIAL_CARD_VER}",
        image_alt="Academic Audit interactive Audit Map of academic subjects, institutions, and researchers",
    )
    cit_sum = cit_exp.get("summary") or {}
    cit_track_trs: list[str] = []
    for row in cit_exp.get("by_track") or []:
        tr_id = str(row.get("track") or "")
        tr_lbl = track_name_map.get(tr_id, tr_id)
        pmc_n = int(row.get("catalog_pmc_n") or 0)
        cat_tot = int(row.get("catalog_total") or pmc_n)
        if pmc_n == 0:
            cohort_cell = f"0 (of {cat_tot:,} archival PDFs, non-PMC)" if cat_tot > 0 else "0 (non-PMC)"
            hop1_cell = "&mdash;"
            hop2_cell = "&mdash;"
        else:
            cohort_cell = f"{pmc_n:,}" if pmc_n >= cat_tot else f"{pmc_n:,} (of {cat_tot:,} cataloged)"
            hop1_cell = f"{int(row.get('hop1_direct_n') or 0):,} ({float(row.get('hop1_direct_pct') or 0.0):.2f}%)"
            hop2_cell = f"{int(row.get('within_two_steps_n') or 0):,} ({float(row.get('within_two_steps_pct') or 0.0):.2f}%)"
        cit_track_trs.append(
            f"<tr><td>{html.escape(tr_lbl)}</td><td>{cohort_cell}</td>"
            f"<td>{int(row.get('marked_seed_n') or 0)}</td>"
            f"<td>{hop1_cell}</td>"
            f"<td>{hop2_cell}</td></tr>"
        )
    cit_alz_trs: list[str] = []
    for row in cit_exp.get("alzheimers_themes") or []:
        cit_alz_trs.append(
            f"<tr><td>{html.escape(str(row.get('theme') or ''))}</td><td>{int(row.get('theme_pmc_n') or 0):,}</td>"
            f"<td>{int(row.get('hop1_direct_n') or 0):,} ({float(row.get('hop1_direct_pct') or 0.0):.2f}%)</td>"
            f"<td>{int(row.get('within_two_steps_n') or 0):,} ({float(row.get('within_two_steps_pct') or 0.0):.2f}%)</td></tr>"
        )
    cit_seed_trs: list[str] = []
    for row in (cit_exp.get("top_seeds") or [])[:15]:
        wid_s = str(row.get("work_id") or "")
        link_cell = (
            f'<a href="../audits/{html.escape(wid_s)}/">{html.escape(wid_s)}</a>'
            if row.get("is_audited")
            else f'<code>{html.escape(wid_s)}</code>'
        )
        codes_s = ", ".join(str(c) for c in (row.get("verdict_codes") or [])[:3])
        cit_seed_trs.append(
            f"<tr><td>{link_cell}</td><td>{html.escape(str(row.get('track') or ''))}</td>"
            f"<td>{html.escape(str(row.get('title') or '')[:95])}</td>"
            f"<td><code>{html.escape(codes_s)}</code></td>"
            f"<td>{int(row.get('hop1_pmc_count') or 0):,}</td>"
            f"<td>{int(row.get('catalog_hop1_count') or 0):,}</td></tr>"
        )
    citation_exposure_section_html = f"""
<h2>Downstream citation exposure (one-hop and two-hop)</h2>
<p class="col-note">Tracks how far confirmed-finding audits and retracted catalog papers propagate through PubMed Central citations (direct 1-hop citations and cumulative papers within 2 citation steps). <a href="../data/citation_exposure.csv">Download CSV</a> · <a href="../data/citation_exposure.json">Download JSON</a></p>
<div class="kpi-grid">
  <div class="kpi"><div class="val">{int(cit_sum.get('marked_seeds') or 0):,}</div><div class="lbl">Flagged or retracted seeds</div></div>
  <div class="kpi"><div class="val">{int(cit_sum.get('pmc_hop1_unique') or 0):,}</div><div class="lbl">Direct 1-hop citing PMC papers</div></div>
  <div class="kpi"><div class="val">{int(cit_sum.get('pmc_within_2_hops_unique') or 0):,}</div><div class="lbl">Within 2 citation steps in PMC</div></div>
  <div class="kpi"><div class="val">{int(cit_sum.get('catalog_within_2_hops_count') or 0):,} ({float(cit_sum.get('catalog_within_2_hops_pct') or 0.0):.2f}%)</div><div class="lbl">Catalog PMC works within 2 steps</div></div>
</div>
<h3>Exposure by research track</h3>
<table id="citation-exposure-track-table">
  <thead><tr><th>Research track</th><th>Open-access PMC cohort</th><th>Marked seeds</th><th>Cite a flagged paper directly (1-hop)</th><th>Within two citation steps (&le;2-hop)</th></tr></thead>
  <tbody>{''.join(cit_track_trs) if cit_track_trs else '<tr><td colspan="5">No citation exposure snapshot loaded.</td></tr>'}</tbody>
</table>
<h3>Alzheimer's and neurodegeneration themes</h3>
<table id="citation-exposure-alz-table">
  <thead><tr><th>Theme</th><th>Open-access PMC cohort</th><th>Cite a flagged paper directly (1-hop)</th><th>Within two citation steps (&le;2-hop)</th></tr></thead>
  <tbody>{''.join(cit_alz_trs) if cit_alz_trs else '<tr><td colspan="4">No Alzheimer\'s theme cohort indexed yet.</td></tr>'}</tbody>
</table>
<h3>Top propagating flagged seeds</h3>
<table id="citation-exposure-seeds-table">
  <thead><tr><th>Work ID</th><th>Track</th><th>Title</th><th>Finding / Status</th><th>Direct 1-hop PMC citations</th><th>Catalog 1-hop hits</th></tr></thead>
  <tbody>{''.join(cit_seed_trs) if cit_seed_trs else '<tr><td colspan="6">No marked seed citations indexed yet.</td></tr>'}</tbody>
</table>
"""
    network_body = f"""<h1>Audit Map</h1>
<p class="lead-copy">Maps our {n_active_areas} active research areas alongside {n_frontier_areas} open expansion frontiers across academia, nesting {net_summary['institution_nodes']} institutions and {net_summary['researcher_nodes']} researchers across {net_summary['finding_articles'] + net_summary['clean_articles']} verified audits and {net_summary['queued_articles']} entity-linked open-access queue papers. Crimson contours mark where confirmed discrepancies aggregate, emerald contours mark clean controls, and queued papers carry no verdict until audited.</p>
<div class="kpi-grid">
  <div class="kpi"><div class="val">{n_active_areas} active areas</div><div class="lbl">+ {n_frontier_areas} open frontiers ({net_summary['institution_nodes']} institutions, {net_summary['researcher_nodes']} researchers)</div></div>
  <div class="kpi"><div class="val">{net_summary['finding_articles']}</div><div class="lbl">Confirmed discrepancy articles</div></div>
  <div class="kpi"><div class="val">{net_summary['clean_articles']}</div><div class="lbl">Selected checks passed</div></div>
  <div class="kpi"><div class="val">{net_summary['queued_articles']}</div><div class="lbl">Entity-linked queued candidates</div></div>
</div>
<div class="net-controls">
  <select id="net-view" aria-label="Filter network view">
    <option value="all">All mapped clusters</option>
    <option value="centers">Discrepancy centers only</option>
    <option value="researchers">Researchers and articles</option>
    <option value="institutions">Institutions and articles</option>
  </select>
  <select id="net-track" aria-label="Filter network by track">
    <option value="">All tracks</option>
    {net_track_opts}
  </select>
  <label><input type="checkbox" id="net-queued" checked> Show linked queued papers</label>
  <input id="net-search" type="search" placeholder="Search researcher, institution, journal, or work ID...">
  <span id="net-count" class="index-count"></span>
</div>
<div class="network-workspace">
  <div class="network-stage">
    <canvas id="full-network-canvas" aria-label="Full interactive Audit Map of academic subjects, institutions, and researchers"></canvas>
    <div id="full-network-canvas-lod" class="net-lod-hint"></div>
    <div id="full-network-canvas-tooltip" class="net-tooltip" role="tooltip"></div>
    <div class="net-toolbar">
      <button type="button" id="full-network-canvas-zin" title="Zoom in">Zoom in</button>
      <button type="button" id="full-network-canvas-zout" title="Zoom out">Zoom out</button>
      <button type="button" id="full-network-canvas-reset" title="Reset view">Reset view</button>
    </div>
    <div class="net-legend">
      <span class="net-leg-item"><span class="net-swatch circle-find"></span>Confirmed discrepancy</span>
      <span class="net-leg-item"><span class="net-swatch circle-clean"></span>Clean control</span>
      <span class="net-leg-item"><span class="net-swatch circle-queue"></span>Queued candidate</span>
      <span class="net-leg-item"><span class="net-swatch diamond-res"></span>Researcher</span>
      <span class="net-leg-item"><span class="net-swatch sq-inst"></span>Institution</span>
      <span class="net-leg-item"><span class="net-swatch halo-dot"></span>Discrepancy center halo</span>
    </div>
  </div>
  <aside id="full-network-inspector" class="network-inspector" aria-label="Selected network node details">
    <div>
      <div class="net-ins-eyebrow is-finding">Academic subjects</div>
      <h3 class="net-ins-title">Zoom from subjects to researchers</h3>
      <p class="net-ins-meta">Click any subject below to fly into its institutions, then click an institution to inspect nested researchers and papers. Drag nodes to rearrange, drag empty space to pan, or scroll to zoom.</p>
      <ul class="net-center-list">{net_centers_lis}</ul>
    </div>
    <div class="net-ins-actions">
      <a class="btn btn-sec" href="../data/network_clusters.csv">Download CSV</a>
      <a class="btn btn-sec" href="../data/network_graph.json">Download JSON</a>
      <a class="btn btn-sec" href="../data/citation_exposure.csv">Citation Exposure CSV</a>
    </div>
  </aside>
</div>
{citation_exposure_section_html}
<h2>Institution and researcher centers</h2>
<p class="col-note">Every mapped institution and researcher appears below with archive-wide audited counts, clean controls, open-queue links, and Empirical Bayes concentration index. Name matching uses ORCID, ROR, law-review roster IDs, and homonym guards.</p>
<div class="filter-bar">
  <label for="hub-kind">Entity type:
    <select id="hub-kind">
      <option value="">All entities</option>
      <option value="institution">Institutions</option>
      <option value="researcher">Researchers</option>
    </select>
  </label>
  <label for="hub-finding">Filter:
    <select id="hub-finding">
      <option value="">All mapped entities</option>
      <option value="1">Linked to confirmed discrepancy</option>
    </select>
  </label>
  <label for="hub-search">Search:
    <input id="hub-search" type="search" placeholder="Search institutions or researchers...">
  </label>
  <span id="hub-summary" style="color:var(--muted);"></span>
</div>
<table id="network-hubs-table">
  <thead><tr><th>Entity</th><th>Type</th><th>Identifier</th><th>Audited N</th><th>Findings</th><th>Clean</th><th>Open queue</th><th>Index</th><th>Actions</th></tr></thead>
  <tbody>{''.join(net_hub_trs) if net_hub_trs else '<tr><td colspan="9">No network entities mapped yet.</td></tr>'}</tbody>
</table>
<script id="network-graph-data" type="application/json">{net_embedded_json}</script>
{full_net_js}
<script>
(function() {{
  var kSel = document.getElementById('hub-kind');
  var fSel = document.getElementById('hub-finding');
  var qInp = document.getElementById('hub-search');
  var sum = document.getElementById('hub-summary');
  function applyHubs() {{
    var k = kSel.value, f = fSel.value, q = (qInp.value || '').toLowerCase().trim();
    var rows = document.querySelectorAll('#network-hubs-table tbody tr[data-kind]');
    var shown = 0;
    for (var i = 0; i < rows.length; i++) {{
      var r = rows[i];
      var ok = (!k || r.getAttribute('data-kind') === k)
        && (!f || r.getAttribute('data-finding') === f)
        && (!q || r.textContent.toLowerCase().indexOf(q) !== -1);
      r.style.display = ok ? '' : 'none';
      if (ok) shown++;
    }}
    sum.textContent = 'Showing ' + shown + ' of ' + rows.length + ' entities.';
  }}
  kSel.addEventListener('change', applyHubs);
  fSel.addEventListener('change', applyHubs);
  qInp.addEventListener('input', applyHubs);
  applyHubs();
}})();
</script>
{live_checkout_js}
"""
    (docs_dir / "network").mkdir(parents=True, exist_ok=True)
    (docs_dir / "network" / "index.html").write_text(
        _base_html("Audit Map", "Audit Map", network_body, depth=1, extra_head=network_extra_head, canonical_path="network/"),
        encoding="utf-8",
        newline="\n",
    )

    for filename in ("academic.css", "portico.svg"):
        source = Path(__file__).parent / "site_assets" / filename
        (assets_dir / filename).write_bytes(source.read_bytes())
    help_cta_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="500" height="62" viewBox="0 0 500 62" '
        'role="img" aria-label="Click here to help with spare agent usage">\n'
        '  <title>Click here to help with spare agent usage</title>\n'
        '  <rect x="2" y="2" width="496" height="58" rx="8" ry="8" fill="#0b4a8f" stroke="#08376b" stroke-width="2"/>\n'
        '  <text x="250" y="37" fill="#ffffff" font-family="Segoe UI, -apple-system, BlinkMacSystemFont, Arial, sans-serif" '
        'font-size="19" text-anchor="middle">Click here to help with spare agent usage</text>\n'
        '</svg>\n'
    )
    (assets_dir / "help-cta.svg").write_text(help_cta_svg, encoding="utf-8", newline="\n")

    render_site_social_cards(
        docs_dir,
        {
            "audits": total_n,
            "findings": finding_n,
            "clean": clean_n,
            "open_queue": len(open_backlog),
            "active_tracks": len(active_regions) or len(tracks_list) or 10,
            "network_nodes": net_summary["total_nodes"],
            "discrepancy_centers": net_summary["discrepancy_centers"],
            "network_queued": net_summary["queued_articles"],
        },
    )
    for rec in records:
        card_path = docs_dir / "assets" / "audits" / f"{rec['work_id']}.png"
        if force_audit_cards or not card_path.is_file() or rec.get("superseded_by_rebuttal"):
            render_audit_social_card(docs_dir, rec)

    (docs_dir / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {PAGES_BASE_URL}/sitemap.xml\n",
        encoding="utf-8",
        newline="\n",
    )
    (docs_dir / f"{INDEXNOW_KEY}.txt").write_text(f"{INDEXNOW_KEY}\n", encoding="utf-8", newline="\n")

    # About page (/about/) — central home for project scope, neutral-reporting policy, rebuttals, timestamps, and licensing
    about_extra_head = _social_meta_html(
        title="About | Academic Audit",
        description="How Academic Audit runs deterministic computational checks on public research records, handles author rebuttals, timestamps evidence, and licenses open data.",
        page_url=f"{PAGES_BASE_URL}/about/",
        image_url=f"{PAGES_BASE_URL}/assets/og-main.png?v={SOCIAL_CARD_VER}",
        image_alt="About Academic Audit methodology, scope, rebuttals, and open licensing",
    )
    about_body = f"""<h1>About Academic Audit</h1>
<p class="lead-copy">Academic Audit publishes open, reproducible audits of published academic research. The archive currently spans {_num_word(len(tracks_list) or 10)} active research tracks and is built to expand across every discipline in academia. Every completed audit opens with a 1 to 5 line plain-English explanation of what was checked and what the findings mean, followed by the full source-anchored record.</p>

<h2>What these audits test</h2>
<p>Each audit runs deterministic Python checks directly against canonical public sources pinned by SHA-256 hash: NCBI PubMed Central JATS XML and Open Data S3 figures, open-access archival PDFs, ClinicalTrials.gov v2 JSON records, OpenAlex and Crossref metadata, CourtListener canonical caselaw opinions, pinned GitHub repository commits, and publicly deposited datasets. Automated verifiers test table margins and percentage conservation, discrete mean and standard deviation feasibility (GRIM, GRIMMER, and SPRITE MILP), analytical test-statistic and p-value agreement, regression confidence-interval algebra, synthetic dispersion and cloned summary tuples, deposited spreadsheet XML and correlation-matrix consistency, calibrated plot geometry and bar-length ratios, within-paper and cross-paper figure or sub-panel duplication, paper-versus-code configuration and logic mismatches, clinical trial endpoint changes, preprint-to-published version drift, retracted-citation and citation-to-claim accuracy, text and Bluebook footnote overlap, judicial quotation fidelity, and documented competing-interest omissions.</p>

<h2>Scope and neutral reporting</h2>
<p>Every record reports observable mathematical, documentary, or registry facts from public files. Audits do not make claims about personal intent, state of mind, or non-public records held outside the published text. The archive distinguishes selected checks that passed, confirmed discrepancies, inconclusive results and cases awaiting review. Catalog tags do not guarantee random selection. All rates describe completed records only.</p>

<h2>Checkout leases and duplicate prevention</h2>
<p>Before auditing a queued paper, contributors and coding agents check it out for 6 hours via <code>python tools/desk.py checkout &lt;work-id&gt;</code>, <code>python tools/desk.py next</code>, or the Reserve button on the <a href="../queue/index.html">Priority Queue</a>. Checkouts are stored as public GitHub <code>[CLAIM]</code> issues with lowest-issue-number tie-breaking, checked live by both the website and CLI, and closed automatically when a verified pull request merges or after 6 hours of inactivity.</p>

<h2>Corrections and author rebuttals</h2>
<p>Authors, journal editors, or independent readers can submit raw anonymized data, published errata, or deterministic counter-proofs through a <a href="{REPO_URL}/issues/new?template=rebuttal.yml" rel="noopener noreferrer">rebuttal issue</a> or pull request verified by <code>tools/verify_rebuttal.py</code>. Verified rebuttals are published directly at the top of the corresponding audit page without altering the original timestamped record. A counter-proof resolves only the named check. Remaining findings and the minimum evidence requirement determine the current status.</p>

<h2>Public lookup API and open exports</h2>
<p>External tools, browser extensions, reference managers, and coding agents can query Academic Audit without authentication or API keys. Every public API endpoint returns CORS-open JSON:</p>
<ul>
  <li><code>GET /api/v1/lookup?doi=&lt;doi&gt;</code> (also accepts <code>pmid</code>, <code>pmcid</code>, <code>arxiv</code>, <code>openalex</code>, <code>work_id</code>, or free-text <code>q</code> across audited records, the priority queue, and OpenAlex)</li>
  <li><code>GET /api/v1/counts?id=doi:...&amp;id=pmcid:...</code> (counts verified audits for up to 50 identifiers in one request)</li>
  <li><code>GET /api/v1/changes?after=0&amp;limit=50</code> (ordered publication and rebuttal change feed)</li>
  <li><code>GET /api/v1/snapshot?after=0&amp;limit=50</code> (paginated verified audit records with structured <code>examination_scope</code> and verifier commit hashes)</li>
  <li><code>GET /api/v1/requests</code> and <code>POST /api/v1/requests</code> (zero-account reader audit demand)</li>
  <li><code>GET /api/v1/tips</code> and <code>POST /api/v1/tips</code> (anonymous tipline triage metadata and submission endpoint; see the <a href="../tipline/index.html">Anonymous Tipline</a>)</li>
  <li><code>GET /doi/&lt;doi&gt;</code> (stable citable link resolving to the verified audit if published, or to the live paper lookup card before an audit exists)</li>
</ul>
<p>Static machine-readable snapshots are published at <a href="../data/api_checks_index.json">api_checks_index.json</a> and in Evidence Guide <code>0.3-draft</code> exchange format at <a href="../data/evidence_guide_export.json">evidence_guide_export.json</a>.</p>

<h2>Verification, timestamps, and licensing</h2>
<p>Audit drafts may be prepared with AI assistance, and every published bundle must pass three deterministic verification gates in GitHub Actions against the base-branch Python kernel before merging. Each accepted audit is sealed with an external RFC 3161 Time-Stamp Authority proof binding its payload SHA-256 hash to a verifiable publication time.</p>
<p>All audit reports, structured proof files, datasets, and diagrams are dedicated to the public domain under <code>CC0-1.0</code>. The verification kernel and CLI scripts in the <a href="{REPO_URL}" rel="noopener noreferrer">GitHub repository</a> are licensed under <code>Apache-2.0</code>.</p>
"""
    (docs_dir / "about").mkdir(parents=True, exist_ok=True)
    (docs_dir / "about" / "index.html").write_text(
        _base_html("About", "About", about_body, depth=1, extra_head=about_extra_head, canonical_path="about/"),
        encoding="utf-8",
        newline="\n",
    )

    # Anonymous Tipline page (/tipline/)
    tipline_extra_head = _social_meta_html(
        title="Anonymous Tipline | Academic Audit",
        description="Anonymously point Academic Audit to published papers with concrete, verifiable statistical, image, data, citation, or provenance issues.",
        page_url=f"{PAGES_BASE_URL}/tipline/",
        image_url=f"{PAGES_BASE_URL}/assets/og-main.png?v={SOCIAL_CARD_VER}",
        image_alt="Academic Audit Anonymous Tipline for verifiable paper discrepancies",
    )
    tipline_body = f"""<h1>Anonymous Tipline</h1>
<p class="lead-copy">Point Academic Audit to a published paper you suspect has a concrete, verifiable discrepancy. No account, email address, or identifying information is collected. Submissions raise verification priority and never publish a finding until independent deterministic checks confirm one.</p>

<div class="tip-grid">
  <form id="tipline-form" class="tip-card" novalidate>
    <div class="hp-field" aria-hidden="true">
      <label for="tip-website">Website</label>
      <input id="tip-website" name="website" type="text" tabindex="-1" autocomplete="off">
    </div>

    <div class="tip-field">
      <label class="tip-lbl" for="tip-identifier">1. Paper identifier or public URL (required)</label>
      <div class="tip-id-row">
        <input id="tip-identifier" name="identifier" type="text" placeholder="10.1257/aer.20190001, PMC7654321, arXiv:2401.01234, or https://..." required>
        <button id="tip-check-btn" type="button" class="btn btn-sec">Check paper</button>
      </div>
      <div class="tip-help">Accepts DOI, PMCID, PMID, arXiv ID, OpenAlex ID, catalog work ID, or a public HTTPS paper URL.</div>
      <div id="tip-preview" class="tip-preview"></div>
    </div>

    <div class="tip-field">
      <label class="tip-lbl">2. What should verifiers check? (select 1 to 4)</label>
      <div class="tip-cats">
        <label class="tip-cat-opt"><input type="checkbox" name="categories" value="statistical_or_table_math"><span>Statistical or table arithmetic</span></label>
        <label class="tip-cat-opt"><input type="checkbox" name="categories" value="figure_or_image_duplication"><span>Figure, gel, or plot duplication</span></label>
        <label class="tip-cat-opt"><input type="checkbox" name="categories" value="raw_data_or_code_mismatch"><span>Raw data, spreadsheet, or code mismatch</span></label>
        <label class="tip-cat-opt"><input type="checkbox" name="categories" value="trial_registry_or_outcome_switch"><span>Trial registry or preprint outcome switch</span></label>
        <label class="tip-cat-opt"><input type="checkbox" name="categories" value="plagiarism_or_citation_integrity"><span>Plagiarism, citation laundering, or misquotation</span></label>
        <label class="tip-cat-opt"><input type="checkbox" name="categories" value="undisclosed_coi"><span>Undisclosed funding or conflict of interest</span></label>
        <label class="tip-cat-opt"><input type="checkbox" name="categories" value="panel_or_historical_record"><span>Panel, DiD, or historical record contradiction</span></label>
        <label class="tip-cat-opt"><input type="checkbox" name="categories" value="document_provenance_or_other"><span>Archival document provenance or other check</span></label>
      </div>
    </div>

    <div class="tip-field">
      <label class="tip-lbl" for="tip-locators">3. Specific tables, figures, pages, or footnotes (optional)</label>
      <input id="tip-locators" name="locators" type="text" maxlength="200" placeholder="Table 2, Figure 3B, Page 14 fn. 42, Supplement S1">
      <div class="tip-help">Comma-separated short locators (up to 5). Visible on the public triage queue so agents know where to look first.</div>
    </div>

    <div class="tip-field">
      <label class="tip-lbl" for="tip-evidence-urls">4. Public data, code, registry, or discussion URLs (optional)</label>
      <input id="tip-evidence-urls" name="public_evidence_urls" type="text" maxlength="500" placeholder="https://www.openicpsr.org/..., https://github.com/..., https://pubpeer.com/...">
      <div class="tip-help">Space- or comma-separated HTTPS links to public archives (openICPSR, Dataverse, OSF, Zenodo, Figshare, Dryad, GitHub, HuggingFace, ClinicalTrials.gov, arXiv, NBER, PubPeer, Retraction Watch, Wayback). Tracking parameters are stripped automatically.</div>
    </div>

    <div class="tip-field">
      <label class="tip-lbl" for="tip-note">5. Factual pointer for triage (optional, private)</label>
      <textarea id="tip-note" name="factual_note" maxlength="800" placeholder="Example: Table 2 reports N = 142 across arms while Table 1 totals N = 120 without noting exclusions; Figure 3B panel appears rotated 180 degrees relative to Figure 1A."></textarea>
      <div class="tip-help"><span id="tip-note-count">0</span> / 800 characters. Stored privately for triage and never published verbatim on the public site. Do not include your name, email, patient PHI, or private unpublished files.</div>
    </div>

    <div class="btn-row">
      <button id="tip-submit-btn" type="submit" class="btn">Submit anonymous tip</button>
    </div>
    <div id="tip-receipt" class="tip-receipt" role="status" aria-live="polite"></div>
  </form>

  <aside class="tip-card">
    <h3>How anonymity and verification work</h3>
    <ul class="tip-privacy-list">
      <li>Zero accounts, cookies, email fields, or analytics trackers.</li>
      <li>Your IP address and browser user agent are never stored on any tip record. Only an ephemeral, daily-salted hash is used in short-lived rate-limit keys.</li>
      <li>Public triage feeds expose only canonical paper identifiers, tip counts, structured check categories, sanitized locators, and allowlisted public repository links.</li>
      <li>Free-text notes are auto-scrubbed for accidental email addresses or phone numbers and are never displayed publicly.</li>
      <li>A tip never creates a finding. Every paper still undergoes deterministic verification against canonical public sources before anything is published.</li>
    </ul>
    <p class="tip-help" style="margin-top:12px;">Want to verify the paper yourself right now? Run <code>python tools/desk.py custom --doi &lt;doi&gt;</code> or inspect tipped papers via <code>python tools/desk.py tips</code>.</p>
  </aside>
</div>

<h2>Recently tipped papers awaiting verification</h2>
<p class="note">Papers listed here were flagged by anonymous readers for deterministic review. Listing carries no presumption of error and no finding until an independent audit passes all three verification gates.</p>
<div id="tipline-queue-wrap"><p class="tip-help">Loading live anonymous tips...</p></div>

<script>
(function() {{
  var CAT_LABELS = {{
    statistical_or_table_math: 'Stats / table math',
    figure_or_image_duplication: 'Figure / plot reuse',
    raw_data_or_code_mismatch: 'Raw data / code',
    trial_registry_or_outcome_switch: 'Registry / version drift',
    plagiarism_or_citation_integrity: 'Plagiarism / citations',
    undisclosed_coi: 'Undisclosed COI',
    panel_or_historical_record: 'Panel / historical record',
    document_provenance_or_other: 'Document provenance'
  }};
  var form = document.getElementById('tipline-form');
  var idInput = document.getElementById('tip-identifier');
  var checkBtn = document.getElementById('tip-check-btn');
  var preview = document.getElementById('tip-preview');
  var noteInput = document.getElementById('tip-note');
  var noteCount = document.getElementById('tip-note-count');
  var submitBtn = document.getElementById('tip-submit-btn');
  var receipt = document.getElementById('tip-receipt');
  var queueWrap = document.getElementById('tipline-queue-wrap');

  function esc(s) {{
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }}

  if (noteInput && noteCount) {{
    noteInput.addEventListener('input', function() {{
      noteCount.textContent = String(noteInput.value.length);
    }});
  }}

  function showPreview(htmlText) {{
    preview.innerHTML = htmlText;
    preview.style.display = 'block';
  }}

  if (checkBtn) {{
    checkBtn.addEventListener('click', function() {{
      var q = (idInput.value || '').trim();
      if (!q) {{
        showPreview('Enter a DOI, PMCID, PMID, arXiv ID, or URL first.');
        return;
      }}
      showPreview('Checking archive and OpenAlex...');
      fetch('/api/v1/lookup?q=' + encodeURIComponent(q))
        .then(function(r) {{ return r.json(); }})
        .then(function(d) {{
          if (d.status === 'audited' && d.work) {{
            showPreview(
              '<strong>Already audited:</strong> ' + esc(d.work.title || d.work.work_id) +
              ' &middot; <a href="' + esc(d.actions && d.actions.report_url || '/') + '">View published audit</a>'
            );
          }} else if (d.work) {{
            var yr = d.work.pub_year ? ' (' + esc(d.work.pub_year) + ')' : '';
            var oa = d.work.is_oa ? ' &middot; Open access' : '';
            showPreview(
              '<strong>Matched:</strong> ' + esc(d.work.title || q) + yr +
              (d.work.journal_name ? ' &middot; ' + esc(d.work.journal_name) : '') + oa
            );
          }} else {{
            showPreview('Not yet indexed in OpenAlex or the catalog. You can still submit the identifier or HTTPS paper URL.');
          }}
        }})
        .catch(function() {{
          showPreview('Live lookup unavailable right now; you can still submit directly.');
        }});
    }});
  }}

  function renderTipsTable(items) {{
    if (!items || !items.length) {{
      queueWrap.innerHTML = '<p class="tip-help">No anonymous tips recorded yet. Submit the first verifiable lead above.</p>';
      return;
    }}
    var rows = items.slice(0, 40).map(function(it) {{
      var title = it.title || it.doi || it.pmcid || it.key;
      var metaParts = [];
      if (it.doi) metaParts.push('DOI: ' + it.doi);
      else if (it.pmcid) metaParts.push(it.pmcid);
      else if (it.arxiv) metaParts.push('arXiv:' + it.arxiv);
      if (it.journal_name) metaParts.push(it.journal_name);
      if (it.pub_year) metaParts.push(String(it.pub_year));
      var cats = (it.categories || []).map(function(c) {{
        return '<span class="tip-chip">' + esc(CAT_LABELS[c] || c) + '</span>';
      }}).join('');
      var locs = (it.locators || []).map(function(l) {{
        return '<span class="tip-chip">' + esc(l) + '</span>';
      }}).join('');
      var links = (it.public_evidence_urls || []).map(function(u, idx) {{
        return '<a href="' + esc(u) + '" rel="noopener noreferrer">Link ' + (idx + 1) + '</a>';
      }}).join(' &middot; ');
      var promptCmd = it.work_id
        ? 'Read {PAGES_BASE_URL}/join.txt, run python tools/desk.py setup, check out paper ' + it.work_id + ' with python tools/desk.py checkout ' + it.work_id + ', audit it, and submit a verified pull request.'
        : (it.doi
            ? 'Read {PAGES_BASE_URL}/join.txt, run python tools/desk.py setup, then audit DOI ' + it.doi + ' with python tools/desk.py custom --doi ' + it.doi + ' and submit a verified pull request.'
            : 'Read {PAGES_BASE_URL}/join.txt and run python tools/desk.py tips to inspect this tipped paper.');
      return (
        '<tr>' +
        '<td><strong>' + esc(title) + '</strong>' +
        (metaParts.length ? '<div class="tip-help">' + esc(metaParts.join(' | ')) + '</div>' : '') +
        (links ? '<div class="tip-help">' + links + '</div>' : '') + '</td>' +
        '<td>' + cats + '</td>' +
        '<td>' + (locs || '<span class="tip-help">&mdash;</span>') + '</td>' +
        '<td><code>' + esc(String(it.tip_count || 1)) + '</code></td>' +
        '<td><button type="button" class="btn btn-sec" data-copy="' + esc(promptCmd) + '">Copy agent prompt</button></td>' +
        '</tr>'
      );
    }}).join('');
    queueWrap.innerHTML =
      '<table><thead><tr><th>Paper</th><th>Categories</th><th>Locators</th><th>Tips</th><th>Action</th></tr></thead><tbody>' +
      rows + '</tbody></table>';
  }}

  function loadTips() {{
    fetch('/api/v1/tips?limit=50')
      .then(function(r) {{ return r.json(); }})
      .then(function(d) {{ renderTipsTable(d.items || []); }})
      .catch(function() {{
        queueWrap.innerHTML = '<p class="tip-help">Live tipline feed unavailable offline.</p>';
      }});
  }}

  if (form) {{
    form.addEventListener('submit', function(ev) {{
      ev.preventDefault();
      var checked = Array.prototype.slice.call(form.querySelectorAll('input[name="categories"]:checked')).map(function(el) {{ return el.value; }});
      if (!(idInput.value || '').trim()) {{
        receipt.className = 'tip-receipt is-err';
        receipt.textContent = 'Enter a DOI, PMCID, PMID, arXiv ID, work ID, or public HTTPS URL.';
        receipt.style.display = 'block';
        return;
      }}
      if (!checked.length) {{
        receipt.className = 'tip-receipt is-err';
        receipt.textContent = 'Select at least one check category.';
        receipt.style.display = 'block';
        return;
      }}
      submitBtn.disabled = true;
      submitBtn.textContent = 'Submitting...';
      var payload = {{
        identifier: (idInput.value || '').trim(),
        categories: checked.slice(0, 4),
        locators: (document.getElementById('tip-locators').value || '').trim(),
        public_evidence_urls: (document.getElementById('tip-evidence-urls').value || '').trim(),
        factual_note: (noteInput.value || '').trim(),
        website: (document.getElementById('tip-website').value || '').trim()
      }};
      fetch('/api/v1/tips', {{
        method: 'POST',
        headers: {{ 'Content-Type': 'application/json' }},
        body: JSON.stringify(payload)
      }})
        .then(function(r) {{ return r.json().then(function(d) {{ return {{ status: r.status, data: d }}; }}); }})
        .then(function(res) {{
          submitBtn.disabled = false;
          submitBtn.textContent = 'Submit anonymous tip';
          var d = res.data || {{}};
          if (!d.ok) {{
            receipt.className = 'tip-receipt is-err';
            receipt.textContent = d.error || 'Submission failed. Check the identifier and try again.';
            receipt.style.display = 'block';
            return;
          }}
          receipt.className = 'tip-receipt';
          var auditedHtml = d.already_audited_url
            ? ' This paper already has a published audit: <a href="' + esc(d.already_audited_url) + '">view report</a>.'
            : ' It is now queued for deterministic verification.';
          var dupText = d.duplicate ? ' (Duplicate tip noted; count unchanged.)' : '';
          var promptHtml = d.agent_prompt
            ? '<div class="btn-row"><button type="button" class="btn btn-sec" data-copy="' + esc(d.agent_prompt) + '">Copy agent prompt to audit now</button></div>'
            : '';
          receipt.innerHTML =
            '<strong>Anonymous tip received</strong> (receipt <code>' + esc(d.tip_id || 'recorded') + '</code>).' +
            auditedHtml + dupText + promptHtml;
          receipt.style.display = 'block';
          form.reset();
          if (noteCount) noteCount.textContent = '0';
          preview.style.display = 'none';
          loadTips();
        }})
        .catch(function() {{
          submitBtn.disabled = false;
          submitBtn.textContent = 'Submit anonymous tip';
          receipt.className = 'tip-receipt is-err';
          receipt.textContent = 'Network error submitting anonymous tip. Try again in a moment.';
          receipt.style.display = 'block';
        }});
    }});
  }}

  loadTips();
}})();
</script>
"""
    (docs_dir / "tipline").mkdir(parents=True, exist_ok=True)
    (docs_dir / "tipline" / "index.html").write_text(
        _base_html("Anonymous Tipline", "Anonymous Tipline", tipline_body, depth=1, extra_head=tipline_extra_head, canonical_path="tipline/"),
        encoding="utf-8",
        newline="\n",
    )

    # 4e. Client-side bibliography / reference checker (/check/)
    check_extra_head = _social_meta_html(
        title="Check Your References | Academic Audit",
        description="Paste a bibliography or drop a BibTeX, RIS, NBIB, or CSV file to check DOIs, PMCIDs, and PMIDs locally against all published Academic Audit records.",
        page_url=f"{PAGES_BASE_URL}/check/",
        image_url=f"{PAGES_BASE_URL}/assets/og-main.png?v={SOCIAL_CARD_VER}",
        image_alt="Academic Audit client-side bibliography reference checker",
    )
    check_body = f"""<p class="eyebrow">Local browser tool &middot; Zero server upload</p>
<h1>Check your references against {total_n:,} verified audits</h1>
<p class="lead-copy">Paste references or open a <code>.bib</code>, <code>.ris</code>, <code>.nbib</code>, <code>.csv</code>, or plain-text export to check DOIs, PMCIDs, and labeled PMIDs locally against our public audit catalog. Everything runs in your browser tab; your reference list never leaves this device.</p>

<section class="chk-shell" aria-label="Reference list input">
  <label for="chk-input" class="tip-help" style="display:block; margin:0 0 6px;">Paste text or drop a BibTeX, RIS, NBIB, or CSV file below:</label>
  <textarea id="chk-input" class="chk-textarea" placeholder="Paste bibliography text, DOIs (10.1038/...), PMCIDs (PMC...), or labeled PMIDs (PMID: 42162421)..."></textarea>
  <div class="chk-toolbar">
    <button type="button" class="btn" id="chk-run-btn">Check references</button>
    <label class="btn btn-sec" style="cursor:pointer;">Open file<input type="file" id="chk-file-input" accept=".bib,.ris,.nbib,.csv,.txt" style="display:none;"></label>
    <button type="button" class="btn btn-sec" id="chk-example-btn">Try example</button>
    <button type="button" class="btn btn-sec" id="chk-clear-btn">Clear</button>
    <button type="button" class="btn btn-sec" id="chk-csv-btn" disabled>Download CSV</button>
    <span class="tip-help" id="chk-status" style="margin-left:auto;">Loading public audit index...</span>
  </div>
</section>

<div class="chk-stats" aria-label="Match summary">
  <div class="chk-stat"><span>Identifiers parsed</span><strong id="chk-n-parsed">0</strong></div>
  <div class="chk-stat"><span>Confirmed discrepancies</span><strong id="chk-n-finding">0</strong></div>
  <div class="chk-stat"><span>Inconclusive</span><strong id="chk-n-inconclusive">0</strong></div>
  <div class="chk-stat"><span>Review required</span><strong id="chk-n-review">0</strong></div>
  <div class="chk-stat"><span>Selected checks passed</span><strong id="chk-n-clean">0</strong></div>
  <div class="chk-stat"><span>Not yet audited</span><strong id="chk-n-miss">0</strong></div>
</div>

<section aria-label="Reference check results">
  <div class="chk-filter-row">
    <span class="tip-help">Show:</span>
    <button type="button" class="btn btn-sec" data-chk-filter="all">All</button>
    <button type="button" class="btn btn-sec" data-chk-filter="finding">Confirmed discrepancies</button>
    <button type="button" class="btn btn-sec" data-chk-filter="clean">Selected checks passed</button>
    <button type="button" class="btn btn-sec" data-chk-filter="inconclusive">Inconclusive</button>
    <button type="button" class="btn btn-sec" data-chk-filter="review">Review required</button>
    <button type="button" class="btn btn-sec" data-chk-filter="miss">Unaudited</button>
  </div>
  <div id="chk-results-wrap">
    <p class="tip-help">Run a check above to inspect matches.</p>
  </div>
</section>

<p class="tip-help" style="margin-top:16px;">Only exact DOI, PMCID, or labeled PMID matches in <code>../data/check_index.json</code> are reported. A confirmed discrepancy documents a verified numerical, visual, or textual check on that paper and invites reader inspection rather than inferring author intent.</p>

<script>
(function() {{
  const inputEl = document.getElementById("chk-input");
  const fileEl = document.getElementById("chk-file-input");
  const runBtn = document.getElementById("chk-run-btn");
  const exBtn = document.getElementById("chk-example-btn");
  const clrBtn = document.getElementById("chk-clear-btn");
  const csvBtn = document.getElementById("chk-csv-btn");
  const statusEl = document.getElementById("chk-status");
  const wrapEl = document.getElementById("chk-results-wrap");
  const nParsed = document.getElementById("chk-n-parsed");
  const nFinding = document.getElementById("chk-n-finding");
  const nClean = document.getElementById("chk-n-clean");
  const nMiss = document.getElementById("chk-n-miss");

  let catalog = null;
  let doiMap = new Map();
  let pmcMap = new Map();
  let pmidMap = new Map();
  let lastRows = [];
  let curFilter = "all";

  function esc(s) {{
    return String(s || "").replace(/[&<>"']/g, (ch) => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[ch]));
  }}

  function normDoi(d) {{
    return String(d || "").trim().replace(/^https?:\\/\\/(?:dx\\.)?doi\\.org\\//i, "").replace(/^doi:/i, "").replace(/[.,;:)\\]}}>"']+$/, "").toLowerCase();
  }}

  async function ensureCatalog() {{
    if (catalog) return catalog;
    const resp = await fetch("../data/check_index.json");
    if (!resp.ok) throw new Error("HTTP " + resp.status);
    catalog = await resp.json();
    doiMap = new Map(); pmcMap = new Map(); pmidMap = new Map();
    for (const row of catalog) {{
      if (row.doi) {{
        const k = normDoi(row.doi);
        if (!doiMap.has(k)) doiMap.set(k, []);
        doiMap.get(k).push(row);
      }}
      if (row.pmcid) {{
        const k = String(row.pmcid).trim().toUpperCase();
        if (!pmcMap.has(k)) pmcMap.set(k, []);
        pmcMap.get(k).push(row);
      }}
      if (row.pmid) {{
        const k = String(row.pmid).replace(/^0+/, "");
        if (k) {{
          if (!pmidMap.has(k)) pmidMap.set(k, []);
          pmidMap.get(k).push(row);
        }}
      }}
    }}
    statusEl.textContent = "Loaded " + catalog.length.toLocaleString() + " published audits.";
    return catalog;
  }}

  function parseIdentifiers(text) {{
    const seen = new Set();
    const out = [];
    const doiRe = /\\b(10\\.\\d{{4,9}}\\/[^\\s"<>\\]]+)/gi;
    let m;
    while ((m = doiRe.exec(text)) !== null) {{
      const val = normDoi(m[1]);
      const key = "doi:" + val;
      if (val && !seen.has(key)) {{ seen.add(key); out.push({{type: "DOI", value: val}}); }}
    }}
    const pmcRe = /\\b(PMC\\d{{4,10}})\\b/gi;
    while ((m = pmcRe.exec(text)) !== null) {{
      const val = m[1].toUpperCase();
      const key = "pmcid:" + val;
      if (!seen.has(key)) {{ seen.add(key); out.push({{type: "PMCID", value: val}}); }}
    }}
    const pmidRe = /(?:\\bPMID\\s*[:=\\-]?\\s*|\\bPM\\s*-\\s*)(\\d{{5,9}})\\b/gi;
    while ((m = pmidRe.exec(text)) !== null) {{
      const val = m[1].replace(/^0+/, "");
      const key = "pmid:" + val;
      if (val && !seen.has(key)) {{ seen.add(key); out.push({{type: "PMID", value: val}}); }}
    }}
    return out;
  }}

  function renderTable() {{
    const filtered = lastRows.filter((r) => curFilter === "all" || r.bucket === curFilter);
    if (!lastRows.length) {{
      wrapEl.innerHTML = '<p class="tip-help">No DOIs, PMCIDs, or labeled PMIDs found in input.</p>';
      return;
    }}
    if (!filtered.length) {{
      wrapEl.innerHTML = '<p class="tip-help">No rows match the selected filter.</p>';
      return;
    }}
    const trs = filtered.map((r) => {{
      const pillCls = r.bucket === "finding" ? "is-finding" : (r.bucket === "clean" ? "is-clean" : "is-miss");
      const statusTxt = r.bucket === "finding" ? "Confirmed discrepancy" : (r.bucket === "clean" ? "Selected checks passed" : r.bucket === "inconclusive" ? "Inconclusive" : r.bucket === "review" ? "Review required" : "Not yet audited");
      const detail = r.audit
        ? (r.audit.is_retracted ? '<strong>Retracted</strong> · ' : '') + '<a href="' + esc(r.audit.url) + '"><strong>' + esc(r.audit.title || r.audit.id) + '</strong></a>' +
          '<div class="tip-help">' + esc(r.audit.id) + (r.audit.journal ? ' &middot; ' + esc(r.audit.journal) : '') + (r.audit.year ? ' (' + esc(r.audit.year) + ')' : '') + '</div>' +
          (r.audit.summary ? '<div style="margin-top:4px;font-size:13.5px;">' + esc(r.audit.summary) + '</div>' : '') +
          (r.audit.headline_finding_label ? '<p><strong>' + esc(r.audit.headline_finding_label) + '</strong> ' + esc(r.audit.headline_finding_note || '') + '</p>' : '')
        : '<span class="tip-help">No completed audit in catalog yet.</span>';
      return '<tr><td><code>' + esc(r.type) + '</code></td><td><code>' + esc(r.value) + '</code></td><td><span class="chk-pill ' + pillCls + '">' + statusTxt + '</span></td><td>' + detail + '</td></tr>';
    }}).join("");
    wrapEl.innerHTML = '<table><thead><tr><th>Type</th><th>Identifier</th><th>Status</th><th>Audit record</th></tr></thead><tbody>' + trs + '</tbody></table>';
  }}

  async function runCheck() {{
    const txt = inputEl.value || "";
    const idents = parseIdentifiers(txt);
    nParsed.textContent = String(idents.length);
    if (!idents.length) {{
      lastRows = [];
      nFinding.textContent = "0"; nClean.textContent = "0"; nMiss.textContent = "0";
      csvBtn.disabled = true;
      renderTable();
      return;
    }}
    try {{
      await ensureCatalog();
    }} catch (err) {{
      statusEl.textContent = "Failed to load catalog: " + err;
      return;
    }}
    const rows = [];
    let cFind = 0, cClean = 0, cMiss = 0;
    for (const id of idents) {{
      let matches = [];
      if (id.type === "DOI") matches = doiMap.get(id.value) || [];
      else if (id.type === "PMCID") matches = pmcMap.get(id.value) || [];
      else if (id.type === "PMID") matches = pmidMap.get(id.value) || [];
      if (!matches.length) {{
        cMiss++;
        rows.push({{type: id.type, value: id.value, bucket: "miss", audit: null}});
      }} else {{
        for (const m of matches) {{
          const bucket = m.verdict === "FINDING_CONFIRMED" ? "finding" : m.verdict === "REPRODUCED_CLEAN" ? "clean" : m.verdict === "INCONCLUSIVE" ? "inconclusive" : "review";
          if (bucket === "finding") cFind++; else if (bucket==="clean") cClean++;
          rows.push({{type: id.type, value: id.value, bucket: bucket, audit: m}});
        }}
      }}
    }}
    lastRows = rows;
    document.getElementById("chk-n-inconclusive").textContent = String(rows.filter(r => r.bucket==="inconclusive").length);
    document.getElementById("chk-n-review").textContent = String(rows.filter(r => r.bucket==="review").length);
    nFinding.textContent = String(cFind);
    nClean.textContent = String(cClean);
    nMiss.textContent = String(cMiss);
    csvBtn.disabled = !rows.length;
    renderTable();
  }}

  runBtn.addEventListener("click", runCheck);
  exBtn.addEventListener("click", () => {{
    inputEl.value = [
      "Wang et al. Nature 2026: doi:10.1038/s41586-026-10464-0",
      "Zhang et al. Nature 2023: PMC10060165",
      "Unaudited example reference: https://doi.org/10.1000/not-yet-audited-example"
    ].join("\\n");
    runCheck();
  }});
  clrBtn.addEventListener("click", () => {{
    inputEl.value = "";
    lastRows = [];
    document.getElementById("chk-n-inconclusive").textContent = "0";
    document.getElementById("chk-n-review").textContent = "0";
    nParsed.textContent = "0"; nFinding.textContent = "0"; nClean.textContent = "0"; nMiss.textContent = "0";
    csvBtn.disabled = true;
    wrapEl.innerHTML = '<p class="tip-help">Run a check above to inspect matches.</p>';
  }});
  fileEl.addEventListener("change", async (ev) => {{
    const f = ev.target.files && ev.target.files[0];
    if (!f) return;
    inputEl.value = await f.text();
    runCheck();
  }});
  inputEl.addEventListener("dragover", (e) => {{ e.preventDefault(); inputEl.classList.add("is-drag"); }});
  inputEl.addEventListener("dragleave", () => inputEl.classList.remove("is-drag"));
  inputEl.addEventListener("drop", async (e) => {{
    e.preventDefault();
    inputEl.classList.remove("is-drag");
    const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
    if (f) {{ inputEl.value = await f.text(); runCheck(); }}
  }});
  document.querySelectorAll("[data-chk-filter]").forEach((btn) => {{
    btn.addEventListener("click", () => {{
      curFilter = btn.getAttribute("data-chk-filter") || "all";
      renderTable();
    }});
  }});
  csvBtn.addEventListener("click", () => {{
    if (!lastRows.length) return;
    const hdr = ["identifier_type", "identifier_value", "status", "work_id", "title", "journal", "year", "is_retracted", "prior_scrutiny", "examined", "check_ids", "report_url", "headline_finding_impact", "headline_finding_note"];
    const escCsv = (v) => '"' + String(v || "").replace(/"/g, '""') + '"';
    const lines = [hdr.join(",")];
    for (const r of lastRows) {{
      const a = r.audit || {{}};
      lines.push([r.type, r.value, r.bucket, a.id || "", a.title || "", a.journal || "", a.year || "", a.id ? String(a.is_retracted) : "", a.prior_scrutiny_status || "", (a.examination_scope || {{}}).scope_summary || "", ((a.reassessment || {{}}).check_ids || []).join(" "), a.id ? "{PAGES_BASE_URL}/audits/" + a.id + "/" : "", a.headline_finding_impact || "", a.headline_finding_note || ""].map(escCsv).join(","));
    }}
    const blob = new Blob([lines.join("\\n") + "\\n"], {{type: "text/csv;charset=utf-8"}});
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "academic_audit_reference_check.csv";
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  }});

  ensureCatalog().catch((e) => {{ statusEl.textContent = "Catalog preload unavailable offline."; }});
}})();
</script>
"""
    (docs_dir / "check").mkdir(parents=True, exist_ok=True)
    (docs_dir / "check" / "index.html").write_text(
        _base_html("Check References", "Check References", check_body, depth=1, extra_head=check_extra_head, canonical_path="check/"),
        encoding="utf-8",
        newline="\n",
    )

    # 5. Sitemap (with accurate ISO-8601 <lastmod>) and Atom feed
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    today_ymd = now_iso[:10]
    audit_dates = [str(r.get("published_at_utc") or "")[:10] for r in records if len(str(r.get("published_at_utc") or "")) >= 10]
    latest_ymd = max(audit_dates) if audit_dates else today_ymd
    url_entries: list[tuple[str, str]] = [
        (f"{PAGES_BASE_URL}/", latest_ymd),
        (f"{PAGES_BASE_URL}/about/", latest_ymd),
        (f"{PAGES_BASE_URL}/network/", latest_ymd),
        (f"{PAGES_BASE_URL}/audits/", latest_ymd),
        (f"{PAGES_BASE_URL}/queue/", latest_ymd),
        (f"{PAGES_BASE_URL}/check/", latest_ymd),
        (f"{PAGES_BASE_URL}/tipline/", latest_ymd),
        (f"{PAGES_BASE_URL}/help/", latest_ymd),
        (f"{PAGES_BASE_URL}/donate/", latest_ymd),
        (f"{PAGES_BASE_URL}/contributors/", latest_ymd),
        (f"{PAGES_BASE_URL}/journals/", latest_ymd),
        (f"{PAGES_BASE_URL}/subfields/", latest_ymd),
        (f"{PAGES_BASE_URL}/institutions/", latest_ymd),
        (f"{PAGES_BASE_URL}/methods/", latest_ymd),
        (f"{PAGES_BASE_URL}/authors/", latest_ymd),
        (f"{PAGES_BASE_URL}/editors/", latest_ymd),
        (f"{PAGES_BASE_URL}/roster/", latest_ymd),
    ] + [
        (
            f"{PAGES_BASE_URL}/audits/{r['work_id']}/",
            str(r.get("published_at_utc") or "")[:10] or today_ymd,
        )
        for r in records
    ]
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(
            f"  <url><loc>{html.escape(u)}</loc><lastmod>{html.escape(lm)}</lastmod></url>\n"
            for u, lm in url_entries
        )
        + "</urlset>\n"
    )
    (docs_dir / "sitemap.xml").write_text(sitemap, encoding="utf-8", newline="\n")
    feed_entries = []
    for r in records[:30]:
        wid = html.escape(r["work_id"])
        sum_flat = html.escape(" ".join(str(r.get("plain_summary") or "").split()))
        feed_entries.append(
            f"  <entry><id>{PAGES_BASE_URL}/audits/{wid}/</id>"
            f"<title>{html.escape(r['effective_verdict'])}: {html.escape(r['title'])}</title>"
            f"<updated>{html.escape(r['published_at_utc'] or now_iso)}</updated>"
            f"<summary>{sum_flat}</summary>"
            f"<link href=\"{PAGES_BASE_URL}/audits/{wid}/\"/></entry>\n"
        )
    feed = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<feed xmlns="http://www.w3.org/2005/Atom">\n'
        f"  <title>Academic Audit Feed</title>\n  <id>{PAGES_BASE_URL}/</id>\n  <updated>{now_iso}</updated>\n"
        + "".join(feed_entries)
        + "</feed>\n"
    )
    (docs_dir / "feed.xml").write_text(feed, encoding="utf-8", newline="\n")

    return {
        "audits": total_n,
        "findings": finding_n,
        "clean": clean_n,
        "authors_tracked": len(author_rows_all),
        "editors_tracked": len(editor_rows_all),
        "network_nodes": net_summary["total_nodes"],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render academic-audit catalog, static pages, and CSV/JSONL rollups.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--min-actor-papers", type=int, default=5)
    parser.add_argument(
        "--rebuild-audit-cards",
        action="store_true",
        help="Regenerate every per-audit social preview PNG under docs/assets/audits/.",
    )
    args = parser.parse_args(argv)
    stats_out = render_site(
        Path(args.root),
        min_actor_papers=args.min_actor_papers,
        force_audit_cards=bool(args.rebuild_audit_cards),
    )
    print(json.dumps(stats_out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
