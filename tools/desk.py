#!/usr/bin/env python3
"""Unified crowdsourced CLI desk for ambientchiefbridge-cmd/academic-audit.

Coordinates GitHub Issue leases ([CLAIM] <work-id>), canonical Europe PMC / OpenAlex /
ClinicalTrials.gov caching, automated precheck lead screening, [REBUTTAL] scaffolding,
static rendering, RFC 3161 timestamping, 3-stage verification, and PR submission.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import html as html_lib
import importlib.util
import json
import os
from pathlib import Path
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
from typing import Any
import urllib.parse

# setup must work in an empty virtual environment. Other commands and imports
# never install packages or make requests to a package index.
def _setup_dependencies() -> list[str]:
    if sys.version_info < (3, 10):
        raise SystemExit("Python 3.10 or newer is required.")
    dependencies = {"numpy": "numpy", "scipy": "scipy", "lxml": "lxml",
                    "PIL": "Pillow", "pypdf": "pypdf", "fontTools": "fonttools"}
    missing = [pkg for mod, pkg in dependencies.items() if importlib.util.find_spec(mod) is None]
    if missing:
        result = subprocess.run([sys.executable, "-m", "pip", "install", *missing],
                                stdout=sys.stderr, check=False)
        if result.returncode:
            raise SystemExit("Could not install dependencies. Create and activate a virtual environment with pip, then retry setup.")
        importlib.invalidate_caches()
    return missing


_installed_at_startup = []
if __name__ == "__main__" and sys.argv[1:2] == ["setup"] and set(sys.argv[2:]) <= {"--local-only"}:
    _installed_at_startup = _setup_dependencies()

from lxml import etree  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from checkout_leases import (  # noqa: E402
    DEFAULT_LEASE_HOURS,
    acquire_remote_checkout,
    fetch_active_checkouts,
    format_lease_conflict_message,
)
from forensics.citation_integrity import (  # noqa: E402
    query_external_check_registries,
    screen_reference_retractions,
)
from forensics.correlation_and_matrix import (  # noqa: E402
    extract_jats_correlation_matrices,
    verify_correlation_matrix_psd,
)
from forensics.editorial_and_cartel_forensics import verify_review_timeline_impossibility  # noqa: E402
from forensics.fabrication_indicators import (  # noqa: E402
    MEAN_SD_PM_RE,
    extract_jats_table_forensic_leads,
    verify_synthetic_data_forensics,
)
from forensics.law_review_forensics import (  # noqa: E402
    count_on_file_with_author,
    extract_bluebook_citations,
)
from forensics.llm_and_reference_forensics import verify_llm_prompt_residue  # noqa: E402
from forensics.registry_diff import analyze_registry_timeline  # noqa: E402
from forensics.reproducibility_crisis import extract_evidential_fragility_leads  # noqa: E402
from forensics.seeded_rng_forensics import scan_jats_and_supplements_for_seeded_rng  # noqa: E402
from forensics.source_anchor import (  # noqa: E402
    _http_get,
    _normalize_ws,
    extract_jats_editorial_metadata,
    extract_linked_github_repos,
    extract_pdf_pages_text,
    fetch_canonical_caselaw_snapshot,
    fetch_clinicaltrials_study,
    fetch_jats_xml,
    fetch_oa_pdf,
    fetch_openalex_work,
    fetch_pmc_media_manifest,
    normalize_pdf_text,
    resolve_doi_open_access,
    sha256_bytes,
    verify_quote_anchor,
)
from forensics.stat_consistency import verify_nhst  # noqa: E402
from forensics.structural_isomorphism import (  # noqa: E402
    extract_jats_reference_dois,
    extract_jats_table_skeletons,
)
from forensics.table_ratio_and_subgroup import verify_log_ratio_ci_midpoint  # noqa: E402
from forensics.version_diff import resolve_work_versions  # noqa: E402
from plain_summary import resolve_plain_summary  # noqa: E402
from scope_metadata import get_verifier_git_commit, infer_examination_scope  # noqa: E402
from headline_impact import VALID_HEADLINE_IMPACTS, VALID_SEVERITY_TIERS, resolve_headline_impact, resolve_severity_tier  # noqa: E402
from prior_scrutiny import (  # noqa: E402
    VALID_PRIOR_SCRUTINY_KINDS,
    VALID_PRIOR_SCRUTINY_STATUSES,
    _clean_doi,
    extract_jats_prior_notices,
    fetch_crossref_updated_by,
    fetch_pubpeer_feedback,
    load_prior_scrutiny_registry,
    parse_crossref_updated_by,
    parse_pubpeer_feedback,
    resolve_prior_scrutiny,
)
from sync_requests import sync_requests  # noqa: E402
from sync_tips import sync_tips  # noqa: E402
from priority_scorer import score_catalog_works, summarize_adaptive_priors  # noqa: E402
from render_audit import PAGES_BASE_URL, render_audit  # noqa: E402
from render_site import render_site  # noqa: E402
from timestamp_proof import compute_bundle_payload_sha256, request_timestamp  # noqa: E402
from verify_audit import (  # noqa: E402
    ALLOWED_BUNDLE_LICENSES,
    ALLOWED_BUNDLE_TEXT_EXTS,
    MAX_AUTHORIZED_TEXT_BYTES,
    MIN_PROSE_WORDS,
    REQUIRED_SECTIONS,
    _load_canonical_source,
    _load_taxonomy,
    verify_audit,
)
from verify_queue import is_public_https_url, normalize_doi, serialize_works_json, verify_queue_additions  # noqa: E402
from verify_rebuttal import verify_rebuttal  # noqa: E402

UPSTREAM_REPO = os.environ.get("ACADEMIC_AUDIT_UPSTREAM", "ambientchiefbridge-cmd/academic-audit")
UPSTREAM_GIT_URL = f"https://github.com/{UPSTREAM_REPO}.git"
STATE_DIR = ROOT / ".desk"

NHST_T_RE = re.compile(
    r"\bt\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*([-+]?\d+(?:\.\d+)?)\s*[,;]\s*p\s*([<>=])\s*(0?\.\d+)",
    re.IGNORECASE,
)
NHST_F_RE = re.compile(
    r"\bF\s*\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*p\s*([<>=])\s*(0?\.\d+)",
    re.IGNORECASE,
)
NHST_CHI2_RE = re.compile(
    r"(?:chi2|χ2|X2)\s*\(\s*(\d+(?:\.\d+)?)(?:\s*,\s*N\s*=\s*\d+)?\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*p\s*([<>=])\s*(0?\.\d+)",
    re.IGNORECASE,
)
SPINBOT_TELLS: tuple[str, ...] = (
    "screen perusers",
    "occupation fulfillment",
    "client surveys",
    "ocular exterior",
    "profound learning",
    "counterfeit consciousness",
    "arbitrary timberland",
    "guileless bayes",
    "bosom malignancy",
    "vitality utilization",
    "fluffy logic",
    "hereditary calculation",
    "help vector machine",
    "mean square mistake",
    "flag to commotion",
    "innate calculation",
)
PDF_DISCLOSURE_RE = re.compile(
    r"\b(?:thank|funded|funding|grant|support(?:ed)?\s+by|counsel|amicus|amici|represented|"
    r"retained|consultant|consulting|client|fellow|foundation|institute|disclos\w+|conflict)\b",
    re.IGNORECASE,
)
COI_SNIPPET_RE = re.compile(r"\b(?:conflict|competing\s+interest|disclos\w+)\b", re.IGNORECASE)
RATIO_CI_RE = re.compile(
    r"\b(OR|aOR|HR|aHR|RR|aRR|IRR)\s*(?:=|:)?\s*(\d+\.\d+)\s*"
    r"(?:\(|\[|,?\s*95%\s*CI\s*[:=]?\s*\(?)\s*(\d+\.\d+)\s*(?:[-\u2013\u2014]|to|,)\s*(\d+\.\d+)\s*[\)\]]?",
    re.IGNORECASE,
)


def _scan_wave2_text_leads(
    full_text: str,
    paper_title: str = "",
    jats_meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Run fast offline Wave-2 screening for LLM residue, impossible review timelines, and log-ratio CI midpoints."""
    llm_res: dict[str, Any] = {"verdict_code": "REPRODUCED_CLEAN", "unquoted_residue_hits": []}
    if full_text.strip():
        try:
            llm_res = verify_llm_prompt_residue(full_text, paper_title=paper_title)
        except Exception:
            pass

    timeline_res: dict[str, Any] = {"verdict_code": "REPRODUCED_CLEAN", "anomalies": []}
    if isinstance(jats_meta, dict) and (jats_meta.get("received_date") or jats_meta.get("accepted_date")):
        try:
            timeline_res = verify_review_timeline_impossibility(
                received_date=str(jats_meta.get("received_date") or ""),
                revised_date=str(jats_meta.get("revised_date") or ""),
                accepted_date=str(jats_meta.get("accepted_date") or ""),
            )
        except Exception:
            pass

    ratio_scanned = 0
    ratio_flagged: list[dict[str, Any]] = []
    norm_t = full_text.replace("\u2212", "-")
    for m in RATIO_CI_RE.finditer(norm_t):
        if ratio_scanned >= 40:
            break
        kind, r_s, lo_s, hi_s = m.group(1).upper(), m.group(2), m.group(3), m.group(4)
        dec = max(len(r_s.split(".")[1]), len(lo_s.split(".")[1]), len(hi_s.split(".")[1]))
        ratio_scanned += 1
        try:
            chk = verify_log_ratio_ci_midpoint(
                ratio=float(r_s),
                ci_low=float(lo_s),
                ci_high=float(hi_s),
                decimals=dec,
                ratio_kind=kind,
            )
            if chk["verdict_code"] != "REPRODUCED_CLEAN":
                ratio_flagged.append({"quote": m.group(0), **chk})
        except Exception:
            continue

    return {
        "llm_residue": llm_res,
        "review_timeline": timeline_res,
        "ratio_ci_scanned": ratio_scanned,
        "ratio_ci_flagged": ratio_flagged,
    }

KERNEL_CHECK_SCHEMAS: dict[str, dict[str, Any]] = {
    "grim": {
        "summary": "Check whether a reported mean is arithmetically possible for integer/discrete sample size N.",
        "verdicts": ["ARITHMETIC_IMPOSSIBILITY", "REPRODUCED_CLEAN"],
        "required_params": ["n", "reported_mean"],
        "optional_params": ["decimals", "items_per_score", "scale_min", "scale_max"],
        "example_params": {"n": 25, "reported_mean": "4.21", "decimals": 2, "items_per_score": 1},
    },
    "grimmer": {
        "summary": "Check whether a reported (mean, SD) pair is arithmetically feasible for integer sample size N.",
        "verdicts": ["ARITHMETIC_IMPOSSIBILITY", "REPRODUCED_CLEAN"],
        "required_params": ["n", "reported_mean", "reported_sd"],
        "optional_params": ["mean_decimals", "sd_decimals", "items_per_score", "sample_sd", "scale_min", "scale_max"],
        "example_params": {"n": 30, "reported_mean": "3.45", "reported_sd": "1.12", "mean_decimals": 2, "sd_decimals": 2},
    },
    "sprite_milp": {
        "summary": "Check via exact MILP and Bhatia-Davis bounds whether any bounded distribution on [scale_min, scale_max] matches (mean, SD).",
        "verdicts": ["BOUNDED_DISTRIBUTION_INFEASIBLE", "REPRODUCED_CLEAN"],
        "required_params": ["n", "scale_min", "scale_max", "reported_mean", "reported_sd"],
        "optional_params": ["mean_decimals", "sd_decimals", "items_per_score", "sample_sd"],
        "example_params": {"n": 40, "scale_min": 1, "scale_max": 5, "reported_mean": "4.80", "reported_sd": "1.20"},
    },
    "claim_consistency": {
        "summary": "Matched results, Holm/BH, margins, endpoints, flow, design, interactions, split groups or joins. See REASSESSMENT.md.",
        "verdicts": ["CLAIM_CONSISTENCY_MISMATCH", "REPRODUCED_CLEAN"],
        "required_params": ["mode", "inputs"], "optional_params": [],
        "example_params": {"mode":"flow","inputs":{"parts":[32,18],"unit":"people","partition":True,"reported_total":50}},
    },
    "nhst": {
        "summary": "Recompute exact analytical p-value from reported t, F, chi2, z, or r statistic and degrees of freedom.",
        "verdicts": ["DECISION_P_MISMATCH", "MINOR_NHST_DRIFT", "DF_SAMPLE_SIZE_MISMATCH", "REPRODUCED_CLEAN"],
        "required_params": ["test_type", "stat", "reported_p"],
        "optional_params": ["p_operator", "df1", "df2", "tails", "alpha", "p_decimals", "stated_total_n", "num_groups_or_params", "stat_decimals", "alternative", "df1_decimals", "df2_decimals"],
        "example_params": {"test_type": "t", "stat": 2.45, "reported_p": 0.018, "p_operator": "=", "df1": 48, "p_decimals": 3},
    },
    "contingency": {
        "summary": "Verify contingency table row/column totals, percentages, subject counts, and exact chi2/Fisher p-values.",
        "verdicts": ["CONTINGENCY_MARGIN_IMPOSSIBILITY", "DECISION_P_MISMATCH", "REPRODUCED_CLEAN"],
        "required_params": ["table"],
        "optional_params": ["reported_row_totals", "reported_col_totals", "reported_percentages", "reported_p", "p_operator", "p_decimals", "alpha", "stated_subject_n", "test_method"],
        "example_params": {"table": [[18, 32], [11, 39]], "reported_row_totals": [50, 50], "reported_p": 0.12, "p_decimals": 2},
    },
    "registry_diff": {
        "summary": "Compare ClinicalTrials.gov, PROSPERO, ISRCTN, WHO ICTRP, OSF Registrations, AsPredicted, or AEA RCT records (plus optional Wayback pre-completion snapshots) against paper outcomes, enrollment, and registration timing.",
        "verdicts": ["REGISTERED_ENDPOINT_DIVERGENCE", "REPRODUCED_CLEAN"],
        "required_params": ["nct_source_id", "paper_claims"],
        "optional_params": ["historical_source_id", "paper_received_date", "first_public_source_id", "last_precompletion_source_id", "protocol_source_id", "sap_source_id"],
        "example_params": {
            "nct_source_id": "ctgov_nct01234567",
            "paper_claims": {
                "published_primary_outcomes": ["HbA1c change at 12 weeks"],
                "analyzed_n": 120,
                "retrospective_registration_checked": True,
            },
            "paper_received_date": "2024-06-01",
        },
    },
    "baseline_carlisle": {
        "summary": "Run correlation-adjusted Carlisle-Stouffer baseline table uniformity/randomization test.",
        "verdicts": ["BASELINE_DISTRIBUTION_ANOMALY", "REPRODUCED_CLEAN"],
        "required_params": ["variables"],
        "optional_params": ["max_corr", "alpha_tail"],
        "example_params": {"variables": [{"name": "Age", "arms": [{"n": 50, "mean": 45.2, "sd": 8.1}, {"n": 50, "mean": 45.3, "sd": 8.2}]}]},
    },
    "subpanel_duplication": {
        "summary": "Verify figure or plot-curve duplication using D4 dihedral SSIM, contrast inversion, multi-scale RootSIFT affine alignment, and high-pass NCC vs. shifted control.",
        "verdicts": ["SUBPANEL_DUPLICATION_MATCH", "REPRODUCED_CLEAN"],
        "required_params": [],
        "optional_params": ["img_a_source_id", "img_b_source_id", "img_a", "img_b", "box_a", "box_b", "ssim_threshold", "min_inliers", "allow_inversion", "allow_scale_warp", "channel_mode", "hp_ncc_threshold"],
        "example_params": {"img_a_source_id": "fig_a_s3", "box_a": [10, 10, 210, 210], "img_b_source_id": "fig_b_s3", "box_b": [250, 10, 450, 210], "channel_mode": "auto"},
    },
    "regression_consistency": {
        "summary": "Check regression/OR/HR/SEM point estimate, 95% CI containment, SE/t/F algebraic bounds, and bivariate R-squared.",
        "verdicts": ["REGRESSION_CI_STAT_IMPOSSIBILITY", "REPRODUCED_CLEAN"],
        "required_params": [],
        "optional_params": ["beta", "t_stat", "f_stat", "df_resid", "se", "ci_low", "ci_high", "reported_p", "reported_r", "reported_r2", "sample_n", "ci_level", "ci_tol", "r2_tol", "f_rel_tol", "reference", "beta_decimals", "se_decimals", "stat_decimals", "p_decimals"],
        "example_params": {"beta": 0.42, "se": 0.14, "ci_low": 0.15, "ci_high": 0.69, "df_resid": 180},
    },
    "synthetic_data_forensics": {
        "summary": "Detect variance hyper-uniformity across independent groups, cloned multi-decimal (mean, SD) tuples, or terminal-digit bias.",
        "verdicts": ["SYNTHETIC_DATA_DISPERSION_ANOMALY", "REPRODUCED_CLEAN"],
        "modes": ["variance_hyper_uniformity", "cloned_summary_tuples", "terminal_digit_anomaly"],
        "required_params": ["mode"],
        "optional_params": ["groups", "tuples", "values", "min_decimals", "scale_decimals"],
        "example_params": {"mode": "terminal_digit_anomaly", "values": ["12.34", "15.67"], "min_decimals": 2},
    },
    "evidential_fragility": {
        "summary": "Test focal p-value distributions (Simonsohn p-curve) or 2x2 binary primary endpoint Walsh Fragility Index vs attrition.",
        "verdicts": ["EVIDENTIAL_FRAGILITY_ANOMALY", "REPRODUCED_CLEAN"],
        "modes": ["p_curve", "fragility_index"],
        "required_params": ["mode"],
        "optional_params": ["focal_tests", "table_2x2", "lost_to_follow_up", "alpha"],
        "example_params": {"mode": "fragility_index", "table_2x2": [[12, 38], [3, 47]], "lost_to_follow_up": 8, "alpha": 0.05},
    },
    "citation_forensics": {
        "summary": "Verify whether a bibliography entry's explicit DOI resolves in canonical OpenAlex metadata to the cited authors and title.",
        "verdicts": ["PHANTOM_OR_MISMATCHED_CITATION", "REPRODUCED_CLEAN"],
        "required_params": ["canonical_source_id", "cited_doi", "claimed_author_surnames", "claimed_title"],
        "optional_params": ["cited_entry_quote"],
        "example_params": {
            "canonical_source_id": "oa_10_1000_example",
            "cited_doi": "10.1000/example",
            "claimed_author_surnames": ["Smith", "Jones"],
            "claimed_title": "Example Study Title",
        },
    },
    "spinbot_plagiarism": {
        "summary": "Detect tortured-phrase synonym substitution and retained structural anchors against an earlier disjoint-author canonical OpenAlex record.",
        "verdicts": ["DISGUISED_PLAGIARISM_SPINBOT", "REPRODUCED_CLEAN"],
        "required_params": ["prior_source_id", "target_pub_year", "documented_synonym_pairs", "retained_anchor_tokens"],
        "optional_params": ["prior_pub_year", "shared_authors", "first_person_appropriation_tokens", "min_synonym_pairs", "min_retained_anchors"],
        "example_params": {
            "prior_source_id": "oa_prior_work",
            "target_pub_year": 2023,
            "shared_authors": [],
            "documented_synonym_pairs": [["deep learning", "profound learning"]],
            "retained_anchor_tokens": ["MNIST", "98.4%"],
        },
    },
    "law_review_overlap": {
        "summary": "Detect multi-sentence unattributed verbatim/near-verbatim lexical overlap or unquoted pawn-sacrifice copying in historical law reviews (<=2015) or pre-2023 humanities works.",
        "verdicts": ["UNATTRIBUTED_VERBATIM_OVERLAP", "UNQUOTED_PAWN_SACRIFICE_OVERLAP", "REPRODUCED_CLEAN"],
        "modes": ["unattributed_overlap", "pawn_sacrifice_overlap", "attribution_control"],
        "required_params": ["prior_source_id", "target_pub_year", "prior_pub_year", "prior_author_surnames"],
        "optional_params": ["target_source_id", "prior_source_kind", "prior_passage_quote", "prior_page_start", "prior_page_end", "prior_xpath", "shared_authors", "prior_work_title_anchor", "max_historical_pub_year", "min_passage_words", "min_contiguous_words", "check_mode", "allow_pawn_sacrifice"],
        "example_params": {
            "prior_source_id": "prior_pdf",
            "prior_source_kind": "oa_pdf",
            "prior_passage_quote": "Verbatim passage from prior source...",
            "target_pub_year": 2012,
            "prior_pub_year": 2005,
            "shared_authors": [],
            "prior_author_surnames": ["Doe"],
        },
    },
    "bluebook_footnote_laundering": {
        "summary": "Detect laundered Bluebook footnote string-cite sequences, copied explanatory parentheticals, or shared citation errors against an earlier disjoint-author work.",
        "verdicts": ["FOOTNOTE_STRING_LAUNDERING", "REPRODUCED_CLEAN"],
        "required_params": ["prior_source_id", "prior_footnote_quote", "target_pub_year", "prior_pub_year", "prior_author_surnames"],
        "optional_params": ["target_source_id", "prior_source_kind", "prior_passage_quote", "prior_page_start", "prior_page_end", "prior_xpath", "shared_authors", "prior_work_title_anchor", "local_fn_window", "max_historical_pub_year", "min_lcs", "min_window_ratio", "min_parenthetical_lcs", "min_parenthetical_jaccard", "documented_shared_errors"],
        "example_params": {
            "prior_source_id": "prior_pdf",
            "prior_source_kind": "oa_pdf",
            "prior_footnote_quote": "See 347 U.S. 483 (1954); 384 U.S. 436 (1966)...",
            "target_pub_year": 2012,
            "prior_pub_year": 2004,
            "shared_authors": [],
            "prior_author_surnames": ["Doe"],
        },
    },
    "legal_authority_misquotation": {
        "summary": "Verify whether a Bluebook pin cite exceeds a canonical judicial opinion's reporter page range or an enclosed court quote alters/fabricates canonical opinion text.",
        "verdicts": ["LEGAL_AUTHORITY_MISQUOTATION", "REPRODUCED_CLEAN"],
        "modes": ["pin_cite_out_of_bounds", "fabricated_or_negation_altered_quote"],
        "required_params": ["mode", "case_source_id"],
        "optional_params": ["target_quote", "cited_volume", "cited_first_page", "claimed_pin_page", "claimed_case_quote", "target_pub_year", "max_historical_pub_year"],
        "example_params": {
            "mode": "pin_cite_out_of_bounds",
            "case_source_id": "caselaw_us_550_544",
            "cited_volume": "550",
            "cited_first_page": "544",
            "claimed_pin_page": 620,
            "target_pub_year": 2012,
        },
    },
    "legal_coi_and_recycling": {
        "summary": "Verify undisclosed counsel-of-record COI in a substantively discussed canonical case or undisclosed duplicate publication/brief recycling by the same author.",
        "verdicts": ["UNDISCLOSED_CASE_COUNSEL_COI", "UNDISCLOSED_DUPLICATE_PUBLICATION", "REPRODUCED_CLEAN"],
        "modes": ["undisclosed_case_counsel_coi", "undisclosed_duplicate_or_brief_recycling"],
        "required_params": ["mode", "target_pub_year"],
        "optional_params": ["target_source_id", "case_source_id", "prior_source_id", "max_historical_pub_year", "author_full_name", "author_identifying_anchor", "case_discussion_quote", "star_footnote_text", "prior_pub_year", "shared_author_surname", "prior_title_anchor", "prior_venue_or_docket_anchor", "min_matched_words", "min_overlap_ratio"],
        "example_params": {
            "mode": "undisclosed_case_counsel_coi",
            "case_source_id": "caselaw_us_550_544",
            "target_pub_year": 2012,
            "author_full_name": "Jane Q. Counsel",
            "author_identifying_anchor": "Washington, D.C.",
            "star_footnote_text": "* Professor of Law.",
        },
    },
    "funding_coi": {
        "summary": "Cross-check 'no competing interests' declarations against FundRef XML, same-ORCID comparator XML, CMS Open Payments, or patent filings.",
        "verdicts": ["UNDISCLOSED_FUNDING_OR_COI", "REPRODUCED_CLEAN"],
        "modes": [
            "intra_xml_industry_funder_omission",
            "orcid_cross_paper_coi_contradiction",
            "cms_open_payments_undisclosed",
            "patent_inventor_undisclosed",
        ],
        "required_params": ["check_mode"],
        "optional_params": ["target_source_id", "claimed_no_coi_quote", "expected_fundref_id", "industry_parent_terms", "comparator_source_id", "shared_orcid", "comparator_coi_quote", "undisclosed_entity_terms", "shared_author_surname", "cms_source_id", "author_npi", "manufacturer_terms", "intervention_terms", "min_payment_usd", "paper_pub_year", "patent_source_id", "paper_submission_or_pub_date"],
        "example_params": {
            "check_mode": "cms_open_payments_undisclosed",
            "cms_source_id": "cms_npi_1234567890",
            "author_npi": "1234567890",
            "manufacturer_terms": ["Merck"],
            "min_payment_usd": 5000.0,
            "paper_pub_year": 2024,
        },
    },
    "reexecution_sandbox": {
        "summary": "Run a deterministic reproduction witness script (repro.py) over SHA-256 verified deposited datasets.",
        "verdicts": ["UNDECLARED_SUBSET_DEPENDENCE", "PREPROCESSING_DATA_LEAKAGE", "REPRODUCED_CLEAN"],
        "required_params": ["script", "datasets"],
        "optional_params": ["expected_verdict"],
        "example_params": {"script": "repro.py", "datasets": [{"filename": "data.csv", "sha256": "<64-hex>"}]},
    },
    "spreadsheet_forensics": {
        "summary": "Audit deposited .dta/.sav/.rds/.xlsx/.csv/.tsv microdata for interior formula overrides, precision mixtures, cloned/offset rows, digit heaping, or single-arm correlation collapse.",
        "verdicts": ["SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY", "REPRODUCED_CLEAN"],
        "required_params": ["dataset_source_id"],
        "optional_params": ["filename", "group_col", "has_header"],
        "example_params": {"dataset_source_id": "supp_dta", "filename": "replication_panel.dta", "group_col": 0, "has_header": True},
    },
    "correlation_matrix_forensics": {
        "summary": "Verify whether a published Pearson correlation matrix is positive semi-definite (PSD) and consistent with reported OLS betas/R-squared.",
        "verdicts": ["CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY", "REPRODUCED_CLEAN"],
        "modes": ["psd_feasibility", "ols_reconstruction"],
        "required_params": ["mode"],
        "optional_params": ["corr_matrix", "decimals", "labels", "outcome_index", "predictor_indices", "reported_betas", "reported_r2", "sds", "beta_tol", "r2_tol"],
        "example_params": {"mode": "psd_feasibility", "corr_matrix": [[1.0, 0.85, 0.85], [0.85, 1.0, -0.85], [0.85, -0.85, 1.0]], "decimals": 2},
    },
    "supplement_conservation": {
        "summary": "Verify mutually exclusive supplemental subgroup sample-size conservation or 3-variable covariate sign-reversal algebraic bounds.",
        "verdicts": ["SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY", "REPRODUCED_CLEAN"],
        "modes": ["denominator_conservation", "covariate_suppression_bounds"],
        "required_params": ["mode"],
        "optional_params": ["main_n", "subgroup_counts", "declared_missing", "r_xy", "r_xz", "r_yz", "reported_beta_xy_given_z", "discloses_suppression"],
        "example_params": {"mode": "denominator_conservation", "main_n": 200, "subgroup_counts": [120, 95], "declared_missing": 0},
    },
    "portfolio_reuse": {
        "summary": "Detect cross-paper summary-statistic tuple reuse, multi-trial Carlisle-Stouffer meta-baseline anomalies, cross-paper figure/plot reuse, or cross-paper raw microdata column reuse (.dta/.csv/.xlsx).",
        "verdicts": ["PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY", "REPRODUCED_CLEAN"],
        "modes": [
            "cross_paper_summary_reuse",
            "portfolio_carlisle_meta",
            "cross_paper_figure_duplication",
            "cross_paper_microdata_reuse",
        ],
        "required_params": ["mode"],
        "optional_params": [
            "paper_a_tuples", "paper_b_tuples", "paper_a_id", "paper_b_id", "disjoint_cohorts_verified",
            "trial_z_scores", "alpha_meta", "img_a_source_id", "img_b_source_id", "img_a", "img_b",
            "box_a", "box_b", "uncredited_or_contradictory_reuse", "allow_inversion", "allow_scale_warp",
            "channel_mode", "hp_ncc_threshold", "dataset_a_source_id", "dataset_b_source_id",
            "dataset_a_filename", "dataset_b_filename", "min_shared_rows", "min_r2_affine",
        ],
        "example_params": {
            "mode": "cross_paper_microdata_reuse",
            "paper_a_id": "paper_a",
            "paper_b_id": "paper_b",
            "dataset_a_source_id": "data_a_dta",
            "dataset_b_source_id": "data_b_dta",
            "disjoint_cohorts_verified": True,
        },
    },
    "plot_geometry": {
        "summary": "Audit calibrated bar-chart/dot-plot geometry for SEM-labeled-as-SD, Bhatia-Davis bound violations, starred p-value mismatches, or bar-length-vs-printed-label ratios.",
        "verdicts": ["PLOT_GEOMETRY_STAT_MISMATCH", "REPRODUCED_CLEAN"],
        "modes": ["dot_and_error_bars", "bar_label_pixel_ratio"],
        "required_params": [],
        "optional_params": ["mode", "groups", "claimed_error_bar_type", "claimed_p_threshold", "calibration", "scale_min", "scale_max", "sem_sd_rel_tol", "p_mismatch_floor", "bars", "axis_zero_px", "axis_max_px", "axis_max_value", "axis_zero_value", "pixel_tol_px"],
        "example_params": {
            "mode": "bar_label_pixel_ratio",
            "axis_zero_px": 800,
            "axis_max_px": 3558,
            "axis_max_value": 1.0,
            "bars": [{"label": "Model A", "bar_end_px": 2743, "printed_value": 0.73, "reported_decimals": 2}],
        },
    },
    "paper_code_drift": {
        "summary": "Verify paper-vs-code discrepancies against a SHA-256-pinned GitHub commit file or git tree (model/config set mismatches, parameter or classifier logic contradictions, or missing release artifacts).",
        "verdicts": ["PAPER_CODE_IMPLEMENTATION_DRIFT", "REPRODUCED_CLEAN"],
        "modes": ["config_set_mismatch", "parameter_or_logic_contradiction", "missing_release_artifact"],
        "required_params": ["mode", "repo", "commit_sha"],
        "optional_params": ["code_source_id", "tree_source_id", "file_path", "line_start", "line_end", "paper_claimed_items", "paper_excluded_items", "case_insensitive", "min_discrepancy_count", "paper_value", "code_numeric_pattern", "rel_tol", "abs_tol", "required_code_substrings", "forbidden_override_substrings", "paper_claim_contradicted", "script_path", "expected_artifact_globs"],
        "example_params": {
            "mode": "config_set_mismatch",
            "repo": "org/project-code",
            "commit_sha": "0123456789abcdef0123456789abcdef01234567",
            "code_source_id": "gh_config_yaml",
            "file_path": "configs/experiment.yaml",
            "line_start": 10,
            "line_end": 42,
            "paper_claimed_items": ["claude-3-5-sonnet"],
            "paper_excluded_items": ["o3"],
        },
    },
    "structural_isomorphism": {
        "summary": "Verify undisclosed retracted-citation dependency, ordered citation-sequence paraphrase overlap, or non-standard table-skeleton clones.",
        "verdicts": [
            "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY",
            "CITATION_SEQUENCE_PARAPHRASE_OVERLAP",
            "TABLE_SKELETON_TEMPLATE_CLONE",
            "REPRODUCED_CLEAN",
        ],
        "modes": ["retracted_citation_dependency", "citation_sequence_isomorphism", "table_skeleton_clone"],
        "required_params": ["mode"],
        "optional_params": ["canonical_source_id", "cited_doi", "target_pub_year", "retraction_notice_year", "citation_context_quote", "meta_analysis_flip_confirmed", "target_citation_order", "prior_citation_order", "prior_pub_year", "shared_authors", "target_skeleton", "prior_skeleton"],
        "example_params": {
            "mode": "retracted_citation_dependency",
            "canonical_source_id": "oa_retracted_ref",
            "cited_doi": "10.1000/retracted",
            "target_pub_year": 2024,
            "retraction_notice_year": 2021,
        },
    },
    "citation_claim_integrity": {
        "summary": "Verify substantive reliance on an undisclosed retracted reference or a direct citation-to-claim contradiction against a cited paper's canonical text.",
        "verdicts": [
            "CITATION_CLAIM_CONTRADICTION",
            "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY",
            "REPRODUCED_CLEAN",
        ],
        "modes": ["claim_contradiction", "retracted_source_substantive_reliance"],
        "required_params": ["mode", "canonical_source_id", "cited_doi"],
        "optional_params": ["cited_verbatim_quote", "contradiction_kind", "target_claimed_n", "cited_actual_n", "target_pub_year", "retraction_notice_year", "cited_entry_quote", "meta_analysis_flip_confirmed"],
        "example_params": {
            "mode": "claim_contradiction",
            "canonical_source_id": "oa_cited_work",
            "cited_doi": "10.1000/cited",
            "contradiction_kind": "significance_reversal",
            "cited_verbatim_quote": "There was no statistically significant difference between treatment and placebo (p = 0.48).",
        },
    },
    "version_diff": {
        "summary": "Compare anchored preprint/working-paper and published journal versions of the same study for undisclosed outcome switches, sample-size/arm drops, significance flips, raw microdata/summary-table distribution shifts, or undisclosed author swaps.",
        "verdicts": ["UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT", "REPRODUCED_CLEAN"],
        "modes": ["text_claim_diff", "working_paper_raw_data_diff", "preprint_author_swap"],
        "required_params": [],
        "optional_params": [
            "mode", "preprint_source_id", "published_source_id", "preprint_claims", "published_claims",
            "preprint_locator", "preprint_quote", "published_quote",
            "working_paper_dataset_source_id", "published_dataset_source_id",
            "working_paper_filename", "published_filename",
            "working_paper_stats", "published_stats", "variables",
            "discloses_version_change", "n_shift_tol", "moment_shift_tol",
            "preprint_authors", "published_authors", "discloses_authorship_change",
            "min_added_authors", "min_replaced_fraction",
        ],
        "example_params": {
            "mode": "working_paper_raw_data_diff",
            "working_paper_dataset_source_id": "wp_dta",
            "published_dataset_source_id": "pub_dta",
            "discloses_version_change": False,
        },
    },
    "economics_forensics": {
        "summary": "Audit economics panel/DiD pre-trend hyper-uniformity, synthetic constant-growth/cloned panel trajectories (.dta/.csv/.xlsx), cross-table sample-size conservation, or external historical/administrative ground-truth contradictions.",
        "verdicts": [
            "PANEL_OR_DID_DATA_ANOMALY",
            "HISTORICAL_OR_ADMINISTRATIVE_CONTRADICTION",
            "REPRODUCED_CLEAN",
        ],
        "modes": [
            "event_study_pretrend_uniformity",
            "synthetic_panel_trajectory",
            "cross_table_sample_conservation",
            "historical_or_administrative_ground_truth",
        ],
        "required_params": ["mode"],
        "optional_params": [
            "pretrend_estimates", "alpha_hyper", "rhos",
            "dataset_source_id", "filename", "entity_col", "time_col", "value_col",
            "min_entities_constant_growth", "min_cloned_entity_pairs", "min_periods",
            "table_a_n", "table_b_n", "table_a_label", "table_b_label", "discloses_sample_restriction",
            "canonical_source_id", "canonical_quote", "claimed_count", "canonical_ceiling_count",
            "claimed_effective_year", "canonical_effective_year",
            "claimed_eligible_units", "canonical_eligible_units",
        ],
        "example_params": {
            "mode": "event_study_pretrend_uniformity",
            "pretrend_estimates": [
                {"period": -4, "beta": 0.001, "se": 0.085, "decimals": 3},
                {"period": -3, "beta": -0.002, "se": 0.082, "decimals": 3},
                {"period": -2, "beta": 0.001, "se": 0.080, "decimals": 3},
                {"period": -1, "beta": 0.000, "se": 0.079, "decimals": 3},
            ],
        },
    },
    "document_provenance": {
        "summary": "Audit PDF or image archival exhibits and rebuttal attachments for post-dated visible digital fonts, modern word-processor creators, curly smart quotes (with invisible 3 Tr OCR layer guard), or raster image editor metadata.",
        "verdicts": ["DOCUMENT_PROVENANCE_ANACHRONISM", "REPRODUCED_CLEAN"],
        "required_params": ["document_source_id"],
        "optional_params": ["filename", "claimed_origin_year", "claimed_raw_archival_scan"],
        "example_params": {
            "document_source_id": "archival_exhibit_pdf",
            "filename": "exhibit_1955.pdf",
            "claimed_origin_year": 1955,
        },
    },
    "pdf_vector_forensics": {
        "summary": "Audit PDF vector polylines, embedded XObject images, opaque white blot-masking rectangles, and JCAMP-DX (.jdx/.dx) 1D spectra for cloned/mirrored curves or zero-noise flatlines.",
        "verdicts": ["VECTOR_CURVE_OR_MASKING_ANOMALY", "REPRODUCED_CLEAN"],
        "modes": ["vector_curve_cloning", "pdf_xobject_or_mask_tamper", "jcamp_spectral_cloning"],
        "required_params": ["mode"],
        "optional_params": ["pdf_source_id", "spectrum_source_id", "curves", "min_vertices", "min_abs_r", "window_size", "min_xobject_bytes", "min_flatline_run"],
        "example_params": {"mode": "pdf_xobject_or_mask_tamper", "pdf_source_id": "paper_pdf"},
    },
    "bio_reagent_forensics": {
        "summary": "Verify PCR primers, siRNA, shRNA, sgRNA, and non-targeting controls against canonical transcript sequences, screen ICLAC/Cellosaurus misidentified cell lines, and verify GEO/SRA accessions.",
        "verdicts": ["NUCLEOTIDE_REAGENT_MISMATCH", "MISIDENTIFIED_CELL_LINE_OR_ACCESSION", "REPRODUCED_CLEAN"],
        "modes": ["nucleotide_reagent_mismatch", "misidentified_cell_line", "geo_sra_accession_mismatch"],
        "required_params": ["mode"],
        "optional_params": [
            "reagent_kind", "claimed_gene", "claimed_species", "forward_seq", "reverse_seq", "reagent_seq",
            "target_sequence_source_id", "actual_hit_sequence_source_id", "canonical_target_sequence",
            "canonical_actual_hit_sequence", "actual_hit_gene", "claimed_amplicon_bp", "claimed_non_targeting_control",
            "cell_line_name", "claimed_tissue_or_cancer", "discloses_misidentification", "cellosaurus_source_id",
            "accession_source_id", "accession", "claimed_sample_n", "claimed_organism", "claimed_tissue_or_disease", "discloses_subset",
        ],
        "example_params": {"mode": "misidentified_cell_line", "cell_line_name": "L-02", "claimed_tissue_or_cancer": "normal human hepatocyte"},
    },
    "clinical_psych_algebra": {
        "summary": "Recompute fixed/random-effects meta-analyses (including retracted-trial removal flips), CONSORT and Kaplan-Meier risk-table conservation, SEM/CFA RMSEA, Cronbach's alpha bounds, and survey/Qualtrics sort-order and duration tamper.",
        "verdicts": ["META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY", "PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY", "REPRODUCED_CLEAN"],
        "modes": [
            "meta_analysis_recalculation",
            "consort_and_km_conservation",
            "sem_cfa_fit_consistency",
            "cronbach_alpha_bounds",
            "survey_sort_and_timestamp_tamper",
        ],
        "required_params": ["mode"],
        "optional_params": [
            "studies", "reported_pooled_effect", "reported_ci_low", "reported_ci_high", "reported_i2_pct",
            "model", "null_value", "effect_tol", "exclude_retracted_indices",
            "screened_n", "excluded_n", "randomized_n", "arm_flows", "km_risk_tables", "irb_approval_date", "enrollment_start_date",
            "chi2", "df", "sample_n", "reported_rmsea", "rmsea_decimals", "n_groups",
            "item_count_k", "reported_alpha", "mean_inter_item_r", "alpha_tol",
            "dataset_source_id", "filename", "id_col", "start_col", "end_col", "duration_col", "item_count", "check_independent_column_sort",
        ],
        "example_params": {"mode": "sem_cfa_fit_consistency", "chi2": 420.0, "df": 50, "sample_n": 200, "reported_rmsea": 0.041},
    },
    "stem_metrics_forensics": {
        "summary": "Verify ML confusion-matrix/F1/accuracy algebra, Jupyter .ipynb execution and train/test split row leakage, copied prior-paper baseline drift, chemical CHN/HRMS/CIF invariants, and solar PCE/Faradaic/battery physical limits.",
        "verdicts": ["ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY", "PHYSICAL_OR_CHEMICAL_CONSERVATION_VIOLATION", "REPRODUCED_CLEAN"],
        "modes": [
            "classification_metric_algebra",
            "notebook_and_split_integrity",
            "copied_baseline_table_drift",
            "chemical_stoichiometry_and_hrms",
            "physical_device_bounds",
        ],
        "required_params": ["mode"],
        "optional_params": [
            "tp", "fp", "tn", "fn", "reported_accuracy", "reported_precision", "reported_recall", "reported_f1",
            "reported_specificity", "n_positive", "n_negative", "is_percent", "decimals",
            "notebook_source_id", "train_source_id", "test_source_id", "train_filename", "test_filename",
            "prior_source_id", "comparisons", "score_tol", "discloses_reimplementation",
            "formula", "reported_elemental_pct", "elemental_tol_pct", "hrms_ion", "reported_hrms_mz", "hrms_tol_ppm",
            "cif_source_id", "reported_cif_r_factor",
            "jsc_ma_cm2", "voc_v", "ff", "reported_pce_pct", "pin_mw_cm2", "reported_faradaic_efficiency_pct",
            "reported_capacity_mah_g", "electrons_transferred", "active_molar_mass_g_mol",
        ],
        "example_params": {"mode": "physical_device_bounds", "jsc_ma_cm2": 20.0, "voc_v": 1.0, "ff": 0.75, "reported_pce_pct": 22.5},
    },
    "archival_humanities_forensics": {
        "summary": "Detect uncredited cross-language translation plagiarism via ordered entity/date/citation LCS alignment and verify historical primary-source quotations and dates against canonical digitized archives.",
        "verdicts": ["CROSS_LANGUAGE_OVERLAP_ANOMALY", "PRIMARY_SOURCE_MISQUOTATION", "REPRODUCED_CLEAN"],
        "modes": ["cross_language_citation_and_entity_overlap", "primary_source_quote_verification"],
        "required_params": ["mode"],
        "optional_params": [
            "prior_source_id", "target_source_id", "target_passage", "prior_foreign_passage",
            "target_pub_year", "prior_pub_year", "prior_author_surnames", "shared_authors",
            "prior_work_title_anchor", "explicit_target_sequence", "explicit_prior_sequence", "min_lcs",
            "canonical_source_id", "claimed_quote", "claimed_source_year", "canonical_source_year", "min_quote_tokens",
        ],
        "example_params": {
            "mode": "primary_source_quote_verification",
            "canonical_source_id": "archival_source",
            "claimed_quote": "The committee unanimously approved the measure without objection.",
            "claimed_source_year": 1892,
            "canonical_source_year": 1892,
        },
    },
    "table_ratio_and_subgroup": {
        "summary": "Verify OR/HR/RR/IRR log-scale CI midpoint symmetry and CI/p decision consistency, pooled subgroup weighted-mean and ANOVA within+between SD conservation, and rare-disease catchment recruitment ceilings.",
        "verdicts": ["RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY", "REPRODUCED_CLEAN"],
        "modes": ["log_ratio_ci_midpoint", "subgroup_weighted_mean_conservation", "rare_disease_recruitment_ceiling"],
        "required_params": ["mode"],
        "optional_params": [
            "ratio", "ci_low", "ci_high", "decimals", "ratio_kind", "asymmetric_method_disclosed",
            "ci_level", "reported_p", "p_operator", "p_decimals", "alpha",
            "subgroups", "total_n", "total_mean", "total_sd", "mean_decimals", "sd_decimals",
            "sample_sd", "missing_data_disclosed",
            "claimed_n", "catchment_population", "annual_incidence_per_100k", "recruitment_years",
            "single_or_listed_centers_only", "safety_multiplier",
        ],
        "example_params": {"mode": "log_ratio_ci_midpoint", "ratio": 2.15, "ci_low": 1.10, "ci_high": 2.40, "decimals": 2},
    },
    "llm_and_reference_forensics": {
        "summary": "Detect unedited conversational LLM assistant prompt/refusal boilerplate in manuscript body text (guarded against quotes and LLM-focused papers) and verify DOI-less citations across two or more canonical bibliographic databases.",
        "verdicts": ["LLM_GENERATION_RESIDUE_ARTIFACT", "PHANTOM_OR_MISMATCHED_CITATION", "REPRODUCED_CLEAN"],
        "modes": ["llm_prompt_residue", "doiless_phantom_reference"],
        "required_params": ["mode"],
        "optional_params": [
            "target_source_id", "paper_title", "matched_excerpt", "paper_studies_llms_or_prompts",
            "canonical_search_source_ids", "canonical_source_id", "databases_queried",
            "cited_entry_quote", "claimed_title", "claimed_author_surnames", "claimed_year",
            "claimed_journal", "min_title_jaccard",
        ],
        "example_params": {"mode": "llm_prompt_residue", "target_source_id": "main_xml"},
    },
    "grant_and_ethics_forensics": {
        "summary": "Verify NIH RePORTER / NSF Award grant numbers, PI surnames, awardee institutions, and timelines against canonical JSON snapshots, and screen recycled IRB/IACUC approval numbers across unrelated cohorts or incompatible species.",
        "verdicts": ["GRANT_OR_ETHICS_RECORD_CONTRADICTION", "REPRODUCED_CLEAN"],
        "modes": ["federal_grant_verification", "recycled_ethics_approval_number"],
        "required_params": ["mode"],
        "optional_params": [
            "grant_source_id", "grant_id", "paper_author_surnames", "paper_institutions",
            "paper_pub_year", "agency", "discloses_subaward_or_collaboration",
            "approval_id", "paper_a_meta", "paper_b_meta", "discloses_shared_cohort_or_umbrella_irb",
        ],
        "example_params": {
            "mode": "federal_grant_verification",
            "grant_source_id": "nih_reporter_r01",
            "grant_id": "R01CA123456",
            "paper_author_surnames": ["Smith"],
        },
    },
    "editorial_and_cartel_forensics": {
        "summary": "Detect JATS peer-review chronology inversions, 0-2 day empirical turnaround anomalies, special-issue same-day batch acceptances, and disjoint handling-editor or reviewer citation stuffing.",
        "verdicts": ["EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY", "REPRODUCED_CLEAN"],
        "modes": ["review_timeline_impossibility", "editor_or_reviewer_citation_stuffing"],
        "required_params": ["mode"],
        "optional_params": [
            "received_date", "revised_date", "accepted_date", "published_date",
            "article_kind", "is_invited_or_editorial", "transferred_manuscript_disclosed",
            "special_issue_batch_dates",
            "reference_records", "target_author_surnames", "handling_editor_surnames",
            "reviewer_surnames", "cited_target_author_name", "min_stuffed_refs",
            "min_stuffed_fraction", "unrelated_domain_verified",
        ],
        "example_params": {
            "mode": "review_timeline_impossibility",
            "received_date": "2024-05-10",
            "accepted_date": "2024-05-01",
            "article_kind": "empirical",
        },
    },
    "blot_splice_and_scale_bar": {
        "summary": "Verify Western blot loading-control strip reuse across distinct conditions, unmarked vertical background splice seams in gel strips, and microscopy scale-bar vs magnification/object/FOV contradictions.",
        "verdicts": ["BLOT_SPLICE_OR_SCALE_CONTRADICTION", "REPRODUCED_CLEAN"],
        "modes": ["loading_control_strip_reuse", "vertical_splice_discontinuity", "scale_bar_magnification_contradiction"],
        "required_params": ["mode"],
        "optional_params": [
            "img_a_source_id", "img_b_source_id", "img_source_id", "img_a", "img_b", "img",
            "box_a", "box_b", "box", "uncredited_or_distinct_conditions",
            "hp_ncc_threshold", "ssim_threshold", "min_margin_over_shifted", "allow_inversion",
            "discloses_splice_line", "min_z_score", "min_row_agreement", "min_step_gray",
            "scale_bar_px", "scale_bar_um", "panel_b_scale_bar_px", "panel_b_scale_bar_um",
            "claimed_magnification_ratio", "measured_object_px", "claimed_object_um_min",
            "claimed_object_um_max", "panel_width_px", "claimed_fov_um",
            "ratio_tol", "min_factor_contradiction",
        ],
        "example_params": {
            "mode": "scale_bar_magnification_contradiction",
            "scale_bar_px": 100,
            "scale_bar_um": 50,
            "panel_width_px": 500,
            "claimed_fov_um": 50.0,
        },
    },
    "seeded_rng_forensics": {
        "summary": "Verify whether a published table column, spreadsheet column, or vector sequence reproduces a deterministic seeded PRNG stream (affine a + b*z or cubic-trend B(x)c + s*z) within rounding tolerance with excess bits beyond search chance, guarded against disclosed simulations or jitter.",
        "verdicts": ["SEEDED_RNG_DATA_GENERATION", "REPRODUCED_CLEAN"],
        "modes": ["affine", "trend", "scan_and_verify"],
        "required_params": ["mode", "values"],
        "optional_params": [
            "generator", "seed", "offset", "covariate", "decimals", "tolerance",
            "margin_bits", "max_ulp_tolerance", "search_space_size",
            "simulation_or_jitter_disclosed", "is_jitter_axis", "label", "check_trend",
        ],
        "example_params": {
            "mode": "affine",
            "generator": "numpy_legacy:normal",
            "seed": 42,
            "offset": 100,
            "values": ["12.34", "15.67"],
            "simulation_or_jitter_disclosed": False,
        },
    },
}


def _tool_env() -> dict[str, str]:
    env = dict(os.environ)
    personal_gh = Path.home() / ".config" / "gh-personal"
    if personal_gh.is_dir() and not env.get("GH_CONFIG_DIR"):
        env["GH_CONFIG_DIR"] = str(personal_gh)
    env["PYTHONIOENCODING"] = "utf-8"
    return env


def _run(cmd: list[str], cwd: Path = ROOT, check: bool = True, timeout: int = 120) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=cwd,
        env=_tool_env(),
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        timeout=timeout,
        check=check,
    )


def _gh(args: list[str], check: bool = False) -> subprocess.CompletedProcess[str]:
    try:
        return _run(["gh", *args], cwd=ROOT, check=check)
    except FileNotFoundError:
        return subprocess.CompletedProcess(["gh", *args], returncode=127, stdout="", stderr="gh CLI not found")


def _gh_login() -> str:
    res = _gh(["api", "user", "--jq", ".login"], check=False)
    if res.returncode == 0 and res.stdout.strip():
        return res.stdout.strip().splitlines()[0].strip()
    return ""


def _sanitize_x_handle(raw: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_]", "", str(raw or "").strip().lstrip("@"))[:15]
    return f"@{cleaned}" if cleaned else ""


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _load_works() -> list[dict[str, Any]]:
    path = ROOT / "catalog" / "works.json"
    if not path.is_file():
        return []
    return list(json.loads(path.read_text(encoding="utf-8")).get("works") or [])


def _work_by_id(work_id: str) -> dict[str, Any]:
    for w in _load_works():
        if w["id"] == work_id:
            return w
    custom_meta = STATE_DIR / "cache" / work_id / "work_meta.json"
    if custom_meta.is_file():
        return json.loads(custom_meta.read_text(encoding="utf-8"))
    proof_path = ROOT / "audits" / work_id / "proof.json"
    if proof_path.is_file():
        pdata = json.loads(proof_path.read_text(encoding="utf-8"))
        wm = dict(pdata.get("work_meta") or {})
        wm.setdefault("id", work_id)
        wm.setdefault("track", pdata.get("track", ""))
        return wm
    raise KeyError(f"Work ID not found in catalog/works.json or local custom cache: {work_id}")


def _completed_ids() -> set[str]:
    audits_dir = ROOT / "audits"
    if not audits_dir.is_dir():
        return set()
    return {d.name for d in audits_dir.iterdir() if d.is_dir() and (d / "manifest.json").is_file()}


def _active_checkouts_map() -> dict[str, dict[str, Any]]:
    return fetch_active_checkouts(UPSTREAM_REPO, gh_fn=_gh, lease_hours=DEFAULT_LEASE_HOURS)


def _open_remote_claims() -> set[str]:
    return set(_active_checkouts_map().keys())


def cmd_setup(args: argparse.Namespace) -> int:
    missing_pkgs = _installed_at_startup
    if getattr(args, "local_only", False):
        print(
            json.dumps(
                {
                    "ok": True,
                    "mode": "local_only_ready",
                    "python": sys.version.split()[0],
                    "installed_missing": missing_pkgs,
                    "hint": "Use `python tools/desk.py custom --file <path> --local-only` or `next --local-only`.",
                },
                indent=2,
            )
        )
        return 0

    auth = _gh(["auth", "status"], check=False)
    login = _gh_login() if auth.returncode == 0 else ""
    if not login:
        print(
            json.dumps(
                {
                    "ok": True,
                    "mode": "local_only_ready",
                    "gh_authenticated": False,
                    "python": sys.version.split()[0],
                    "installed_missing": missing_pkgs,
                    "hint": "Run `gh auth login` to submit public PRs, or pass `--local-only` to audit papers privately on your machine.",
                },
                indent=2,
            )
        )
        return 0

    fetch = _run(["git", "fetch", UPSTREAM_GIT_URL, "main"], check=False)
    if fetch.returncode:
        print(json.dumps({"ok": False, "error": "Cannot fetch upstream main. Check Git access and retry setup."}))
        return 1
    try:
        push_remote, _ = _resolve_push_remote_and_head("main", login)
    except RuntimeError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}))
        return 1
    print(
        json.dumps(
            {
                "ok": True,
                "mode": "public_pr_ready",
                "gh_authenticated": True,
                "github_user": login,
                "upstream": UPSTREAM_REPO,
                "forked_remote": login.lower() != UPSTREAM_REPO.split("/")[0].lower(),
                "push_remote": push_remote,
                "installed_missing": missing_pkgs,
            },
            indent=2,
        )
    )
    return 0


def cmd_sync(args: argparse.Namespace) -> int:
    if not os.environ.get("ACADEMIC_AUDIT_OFFLINE"):
        try:
            sync_requests(ROOT, local_cache=True, timeout=4)
        except Exception:
            pass
        try:
            sync_tips(ROOT, local_cache=True, timeout=4)
        except Exception:
            pass
    fetch_res = _run(["git", "fetch", UPSTREAM_GIT_URL, "main"], check=False)
    if fetch_res.returncode != 0:
        print("Local-only repo or upstream remote unreachable; skipped git sync.")
        return 0
    branch_res = _run(["git", "rev-parse", "--abbrev-ref", "HEAD"], check=False)
    dirty_res = _run(["git", "status", "--porcelain"], check=False)
    if branch_res.stdout.strip() == "main" and not dirty_res.stdout.strip():
        merge_res = _run(["git", "merge", "--ff-only", "FETCH_HEAD"], check=False)
        if merge_res.returncode == 0:
            print(merge_res.stdout.strip() or f"Synced main with {UPSTREAM_REPO}@main.")
            return 0
    print(f"Fetched {UPSTREAM_REPO}@main (FETCH_HEAD updated; local branch not fast-forwarded).")
    return 0


def _load_law_review_authors() -> list[dict[str, Any]]:
    path = ROOT / "catalog" / "law_review_authors.json"
    if not path.is_file():
        return []
    return list(json.loads(path.read_text(encoding="utf-8")).get("authors") or [])


def _role_matches(actual_role: str, requested_role: str) -> bool:
    rf = requested_role.strip().lower()
    if not rf:
        return True
    ar = str(actual_role or "").strip().lower()
    if rf == "all_judges":
        return ar in ("sitting_judge", "federal_district_judge", "state_lower_judge")
    return ar == rf


def _matches_filters(
    work: dict[str, Any],
    track: str = "",
    affiliation: str = "",
    role: str = "",
    exclude_track: str = "",
) -> bool:
    w_track = str(work.get("track") or "").lower()
    if track and w_track != track.lower():
        return False
    if exclude_track:
        excluded = {t.strip().lower() for t in str(exclude_track).split(",") if t.strip()}
        if w_track in excluded:
            return False
    if affiliation and str(work.get("political_affiliation") or "").lower() != affiliation.lower():
        return False
    if role and not _role_matches(str(work.get("author_role") or ""), role):
        return False
    return True


def cmd_authors(args: argparse.Namespace) -> int:
    authors = _load_law_review_authors()
    works = [w for w in _load_works() if w.get("track") == "law-reviews"]
    by_author_total: dict[str, int] = {}
    by_author_pdf: dict[str, int] = {}
    for w in works:
        aid = str(w.get("roster_author_id") or "")
        if not aid:
            continue
        by_author_total[aid] = by_author_total.get(aid, 0) + 1
        if w.get("oa_pdf_url"):
            by_author_pdf[aid] = by_author_pdf.get(aid, 0) + 1

    aff_f = str(getattr(args, "affiliation", "") or "").strip().lower()
    role_f = str(getattr(args, "role", "") or "").strip().lower()
    filtered = [
        a for a in authors
        if (not aff_f or str(a.get("political_affiliation") or "").lower() == aff_f)
        and _role_matches(str(a.get("role") or ""), role_f)
    ]
    print(f"{'AUTHOR_ID':20s} | {'NAME':22s} | {'ROLE':22s} | {'AFFILIATION':12s} | {'<=2015':6s} | {'PDF':3s} | BASIS")
    print("-" * 132)
    for a in filtered:
        aid = str(a.get("author_id") or "")
        print(
            f"{aid:20s} | {str(a.get('name') or '')[:22]:22s} | {str(a.get('role') or ''):22s} | "
            f"{str(a.get('political_affiliation') or ''):12s} | {by_author_total.get(aid, 0):6d} | "
            f"{by_author_pdf.get(aid, 0):3d} | {str(a.get('affiliation_basis') or '')[:55]}"
        )
    aff_counts: dict[str, int] = {}
    role_counts: dict[str, int] = {}
    for a in filtered:
        af = str(a.get("political_affiliation") or "Unknown")
        rl = str(a.get("role") or "unknown")
        aff_counts[af] = aff_counts.get(af, 0) + 1
        role_counts[rl] = role_counts.get(rl, 0) + 1
    print(f"Total authors shown: {len(filtered)} | By affiliation: {aff_counts} | By role: {role_counts}")
    return 0


def _weighted_sample_without_replacement(
    candidates: list[dict[str, Any]],
    scored_by_id: dict[str, dict[str, Any]],
    k: int = 5,
    power: float = 3.0,
) -> list[dict[str, Any]]:
    pool = list(candidates)
    chosen: list[dict[str, Any]] = []
    limit = min(k, len(pool))
    for _ in range(limit):
        weights = [max(1.0, float((scored_by_id.get(w["id"]) or {}).get("priority_score", 1.0))) ** power for w in pool]
        pick = random.choices(pool, weights=weights, k=1)[0]
        chosen.append(pick)
        pool.remove(pick)
    return chosen


def cmd_list(args: argparse.Namespace) -> int:
    works = _load_works()
    done = _completed_ids()
    claimed = set() if args.local_only else _open_remote_claims()
    aff_f = str(getattr(args, "affiliation", "") or "").strip()
    role_f = str(getattr(args, "role", "") or "").strip()
    excl_f = str(getattr(args, "exclude_track", "") or "").strip()
    ft_only = bool(getattr(args, "full_text_only", False))
    only_assoc = bool(getattr(args, "only_associated", False))
    scored_list = score_catalog_works(ROOT, works=works)
    scored_by_id = {x["work_id"]: x for x in scored_list}
    filtered = [
        w for w in works
        if w["id"] not in done
        and w["id"] not in claimed
        and (not ft_only or bool(w.get("pmcid") or w.get("oa_pdf_url")))
        and _matches_filters(w, track=args.track, affiliation=aff_f, role=role_f, exclude_track=excl_f)
        and (
            not only_assoc
            or bool(((scored_by_id.get(w["id"]) or {}).get("associations") or {}).get("confirmed_links"))
            or float((scored_by_id.get(w["id"]) or {}).get("association_score", 0.0)) >= 3.0
        )
    ]
    filtered.sort(key=lambda w: (-float((scored_by_id.get(w["id"]) or {}).get("priority_score", 0.0)), w["id"]))
    for w in filtered[: args.top]:
        sc = scored_by_id.get(w["id"]) or {}
        ident = w.get("pmcid") or (f"pdf/{w.get('pub_year', '')}" if w.get("oa_pdf_url") else f"yr/{w.get('pub_year', '')}")
        tags = list(((sc.get("associations") or {}).get("association_tags") or [])[:2])
        if w.get("political_affiliation"):
            tags.append(f"{w.get('political_affiliation')}/{w.get('author_role')}")
        tag_s = f" [{'; '.join(tags)}]" if tags else ""
        print(
            f"{w['id']:26s} | {w['track']:14s} | prio={float(sc.get('priority_score', 0.0)):5.1f} "
            f"(I:{float(sc.get('impact_score', 0.0)):4.1f} D:{float(sc.get('detection_score', 0.0)):4.1f} "
            f"A:{float(sc.get('association_score', 0.0)):4.1f}) | {ident:11s} | {(w.get('title', '') + tag_s)[:72]}"
        )
    print(f"Total available: {len(filtered)} (completed: {len(done)}, active claims: {len(claimed)})")
    return 0


def cmd_rank(args: argparse.Namespace) -> int:
    works = _load_works()
    if getattr(args, "priors", False):
        priors = summarize_adaptive_priors(ROOT, works=works)
        if getattr(args, "json", False):
            print(json.dumps(priors, indent=2, ensure_ascii=False))
            return 0
        print(
            f"Adaptive priors (active={priors['adaptive_active']} | dedup_audits={priors['dedup_audits']} "
            f"| substantive_findings={priors['substantive_confirmed_audits']} "
            f"| demoted_non_empirical_catalog={priors['catalog_non_empirical_demoted']})"
        )
        for tr in priors["tracks"]:
            print(
                f"  {tr['track']:16s} | audits={tr['audits_n']:2d} | w_find={tr['weighted_findings']:4.1f} "
                f"| EB={tr['eb_yield_pct']:4.1f}% | delta={tr['eb_delta']:+5.2f} | UCB={tr['explore_ucb']:+4.2f} "
                f"| net={tr['net_priority_shift']:+5.2f}"
            )
        return 0
    scored_list = score_catalog_works(ROOT, works=works)
    scored_by_id = {x["work_id"]: x for x in scored_list}
    if getattr(args, "work_id", ""):
        item = scored_by_id.get(args.work_id)
        if not item:
            print(f"Work ID not found in catalog/works.json: {args.work_id}")
            return 1
        out_item = dict(item)
        if not getattr(args, "local_only", False):
            active_chk = _active_checkouts_map().get(args.work_id)
            if active_chk:
                out_item["active_checkout"] = active_chk
        print(json.dumps(out_item, indent=2, ensure_ascii=False))
        return 0

    done = _completed_ids()
    claimed = set() if args.local_only else _open_remote_claims()
    aff_f = str(getattr(args, "affiliation", "") or "").strip()
    role_f = str(getattr(args, "role", "") or "").strip()
    excl_f = str(getattr(args, "exclude_track", "") or "").strip()
    only_assoc = bool(getattr(args, "only_associated", False))
    work_by_id = {w["id"]: w for w in works}

    ranked: list[dict[str, Any]] = []
    for item in scored_list:
        wid = item["work_id"]
        w = work_by_id.get(wid) or {}
        if wid in done or wid in claimed or not item.get("has_full_text"):
            continue
        if not _matches_filters(w, track=args.track, affiliation=aff_f, role=role_f, exclude_track=excl_f):
            continue
        if only_assoc and not (item["associations"]["confirmed_links"] or item["association_score"] >= 3.0):
            continue
        ranked.append(item)

    if getattr(args, "json", False):
        print(json.dumps(ranked[: args.top], indent=2, ensure_ascii=False))
        return 0

    for idx, item in enumerate(ranked[: args.top], start=1):
        tags = "; ".join(item["associations"]["association_tags"][:2])
        rel = ", ".join(item["associations"]["related_work_ids"][:3])
        extra = f" | {tags}" if tags else ""
        if rel:
            extra += f" | rel={rel}"
        print(
            f"#{idx:3d} {item['work_id']:26s} | {item['track']:14s} | prio={item['priority_score']:5.1f} "
            f"(I:{item['impact_score']:4.1f} D:{item['detection_score']:4.1f} A:{item['association_score']:4.1f}) | "
            f"{item['title'][:58]}{extra}"
        )
    print(f"Total ranked open full-text works: {len(ranked)} (completed: {len(done)}, active claims: {len(claimed)})")
    return 0


def _plain_title(raw_title: Any) -> str:
    txt = html_lib.unescape(str(raw_title or ""))
    txt = re.sub(r"<[^>]+>", "", txt)
    return " ".join(txt.split()).strip()


def _normalize_inst_list(items: Any) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for inst in items or []:
        if isinstance(inst, str):
            nm = " ".join(inst.split()).strip()
            if nm:
                out.append({"name": nm, "ror": None})
        elif isinstance(inst, dict):
            nm = " ".join(str(inst.get("name") or "").split()).strip()
            ror = str(inst.get("ror") or "").strip() or None
            if nm or ror:
                out.append({"name": nm, "ror": ror})
    return out


def _normalize_author_list(items: Any) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for au in items or []:
        if isinstance(au, str):
            nm = " ".join(au.split()).strip()
            if nm:
                out.append({"name": nm, "orcid": None, "institutions": []})
        elif isinstance(au, dict):
            cleaned = dict(au)
            if "institutions" in cleaned:
                cleaned["institutions"] = _normalize_inst_list(cleaned.get("institutions"))
            out.append(cleaned)
    return out


def _build_starter_work_meta(work: dict[str, Any], cache_dir: Path | None = None) -> dict[str, Any]:
    jats_meta: dict[str, Any] = {}
    if cache_dir is not None:
        jm_path = cache_dir / "jats_editorial_meta.json"
        if jm_path.is_file():
            try:
                jats_meta = json.loads(jm_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                jats_meta = {}
    return {
        "title": _plain_title(work.get("title")),
        "doi": str(work.get("doi") or ""),
        "pmcid": str(work.get("pmcid") or ""),
        "openalex_id": work.get("openalex_id"),
        "pub_year": work.get("pub_year"),
        "journal_name": str(work.get("journal_name") or ""),
        "journal_issn": str(work.get("journal_issn") or ""),
        "subfield": str(work.get("subfield") or ""),
        "stratum": str(work.get("stratum") or "stratified_random"),
        "is_retracted": bool(work.get("is_retracted", False)),
        "nct_ids": list(jats_meta.get("nct_ids") or work.get("nct_ids") or []),
        "authors": _normalize_author_list(work.get("authors") or []),
        "institutions": _normalize_inst_list(work.get("institutions") or []),
        "funders": list(work.get("funders") or []),
        "editors": list(work.get("editors") or jats_meta.get("editors") or []),
        "review_timeline": dict(work.get("review_timeline") or jats_meta.get("review_timeline") or {}),
    }


def _scaffold_starter_bundle(
    bundle_dir: Path,
    wid: str,
    track: str,
    work_meta: dict[str, Any],
    sources: list[dict[str, Any]],
) -> list[str]:
    """Create non-destructive starter diagrams/mechanism.svg, proof.json, and report.md (never manifest.json)."""
    created: list[str] = []
    bundle_dir.mkdir(parents=True, exist_ok=True)
    diag_dir = bundle_dir / "diagrams"
    diag_dir.mkdir(parents=True, exist_ok=True)

    title = str(work_meta.get("title") or wid)
    safe_wid = html_lib.escape(wid)
    safe_title = html_lib.escape(title[:84] + ("..." if len(title) > 84 else ""))
    safe_track = html_lib.escape(track)

    svg_path = diag_dir / "mechanism.svg"
    if not svg_path.is_file():
        svg_text = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 220" width="820" height="220">\n'
            '  <rect width="820" height="220" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>\n'
            f'  <text x="28" y="42" font-family="system-ui, -apple-system, sans-serif" font-size="18" font-weight="700" fill="#0f172a">Audit Mechanism Diagram: {safe_wid}</text>\n'
            f'  <text x="28" y="68" font-family="system-ui, -apple-system, sans-serif" font-size="13" fill="#334155">{safe_title}</text>\n'
            f'  <text x="28" y="92" font-family="monospace" font-size="12" fill="#475569">Track: {safe_track}</text>\n'
            '  <rect x="28" y="114" width="230" height="72" rx="6" fill="#ffffff" stroke="#94a3b8"/>\n'
            '  <text x="42" y="144" font-family="system-ui, sans-serif" font-size="13" font-weight="600" fill="#0f172a">1. Canonical Source</text>\n'
            '  <text x="42" y="166" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Replace with extracted values</text>\n'
            '  <line x1="258" y1="150" x2="294" y2="150" stroke="#64748b" stroke-width="2"/>\n'
            '  <rect x="294" y="114" width="230" height="72" rx="6" fill="#ffffff" stroke="#94a3b8"/>\n'
            '  <text x="308" y="144" font-family="system-ui, sans-serif" font-size="13" font-weight="600" fill="#0f172a">2. Forensic Kernel Check</text>\n'
            '  <text x="308" y="166" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Replace with computed bounds</text>\n'
            '  <line x1="524" y1="150" x2="560" y2="150" stroke="#64748b" stroke-width="2"/>\n'
            '  <rect x="560" y="114" width="232" height="72" rx="6" fill="#ffffff" stroke="#94a3b8"/>\n'
            '  <text x="574" y="144" font-family="system-ui, sans-serif" font-size="13" font-weight="600" fill="#0f172a">3. Verdict &amp; Sensitivity</text>\n'
            '  <text x="574" y="166" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Replace with final comparison</text>\n'
            "</svg>\n"
        )
        svg_path.write_text(svg_text, encoding="utf-8", newline="\n")
        created.append("diagrams/mechanism.svg")

    proof_path = bundle_dir / "proof.json"
    if not proof_path.is_file():
        starter_proof = {
            "schema": "academic-audit-proof.v1",
            "work_id": wid,
            "track": track,
            "overall_verdict": "REPRODUCED_CLEAN",
            "plain_summary": "[placeholder: Replace with 1 to 5 plain-English sentences (<= 650 characters), starting with one jargon-free sentence a non-scientist can understand, then what was checked and the exact numbers.]",
            "work_meta": work_meta,
            "examination_inventory": [],
            "checks": [],
        }
        proof_path.write_text(json.dumps(starter_proof, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        created.append("proof.json")

    report_path = bundle_dir / "report.md"
    if not report_path.is_file():
        src_lines = []
        for s in sources:
            src_lines.append(
                f"- `{s.get('id', '')}` (`{s.get('kind', '')}`): `{s.get('url') or s.get('bundle_file') or s.get('local_file') or ''}` "
                f"(SHA-256: `{s.get('sha256', '')}`)"
            )
        src_block = "\n".join(src_lines) if src_lines else "- [placeholder: list canonical sources from source_snapshot.json]"
        sections_md = [
            f"# Audit Report: {title}",
            "",
            f"- Work ID: `{wid}`",
            f"- Track: `{track}`",
            f"- DOI: `{work_meta.get('doi') or ''}`",
            f"- PMCID: `{work_meta.get('pmcid') or ''}`",
            f"- Journal: {work_meta.get('journal_name') or ''}",
            "",
            f"## {REQUIRED_SECTIONS[0]}",
            "",
            src_block,
            "",
            "[placeholder: Summarize the target study design, sample size, publication timeline, and canonical source anchors.]",
            "",
            f"## {REQUIRED_SECTIONS[1]}",
            "",
            "[placeholder: Quote verbatim passages and numeric tables extracted via `python tools/desk.py quote <work-id> \"<phrase>\"`.]",
            "",
            f"## {REQUIRED_SECTIONS[2]}",
            "",
            "[placeholder: Detail each deterministic forensic check in proof.json, exact input parameters, recomputed outputs, and verdict codes.]",
            "",
            f"## {REQUIRED_SECTIONS[3]}",
            "",
            "![Mechanism diagram](diagrams/mechanism.svg)",
            "",
            "[placeholder: Explain the counterfactual mechanism, rounding/sensitivity bounds, and what value would have reproduced the reported figure.]",
            "",
            f"## {REQUIRED_SECTIONS[4]}",
            "",
            "[placeholder: Document every adversarial falsification check required by catalog/taxonomy.json and rule out benign alternative explanations.]",
            "",
            f"## {REQUIRED_SECTIONS[5]}",
            "",
            "[placeholder: State the exact scope of what was audited, what supplementary data were unavailable, and neutral bounds of the verdict. Replace all placeholders and ensure at least 420 prose words with LF line endings.]",
            "",
        ]
        report_path.write_text("\n".join(sections_md), encoding="utf-8", newline="\n")
        created.append("report.md")

    return created


def _print_verification_hints(wid: str, errors: list[str]) -> None:
    joined = "\n".join(errors).lower()
    hints: list[str] = []
    if any(k in joined for k in ("quote anchor", "verbatim_quote", "xpath", "unknown source_id", "anchored numeric")):
        hints.append(
            f'Run `python tools/desk.py quote {wid} "<search phrase>"` to extract a verified source_locator JSON snippet.'
        )
    if any(
        k in joined
        for k in (
            "unsupported check_type",
            "kernel error",
            "required falsification field",
            "unknown taxonomy verdict",
            "at least one forensic check",
            "at least 2 verified checks",
            "claimed verdict",
            "overall_verdict",
        )
    ):
        hints.append(
            "Run `python tools/desk.py schema` (or `python tools/desk.py schema <check_type_or_verdict>`) for exact params and required falsification fields."
        )
    if any(
        k in joined
        for k in (
            "rendered static page",
            "timestamp.tsr",
            "manifest.json",
            "manifest sha-256",
            "payload sha-256",
            "tsr",
            "byte count mismatch",
        )
    ):
        hints.append(
            f"Run `python tools/desk.py seal {wid} --model <your-model>` to re-render HTML, re-timestamp, rebuild manifest.json, and re-verify in one command."
        )
    if any(k in joined for k in ("prose word count", "required section", "placeholder text", "line endings", "diagrams/*.svg", "plain_summary")):
        hints.append(
            f"Check audits/{wid}/report.md (6 exact headings, >= {MIN_PROSE_WORDS} prose words, LF endings, zero placeholders, local diagrams/*.svg) and plain_summary in proof.json."
        )
    if "safety/language rule" in joined:
        hints.append(
            "Rewrite flagged phrases in neutral, factual terms describing the numerical or structural discrepancy without inferring author intent."
        )
    if hints:
        print("Recovery hints:")
        for h in hints:
            print(f"  -> {h}")


def cmd_schema(args: argparse.Namespace) -> int:
    """Display machine-readable and concise human-readable schemas for all forensic kernel checks and taxonomy verdicts."""
    taxonomy = _load_taxonomy(ROOT)
    query = str(getattr(args, "query", "") or "").strip().lower()

    enriched_checks: dict[str, dict[str, Any]] = {}
    for ctype, spec in KERNEL_CHECK_SCHEMAS.items():
        falsif_by_verdict: dict[str, list[str]] = {}
        for vcode in spec.get("verdicts") or []:
            tax_entry = taxonomy.get(vcode) or {}
            falsif_by_verdict[vcode] = list(tax_entry.get("required_falsification_fields") or [])
        enriched_checks[ctype] = {
            **spec,
            "required_falsification_fields_by_verdict": falsif_by_verdict,
        }

    bundle_rules = {
        "min_prose_words": MIN_PROSE_WORDS,
        "required_sections": list(REQUIRED_SECTIONS),
        "reproduced_clean_min_checks": 2,
        "plain_summary": "1 to 5 plain-English sentences (<= 650 chars, starting with one jargon-free sentence for non-specialists, no placeholders or markdown headings)",
        "headline_finding_impact": f"Optional proof.json enum in {list(VALID_HEADLINE_IMPACTS)} stating whether the discrepancy affects the paper's headline finding",
        "severity_tier": f"Optional proof.json enum in {list(VALID_SEVERITY_TIERS)} (resolved automatically in manifest.json and HTML)",
        "prior_scrutiny": f"Optional proof.json object documenting prior retraction, EOC, or public scrutiny (status in {list(VALID_PRIOR_SCRUTINY_STATUSES)}, kinds subset of {list(VALID_PRIOR_SCRUTINY_KINDS)})",
        "line_endings": "LF (\\n) only in report.md",
        "diagram_requirement": "At least one local diagrams/*.svg referenced in report.md (no <script> or on* attributes)",
    }

    if query:
        matched_checks = {
            k: v
            for k, v in enriched_checks.items()
            if query in k.lower()
            or any(query in vc.lower() for vc in (v.get("verdicts") or []))
            or any(query in m.lower() for m in (v.get("modes") or []))
        }
        matched_verdicts = {
            k: v
            for k, v in taxonomy.items()
            if query in k.lower() or any(query in kc.lower() for kc in (v.get("kernel_checks") or []))
        }
        if not matched_checks and not matched_verdicts:
            print(f"No check_type or verdict matched {args.query!r}. Run `python tools/desk.py schema` to list all.")
            return 1
    else:
        matched_checks = enriched_checks
        matched_verdicts = taxonomy

    payload = {
        "bundle_rules": bundle_rules,
        "check_types": matched_checks,
        "verdicts": matched_verdicts,
    }
    if getattr(args, "json", False):
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    if not query:
        print("=== Bundle Rules ===")
        print(f"  report.md minimum prose words : {MIN_PROSE_WORDS}")
        print("  report.md required headings   :")
        for idx, sec in enumerate(REQUIRED_SECTIONS, start=1):
            print(f"    {idx}. ## {sec}")
        print(f"  REPRODUCED_CLEAN min checks   : 2")
        print(f"  plain_summary                 : {bundle_rules['plain_summary']}")
        print(f"\n=== Forensic Kernel Check Types ({len(matched_checks)}) ===")
        for ctype, spec in matched_checks.items():
            verdicts_s = ", ".join(spec.get("verdicts") or [])
            req_s = ", ".join(spec.get("required_params") or []) or "(none)"
            print(f"  {ctype:30s} | req=[{req_s}] | verdicts=[{verdicts_s}]")
        print("\nRun `python tools/desk.py schema <check_type_or_verdict>` for full params, modes, falsification fields, and an example.")
        return 0

    for ctype, spec in matched_checks.items():
        print(f"=== check_type: {ctype} ===")
        print(f"Summary         : {spec['summary']}")
        if spec.get("modes"):
            print(f"Modes           : {', '.join(spec['modes'])}")
        print(f"Required params : {', '.join(spec.get('required_params') or []) or '(none)'}")
        print(f"Optional params : {', '.join(spec.get('optional_params') or []) or '(none)'}")
        print("Example params  :")
        print(json.dumps(spec.get("example_params") or {}, indent=2, ensure_ascii=False))
        print("Verdicts & required_falsification_fields:")
        for vc, fields in (spec.get("required_falsification_fields_by_verdict") or {}).items():
            print(f"  - {vc}: {fields}")
        print()

    if matched_verdicts and not matched_checks:
        for vc, vspec in matched_verdicts.items():
            print(f"=== verdict: {vc} ===")
            print(f"Severity        : {vspec.get('severity')}")
            print(f"Kernel checks   : {', '.join(vspec.get('kernel_checks') or [])}")
            print(f"Description     : {vspec.get('description')}")
            print(f"Falsification   : {vspec.get('required_falsification_fields') or []}")
            print()
    return 0


def _extract_snippet_bounds(text: str, start: int, end: int, context: int) -> str:
    lo = max(0, start - context)
    hi = min(len(text), end + context)
    while lo > 0 and not text[lo - 1].isspace():
        lo -= 1
    while hi < len(text) and not text[hi].isspace():
        hi += 1
    return text[lo:hi].strip()


def _narrowest_xml_xpath(root: etree._Element, raw_bytes: bytes, sid: str, source_kind: str, snippet: str) -> str:
    candidates: list[str] = []
    for tag in ("table-wrap", "sec"):
        for node in root.xpath(f".//{tag}[@id]"):
            nid = str(node.get("id") or "").strip()
            if not nid or "'" in nid:
                continue
            if snippet in _normalize_ws(" ".join(node.itertext())):
                candidates.append(f".//{tag}[@id='{nid}']")
    for tag in ("abstract", "funding-group", "ack", "fn-group", "notes", "ref-list", "body", "back"):
        nodes = root.xpath(f".//{tag}")
        if nodes and snippet in _normalize_ws(" ".join(" ".join(n.itertext()) for n in nodes)):
            candidates.append(f".//{tag}")
    for xp in candidates:
        ok, _ = verify_quote_anchor(
            raw_bytes,
            {"source_id": sid, "source_kind": source_kind, "xpath": xp, "verbatim_quote": snippet},
        )
        if ok:
            return xp
    return ""


def cmd_quote(args: argparse.Namespace) -> int:
    """Find whitespace-tolerant matches in cached canonical sources and print verified source_locator JSON snippets."""
    wid = str(args.work_id).strip()
    query = str(args.query or "").strip()
    if not query:
        print("Provide a non-empty search query.")
        return 1

    bundle_dir = ROOT / "audits" / wid
    snap_path = bundle_dir / "source_snapshot.json"
    if not snap_path.is_file():
        print(f"Missing audits/{wid}/source_snapshot.json. Run `python tools/desk.py checkout {wid}` first.")
        return 1

    snapshot = json.loads(snap_path.read_text(encoding="utf-8"))
    cache_dir = STATE_DIR / "cache" / wid
    sources, src_errors = _load_canonical_source(snapshot, cache_dir=cache_dir, live_fetch=False, bundle_dir=bundle_dir)
    if src_errors and not sources:
        for err in src_errors:
            print(f"Error: {err}")
        return 1

    want_sid = str(getattr(args, "source_id", "") or "").strip()
    context = max(0, int(getattr(args, "context", 90)))
    limit = max(1, int(getattr(args, "limit", 5)))

    norm_q = _normalize_ws(query)
    tokens = re.findall(r"[A-Za-z0-9]+|[^\sA-Za-z0-9]", norm_q)
    if not tokens:
        print(f"Could not tokenize search query: {query!r}")
        return 1
    pattern = re.compile(r"\s*".join(re.escape(tok) for tok in tokens), re.IGNORECASE)

    results: list[dict[str, Any]] = []
    seen_keys: set[tuple[str, str]] = set()

    for entry in snapshot.get("sources") or []:
        sid = str(entry.get("id") or "").strip()
        if want_sid and sid != want_sid:
            continue
        raw = sources.get(sid)
        if raw is None:
            continue
        source_kind = str(entry.get("kind") or "jats_xml").lower()
        is_pdf = source_kind == "oa_pdf" or (
            source_kind in ("local_private_file", "public_url_blob")
            and (str(entry.get("file_format") or "").lower() == "pdf" or raw[:5] == b"%PDF-")
        )
        is_xml = source_kind == "jats_xml" or (
            source_kind in ("authorized_text", "local_private_file", "inline_fixture_xml")
            and raw.lstrip().startswith(b"<")
        )

        if is_xml:
            xml_root = etree.fromstring(raw, parser=etree.XMLParser(recover=True))
            scoped_containers: list[tuple[str, str]] = []
            for tag in ("table-wrap",):
                for node in xml_root.xpath(f".//{tag}[@id]"):
                    nid = str(node.get("id") or "").strip()
                    if nid and "'" not in nid:
                        scoped_containers.append((f".//{tag}[@id='{nid}']", _normalize_ws(" ".join(node.itertext()))))
            for tag in ("abstract", "funding-group", "ack", "fn-group", "notes", "ref-list"):
                nodes = xml_root.xpath(f".//{tag}")
                if nodes:
                    scoped_containers.append((f".//{tag}", _normalize_ws(" ".join(" ".join(n.itertext()) for n in nodes))))
            for node in xml_root.xpath(".//sec[@id]"):
                nid = str(node.get("id") or "").strip()
                if nid and "'" not in nid:
                    scoped_containers.append((f".//sec[@id='{nid}']", _normalize_ws(" ".join(node.itertext()))))
            scoped_containers.append(("", _normalize_ws(" ".join(xml_root.itertext()))))

            matched_spans: set[str] = set()
            for xp, haystack in scoped_containers:
                if len(results) >= limit:
                    break
                for m in pattern.finditer(haystack):
                    snippet = _extract_snippet_bounds(haystack, m.start(), m.end(), context)
                    span_sig = _normalize_ws(m.group(0)).lower()
                    key = (sid, snippet)
                    if key in seen_keys or (xp == "" and span_sig in matched_spans):
                        continue
                    seen_keys.add(key)
                    loc: dict[str, Any] = {
                        "source_id": sid,
                        "source_kind": source_kind,
                        "verbatim_quote": snippet,
                    }
                    chosen_xp = xp or _narrowest_xml_xpath(xml_root, raw, sid, source_kind, snippet)
                    if chosen_xp:
                        loc["xpath"] = chosen_xp
                    nums = list(dict.fromkeys(re.findall(r"\b\d+(?:\.\d+)?\b", m.group(0))))[:6]
                    if nums:
                        loc["anchored_numbers"] = nums
                    ok, _ = verify_quote_anchor(raw, loc)
                    if not ok and "xpath" in loc:
                        loc.pop("xpath", None)
                        ok, _ = verify_quote_anchor(raw, loc)
                    if ok:
                        matched_spans.add(span_sig)
                        results.append(loc)
                    if len(results) >= limit:
                        break
        elif is_pdf:
            pages = extract_pdf_pages_text(raw)
            pdf_q = normalize_pdf_text(query)
            pdf_tokens = re.findall(r"[A-Za-z0-9]+|[^\sA-Za-z0-9]", pdf_q)
            pdf_pat = re.compile(r"\s*".join(re.escape(tok) for tok in pdf_tokens), re.IGNORECASE) if pdf_tokens else pattern
            for p_idx, p_text in enumerate(pages, start=1):
                for m in pdf_pat.finditer(p_text):
                    snippet = _extract_snippet_bounds(p_text, m.start(), m.end(), context)
                    key = (f"{sid}:p{p_idx}", snippet)
                    if key in seen_keys:
                        continue
                    seen_keys.add(key)
                    loc = {
                        "source_id": sid,
                        "source_kind": source_kind,
                        "page_start": p_idx,
                        "page_end": p_idx,
                        "verbatim_quote": snippet,
                    }
                    nums = list(dict.fromkeys(re.findall(r"\b\d+(?:\.\d+)?\b", m.group(0))))[:6]
                    if nums:
                        loc["anchored_numbers"] = nums
                    ok, _ = verify_quote_anchor(raw, loc)
                    if ok:
                        results.append(loc)
                    if len(results) >= limit:
                        break
                if len(results) >= limit:
                    break
        else:
            haystack = _normalize_ws(raw.decode("utf-8", errors="replace"))
            for m in pattern.finditer(haystack):
                snippet = _extract_snippet_bounds(haystack, m.start(), m.end(), context)
                key = (sid, snippet)
                if key in seen_keys:
                    continue
                seen_keys.add(key)
                loc = {
                    "source_id": sid,
                    "source_kind": source_kind,
                    "verbatim_quote": snippet,
                }
                nums = list(dict.fromkeys(re.findall(r"\b\d+(?:\.\d+)?\b", m.group(0))))[:6]
                if nums:
                    loc["anchored_numbers"] = nums
                ok, _ = verify_quote_anchor(raw, loc)
                if ok:
                    results.append(loc)
                if len(results) >= limit:
                    break

        if len(results) >= limit:
            break

    if getattr(args, "json", False):
        print(json.dumps({"work_id": wid, "query": query, "matches": results}, indent=2, ensure_ascii=False))
        return 0 if results else 1

    if not results:
        print(f"No verified quote matches for {query!r} in {wid} (searched {len(sources)} source(s)).")
        return 1

    print(f"Found {len(results)} verified source_locator match(es) for {query!r} in {wid}:")
    for idx, loc in enumerate(results, start=1):
        print(f"\n--- Match #{idx} ---")
        print(json.dumps(loc, indent=2, ensure_ascii=False))
    return 0


def cmd_seal(args: argparse.Namespace) -> int:
    """Atomically run render -> timestamp (unless --skip-timestamp) -> manifest -> verify_audit."""
    wid = str(args.work_id).strip()
    rebuttal = str(getattr(args, "rebuttal", "") or "").strip()
    skip_ts = bool(getattr(args, "skip_timestamp", False))
    live_fetch = bool(getattr(args, "live_fetch", False))
    model = str(getattr(args, "model", "") or "").strip()
    contributor = str(getattr(args, "contributor", "") or "").strip()
    x_handle = str(getattr(args, "x_handle", "") or "").strip()

    bdir = ROOT / "audits" / wid
    if not bdir.is_dir():
        print(f"SEAL FAILED ({wid}): audit directory audits/{wid} not found.")
        return 1

    if not rebuttal and not skip_ts and (bdir/"proof.json").is_file():
        from inventory import publication_requirements, validate_inventory
        proof = json.loads((bdir/"proof.json").read_bytes())
        errors = validate_inventory(proof,"") or publication_requirements(proof)
        if errors:
            print("SEAL FAILED. See REASSESSMENT.md. "+" | ".join(errors))
            return 1
    # Preserve existing contributor metadata if caller omitted flags during re-seal
    mf_path = bdir / "manifest.json"
    if not rebuttal and mf_path.is_file():
        try:
            old_mf = json.loads(mf_path.read_text(encoding="utf-8"))
            if not model:
                model = str(old_mf.get("contributor_model") or "")
            if not contributor:
                contributor = str(old_mf.get("contributor_github") or "")
            if not x_handle:
                x_handle = str(old_mf.get("contributor_x") or "")
        except (OSError, json.JSONDecodeError):
            pass

    try:
        out_path = render_audit(ROOT, wid, model_name=model)
        print(f"[1/4] Rendered {out_path}")
    except Exception as exc:
        print(f"SEAL FAILED ({wid}) at render step: {exc}")
        return 1

    if skip_ts:
        print("[2/4] Skipped RFC 3161 timestamp (--skip-timestamp)")
    else:
        try:
            ts_args = argparse.Namespace(work_id=wid, rebuttal=rebuttal)
            cmd_timestamp(ts_args)
            print("[2/4] Timestamped bundle via RFC 3161 TSA")
        except Exception as exc:
            print(f"SEAL FAILED ({wid}) at timestamp step: {exc}")
            return 1

    try:
        mf_args = argparse.Namespace(
            work_id=wid,
            model=model,
            contributor=contributor,
            x_handle=x_handle,
            rebuttal=rebuttal,
        )
        cmd_manifest(mf_args)
        print("[3/4] Updated manifest.json")
    except Exception as exc:
        print(f"SEAL FAILED ({wid}) at manifest step: {exc}")
        return 1

    if rebuttal:
        ok, errors, meta = verify_rebuttal(ROOT, wid, rebuttal, skip_timestamp=skip_ts)
        if ok:
            print(f"[4/4] SEALED & ACCEPTED REBUTTAL ({wid}/{rebuttal}): {meta.get('outcome')}")
            return 0
        print(f"SEAL FAILED REBUTTAL ({wid}/{rebuttal}):")
        for err in errors:
            print(f"  - {err}")
        _print_verification_hints(wid, errors)
        return 1

    ok, errors, meta = verify_audit(ROOT, wid, live_fetch=live_fetch, skip_timestamp=skip_ts)
    if ok:
        print(f"[4/4] SEALED & ACCEPTED ({wid}): {meta.get('verdict')} [{','.join(meta.get('verdict_codes') or [])}]")
        return 0
    print(f"SEAL FAILED ({wid}):")
    for err in errors:
        print(f"  - {err}")
    _print_verification_hints(wid, errors)
    return 1


def _close_claim_issues(wid: str, comment: str) -> int:
    login = _gh_login().lower()
    owner = UPSTREAM_REPO.split("/")[0].lower()
    res = _gh(
        [
            "issue",
            "list",
            "--repo",
            UPSTREAM_REPO,
            "--state",
            "open",
            "--search",
            f"[CLAIM] {wid} in:title",
            "--json",
            "number,title,author",
        ]
    )
    closed = 0
    if res.returncode == 0 and res.stdout.strip():
        for iss in json.loads(res.stdout):
            if f"[CLAIM] {wid}" not in str(iss.get("title") or ""):
                continue
            author_login = str((iss.get("author") or {}).get("login") or "").lower()
            if login and (login == owner or login == author_login):
                cres = _gh(["issue", "close", str(iss["number"]), "--repo", UPSTREAM_REPO, "--comment", comment])
                if cres.returncode == 0:
                    closed += 1
    return closed


def cmd_next(args: argparse.Namespace) -> int:
    works = _load_works()
    done = _completed_ids()
    active_map: dict[str, dict[str, Any]] = {} if args.local_only else _active_checkouts_map()
    claimed = set(active_map.keys())
    login = "" if args.local_only else _gh_login()
    scored_list = score_catalog_works(ROOT, works=works)
    scored_by_id = {x["work_id"]: x for x in scored_list}
    explicit_wid = str(getattr(args, "work_id", "") or "").strip()
    if explicit_wid:
        work = _work_by_id(explicit_wid)
        if work["id"] in done:
            print(f"Work {work['id']} is already audited: {PAGES_BASE_URL}/audits/{work['id']}/")
            return 1
        if not args.local_only and work["id"] in active_map:
            existing = active_map[work["id"]]
            if existing.get("status") == "pr_open" or (
                not login or existing.get("claimed_by", "").lower() != login.lower()
            ):
                print(format_lease_conflict_message(work["id"], existing))
                return 1
        ordered = [work]
    else:
        aff_f = str(getattr(args, "affiliation", "") or "").strip()
        role_f = str(getattr(args, "role", "") or "").strip()
        excl_f = str(getattr(args, "exclude_track", "") or "").strip()
        candidates = [
            w for w in works
            if w["id"] not in done
            and w["id"] not in claimed
            and bool(w.get("pmcid") or w.get("oa_pdf_url"))
            and _matches_filters(w, track=args.track, affiliation=aff_f, role=role_f, exclude_track=excl_f)
        ]
        if not candidates:
            print("No unclaimed full-text works available.")
            return 1
        candidates.sort(key=lambda w: (-float((scored_by_id.get(w["id"]) or {}).get("priority_score", 0.0)), w["id"]))
        strategy = str(getattr(args, "strategy", "") or "weighted").strip().lower()
        if getattr(args, "deterministic", False):
            strategy = "priority"
        elif getattr(args, "random", False):
            strategy = "random"
        elif strategy == "deterministic":
            strategy = "priority"

        if strategy == "priority":
            ordered = candidates
        elif strategy == "random":
            ordered = random.sample(candidates, len(candidates))
        else:
            ordered = _weighted_sample_without_replacement(candidates, scored_by_id, k=5, power=3.0)

    chosen_work: dict[str, Any] | None = None
    chosen_lease: dict[str, Any] = {}
    sources: list[dict[str, Any]] = []
    cache_dir = STATE_DIR / "cache"
    last_exc: Exception | None = None

    for cand in ordered[: min(5, len(ordered))]:
        wid_try = cand["id"]
        lease_try: dict[str, Any] = {"ok": True, "renewed": False, "issue_number": 0, "issue_url": ""}
        if not args.local_only:
            lease_try = acquire_remote_checkout(
                wid_try,
                cand,
                model=str(getattr(args, "model", "") or "local-agent"),
                repo=UPSTREAM_REPO,
                gh_fn=_gh,
                login=login,
                lease_hours=DEFAULT_LEASE_HOURS,
            )
            if not lease_try.get("ok"):
                existing = lease_try.get("existing")
                if isinstance(existing, dict):
                    msg = format_lease_conflict_message(wid_try, existing)
                else:
                    msg = f"Could not acquire remote checkout for {wid_try}: {lease_try.get('error') or lease_try.get('reason')}"
                if explicit_wid:
                    print(msg)
                    return 1
                print(f"{msg} Trying next candidate...")
                continue

        cdir_try = STATE_DIR / "cache" / wid_try
        cdir_try.mkdir(parents=True, exist_ok=True)
        sources_try: list[dict[str, Any]] = []
        try:
            # Fetch canonical NCBI PMC JATS XML + NCT records or OA PDF into local cache
            if cand.get("pmcid"):
                xml_bytes, xml_path, xml_sha, used_url = fetch_jats_xml(cand["pmcid"], cdir_try)
                jats_meta = extract_jats_editorial_metadata(xml_bytes)
                sources_try.append(
                    {
                        "id": f"pmc_{cand['pmcid'].lower()}",
                        "kind": "jats_xml",
                        "pmcid": cand["pmcid"],
                        "url": used_url,
                        "sha256": xml_sha,
                    }
                )
                for nct in jats_meta.get("nct_ids") or []:
                    try:
                        nct_data = fetch_clinicaltrials_study(nct, cdir_try)
                        nct_raw = (json.dumps(nct_data, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
                        sources_try.append(
                            {
                                "id": f"ctgov_{nct.lower()}",
                                "kind": "clinicaltrials_json",
                                "nct_id": nct,
                                "url": f"https://clinicaltrials.gov/api/v2/studies/{nct}",
                                "sha256": hashlib.sha256(nct_raw).hexdigest(),
                            }
                        )
                    except Exception:
                        pass
                (cdir_try / "jats_editorial_meta.json").write_text(
                    json.dumps(jats_meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
                )
            elif cand.get("oa_pdf_url"):
                mirrors = (
                    [cand["original_pdf_url"]]
                    if cand.get("original_pdf_url") and cand["original_pdf_url"] != cand["oa_pdf_url"]
                    else []
                )
                _, _, pdf_sha, used_url = fetch_oa_pdf(
                    cand["oa_pdf_url"],
                    cache_dir=cdir_try,
                    source_id=f"pdf_{wid_try}",
                    mirror_urls=mirrors,
                )
                src_entry: dict[str, Any] = {
                    "id": f"pdf_{wid_try}",
                    "kind": "oa_pdf",
                    "url": used_url,
                    "sha256": pdf_sha,
                }
                if mirrors:
                    src_entry["mirror_urls"] = mirrors
                sources_try.append(src_entry)
            chosen_work = cand
            chosen_lease = lease_try
            sources = sources_try
            cache_dir = cdir_try
            break
        except Exception as exc:
            last_exc = exc
            if not args.local_only and not lease_try.get("renewed") and lease_try.get("issue_number"):
                _close_claim_issues(wid_try, f"Released automatically after canonical source fetch failure: `{exc}`")
            if explicit_wid:
                raise
            print(f"Transient fetch failure for {wid_try} ({exc}); trying next candidate...")

    if chosen_work is None:
        raise RuntimeError(f"Failed to check out or fetch canonical source for selected candidates: {last_exc}")

    work = chosen_work
    wid = work["id"]

    bundle_dir = ROOT / "audits" / wid
    bundle_dir.mkdir(parents=True, exist_ok=True)
    snap_path = bundle_dir / "source_snapshot.json"
    if not snap_path.is_file():
        snap = {
            "schema": "academic-audit-snapshot.v1",
            "work_id": wid,
            "stratum": str(work.get("stratum") or "stratified_random"),
            "retrieved_at_utc": _now_utc_iso(),
            "sources": sources,
        }
        snap_path.write_text(json.dumps(snap, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    starter_meta = _build_starter_work_meta(work, cache_dir=cache_dir)
    created_files = _scaffold_starter_bundle(bundle_dir, wid, str(work.get("track") or ""), starter_meta, sources)

    if not args.local_only and chosen_lease.get("issue_number"):
        (cache_dir / "checkout_lease.json").write_text(
            json.dumps(
                {
                    "work_id": wid,
                    "issue_number": chosen_lease.get("issue_number"),
                    "issue_url": chosen_lease.get("issue_url"),
                    "renewed": bool(chosen_lease.get("renewed")),
                    "lease_hours": DEFAULT_LEASE_HOURS,
                    "acquired_at_utc": _now_utc_iso(),
                },
                indent=2,
            ) + "\n",
            encoding="utf-8",
            newline="\n",
        )

    profile = scored_by_id.get(wid)
    if profile:
        (cache_dir / "priority_profile.json").write_text(
            json.dumps(profile, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
        )
    lease_note = ""
    if chosen_lease.get("issue_url"):
        verb = "renewed" if chosen_lease.get("renewed") else "6h lease"
        lease_note = f" | Lease ({verb}): {chosen_lease['issue_url']}"
    print(f"CLAIMED {wid} ({work['track']}) | PMCID={work.get('pmcid')} | DOI={work.get('doi')}{lease_note}")
    if profile:
        assoc = profile.get("associations") or {}
        tags_s = ", ".join((assoc.get("association_tags") or [])[:3]) or "none"
        rel_s = ", ".join((assoc.get("related_work_ids") or [])[:4]) or "none"
        print(
            f"Priority: {profile['priority_score']:.1f} "
            f"(impact={profile['impact_score']:.1f}, detect={profile['detection_score']:.1f}, "
            f"assoc={profile['association_score']:.1f}) | tags={tags_s} | related={rel_s}"
        )
    print(f"Cached {len(sources)} canonical source(s) in {cache_dir}")
    if created_files:
        print(f"Scaffolded starter bundle in audits/{wid}/: {', '.join(created_files)}")
    print(
        f"Next steps: python tools/desk.py precheck {wid} | "
        f"python tools/desk.py quote {wid} \"<phrase>\" | "
        f"python tools/desk.py schema | "
        f"python tools/desk.py seal {wid} --model <your-model>"
    )
    return 0


def cmd_checkout(args: argparse.Namespace) -> int:
    """Explicitly check out a specific queued work_id with a 6-hour remote lease."""
    args.work_id = args.pos_work_id
    args.track = ""
    args.exclude_track = ""
    args.affiliation = ""
    args.role = ""
    args.strategy = "priority"
    args.deterministic = False
    args.random = False
    return cmd_next(args)


def cmd_claims(args: argparse.Namespace) -> int:
    """List all currently checked-out works and open audit pull requests."""
    active = _active_checkouts_map()
    rows = sorted(active.values(), key=lambda r: (0 if r["status"] == "pr_open" else 1, int(r.get("number") or 0)))
    if getattr(args, "json", False):
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return 0
    if not rows:
        print("No active checkouts or open audit pull requests right now.")
        return 0
    for r in rows:
        who = f"@{r['claimed_by']}" if r.get("claimed_by") else "community"
        if r["status"] == "pr_open":
            st = f"PR #{r['number']} in review"
        else:
            mins = r.get("minutes_remaining")
            rem = f"{mins // 60}h {mins % 60}m left" if isinstance(mins, int) else "active"
            model_s = f" [{r['model']}]" if r.get("model") else ""
            st = f"#{r['number']} ({rem}){model_s}"
        print(f"{r['work_id']:26s} | {who:22s} | {st:34s} | {r.get('url', '')}")
    print(f"Total active checkouts: {len(rows)} (lease TTL: {DEFAULT_LEASE_HOURS}h)")
    return 0


def cmd_renew(args: argparse.Namespace) -> int:
    """Extend an active 6-hour checkout lease on a paper you already hold."""
    wid = str(args.work_id).strip().lower()
    login = _gh_login()
    active = _active_checkouts_map()
    existing = active.get(wid)
    if not existing:
        print(f"No active remote checkout found for {wid}. Run `python tools/desk.py checkout {wid}` to check it out.")
        return 1
    if existing["status"] == "pr_open":
        print(f"Work {wid} already has an open pull request #{existing['number']} ({existing['url']}); no renewal needed.")
        return 0
    if login and existing.get("claimed_by", "").lower() != login.lower():
        print(format_lease_conflict_message(wid, existing))
        return 1
    now_s = _now_utc_iso()
    res = _gh(
        [
            "issue",
            "comment",
            str(existing["number"]),
            "--repo",
            UPSTREAM_REPO,
            "--body",
            f"Renewed {DEFAULT_LEASE_HOURS}-hour checkout lease at `{now_s}`.",
        ]
    )
    if res.returncode != 0:
        print(f"Failed to renew lease #{existing['number']} for {wid}: {res.stderr.strip()}")
        return 1
    print(f"Renewed {DEFAULT_LEASE_HOURS}-hour checkout lease for {wid} (#{existing['number']}, {existing['url']})")
    return 0


def cmd_custom(args: argparse.Namespace) -> int:
    """Initialize a bring-your-own-paper audit bundle (public OA/rightsholder-licensed or --local-only private)."""
    pmcid = str(args.pmcid or "").strip().upper()
    if pmcid and not pmcid.startswith("PMC"):
        pmcid = f"PMC{pmcid}"
    doi = str(args.doi or "").strip()
    pdf_url = str(args.pdf_url or "").strip()
    xml_url = str(args.xml_url or "").strip()
    file_arg = str(args.file or "").strip()

    if not any([pmcid, doi, pdf_url, xml_url, file_arg]):
        print("Provide at least one of --pmcid, --doi, --pdf-url, --xml-url, or --file.")
        return 1

    if not args.local_only and (pmcid or doi):
        norm_d = normalize_doi(doi) if doi else ""
        done_ids = _completed_ids()
        active_map = _active_checkouts_map()
        login = _gh_login()
        for w in _load_works():
            w_pmc = str(w.get("pmcid") or "").strip().upper()
            w_doi = normalize_doi(str(w.get("doi") or "")) if w.get("doi") else ""
            if (pmcid and w_pmc == pmcid) or (norm_d and w_doi == norm_d):
                cat_wid = w["id"]
                if cat_wid in done_ids:
                    print(f"Paper is already audited as {cat_wid}: {PAGES_BASE_URL}/audits/{cat_wid}/")
                    return 1
                if cat_wid in active_map:
                    existing = active_map[cat_wid]
                    if existing.get("status") == "pr_open" or (
                        not login or existing.get("claimed_by", "").lower() != login.lower()
                    ):
                        print(format_lease_conflict_message(cat_wid, existing))
                        return 1
                break

    tmp_cache = STATE_DIR / "cache" / "_custom_lookup"
    resolved_meta: dict[str, Any] = {}
    if doi and (not args.local_only or not any([pmcid, pdf_url, xml_url, file_arg])):
        resolved = resolve_doi_open_access(doi, tmp_cache)
        doi = resolved.get("doi") or doi
        if not pmcid and not pdf_url and not xml_url and resolved.get("pmcid"):
            pmcid = resolved["pmcid"]
        if not pdf_url and resolved.get("oa_pdf_url"):
            pdf_url = resolved["oa_pdf_url"]
        resolved_meta = resolved.get("work_meta") or {}

    title = str(args.title or resolved_meta.get("title") or "").strip()
    if not title:
        if file_arg:
            title = Path(file_arg).stem.replace("_", " ").replace("-", " ").strip()
        elif pmcid:
            title = pmcid
        elif doi:
            title = doi
        else:
            title = "Custom paper audit"

    if args.work_id:
        wid = str(args.work_id).strip().lower()
        if not re.fullmatch(r"[a-z0-9-]+", wid):
            print(f"Invalid --work-id {wid!r}: use lowercase letters, digits, and hyphens only.")
            return 1
    elif pmcid:
        wid = f"byop-{pmcid.lower()}"
    else:
        seed = doi or pdf_url or xml_url or (str(Path(file_arg).name) + "|" + title)
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:18] or "paper"
        h6 = hashlib.sha1(seed.encode("utf-8")).hexdigest()[:6]
        wid = f"byop-{slug}-{h6}"

    bundle_dir = ROOT / "audits" / wid
    if (bundle_dir / "manifest.json").is_file():
        print(f"Already sealed as {wid}. Use a rebuttal to submit new evidence for a published audit.")
        return 1
    cache_dir = STATE_DIR / "cache" / wid
    cache_dir.mkdir(parents=True, exist_ok=True)
    bundle_dir.mkdir(parents=True, exist_ok=True)

    sources: list[dict[str, Any]] = []
    jats_meta: dict[str, Any] = {}
    local_only = bool(args.local_only)

    if pmcid or xml_url:
        fetch_id = pmcid or wid.upper()
        xml_bytes, _, xml_sha, used_url = fetch_jats_xml(fetch_id, cache_dir, url_override=xml_url)
        jats_meta = extract_jats_editorial_metadata(xml_bytes)
        sources.append(
            {
                "id": f"pmc_{fetch_id.lower()}",
                "kind": "jats_xml",
                "pmcid": fetch_id,
                "url": used_url,
                "sha256": xml_sha,
            }
        )
        for nct in jats_meta.get("nct_ids") or []:
            try:
                nct_data = fetch_clinicaltrials_study(nct, cache_dir)
                nct_raw = (json.dumps(nct_data, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
                sources.append(
                    {
                        "id": f"ctgov_{nct.lower()}",
                        "kind": "clinicaltrials_json",
                        "nct_id": nct,
                        "url": f"https://clinicaltrials.gov/api/v2/studies/{nct}",
                        "sha256": hashlib.sha256(nct_raw).hexdigest(),
                    }
                )
            except Exception:
                pass
        (cache_dir / "jats_editorial_meta.json").write_text(
            json.dumps(jats_meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
        )
    elif pdf_url:
        try:
            # An earlier attempt at this DOI may have cached a different version.
            _, _, pdf_sha, used_url = fetch_oa_pdf(
                pdf_url, cache_dir=cache_dir, source_id=f"pdf_{wid}", force_refresh=True
            )
        except RuntimeError as exc:
            print(f"Could not retrieve the paper. {exc}")
            print("Retry with --pdf-url and a direct public PDF link. Keep the DOI and check the manuscript version.")
            return 1
        sources.append(
            {
                "id": f"pdf_{wid}",
                "kind": "oa_pdf",
                "url": used_url,
                "sha256": pdf_sha,
            }
        )

    if file_arg:
        src_path = Path(file_arg).expanduser().resolve()
        if not src_path.is_file():
            print(f"File not found: {src_path}")
            return 1
        ext = src_path.suffix.lower()
        safe_name = re.sub(r"[^A-Za-z0-9._-]+", "_", src_path.name)
        raw_bytes = src_path.read_bytes()
        fsha = sha256_bytes(raw_bytes)
        if local_only:
            dest_local = cache_dir / safe_name
            shutil.copy2(src_path, dest_local)
            sources.append(
                {
                    "id": "local_source",
                    "kind": "local_private_file",
                    "local_file": safe_name,
                    "file_format": ext.lstrip(".") or "txt",
                    "sha256": fsha,
                }
            )
        else:
            if ext == ".pdf":
                print(
                    "Raw PDF binaries cannot be committed to the public repository. Pass --local-only for a private local PDF audit, "
                    "host the PDF at a public open-access URL (arXiv, bioRxiv, Zenodo, OSF) and pass --pdf-url, or pass an openly licensed text/XML/Markdown/LaTeX file with --rights-license."
                )
                return 1
            if ext not in ALLOWED_BUNDLE_TEXT_EXTS:
                print(f"Unsupported public bundle file extension {ext!r}. Allowed: {sorted(ALLOWED_BUNDLE_TEXT_EXTS)}")
                return 1
            if len(raw_bytes) > MAX_AUTHORIZED_TEXT_BYTES:
                print(f"File exceeds maximum public bundle size of {MAX_AUTHORIZED_TEXT_BYTES} bytes.")
                return 1
            r_lic = str(args.rights_license or "").strip()
            if r_lic.lower() not in ALLOWED_BUNDLE_LICENSES:
                print(
                    f"Public bundle submission of a local file requires --rights-license in {sorted(ALLOWED_BUNDLE_LICENSES)} "
                    "(or pass --local-only for a private local check)."
                )
                return 1
            r_basis = str(args.rights_basis or "author_own_work").strip()
            r_holder = str(args.rights_holder or "contributor").strip()
            src_dir = bundle_dir / "sources"
            src_dir.mkdir(parents=True, exist_ok=True)
            dest_bundle = src_dir / safe_name
            shutil.copy2(src_path, dest_bundle)
            sources.append(
                {
                    "id": "bundle_source",
                    "kind": "authorized_text",
                    "bundle_file": f"sources/{safe_name}",
                    "sha256": fsha,
                    "rights_basis": r_basis,
                    "rights_license": r_lic,
                    "rights_declaration": f"Submitted under {r_lic} ({r_basis}) by {r_holder}",
                }
            )

    if not sources:
        print(
            "Could not resolve an open-access full text (PMCID or OA PDF URL) for that DOI. "
            "Pass --pdf-url with a public open-access PDF, or pass --file with --local-only for a private local audit."
        )
        return 1

    version_links: dict[str, Any] = {}
    if doi and not os.environ.get("ACADEMIC_AUDIT_OFFLINE"):
        try:
            first_surname = ""
            if resolved_meta.get("authors"):
                dn = str((resolved_meta["authors"][0] or {}).get("name") or "").strip()
                first_surname = dn.split()[-1] if dn else ""
            version_links = resolve_work_versions(
                doi=doi,
                pmcid=pmcid,
                title=title,
                first_author_surname=first_surname,
                timeout=6,
            )
            if version_links.get("has_newer_published_version"):
                print(
                    f"WARNING: Target is a preprint with a newer published journal version "
                    f"({version_links.get('published_doi')}). Audit the published DOI or compare both versions via version_diff."
                )
        except Exception:
            version_links = {}

    work_meta = {
        "id": wid,
        "track": str(args.track or "psych-behavior"),
        "stratum": "bring_your_own",
        "title": _plain_title(title),
        "doi": doi,
        "pmcid": pmcid,
        "journal_name": str(args.journal or resolved_meta.get("journal_name") or "Preprint / Author Manuscript"),
        "journal_issn": str(resolved_meta.get("journal_issn") or ""),
        "pub_year": int(args.pub_year) if args.pub_year else resolved_meta.get("pub_year"),
        "subfield": str(resolved_meta.get("subfield") or ""),
        "is_retracted": bool(resolved_meta.get("is_retracted", False)),
        "authors": _normalize_author_list(resolved_meta.get("authors") or []),
        "institutions": _normalize_inst_list(resolved_meta.get("institutions") or []),
        "funders": resolved_meta.get("funders") or [],
        "editors": jats_meta.get("editors") or [],
        "review_timeline": jats_meta.get("review_timeline") or {},
        "version_links": version_links,
        "rights_basis": str(args.rights_basis or ("author_own_work" if file_arg else "open_access")),
        "rights_license": str(args.rights_license or ("private-local-only" if local_only else "open-access")),
        "local_only": local_only,
    }
    (cache_dir / "work_meta.json").write_text(
        json.dumps(work_meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )

    snap = {
        "schema": "academic-audit-snapshot.v1",
        "work_id": wid,
        "stratum": "bring_your_own",
        "local_only": local_only,
        "retrieved_at_utc": _now_utc_iso(),
        "sources": sources,
    }
    (bundle_dir / "source_snapshot.json").write_text(
        json.dumps(snap, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    created_files = _scaffold_starter_bundle(bundle_dir, wid, str(work_meta["track"]), work_meta, sources)

    mode_label = "LOCAL_ONLY (private)" if local_only else "PUBLIC_READY"
    print(f"INITIALIZED {wid} [{mode_label}] ({work_meta['track']}) | sources={len(sources)}")
    if created_files:
        print(f"Scaffolded starter bundle in audits/{wid}/: {', '.join(created_files)}")
    print(f"Next step: python tools/desk.py precheck {wid} (then edit audits/{wid}/proof.json + report.md and run `python tools/desk.py seal {wid} --model <your-model>`)")
    return 0


def cmd_precheck(args: argparse.Namespace) -> int:
    wid = args.work_id
    cache_dir = STATE_DIR / "cache" / wid
    bundle_dir = ROOT / "audits" / wid
    xml_files = sorted(cache_dir.glob("*_fullText.xml")) if cache_dir.is_dir() else []
    pdf_files = sorted(cache_dir.glob("*.pdf")) if cache_dir.is_dir() else []
    bundle_sources = sorted((bundle_dir / "sources").glob("*")) if (bundle_dir / "sources").is_dir() else []
    local_text_files = [
        p
        for p in (sorted(cache_dir.glob("*")) if cache_dir.is_dir() else [])
        if p.is_file()
        and p.suffix.lower() in ALLOWED_BUNDLE_TEXT_EXTS
        and p.name not in ("work_meta.json", "jats_editorial_meta.json", "precheck_leads.json")
        and not p.name.endswith("_fullText.xml")
    ]
    if not xml_files and not pdf_files and not bundle_sources and not local_text_files:
        work = _work_by_id(wid)
        if work.get("pmcid"):
            _, xml_path, _, _ = fetch_jats_xml(work["pmcid"], cache_dir)
            xml_files = [xml_path]
        elif work.get("oa_pdf_url"):
            mirrors = [work["original_pdf_url"]] if work.get("original_pdf_url") and work["original_pdf_url"] != work["oa_pdf_url"] else []
            _, pdf_path, _, _ = fetch_oa_pdf(work["oa_pdf_url"], cache_dir, source_id=f"pdf_{wid}", mirror_urls=mirrors)
            pdf_files = [pdf_path]
        else:
            print(f"No JATS XML, OA PDF, or authorized text source found for {wid}")
            return 1

    if not xml_files and not pdf_files and (bundle_sources or local_text_files):
        text_file = bundle_sources[0] if bundle_sources else local_text_files[0]
        raw_bytes = text_file.read_bytes()
        if text_file.suffix.lower() == ".xml" and raw_bytes.lstrip().startswith(b"<"):
            root = etree.fromstring(raw_bytes, parser=etree.XMLParser(recover=True))
            full_text = " ".join(" ".join(root.itertext()).replace("\u2212", "-").split())
        else:
            full_text = " ".join(raw_bytes.decode("utf-8", errors="replace").replace("\u2212", "-").split())
        nhst_leads: list[dict[str, Any]] = []
        for m in NHST_T_RE.finditer(full_text):
            df1, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
            nhst_leads.append({"quote": m.group(0), **verify_nhst("t", stat_v, float(p_str), op, df1=df1, p_decimals=max(2, len(p_str) - 1))})
        for m in NHST_F_RE.finditer(full_text):
            df1, df2, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4), m.group(5)
            nhst_leads.append({"quote": m.group(0), **verify_nhst("f", stat_v, float(p_str), op, df1=df1, df2=df2, p_decimals=max(2, len(p_str) - 1))})
        for m in NHST_CHI2_RE.finditer(full_text):
            df1, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
            nhst_leads.append({"quote": m.group(0), **verify_nhst("chi2", stat_v, float(p_str), op, df1=df1, p_decimals=max(2, len(p_str) - 1))})
        work_title_hint = str(_work_by_id(wid).get("title") or "") if wid else ""
        wave2_leads = _scan_wave2_text_leads(full_text, paper_title=work_title_hint)
        leads = {
            "work_id": wid,
            "source_kind": "authorized_text" if bundle_sources else "local_private_file",
            "source_file": text_file.name,
            "word_count": len(re.findall(r"[A-Za-z0-9']+", full_text)),
            "nhst_candidates_scanned": len(nhst_leads),
            "nhst_flagged": [x for x in nhst_leads if x["verdict_code"] != "REPRODUCED_CLEAN"],
            "nhst_clean_sample": [x for x in nhst_leads if x["verdict_code"] == "REPRODUCED_CLEAN"][:10],
            "wave2_leads": wave2_leads,
        }
        cache_dir.mkdir(parents=True, exist_ok=True)
        out_path = cache_dir / "precheck_leads.json"
        out_path.write_text(json.dumps(leads, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(
            f"Precheck {wid} ({leads['source_kind']}): words={leads['word_count']}, "
            f"nhst_scanned={len(nhst_leads)}, nhst_flagged={len(leads['nhst_flagged'])}"
        )
        print(f"Saved leads to {out_path}")
        return 0

    if not xml_files and pdf_files:
        pdf_bytes = pdf_files[0].read_bytes()
        pages = extract_pdf_pages_text(pdf_bytes)
        full_text = " ".join(pages)
        words = re.findall(r"[A-Za-z0-9']+", full_text)
        quoted_spans = re.findall(r'"[^"]{25,400}"', full_text)
        candidates: list[dict[str, Any]] = []
        for idx, ptxt in enumerate(pages, start=1):
            sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", ptxt) if len(s.split()) >= 22]
            for s in sents:
                if '"' in s or "U.S.C." in s or "F.2d" in s or "F.3d" in s:
                    continue
                candidates.append({"page": idx, "word_count": len(s.split()), "excerpt": s[:240]})
                if len(candidates) >= 25:
                    break
            if len(candidates) >= 25:
                break
        star_footnote_disclosure_lines: list[dict[str, Any]] = []
        for idx, ptxt in enumerate(pages[:3], start=1):
            for s in re.split(r"(?<=[.!?])\s+", ptxt):
                sc = s.strip()
                if not sc:
                    continue
                if sc.startswith(("*", "\u2020")) or PDF_DISCLOSURE_RE.search(sc):
                    star_footnote_disclosure_lines.append({"page": idx, "excerpt": sc[:300]})
                    if len(star_footnote_disclosure_lines) >= 12:
                        break
            if len(star_footnote_disclosure_lines) >= 12:
                break
        pdf_num_tokens: list[str] = []
        for m_ms in MEAN_SD_PM_RE.finditer(full_text):
            for tok in (m_ms.group(1), m_ms.group(2)):
                if "." in tok and len(tok.split(".", 1)[1]) >= 2:
                    pdf_num_tokens.append(tok)
        pdf_td_leads: list[dict[str, Any]] = []
        if len(pdf_num_tokens) >= 40:
            try:
                td_res = verify_synthetic_data_forensics(mode="terminal_digit_anomaly", values=pdf_num_tokens, min_decimals=2)
                if td_res["verdict_code"] != "REPRODUCED_CLEAN":
                    pdf_td_leads.append(td_res)
            except Exception:
                pass
        pdf_frag_leads = extract_evidential_fragility_leads("\n".join(pages))
        norm_pdf_text = full_text.replace("\u2212", "-")
        pdf_nhst_leads: list[dict[str, Any]] = []
        for m in NHST_T_RE.finditer(norm_pdf_text):
            df1, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
            pdf_nhst_leads.append({"quote": m.group(0), **verify_nhst("t", stat_v, float(p_str), op, df1=df1, p_decimals=max(2, len(p_str) - 1))})
        for m in NHST_F_RE.finditer(norm_pdf_text):
            df1, df2, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4), m.group(5)
            pdf_nhst_leads.append({"quote": m.group(0), **verify_nhst("f", stat_v, float(p_str), op, df1=df1, df2=df2, p_decimals=max(2, len(p_str) - 1))})
        for m in NHST_CHI2_RE.finditer(norm_pdf_text):
            df1, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
            pdf_nhst_leads.append({"quote": m.group(0), **verify_nhst("chi2", stat_v, float(p_str), op, df1=df1, p_decimals=max(2, len(p_str) - 1))})

        bb_cites = extract_bluebook_citations(full_text)
        on_file_mentions = count_on_file_with_author(full_text)
        work_rec = _work_by_id(wid)
        author_surnames = {
            str(a.get("name") or "").split()[-1].lower()
            for a in (work_rec.get("authors") or [])
            if str(a.get("name") or "").strip()
        }
        if work_rec.get("roster_author_name"):
            author_surnames.add(str(work_rec["roster_author_name"]).split()[-1].lower())
        caselaw_spotcheck_leads: list[dict[str, Any]] = []
        checked_case_keys: set[str] = set()
        for cc in bb_cites:
            if len(checked_case_keys) >= 4:
                break
            if cc.get("kind") != "case":
                continue
            rslug = str(cc.get("reporter_slug") or "")
            if rslug not in {"us", "f2d", "f3d", "f-supp"}:
                continue
            ckey = str(cc.get("canonical_key") or "")
            if not ckey or ckey in checked_case_keys:
                continue
            checked_case_keys.add(ckey)
            cite_str = f"{cc['volume']} {cc['reporter']} {cc['first_page']}"
            try:
                raw_case, _, _ = fetch_canonical_caselaw_snapshot(cite_str, cache_dir=cache_dir)
                cobj = json.loads(raw_case.decode("utf-8"))
                first_p = int(str(cobj.get("first_page") or "0")) if str(cobj.get("first_page") or "").isdigit() else 0
                last_p = int(str(cobj.get("last_page") or "0")) if str(cobj.get("last_page") or "").isdigit() else 0
                pin_raw = str(cc.get("pin_page") or "").split("-")[0].split("\u2013")[0].strip()
                pin_oob = False
                if pin_raw.isdigit() and first_p > 0 and last_p >= first_p:
                    pin_int = int(pin_raw)
                    if pin_int < first_p or pin_int > last_p:
                        pin_oob = True
                att_blob = " ".join(cobj.get("attorneys") or []).lower()
                matched_surnames = sorted(s for s in author_surnames if len(s) >= 4 and re.search(rf"\b{re.escape(s)}\b", att_blob))
                if pin_oob or matched_surnames:
                    caselaw_spotcheck_leads.append(
                        {
                            "citation": cite_str,
                            "case_name": cobj.get("name_abbreviation") or cobj.get("name") or "",
                            "canonical_page_range": [first_p, last_p],
                            "claimed_pin_page": pin_raw or None,
                            "pin_out_of_bounds": pin_oob,
                            "author_surname_in_attorneys": matched_surnames,
                        }
                    )
            except Exception:
                continue

        linked_code_repos = extract_linked_github_repos(full_text)
        wave2_leads = _scan_wave2_text_leads(full_text, paper_title=str(work_rec.get("title") or ""))
        leads = {
            "work_id": wid,
            "source_kind": "oa_pdf",
            "pdf_file": pdf_files[0].name,
            "page_count": len(pages),
            "word_count": len(words),
            "quoted_spans_detected": len(quoted_spans),
            "star_footnote_disclosure_lines": star_footnote_disclosure_lines,
            "unquoted_analytical_candidates": candidates,
            "nhst_candidates_scanned": len(pdf_nhst_leads),
            "nhst_flagged": [x for x in pdf_nhst_leads if x["verdict_code"] != "REPRODUCED_CLEAN"],
            "bluebook_citations_count": len(bb_cites),
            "bluebook_citations_sample": bb_cites[:25],
            "on_file_with_author_mentions": on_file_mentions,
            "on_file_with_author_note": "Scope availability metadata only; never a standalone defect.",
            "caselaw_spotcheck_leads": caselaw_spotcheck_leads,
            "linked_code_repos": linked_code_repos,
            "fabrication_leads": {
                "summary_decimal_tokens_count": len(pdf_num_tokens),
                "terminal_digit_leads": pdf_td_leads,
                "total_flagged": len(pdf_td_leads),
            },
            "fragility_leads": pdf_frag_leads,
            "wave2_leads": wave2_leads,
        }
        out_path = cache_dir / "precheck_leads.json"
        out_path.write_text(json.dumps(leads, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(
            f"Precheck {wid} (oa_pdf): pages={len(pages)}, words={len(words)}, "
            f"quoted_spans={len(quoted_spans)}, disclosure_lines={len(star_footnote_disclosure_lines)}, "
            f"unquoted_candidates={len(candidates)}, bluebook_cites={len(bb_cites)}, "
            f"nhst_flagged={len(leads['nhst_flagged'])}, caselaw_leads={len(caselaw_spotcheck_leads)}, "
            f"github_repos={len(linked_code_repos)}"
        )
        print(f"Saved leads to {out_path}")
        return 0

    raw = xml_files[0].read_bytes()
    jats_meta = extract_jats_editorial_metadata(raw)
    root = etree.fromstring(raw, parser=etree.XMLParser(recover=True))
    full_text = " ".join(" ".join(root.itertext()).replace("\u2212", "-").split())

    nhst_leads: list[dict[str, Any]] = []
    for m in NHST_T_RE.finditer(full_text):
        df1, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
        res = verify_nhst("t", stat_v, float(p_str), op, df1=df1, p_decimals=max(2, len(p_str) - 1))
        nhst_leads.append({"quote": m.group(0), **res})
    for m in NHST_F_RE.finditer(full_text):
        df1, df2, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4), m.group(5)
        res = verify_nhst("f", stat_v, float(p_str), op, df1=df1, df2=df2, p_decimals=max(2, len(p_str) - 1))
        nhst_leads.append({"quote": m.group(0), **res})
    for m in NHST_CHI2_RE.finditer(full_text):
        df1, stat_v, op, p_str = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
        res = verify_nhst("chi2", stat_v, float(p_str), op, df1=df1, p_decimals=max(2, len(p_str) - 1))
        nhst_leads.append({"quote": m.group(0), **res})

    low_text = full_text.lower()
    spinbot_tells_found = [phrase for phrase in SPINBOT_TELLS if phrase in low_text]
    funding_groups = [
        " ".join(" ".join(fg.itertext()).split())
        for fg in root.xpath(".//funding-group")
        if "".join(fg.itertext()).strip()
    ]
    coi_snippets = [
        s.strip()[:300]
        for s in re.split(r"(?<=[.!?])\s+", full_text)
        if COI_SNIPPET_RE.search(s)
    ][:5]

    fab_leads = extract_jats_table_forensic_leads(raw)
    frag_leads = extract_evidential_fragility_leads(raw)
    try:
        seeded_rng_leads = scan_jats_and_supplements_for_seeded_rng(raw)
    except Exception:
        seeded_rng_leads = {"sequences_scanned": 0, "simulation_context_detected": False, "total_flagged": 0, "hits": []}

    # Adversarial concealment local precheck leads (correlation-matrix PSD, table skeletons, refs, NCT timelines)
    corr_mats = extract_jats_correlation_matrices(raw)
    corr_flagged: list[dict[str, Any]] = []
    for cm in corr_mats:
        try:
            psd_res = verify_correlation_matrix_psd(cm["corr_matrix"], decimals=cm["decimals"], labels=cm["variables"])
            if psd_res["verdict_code"] != "REPRODUCED_CLEAN":
                corr_flagged.append({"table_id": cm["table_id"], "label": cm["label"], **psd_res})
        except Exception:
            continue
    ref_dois = extract_jats_reference_dois(raw)
    table_skels = extract_jats_table_skeletons(raw)
    retro_reg_flags: list[dict[str, Any]] = []
    for nct_id in (jats_meta.get("nct_ids") or [])[:3]:
        try:
            ct_json = fetch_clinicaltrials_study(nct_id, cache_dir)
            tl = analyze_registry_timeline(ct_json, paper_received_date=str(jats_meta.get("received_date") or ""))
            if tl.get("retrospective_registration_gt90d") or tl.get("post_completion_update_gt30d"):
                retro_reg_flags.append({"nct_id": nct_id, **tl})
        except Exception:
            continue
    supp_count = 0
    fig_blob_count = 0
    s3_figure_scan: dict[str, Any] = {}
    work_track = ""
    try:
        work_track = str(_work_by_id(wid).get("track") or "").lower()
    except Exception:
        pass
    pmcid_match = re.match(r"^(PMC\d+)_fullText\.xml$", xml_files[0].name, re.IGNORECASE)
    if pmcid_match:
        try:
            mm = fetch_pmc_media_manifest(pmcid_match.group(1), cache_dir)
            supp_count = len(mm.get("supplements") or [])
            fig_blobs = list(mm.get("figures") or [])
            fig_blob_count = len(fig_blobs)
            if fig_blobs and (
                getattr(args, "scan_figures", False)
                or work_track in ("alzheimers-neuro", "preclinical-bio")
            ):
                from forensics.portfolio_and_figures import scan_pmc_figure_set

                fig_dir = cache_dir / "figures"
                fig_dir.mkdir(parents=True, exist_ok=True)
                local_figs: list[Path] = []
                for f_item in fig_blobs[:10]:
                    furl = str(f_item.get("url") or "").strip()
                    fname = re.sub(r"[^A-Za-z0-9._-]+", "_", str(f_item.get("filename") or "fig.jpg"))
                    if not furl:
                        continue
                    fdest = fig_dir / fname
                    try:
                        if not fdest.is_file() or fdest.stat().st_size <= 256:
                            fdest.write_bytes(_http_get(furl, timeout=20, retries=1))
                        if fdest.stat().st_size > 256:
                            local_figs.append(fdest)
                    except Exception:
                        continue
                if local_figs:
                    s3_figure_scan = scan_pmc_figure_set(local_figs, include_plots=True, max_verify_pairs=16)
        except Exception:
            pass
    concealment_leads = {
        "correlation_matrices_scanned": len(corr_mats),
        "correlation_matrices_flagged": corr_flagged,
        "reference_dois_extracted": len(ref_dois),
        "table_skeletons_extracted": len(table_skels),
        "retrospective_registration_flagged": retro_reg_flags,
        "supplement_files_found": supp_count,
        "figure_blobs_found": fig_blob_count,
        "s3_figure_scan": s3_figure_scan,
    }

    target_work: dict[str, Any] = {}
    try:
        target_work = _work_by_id(wid)
    except KeyError:
        target_work = {}
    target_doi = str(target_work.get("doi") or "").strip()
    target_pmid = str(target_work.get("pmid") or "").strip()
    citation_integrity_leads: dict[str, Any] = {"references_checked": 0, "retracted_references": []}
    external_registry_checks: dict[str, Any] = {}
    version_links_pre: dict[str, Any] = {}
    prior_scrutiny_leads: dict[str, Any] = extract_jats_prior_notices(raw.decode("utf-8", errors="replace") if raw else "")
    if not os.environ.get("ACADEMIC_AUDIT_OFFLINE"):
        if ref_dois:
            citation_integrity_leads = screen_reference_retractions(ref_dois, jats_xml_bytes=raw, timeout=8)
        if target_doi:
            cr_upd = fetch_crossref_updated_by(target_doi, timeout=6)
            cr_prior = parse_crossref_updated_by(cr_upd)
            if cr_prior["kinds"]:
                for k in cr_prior["kinds"]:
                    if k not in prior_scrutiny_leads["kinds"]:
                        prior_scrutiny_leads["kinds"].append(k)
                for s in cr_prior["sources"]:
                    if s not in prior_scrutiny_leads["sources"]:
                        prior_scrutiny_leads["sources"].append(s)
                if cr_prior["earliest_date"]:
                    prior_scrutiny_leads["earliest_date"] = cr_prior["earliest_date"]
                if cr_prior["summary"]:
                    prior_scrutiny_leads["summary"] = cr_prior["summary"]
            pp_map, _ = fetch_pubpeer_feedback([target_doi], timeout=6, max_retries=0)
            pp_prior = parse_pubpeer_feedback(pp_map.get(_clean_doi(target_doi)))
            if pp_prior["kinds"]:
                for k in pp_prior["kinds"]:
                    if k not in prior_scrutiny_leads["kinds"]:
                        prior_scrutiny_leads["kinds"].append(k)
                for s in pp_prior["sources"]:
                    if s not in prior_scrutiny_leads["sources"]:
                        prior_scrutiny_leads["sources"].append(s)
                pp_dt = pp_prior.get("earliest_date") or ""
                cur_dt = prior_scrutiny_leads.get("earliest_date") or ""
                if pp_dt and (not cur_dt or pp_dt < cur_dt):
                    prior_scrutiny_leads["earliest_date"] = pp_dt
                pp_sum = pp_prior.get("summary") or ""
                cur_sum = prior_scrutiny_leads.get("summary") or ""
                if pp_sum and pp_sum not in cur_sum:
                    joined = f"{cur_sum}; {pp_sum}" if cur_sum else pp_sum
                    prior_scrutiny_leads["summary"] = joined[:280]
    if bool(target_work.get("is_retracted")) and "retraction" not in prior_scrutiny_leads["kinds"]:
        prior_scrutiny_leads["kinds"].append("retraction")
    if str(target_work.get("stratum") or "") == "nominated" and "nominated_under_suspicion" not in prior_scrutiny_leads["kinds"]:
        prior_scrutiny_leads["kinds"].append("nominated_under_suspicion")
    if prior_scrutiny_leads["kinds"]:
        print(
            f"PRIOR_SCRUTINY_NOTICE ({wid}): kinds={prior_scrutiny_leads['kinds']} "
            f"earliest={prior_scrutiny_leads.get('earliest_date', '')} summary={prior_scrutiny_leads.get('summary', '')}"
        )
    if not os.environ.get("ACADEMIC_AUDIT_OFFLINE"):
        if target_doi or target_pmid or ref_dois:
            external_registry_checks = query_external_check_registries(
                target_doi=target_doi,
                target_pmid=target_pmid,
                ref_dois=ref_dois,
                timeout=6,
            )
        if target_doi:
            first_sn = ""
            if target_work.get("authors"):
                dn = str((target_work["authors"][0] or {}).get("name") or "").strip()
                first_sn = dn.split()[-1] if dn else ""
            version_links_pre = resolve_work_versions(
                doi=target_doi,
                pmcid=str(target_work.get("pmcid") or ""),
                title=str(target_work.get("title") or ""),
                first_author_surname=first_sn,
                timeout=6,
            )
            if version_links_pre.get("has_newer_published_version"):
                print(
                    f"WARNING: {wid} is a preprint with a newer published journal version "
                    f"({version_links_pre.get('published_doi')}). Audit the published DOI or run version_diff."
                )

    linked_code_repos = extract_linked_github_repos(full_text)
    wave2_leads = _scan_wave2_text_leads(
        full_text,
        paper_title=str(target_work.get("title") or ""),
        jats_meta=jats_meta,
    )
    leads = {
        "work_id": wid,
        "editorial_metadata": jats_meta,
        "spinbot_tells_found": spinbot_tells_found,
        "funding_groups": funding_groups,
        "coi_snippets": coi_snippets,
        "nhst_candidates_scanned": len(nhst_leads),
        "nhst_flagged": [x for x in nhst_leads if x["verdict_code"] != "REPRODUCED_CLEAN"],
        "nhst_clean_sample": [x for x in nhst_leads if x["verdict_code"] == "REPRODUCED_CLEAN"][:10],
        "fabrication_leads": fab_leads,
        "fragility_leads": frag_leads,
        "concealment_leads": concealment_leads,
        "citation_integrity_leads": citation_integrity_leads,
        "external_registry_checks": external_registry_checks,
        "version_links": version_links_pre,
        "linked_code_repos": linked_code_repos,
        "wave2_leads": wave2_leads,
        "seeded_rng_leads": seeded_rng_leads,
        "prior_scrutiny_leads": prior_scrutiny_leads,
    }
    out_path = cache_dir / "precheck_leads.json"
    out_path.write_text(json.dumps(leads, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    ext_hits = len(external_registry_checks.get("evidence_guide_target_checks") or [])
    ret_refs = len(citation_integrity_leads.get("retracted_references") or [])
    print(
        f"Precheck {wid}: tables={jats_meta['table_count']}, figures={jats_meta['figure_count']}, "
        f"editors={len(jats_meta['editors'])}, ncts={len(jats_meta['nct_ids'])}, "
        f"spinbot_tells={len(spinbot_tells_found)}, funding_groups={len(funding_groups)}, "
        f"nhst_scanned={len(nhst_leads)}, nhst_flagged={len(leads['nhst_flagged'])}, "
        f"fab_flagged={fab_leads['total_flagged']}, frag_flagged={frag_leads['total_flagged']}, "
        f"corr_non_psd={len(corr_flagged)}, supplements={supp_count}, "
        f"retracted_refs={ret_refs}, external_checks={ext_hits}, s3_figs={fig_blob_count}, "
        f"fig_clones={len(s3_figure_scan.get('confirmed_duplications') or [])}, "
        f"github_repos={len(linked_code_repos)}, "
        f"ratio_ci_flagged={len(wave2_leads['ratio_ci_flagged'])}, "
        f"llm_residue={len(wave2_leads['llm_residue'].get('unquoted_residue_hits') or [])}, "
        f"timeline_flags={len(wave2_leads['review_timeline'].get('anomalies') or [])}, "
        f"rng_hits={int(seeded_rng_leads.get('total_flagged') or 0)}"
    )
    if work_track in ("alzheimers-neuro", "preclinical-bio") or fig_blob_count > 0:
        print(f"Cross-paper lab sweep hint: python tools/desk.py lab-sweep --work-id {wid}")
    print(f"Saved leads to {out_path}")
    return 0


def cmd_lab_sweep(args: argparse.Namespace) -> int:
    """Run a PMC S3 senior-author cross-paper figure and plot reuse sweep."""
    from lab_sweep import run_senior_author_lab_sweep

    rep = run_senior_author_lab_sweep(
        root=ROOT,
        author_name=str(args.author or ""),
        openalex_author_id=str(args.openalex_author or ""),
        orcid=str(args.orcid or ""),
        work_id=str(args.work_id or ""),
        topic_keyword=str(args.topic or ""),
        max_papers=int(args.max_papers),
        max_figures=int(args.max_figures),
        output_dir=Path(args.output_dir) if args.output_dir else None,
        include_intra_paper=bool(args.include_intra_paper),
    )
    if getattr(args, "json", False):
        print(json.dumps(rep, indent=2, ensure_ascii=False))
        return 0
    auth = rep["author"]
    print(
        f"Lab Sweep: {auth['display_name']} ({auth['openalex_id']}) | "
        f"PMC papers={rep['pmc_papers_checked']} (S3 figures in {rep['papers_with_s3_figures']}) | "
        f"figures={rep['figures_downloaded']} | subpanels={rep['subpanels_segmented']} "
        f"(plots={rep['plot_panels_segmented']}) | confirmed={rep['confirmed_matches_count']} "
        f"(cross-paper={rep['cross_paper_matches_count']})"
    )
    for idx, m in enumerate(rep["matches"], start=1):
        print(
            f"  #{idx} [{m['channel']}] {m['paper_a_id']}/{m['img_a']} <-> {m['paper_b_id']}/{m['img_b']} | "
            f"transform={m['verified_transform']} inv={m['is_contrast_inverted']} scale={m['estimated_scale_ratio']}x | "
            f"HP-NCC={m['highpass_ncc']} (ctrl={m['shifted_control_ncc']}) | inliers={m['ransac_inliers']} | "
            f"svg={m['overlay_svg_path']}"
        )
    print(f"Saved full report to {rep['report_path']}")
    return 0


def cmd_citation_exposure(args: argparse.Namespace) -> int:
    """Compute or display 1-hop and 2-hop downstream citation exposure for flagged and retracted works."""
    from citation_exposure import load_or_compute_offline_citation_exposure, refresh_citation_exposure

    if getattr(args, "refresh", False):
        data = refresh_citation_exposure(ROOT)
    else:
        data = load_or_compute_offline_citation_exposure(ROOT)
    if getattr(args, "json", False):
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    summ = data.get("summary") or {}
    print(
        f"Citation Exposure ({data.get('generated_at_utc', '')}): "
        f"marked_seeds={summ.get('marked_seeds', 0)} (PMC={summ.get('marked_pmc_seeds', 0)}) | "
        f"PMC 1-hop={summ.get('pmc_hop1_unique', 0)} | PMC <=2-hop={summ.get('pmc_within_2_hops_unique', 0)} | "
        f"Catalog 1-hop={summ.get('catalog_hop1_count', 0)} ({summ.get('catalog_hop1_pct', 0.0):.2f}%) | "
        f"Catalog <=2-hop={summ.get('catalog_within_2_hops_count', 0)} ({summ.get('catalog_within_2_hops_pct', 0.0):.2f}%)"
    )
    return 0


def cmd_rebuttal(args: argparse.Namespace) -> int:
    wid = args.work_id
    rid = args.id
    reb_dir = ROOT / "audits" / wid / "rebuttals" / rid
    reb_dir.mkdir(parents=True, exist_ok=True)
    rjson = {
        "schema": "academic-audit-rebuttal.v1",
        "work_id": wid,
        "rebuttal_id": rid,
        "rebuttal_type": args.type,
        "claimed_outcome": "ERRATUM_OR_RETRACTION_LOGGED" if args.type in ("erratum_issued", "retraction_logged") else "AUTHOR_CONTEXT_RECORDED_FINDING_STANDS",
        "submitted_by": args.author or "author-or-replicator",
        "submitted_at_utc": _now_utc_iso(),
        "evidence": {},
    }
    (reb_dir / "rebuttal.json").write_text(json.dumps(rjson, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    (reb_dir / "rebuttal.md").write_text(
        f"# Rebuttal {rid} for {wid}\n\nProvide at least 80 words of factual explanation anchored to public raw data, erratum notices, or deterministic counter-proof parameters.\n",
        encoding="utf-8",
        newline="\n",
    )
    print(f"Scaffolded rebuttal at {reb_dir}")
    return 0


def cmd_render(args: argparse.Namespace) -> int:
    out_path = render_audit(ROOT, args.work_id, model_name=args.model)
    print(f"Rendered {out_path}")
    return 0


def cmd_timestamp(args: argparse.Namespace) -> int:
    if args.rebuttal:
        bdir = ROOT / "audits" / args.work_id / "rebuttals" / args.rebuttal
        proof = request_timestamp(bdir, required_files=("rebuttal.md", "rebuttal.json"))
    else:
        bdir = ROOT / "audits" / args.work_id
        proof = request_timestamp(bdir, required_files=("report.md", "proof.json", "source_snapshot.json"))
    print(f"Timestamped {bdir} via {proof['tsa_url']} (payload={proof['payload_sha256'][:16]}...)")
    return 0


def cmd_manifest(args: argparse.Namespace) -> int:
    if args.rebuttal:
        bdir = ROOT / "audits" / args.work_id / "rebuttals" / args.rebuttal
        rdata = json.loads((bdir / "rebuttal.json").read_text(encoding="utf-8"))
        payload_sha, entries = compute_bundle_payload_sha256(bdir)
        files_map = {rel: {"sha256": sha, "bytes": (bdir / rel).stat().st_size} for rel, sha in entries.items()}
        mf = {
            "schema": "academic-audit-rebuttal-manifest.v1",
            "work_id": args.work_id,
            "rebuttal_id": args.rebuttal,
            "rebuttal_type": rdata.get("rebuttal_type"),
            "claimed_outcome": rdata.get("claimed_outcome"),
            "published_at_utc": _now_utc_iso(),
            "payload_sha256": payload_sha,
            "files": files_map,
        }
        (bdir / "manifest.json").write_text(json.dumps(mf, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(f"Wrote rebuttal manifest {bdir / 'manifest.json'}")
        return 0

    bdir = ROOT / "audits" / args.work_id
    proof = json.loads((bdir / "proof.json").read_text(encoding="utf-8"))
    snap_path = bdir / "source_snapshot.json"
    snap = json.loads(snap_path.read_text(encoding="utf-8")) if snap_path.is_file() else {}
    payload_sha, entries = compute_bundle_payload_sha256(bdir)
    files_map = {rel: {"sha256": sha, "bytes": (bdir / rel).stat().st_size} for rel, sha in entries.items()}
    contrib_gh = str(getattr(args, "contributor", "") or os.environ.get("ACADEMIC_AUDIT_CONTRIBUTOR") or "").strip()
    if not contrib_gh:
        contrib_gh = _gh_login()
    contrib_x = _sanitize_x_handle(getattr(args, "x_handle", "") or os.environ.get("ACADEMIC_AUDIT_X", ""))
    work_meta = dict(proof.get("work_meta") or {})
    if work_meta:
        if "authors" in work_meta:
            work_meta["authors"] = _normalize_author_list(work_meta.get("authors"))
        if "institutions" in work_meta:
            work_meta["institutions"] = _normalize_inst_list(work_meta.get("institutions"))
    stratum = str(work_meta.get("stratum") or snap.get("stratum") or "stratified_random")
    existing_mf: dict[str, Any] = {}
    existing_mf_path = bdir / "manifest.json"
    if existing_mf_path.is_file():
        try:
            existing_mf = json.loads(existing_mf_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            existing_mf = {}
    plain_summary = resolve_plain_summary(proof, existing_mf)
    exam_scope = infer_examination_scope(proof, snap)
    impact_info = resolve_headline_impact(proof, existing_mf)
    tier_info = resolve_severity_tier(proof, existing_mf, impact_info=impact_info)
    ps_reg = load_prior_scrutiny_registry(ROOT)
    ps_entry = ps_reg["by_work_id"].get(args.work_id)
    ps_info = resolve_prior_scrutiny(proof, existing_mf, registry_entry=ps_entry, work_meta=work_meta)
    verifier_commit = get_verifier_git_commit(ROOT) or str(existing_mf.get("verifier_git_commit") or "")
    mf = {
        "schema": "academic-audit-manifest.v1",
        "work_id": args.work_id,
        "track": proof.get("track"),
        "stratum": stratum,
        "overall_verdict": proof.get("overall_verdict"),
        "verdict_codes": sorted({str(c.get("claimed_verdict") or "") for c in (proof.get("checks") or []) if c.get("claimed_verdict")}),
        "plain_summary": plain_summary,
        "examination_scope": exam_scope,
        "verifier_git_commit": verifier_commit,
        "contributor_model": args.model or "",
        "contributor_github": contrib_gh,
        "contributor_x": contrib_x,
        "published_at_utc": _now_utc_iso(),
        "payload_sha256": payload_sha,
        "work_meta": work_meta,
        "files": files_map,
    }
    if impact_info["status"]:
        mf["headline_finding_impact"] = impact_info["status"]
        if impact_info["note"]:
            mf["headline_finding_note"] = impact_info["note"]
    if tier_info["tier"]:
        mf["severity_tier"] = tier_info["tier"]
    if ps_info["flagged"]:
        mf["prior_scrutiny"] = {
            "status": ps_info["status"],
            "kinds": ps_info["kinds"],
            "earliest_date": ps_info["earliest_date"],
            "summary": ps_info["summary"],
            "sources": ps_info["sources"],
        }
    if str(proof.get("overall_verdict") or "").strip().upper() == "REPRODUCED_CLEAN":
        rpt_path = bdir / "report.md"
        if rpt_path.is_file():
            rpt_txt = rpt_path.read_text(encoding="utf-8", errors="replace")
            if re.search(
                r"rule for non-findings|discrepancies were observed but not counted|observed but not counted as findings",
                rpt_txt,
                re.IGNORECASE,
            ):
                print(
                    f"WARNING ({args.work_id}): report.md mentions suppressing observed discrepancies while sealing REPRODUCED_CLEAN. "
                    "Under the uniform threshold rule, all kernel-failing discrepancies should be sealed as FINDING_CONFIRMED.",
                    file=sys.stderr,
                )
    (bdir / "manifest.json").write_text(json.dumps(mf, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"Wrote manifest {bdir / 'manifest.json'}")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    if args.rebuttal:
        ok, errors, meta = verify_rebuttal(ROOT, args.work_id, args.rebuttal)
        if ok:
            print(f"ACCEPTED REBUTTAL ({args.work_id}/{args.rebuttal}): {meta.get('outcome')}")
            return 0
        print(f"REJECTED REBUTTAL ({args.work_id}/{args.rebuttal}):")
        for err in errors:
            print(f"  - {err}")
        return 1

    ok, errors, meta = verify_audit(ROOT, args.work_id, live_fetch=args.live_fetch)
    if ok:
        print(f"ACCEPTED ({args.work_id}): {meta.get('verdict')} [{','.join(meta.get('verdict_codes') or [])}]")
        return 0
    print(f"REJECTED ({args.work_id}):")
    for err in errors:
        print(f"  - {err}")
    _print_verification_hints(args.work_id, errors)
    return 1


def _push_repo(remote: str) -> str:
    # Check all push URLs, since a remote can fetch from one repo and push to several.
    urls = _run(["git", "remote", "get-url", "--push", "--all", remote], check=False)
    match = re.fullmatch(r"(?:https://github\.com/|(?:ssh://)?git@github\.com[:/])"
                         r"([\w.-]+/[\w.-]+?)(?:\.git)?/?", urls.stdout.strip(), re.I)
    return match[1].lower() if urls.returncode == 0 and match else ""


def _writable_fork(name: str) -> bool:
    info = _gh(["api", f"repos/{name}"])
    if info.returncode:
        return False
    data = json.loads(info.stdout)
    return (str(data.get("full_name", "")).lower() == name.lower()
            and bool((data.get("permissions") or {}).get("push"))
            and any(str((data.get(key) or {}).get("full_name", "")).lower() == UPSTREAM_REPO.lower()
                    for key in ("parent", "source")))


def _resolve_push_remote_and_head(branch: str, login: str) -> tuple[str, str]:
    if not login:
        raise RuntimeError("Sign in with gh auth login and rerun python tools/desk.py setup before submitting.")
    owner, project = UPSTREAM_REPO.split("/")
    remotes = _run(["git", "remote"]).stdout.splitlines()
    is_owner = login.lower() == owner.lower()
    for remote in remotes:
        target = _push_repo(remote)
        if is_owner and target == UPSTREAM_REPO.lower():
            return remote, branch
        if not is_owner and target.startswith(login.lower() + "/") and _writable_fork(target):
            return remote, f"{login}:{branch}"
    if is_owner:
        raise RuntimeError(f"Configure a Git remote for {UPSTREAM_REPO} and rerun setup.")

    # An explicit repository argument to gh does not guarantee a local remote.
    # Keep origin and all pre-existing remotes intact.
    name = f"{login}/{project}"
    if not _writable_fork(name):
        result = _gh(["repo", "fork", UPSTREAM_REPO, "--clone=false"])
        if result.returncode:
            raise RuntimeError(f"Could not fork {UPSTREAM_REPO}. Check gh auth status or clone your fork and rerun setup.")
        for delay in (0, 1, 2, 4, 8):
            time.sleep(delay)
            if _writable_fork(name):
                break
        else:
            raise RuntimeError(f"Could not verify write access to a fork at {name}. Clone your fork and rerun setup.")
    remote = "fork" if "fork" not in remotes else "academic-audit-fork"
    if remote in remotes:
        raise RuntimeError(f"Add a Git remote for {name} and rerun setup. Existing remotes were left intact.")
    protocol = _gh(["config", "get", "git_protocol", "--host", "github.com"]).stdout.strip()
    prefix = "git@github.com:" if protocol == "ssh" else "https://github.com/"
    added = _run(["git", "remote", "add", remote, f"{prefix}{name}.git"], check=False)
    if added.returncode or _push_repo(remote) != name.lower():
        raise RuntimeError(f"Could not configure a Git remote for {name}. Check git remote -v and rerun setup.")
    return remote, f"{login}:{branch}"


def cmd_submit(args: argparse.Namespace) -> int:
    wid = args.work_id
    snap_path = ROOT / "audits" / wid / "source_snapshot.json"
    if not args.rebuttal and snap_path.is_file():
        snap = json.loads(snap_path.read_text(encoding="utf-8"))
        if snap.get("local_only") is True or any(
            str(s.get("kind") or "").lower() == "local_private_file" for s in (snap.get("sources") or [])
        ):
            print("Refusing public submit: bundle was created with --local-only for private local inspection.")
            return 1

    if not args.rebuttal:
        bdir = ROOT / "audits" / wid
        html_path = ROOT / "docs" / "audits" / wid / "index.html"
        tsr_path = bdir / "timestamp.tsr"
        mf_path = bdir / "manifest.json"
        if (bdir / "proof.json").is_file() and (bdir / "report.md").is_file():
            needs_seal = not (html_path.is_file() and tsr_path.is_file() and mf_path.is_file())
            if not needs_seal:
                try:
                    cur_sha, _ = compute_bundle_payload_sha256(bdir)
                    mf_data = json.loads(mf_path.read_text(encoding="utf-8"))
                    if mf_data.get("payload_sha256") != cur_sha:
                        needs_seal = True
                except Exception:
                    needs_seal = True
            if needs_seal:
                print(f"Auto-sealing unsealed or modified bundle {wid} before verification...")
                seal_rc = cmd_seal(
                    argparse.Namespace(
                        work_id=wid,
                        model=str(getattr(args, "model", "") or ""),
                        contributor=str(getattr(args, "contributor", "") or ""),
                        x_handle=str(getattr(args, "x_handle", "") or ""),
                        rebuttal="",
                        live_fetch=bool(getattr(args, "live_fetch", False)),
                        skip_timestamp=False,
                    )
                )
                if seal_rc != 0:
                    return seal_rc

    rc = cmd_check(args)
    if rc != 0:
        return rc
    branch = f"rebuttal/{wid}-{args.rebuttal}" if args.rebuttal else f"audit/{wid}"
    login = _gh_login()
    owner = UPSTREAM_REPO.split("/")[0]
    is_owner = bool(login) and login.lower() == owner.lower()
    try:
        push_remote, head_arg = _resolve_push_remote_and_head(branch, login)
    except RuntimeError as exc:
        print(str(exc))
        return 1

    tmp_stage = Path(tempfile.mkdtemp(prefix="aca-submit-"))
    try:
        src_audit = ROOT / "audits" / wid
        src_html = ROOT / "docs" / "audits" / wid / "index.html"
        shutil.copytree(src_audit, tmp_stage / "audit_dir")
        if src_html.is_file():
            shutil.copy2(src_html, tmp_stage / "index.html")
        fetch_res = _run(["git", "fetch", UPSTREAM_GIT_URL, "main"], check=False)
        base_ref = "FETCH_HEAD" if fetch_res.returncode == 0 else "main"
        _run(["git", "checkout", "-B", branch, base_ref])
        if src_audit.exists():
            shutil.rmtree(src_audit)
        shutil.copytree(tmp_stage / "audit_dir", src_audit)
        if (tmp_stage / "index.html").is_file():
            src_html.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(tmp_stage / "index.html", src_html)
    finally:
        shutil.rmtree(tmp_stage, ignore_errors=True)

    if args.rebuttal:
        _run(["git", "add", f"audits/{wid}/rebuttals/{args.rebuttal}", f"docs/audits/{wid}/index.html"])
        msg = f"Add rebuttal {args.rebuttal} for {wid}"
        pr_title = f"[REBUTTAL] {wid}/{args.rebuttal}"
        pr_body = f"Verified rebuttal `{args.rebuttal}` for audited work `{wid}`."
    else:
        mf = json.loads((ROOT / "audits" / wid / "manifest.json").read_text(encoding="utf-8"))
        wm = mf.get("work_meta") or {}
        _run(["git", "add", f"audits/{wid}", f"docs/audits/{wid}/index.html"])
        msg = f"Add verified audit {wid}"
        pr_title = f"[AUDIT] {wid}: {(_plain_title(wm.get('title')) or wid)[:72]}"
        pr_body = "\n".join([
            f"Machine-verified computational audit `{wid}` (`{mf.get('track', '')}`).",
            "",
            f"- Verdict: `{mf.get('overall_verdict', '')}` (`{', '.join(mf.get('verdict_codes') or [])}`)",
            f"- DOI / PMCID: `{wm.get('doi', '')}` / `{wm.get('pmcid', '')}`",
            f"- Journal: {wm.get('journal_name', '')}",
            f"- Contributor / Model: `{mf.get('contributor_github') or login or 'community'}` / `{mf.get('contributor_model') or 'agent'}`",
            f"- Bundle Payload SHA-256: `{mf.get('payload_sha256', '')}`",
            "- Licenses: `CC0-1.0` (audit record/diagrams), `Apache-2.0` (verification code)",
        ])

    diff = _run(["git", "diff", "--cached", "--name-only"]).stdout.strip()
    if not diff:
        print(f"Nothing staged for {wid}")
        return 1
    _run(["git", "commit", "-m", msg])
    _run(["git", "push", "-u", push_remote, branch, "--force-with-lease"])

    pr_res = _gh([
        "pr", "create", "--repo", UPSTREAM_REPO,
        "--base", "main", "--head", head_arg,
        "--title", pr_title, "--body", pr_body,
    ])
    if pr_res.returncode != 0:
        view = _gh(["pr", "view", head_arg, "--repo", UPSTREAM_REPO, "--json", "url,number"], check=True)
        pr_info = json.loads(view.stdout)
        pr_url = pr_info["url"]
        pr_num = str(pr_info["number"])
    else:
        pr_url = pr_res.stdout.strip().splitlines()[-1].strip()
        pr_num = pr_url.rstrip("/").rsplit("/", 1)[-1]

    merged = False
    if not getattr(args, "no_wait", False):
        deadline = time.time() + 240
        while time.time() < deadline:
            st = _gh(["pr", "view", pr_num, "--repo", UPSTREAM_REPO, "--json", "state,statusCheckRollup"])
            if st.returncode == 0 and st.stdout.strip():
                pdata = json.loads(st.stdout)
                if pdata.get("state") == "MERGED":
                    merged = True
                    break
                checks = pdata.get("statusCheckRollup") or []
                verify_checks = [c for c in checks if "verify" in str(c.get("name", "")).lower()]
                if verify_checks:
                    concl = [str(c.get("conclusion") or "").upper() for c in verify_checks]
                    if any(c in ("FAILURE", "CANCELLED", "TIMED_OUT") for c in concl):
                        print(f"CI_FAILED for PR #{pr_num}: {concl}")
                        return 1
                    if all(c == "SUCCESS" for c in concl):
                        for _ in range(6):
                            time.sleep(5)
                            st2 = _gh(["pr", "view", pr_num, "--repo", UPSTREAM_REPO, "--json", "state"])
                            if st2.returncode == 0 and json.loads(st2.stdout).get("state") == "MERGED":
                                merged = True
                                break
                        if merged:
                            break
                        if is_owner:
                            mres = _gh(["pr", "merge", pr_num, "--repo", UPSTREAM_REPO, "--squash", "--delete-branch"])
                            if mres.returncode == 0:
                                merged = True
                                break
            time.sleep(8)

    _run(["git", "checkout", "main"])
    fetch_after = _run(["git", "fetch", UPSTREAM_GIT_URL, "main"], check=False)
    if fetch_after.returncode == 0 and not _run(["git", "status", "--porcelain"], check=False).stdout.strip():
        _run(["git", "merge", "--ff-only", "FETCH_HEAD"], check=False)

    if merged:
        time.sleep(6)
        fetch_final = _run(["git", "fetch", UPSTREAM_GIT_URL, "main"], check=False)
        if fetch_final.returncode == 0 and not _run(["git", "status", "--porcelain"], check=False).stdout.strip():
            _run(["git", "merge", "--ff-only", "FETCH_HEAD"], check=False)
        if not args.rebuttal:
            _close_claim_issues(wid, f"Published and merged in {pr_url}.")

    result = {
        "work_id": wid,
        "pr_url": pr_url,
        "merged": merged,
        "pages_url": f"{PAGES_BASE_URL}/audits/{wid}/",
    }
    print(json.dumps(result, indent=2))
    return 0


def _extract_basic_jats_meta(xml_bytes: bytes) -> dict[str, Any]:
    meta: dict[str, Any] = {"title": "", "journal_name": "", "pub_year": None, "doi": ""}
    try:
        parser = etree.XMLParser(recover=True)
        root = etree.fromstring(xml_bytes, parser=parser)
    except Exception:
        return meta
    title_nodes = root.xpath(".//article-meta//title-group/article-title")
    if title_nodes:
        meta["title"] = " ".join(" ".join(title_nodes[0].itertext()).split())[:380]
    j_nodes = root.xpath(".//journal-meta//journal-title")
    if j_nodes:
        meta["journal_name"] = " ".join(" ".join(j_nodes[0].itertext()).split())[:190]
    for node in root.xpath(".//article-meta/article-id[@pub-id-type='doi']"):
        txt = "".join(node.itertext()).strip()
        if txt:
            meta["doi"] = txt
            break
    for node in root.xpath(".//article-meta/pub-date/year"):
        txt = "".join(node.itertext()).strip()
        if txt.isdigit():
            yr = int(txt)
            if 1800 <= yr <= 2100:
                meta["pub_year"] = yr
                break
    return meta


def _split_tokens(values: list[str] | None) -> list[str]:
    out: list[str] = []
    for v in values or []:
        for tok in re.split(r"[\s,;]+", str(v or "").strip()):
            tok = tok.strip()
            if tok and tok not in out:
                out.append(tok)
    return out


def cmd_enqueue(args: argparse.Namespace) -> int:
    """Resolve and append open-access candidate papers to catalog/works.json with stratum='community_added'."""
    tracks_path = ROOT / "catalog" / "tracks.json"
    tracks_data = json.loads(tracks_path.read_text(encoding="utf-8")) if tracks_path.is_file() else {"tracks": []}
    valid_tracks = {str(t.get("id") or "") for t in (tracks_data.get("tracks") or []) if t.get("id")}
    track = str(args.track or "psych-behavior").strip()
    if valid_tracks and track not in valid_tracks:
        print(f"Invalid --track {track!r}. Choose one of: {', '.join(sorted(valid_tracks))}")
        return 1

    pmcids = _split_tokens(args.pmcid)
    dois = _split_tokens(args.doi)
    pdf_url = str(args.pdf_url or "").strip()
    query = str(args.query or "").strip()
    if not any([pmcids, dois, pdf_url, query]):
        print("Provide at least one of --pmcid, --doi, --pdf-url, or --query.")
        return 1

    works_path = ROOT / "catalog" / "works.json"
    old_data = json.loads(works_path.read_text(encoding="utf-8")) if works_path.is_file() else {
        "schema": "academic-audit-works.v1",
        "generated_at_utc": _now_utc_iso(),
        "works": [],
    }
    existing_works = list(old_data.get("works") or [])
    existing_ids = {str(w.get("id") or "") for w in existing_works}
    existing_pmcids = {str(w.get("pmcid") or "").strip().upper() for w in existing_works if w.get("pmcid")}
    existing_dois = {normalize_doi(str(w.get("doi") or "")) for w in existing_works if w.get("doi")}
    done_ids = _completed_ids()

    prefix = "lawr" if track == "law-reviews" else track.split("-")[0][:4]
    cache_dir = STATE_DIR / "cache" / "_enqueue"
    cache_dir.mkdir(parents=True, exist_ok=True)
    added: list[dict[str, Any]] = []
    limit = min(max(1, int(args.limit or 5)), 15)

    def _register_entry(entry: dict[str, Any]) -> bool:
        wid = str(entry.get("id") or "")
        pmc = str(entry.get("pmcid") or "").strip().upper()
        ndoi = normalize_doi(str(entry.get("doi") or ""))
        if wid in existing_ids or wid in done_ids:
            print(f"SKIP duplicate id: {wid}")
            return False
        if pmc and pmc in existing_pmcids:
            print(f"SKIP duplicate pmcid: {pmc}")
            return False
        if ndoi and ndoi in existing_dois:
            print(f"SKIP duplicate doi: {ndoi}")
            return False
        existing_ids.add(wid)
        if pmc:
            existing_pmcids.add(pmc)
        if ndoi:
            existing_dois.add(ndoi)
        added.append(entry)
        return True

    def _build_from_pmcid(raw_pmc: str, fallback_meta: dict[str, Any] | None = None) -> dict[str, Any] | None:
        pmc = raw_pmc.strip().upper()
        if not pmc.startswith("PMC"):
            pmc = f"PMC{pmc}"
        if pmc in existing_pmcids:
            print(f"SKIP already in catalog: {pmc}")
            return None
        try:
            xml_bytes, _, _, _ = fetch_jats_xml(pmc, cache_dir)
        except Exception as exc:
            print(f"SKIP {pmc}: failed to fetch canonical JATS XML ({exc})")
            return None
        jmeta = _extract_basic_jats_meta(xml_bytes)
        fb = fallback_meta or {}
        doi_val = str(fb.get("doi") or jmeta.get("doi") or "").strip()
        oa_meta: dict[str, Any] = {}
        if doi_val and not fb.get("authors"):
            try:
                oa_meta = resolve_doi_open_access(doi_val, cache_dir).get("work_meta") or {}
            except Exception:
                oa_meta = {}
        title_val = str(args.title or fb.get("title") or oa_meta.get("title") or jmeta.get("title") or pmc).strip()[:380]
        journal_val = str(args.journal or fb.get("journal_name") or oa_meta.get("journal_name") or jmeta.get("journal_name") or "").strip()[:190]
        pub_year = int(args.pub_year) if args.pub_year else (fb.get("pub_year") or oa_meta.get("pub_year") or jmeta.get("pub_year"))
        entry: dict[str, Any] = {
            "id": f"{prefix}-{pmc.lower()}",
            "track": track,
            "stratum": "community_added",
            "score": 85,
            "pmcid": pmc,
            "doi": doi_val,
            "openalex_id": str(fb.get("openalex_id") or oa_meta.get("openalex_id") or ""),
            "title": title_val,
            "pub_year": pub_year,
            "journal_name": journal_val,
            "journal_issn": str(fb.get("journal_issn") or oa_meta.get("journal_issn") or ""),
            "subfield": str(fb.get("subfield") or oa_meta.get("subfield") or ""),
            "is_retracted": bool(fb.get("is_retracted") or oa_meta.get("is_retracted", False)),
            "authors": fb.get("authors") or oa_meta.get("authors") or [],
            "institutions": fb.get("institutions") or oa_meta.get("institutions") or [],
            "funders": fb.get("funders") or oa_meta.get("funders") or [],
        }
        return entry

    for raw_pmc in pmcids:
        entry = _build_from_pmcid(raw_pmc)
        if entry:
            _register_entry(entry)

    for raw_doi in dois:
        resolved = resolve_doi_open_access(raw_doi, cache_dir)
        wmeta = resolved.get("work_meta") or {}
        if resolved.get("pmcid"):
            entry = _build_from_pmcid(str(resolved["pmcid"]), fallback_meta=wmeta)
            if entry:
                _register_entry(entry)
            continue
        cand_pdf = str(resolved.get("oa_pdf_url") or "").strip()
        if cand_pdf and is_public_https_url(cand_pdf):
            title_val = str(args.title or wmeta.get("title") or raw_doi).strip()[:380]
            slug = re.sub(r"[^a-z0-9]+", "-", title_val.lower()).strip("-")[:18] or "paper"
            h6 = hashlib.sha1(f"{raw_doi}|{cand_pdf}".encode("utf-8")).hexdigest()[:6]
            wid = f"{prefix}-{slug}-{h6}"
            try:
                pdf_bytes, _, pdf_sha, used_url = fetch_oa_pdf(cand_pdf, cache_dir=cache_dir, source_id=f"pdf_{wid}")
                pages = extract_pdf_pages_text(pdf_bytes)
                if not pages or not any(p.strip() for p in pages):
                    raise RuntimeError("PDF contained zero extractable text pages")
            except Exception as exc:
                print(f"SKIP DOI {raw_doi}: open-access PDF verification failed ({exc})")
                continue
            entry = {
                "id": wid,
                "track": track,
                "stratum": "community_added",
                "score": 85,
                "pmcid": "",
                "doi": str(resolved.get("doi") or raw_doi),
                "openalex_id": str(wmeta.get("openalex_id") or ""),
                "title": title_val,
                "pub_year": int(args.pub_year) if args.pub_year else wmeta.get("pub_year"),
                "journal_name": str(args.journal or wmeta.get("journal_name") or "").strip()[:190],
                "journal_issn": str(wmeta.get("journal_issn") or ""),
                "subfield": str(wmeta.get("subfield") or ""),
                "is_retracted": bool(wmeta.get("is_retracted", False)),
                "oa_pdf_url": used_url,
                "oa_pdf_sha256": pdf_sha,
                "authors": wmeta.get("authors") or [],
                "institutions": wmeta.get("institutions") or [],
                "funders": wmeta.get("funders") or [],
            }
            _register_entry(entry)
        else:
            print(f"SKIP DOI {raw_doi}: no public Europe PMC PMCID or HTTPS open-access PDF found.")

    if pdf_url:
        if not is_public_https_url(pdf_url):
            print(f"Invalid --pdf-url {pdf_url!r}: must be a public https:// URL.")
            return 1
        title_seed = str(args.title or Path(urllib.parse.urlparse(pdf_url).path).stem or "paper").strip()
        slug = re.sub(r"[^a-z0-9]+", "-", title_seed.lower()).strip("-")[:18] or "paper"
        h6 = hashlib.sha1(pdf_url.encode("utf-8")).hexdigest()[:6]
        wid = f"{prefix}-{slug}-{h6}"
        try:
            pdf_bytes, _, pdf_sha, used_url = fetch_oa_pdf(pdf_url, cache_dir=cache_dir, source_id=f"pdf_{wid}")
            pages = extract_pdf_pages_text(pdf_bytes)
            if not pages or not any(p.strip() for p in pages):
                print("PDF contained zero extractable text pages.")
                return 1
        except Exception as exc:
            print(f"Failed to fetch --pdf-url: {exc}")
            return 1
        title_val = str(args.title or (pages[0].strip()[:120] if pages and pages[0].strip() else title_seed)).strip()[:380]
        entry = {
            "id": wid,
            "track": track,
            "stratum": "community_added",
            "score": 85,
            "pmcid": "",
            "doi": "",
            "title": title_val,
            "pub_year": int(args.pub_year) if args.pub_year else None,
            "journal_name": str(args.journal or "").strip()[:190],
            "oa_pdf_url": used_url,
            "oa_pdf_sha256": pdf_sha,
            "authors": [],
            "institutions": [],
            "funders": [],
        }
        _register_entry(entry)

    if query:
        q_params = urllib.parse.urlencode(
            {
                "query": f"OPEN_ACCESS:y AND IN_EPMC:y AND ({query})",
                "format": "json",
                "resultType": "lite",
                "pageSize": "30",
                "sort": "CITED desc",
            }
        )
        epmc_url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{q_params}"
        raw_epmc = _http_get(epmc_url, timeout=25, retries=1)
        results = (json.loads(raw_epmc.decode("utf-8")).get("resultList") or {}).get("result") or []
        q_added = 0
        for rec in results:
            if q_added >= limit:
                break
            cand_pmc = str(rec.get("pmcid") or "").strip().upper()
            if not cand_pmc or cand_pmc in existing_pmcids:
                continue
            py = int(rec["pubYear"]) if str(rec.get("pubYear") or "").isdigit() else None
            if track == "law-reviews" and (py is None or not (1850 <= py <= 2015)):
                continue
            fb = {
                "doi": str(rec.get("doi") or "").strip(),
                "title": " ".join(str(rec.get("title") or "").split()),
                "journal_name": str(rec.get("journalTitle") or "").strip(),
                "pub_year": py,
            }
            entry = _build_from_pmcid(cand_pmc, fallback_meta=fb)
            if entry and _register_entry(entry):
                q_added += 1

    if not added:
        print("No new open-access works were added to catalog/works.json.")
        return 1

    updated_data = {
        "schema": "academic-audit-works.v1",
        "generated_at_utc": _now_utc_iso(),
        "works": existing_works + added,
    }
    ok, errs, _ = verify_queue_additions(ROOT, old_data, updated_data, live_fetch=False)
    if not ok:
        print("Queue validation failed:")
        for e in errs:
            print(f"  - {e}")
        return 1

    works_path.write_text(serialize_works_json(updated_data), encoding="utf-8", newline="\n")
    print(f"ENQUEUED {len(added)} work(s) into catalog/works.json:")
    for w in added:
        print(f"  - {w['id']} ({w['track']}) | PMCID={w.get('pmcid') or '-'} | {str(w.get('title') or '')[:90]}")
    print("Next: run `python tools/desk.py submit-queue` to open a verified pull request adding these papers to the repo.")
    return 0


def cmd_submit_queue(args: argparse.Namespace) -> int:
    """Submit newly added community_added entries in catalog/works.json as a verified [QUEUE] PR."""
    works_path = ROOT / "catalog" / "works.json"
    if not works_path.is_file():
        print("catalog/works.json not found.")
        return 1
    cur_data = json.loads(works_path.read_text(encoding="utf-8"))
    cur_works = list(cur_data.get("works") or [])

    fetch_res = _run(["git", "fetch", UPSTREAM_GIT_URL, "main"], check=False)
    base_ref = "FETCH_HEAD" if fetch_res.returncode == 0 else "HEAD"
    base_raw = _run(["git", "show", f"{base_ref}:catalog/works.json"]).stdout
    base_data = json.loads(base_raw)
    base_works = list(base_data.get("works") or [])
    base_ids = {str(w.get("id") or "") for w in base_works}

    added = [w for w in cur_works if str(w.get("id") or "") not in base_ids]
    if not added:
        print("No new community_added works in catalog/works.json to submit. Run 'python tools/desk.py enqueue ...' first.")
        return 1

    merged_data = {
        "schema": "academic-audit-works.v1",
        "generated_at_utc": _now_utc_iso(),
        "works": base_works + added,
    }
    ok, errs, _ = verify_queue_additions(ROOT, base_data, merged_data, live_fetch=True)
    if not ok:
        print("REJECTED QUEUE ADDITION (local live verification):")
        for err in errs:
            print(f"  - {err}")
        return 1

    first_id = re.sub(r"[^a-z0-9-]+", "-", str(added[0].get("id") or "paper").lower()).strip("-")[:32]
    branch = f"queue/add-{first_id}-{len(added)}"
    login = _gh_login()
    owner = UPSTREAM_REPO.split("/")[0]
    is_owner = bool(login) and login.lower() == owner.lower()
    try:
        push_remote, head_arg = _resolve_push_remote_and_head(branch, login)
    except RuntimeError as exc:
        print(str(exc))
        return 1

    _run(["git", "checkout", "-B", branch, base_ref])
    works_path.write_text(serialize_works_json(merged_data), encoding="utf-8", newline="\n")
    _run(["git", "add", "catalog/works.json"])
    diff = _run(["git", "diff", "--cached", "--name-only"]).stdout.strip()
    if not diff:
        print("Nothing staged for catalog/works.json.")
        return 1

    msg = f"Add {len(added)} open-access paper(s) to queue"
    _run(["git", "commit", "-m", msg])
    _run(["git", "push", "-u", push_remote, branch, "--force-with-lease"])

    pr_title = f"[QUEUE] Add {len(added)} open-access paper(s) to queue"
    body_lines = [
        f"Adds {len(added)} verified open-access candidate paper(s) (`stratum: community_added`) to `catalog/works.json`.",
        "",
    ]
    for w in added:
        body_lines.append(
            f"- `{w['id']}` (`{w.get('track', '')}`): {str(w.get('title') or '')[:120]} "
            f"(PMCID: `{w.get('pmcid') or '-'}`, DOI: `{w.get('doi') or '-'}`)"
        )
    pr_res = _gh([
        "pr", "create", "--repo", UPSTREAM_REPO,
        "--base", "main", "--head", head_arg,
        "--title", pr_title, "--body", "\n".join(body_lines),
    ])
    if pr_res.returncode != 0:
        view = _gh(["pr", "view", head_arg, "--repo", UPSTREAM_REPO, "--json", "url,number"], check=True)
        pr_info = json.loads(view.stdout)
        pr_url = pr_info["url"]
        pr_num = str(pr_info["number"])
    else:
        pr_url = pr_res.stdout.strip().splitlines()[-1].strip()
        pr_num = pr_url.rstrip("/").rsplit("/", 1)[-1]

    merged = False
    if not getattr(args, "no_wait", False):
        deadline = time.time() + 240
        while time.time() < deadline:
            st = _gh(["pr", "view", pr_num, "--repo", UPSTREAM_REPO, "--json", "state,statusCheckRollup"])
            if st.returncode == 0 and st.stdout.strip():
                pdata = json.loads(st.stdout)
                if pdata.get("state") == "MERGED":
                    merged = True
                    break
                checks = pdata.get("statusCheckRollup") or []
                verify_checks = [c for c in checks if "verify" in str(c.get("name", "")).lower()]
                if verify_checks:
                    concl = [str(c.get("conclusion") or "").upper() for c in verify_checks]
                    if any(c in ("FAILURE", "CANCELLED", "TIMED_OUT") for c in concl):
                        print(f"CI_FAILED for PR #{pr_num}: {concl}")
                        return 1
                    if all(c == "SUCCESS" for c in concl):
                        for _ in range(6):
                            time.sleep(5)
                            st2 = _gh(["pr", "view", pr_num, "--repo", UPSTREAM_REPO, "--json", "state"])
                            if st2.returncode == 0 and json.loads(st2.stdout).get("state") == "MERGED":
                                merged = True
                                break
                        if merged:
                            break
                        if is_owner:
                            mres = _gh(["pr", "merge", pr_num, "--repo", UPSTREAM_REPO, "--squash", "--delete-branch"])
                            if mres.returncode == 0:
                                merged = True
                                break
            time.sleep(8)

    _run(["git", "checkout", "main"])
    fetch_after = _run(["git", "fetch", UPSTREAM_GIT_URL, "main"], check=False)
    if fetch_after.returncode == 0 and not _run(["git", "status", "--porcelain"], check=False).stdout.strip():
        _run(["git", "merge", "--ff-only", "FETCH_HEAD"], check=False)

    print(json.dumps({"added_ids": [w["id"] for w in added], "pr_url": pr_url, "merged": merged}, indent=2))
    return 0


def cmd_econ_feed(args: argparse.Namespace) -> int:
    """Discover top economics/economic-history open-access & replication-linked works and optionally sync external retractions."""
    limit = max(1, min(100, int(args.limit or 25)))
    mailto = "academic-audit@users.noreply.github.com"
    offline_path = Path(args.offline_json) if getattr(args, "offline_json", "") else None

    discovered: list[dict[str, Any]] = []
    errors: list[str] = []

    if offline_path and offline_path.is_file():
        payload = json.loads(offline_path.read_text(encoding="utf-8"))
        discovered = list(payload.get("results") or payload.get("works") or [])
    else:
        # Query OpenAlex for open-access applied economics / economic history works with replication links
        tracks_data = json.loads((ROOT / "catalog" / "tracks.json").read_text(encoding="utf-8"))
        econ_track = next((t for t in (tracks_data.get("tracks") or []) if t.get("id") == "applied-econ"), {})
        venues = list(econ_track.get("openalex_venues") or [
            "American Economic Review",
            "Journal of Political Economy",
            "Quarterly Journal of Economics",
            "Econometrica",
            "Review of Economic Studies",
            "Journal of Economic History",
        ])
        for venue in venues[:6]:
            if len(discovered) >= limit:
                break
            qs = urllib.parse.urlencode(
                {
                    "search": f'"{venue}" (openicpsr OR dataverse OR replication OR "difference-in-differences" OR "event study")',
                    "filter": "is_oa:true,type:article",
                    "sort": "cited_by_count:desc",
                    "per-page": str(min(10, limit)),
                    "select": "id,doi,title,publication_year,cited_by_count,is_retracted,authorships,primary_location,open_access",
                    "mailto": mailto,
                }
            )
            try:
                raw = _http_get(f"https://api.openalex.org/works?{qs}", timeout=20, retries=1)
                res = json.loads(raw.decode("utf-8")).get("results") or []
                for item in res:
                    if isinstance(item, dict):
                        discovered.append(item)
            except Exception as exc:
                errors.append(f"venue={venue}: {exc}")

    retraction_sync: dict[str, Any] = {"synced": False, "added": 0, "total_records": 0}
    if getattr(args, "sync_retractions", False):
        ext_path = ROOT / "catalog" / "external_retractions.json"
        existing_data = (
            json.loads(ext_path.read_text(encoding="utf-8"))
            if ext_path.is_file()
            else {"schema": "academic-audit-external-retractions.v1", "updated_at_utc": _now_utc_iso(), "records": []}
        )
        existing_records = list(existing_data.get("records") or [])
        seen_dois = {str(r.get("doi") or "").strip().lower() for r in existing_records if r.get("doi")}
        ret_candidates: list[dict[str, Any]] = []
        if offline_path and offline_path.is_file():
            ret_candidates = [r for r in discovered if bool(r.get("is_retracted"))]
        else:
            qs_ret = urllib.parse.urlencode(
                {
                    "filter": "is_retracted:true,publication_year:>2015",
                    "sort": "cited_by_count:desc",
                    "per-page": str(min(50, limit)),
                    "select": "id,doi,title,publication_year,is_retracted,authorships",
                    "mailto": mailto,
                }
            )
            try:
                raw_ret = _http_get(f"https://api.openalex.org/works?{qs_ret}", timeout=20, retries=1)
                ret_candidates = list(json.loads(raw_ret.decode("utf-8")).get("results") or [])
            except Exception as exc:
                errors.append(f"sync_retractions: {exc}")

        added_n = 0
        for rec in ret_candidates:
            doi = str(rec.get("doi") or "").removeprefix("https://doi.org/").removeprefix("http://doi.org/").strip().lower()
            if not doi or doi in seen_dois:
                continue
            authors: list[dict[str, str]] = []
            for a in rec.get("authorships") or []:
                au = (a or {}).get("author") or {}
                nm = str(au.get("display_name") or "").strip()
                oc = str(au.get("orcid") or "").removeprefix("https://orcid.org/").strip()
                if nm or oc:
                    authors.append({"name": nm, "orcid": oc})
            existing_records.append(
                {
                    "doi": doi,
                    "title": str(rec.get("title") or "").strip()[:240],
                    "authors": authors,
                    "source": "openalex_is_retracted",
                    "pub_year": rec.get("publication_year"),
                }
            )
            seen_dois.add(doi)
            added_n += 1

        existing_data["updated_at_utc"] = _now_utc_iso()
        existing_data["records"] = existing_records
        ext_path.write_text(json.dumps(existing_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        retraction_sync = {"synced": True, "added": added_n, "total_records": len(existing_records)}

    out = {
        "discovered_count": len(discovered[:limit]),
        "works": [
            {
                "doi": str(w.get("doi") or "").removeprefix("https://doi.org/"),
                "title": str(w.get("title") or "")[:140],
                "pub_year": w.get("publication_year"),
                "cited_by_count": w.get("cited_by_count"),
                "is_retracted": bool(w.get("is_retracted")),
            }
            for w in discovered[:limit]
        ],
        "retraction_sync": retraction_sync,
        "errors": errors,
    }
    if getattr(args, "json", False):
        print(json.dumps(out, indent=2, ensure_ascii=False))
    else:
        print(f"Economics feed: discovered {out['discovered_count']} work(s); retraction_sync={retraction_sync}")
        for w in out["works"][:10]:
            print(f"  - [{w.get('pub_year')}] {w.get('doi') or '-'} | cites={w.get('cited_by_count')} | {w.get('title')}")
        for err in errors:
            print(f"  WARN: {err}")
    return 0


def cmd_author_data_sweep(args: argparse.Namespace) -> int:
    """Sweep an author's local replication packages (.dta/.csv/.xlsx) and archival PDFs/images for cross-paper reuse and anomalies."""
    from forensics.document_provenance import verify_document_provenance
    from forensics.portfolio_and_figures import verify_cross_paper_microdata_reuse
    from forensics.spreadsheet_forensics import verify_spreadsheet_forensics

    author_query = str(args.author_or_orcid or "").strip()
    slug = re.sub(r"[^a-z0-9]+", "-", author_query.lower()).strip("-")[:40] or "author"
    ds_dir = Path(args.datasets_dir) if getattr(args, "datasets_dir", "") else (STATE_DIR / "cache" / "author-data-sweep" / slug / "inputs")
    out_dir = STATE_DIR / "cache" / "author-data-sweep" / slug
    out_dir.mkdir(parents=True, exist_ok=True)

    tabular_exts = {".dta", ".csv", ".tsv", ".xlsx"}
    doc_exts = {".pdf", ".png", ".jpg", ".jpeg", ".tif", ".tiff"}
    tabular_files: list[Path] = []
    doc_files: list[Path] = []
    if ds_dir.is_dir():
        for p in sorted(ds_dir.rglob("*")):
            if not p.is_file():
                continue
            ext = p.suffix.lower()
            if ext in tabular_exts:
                tabular_files.append(p)
            elif ext in doc_exts:
                doc_files.append(p)

    per_file_microdata: list[dict[str, Any]] = []
    for tf in tabular_files:
        try:
            res = verify_spreadsheet_forensics(tf.read_bytes(), filename=tf.name)
            per_file_microdata.append({"file": str(tf), "verdict_code": res["verdict_code"], "result": res})
        except Exception as exc:
            per_file_microdata.append({"file": str(tf), "error": str(exc)})

    cross_paper_matches: list[dict[str, Any]] = []
    for i in range(len(tabular_files)):
        for j in range(i + 1, len(tabular_files)):
            fa, fb = tabular_files[i], tabular_files[j]
            try:
                res = verify_cross_paper_microdata_reuse(
                    dataset_a_bytes=fa.read_bytes(),
                    dataset_b_bytes=fb.read_bytes(),
                    dataset_a_filename=fa.name,
                    dataset_b_filename=fb.name,
                    paper_a_id=fa.stem,
                    paper_b_id=fb.stem,
                    disjoint_cohorts_verified=True,
                )
                if res.get("cloned_columns"):
                    cross_paper_matches.append(
                        {
                            "file_a": str(fa),
                            "file_b": str(fb),
                            "verdict_code": res["verdict_code"],
                            "cloned_columns": res["cloned_columns"],
                        }
                    )
            except Exception as exc:
                cross_paper_matches.append({"file_a": str(fa), "file_b": str(fb), "error": str(exc)})

    claimed_yr = int(args.claimed_origin_year) if getattr(args, "claimed_origin_year", 0) else None
    provenance_findings: list[dict[str, Any]] = []
    for df in doc_files:
        try:
            pres = verify_document_provenance(
                df.read_bytes(),
                filename=df.name,
                claimed_origin_year=claimed_yr,
                claimed_raw_archival_scan=bool(claimed_yr and claimed_yr <= 1985),
            )
            provenance_findings.append({"file": str(df), "verdict_code": pres["verdict_code"], "anomaly_reasons": pres.get("anomaly_reasons") or []})
        except Exception as exc:
            provenance_findings.append({"file": str(df), "error": str(exc)})

    report = {
        "schema": "academic-audit-author-data-sweep.v1",
        "author_query": author_query,
        "datasets_dir": str(ds_dir),
        "generated_at_utc": _now_utc_iso(),
        "tabular_files_scanned": len(tabular_files),
        "document_files_scanned": len(doc_files),
        "per_file_microdata": per_file_microdata,
        "cross_paper_microdata_matches": cross_paper_matches,
        "document_provenance_results": provenance_findings,
    }
    report_path = out_dir / "sweep_report.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    if getattr(args, "json", False):
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(
            f"Author data sweep ({author_query}): scanned {len(tabular_files)} tabular file(s) & {len(doc_files)} document(s); "
            f"cross_paper_matches={len(cross_paper_matches)}; report={report_path}"
        )
    return 0


def cmd_tips(args: argparse.Namespace) -> int:
    """List anonymous tipline leads and indicate which papers are audited, queued, or ready for custom audit."""
    offline_path = Path(args.offline_json) if getattr(args, "offline_json", "") else None
    tips: list[dict[str, Any]] = []
    if offline_path and offline_path.is_file():
        res = sync_tips(ROOT, from_file=offline_path, local_cache=True)
        tips = list(res.get("tips") or [])
    elif getattr(args, "sync", False) and not os.environ.get("ACADEMIC_AUDIT_OFFLINE"):
        try:
            res = sync_tips(ROOT, local_cache=True, timeout=6)
            tips = list(res.get("tips") or [])
        except Exception as exc:
            print(f"Warning: could not fetch live tipline ({exc}); falling back to cached tips.", file=sys.stderr)
    if not tips:
        merged_local: dict[str, dict[str, Any]] = {}
        for p in (ROOT / "catalog" / "tips.json", ROOT / ".desk" / "live_tips.json"):
            if p.is_file():
                try:
                    for item in json.loads(p.read_text(encoding="utf-8")).get("tips") or []:
                        if isinstance(item, dict) and item.get("key"):
                            k = str(item["key"]).lower()
                            if k not in merged_local or int(item.get("tip_count") or 0) > int(merged_local[k].get("tip_count") or 0):
                                merged_local[k] = item
                except (OSError, json.JSONDecodeError):
                    continue
        tips = sorted(
            merged_local.values(),
            key=lambda r: (-int(r.get("tip_count") or 0), str(r.get("last_tipped_utc") or ""), str(r.get("key") or "")),
        )

    done = _completed_ids()
    works = _load_works()
    doi_to_wid = {
        re.sub(r"^https?://(?:dx\.)?doi\.org/", "", str(w.get("doi") or "").strip(), flags=re.I).lower(): str(w.get("id") or "")
        for w in works
        if w.get("doi") and w.get("id")
    }
    top_n = max(1, int(getattr(args, "top", 25) or 25))
    enriched: list[dict[str, Any]] = []
    for t in tips[:top_n]:
        wid = str(t.get("work_id") or "").strip().lower() or doi_to_wid.get(str(t.get("doi") or "").lower(), "")
        status = "audited" if (wid and wid in done) else ("queued" if wid else "external")
        enriched.append({**t, "resolved_work_id": wid, "status": status})

    if getattr(args, "json", False):
        print(json.dumps({"count": len(enriched), "tips": enriched}, indent=2, ensure_ascii=False))
        return 0
    if not enriched:
        print("No anonymous tipline leads cached yet. Run `python tools/desk.py tips --sync` to pull live tips.")
        return 0
    for idx, t in enumerate(enriched, start=1):
        cats = ", ".join((t.get("categories") or [])[:2])
        locs = f" | locators={'; '.join((t.get('locators') or [])[:3])}" if t.get("locators") else ""
        print(
            f"#{idx:2d} [{t['tip_count']:>2} tip(s)] [{t['status']:8s}] {t.get('resolved_work_id') or t['key']} "
            f"| {cats}{locs} | {str(t.get('title') or '')[:70]}"
        )
    return 0


def cmd_release(args: argparse.Namespace) -> int:
    wid = args.work_id
    closed = _close_claim_issues(wid, f"Released lease: `{args.reason}`")
    if closed:
        print(f"Closed {closed} claim issue(s) for {wid} ({args.reason})")
        return 0
    print(f"No closable open remote claim issue found for {wid} (reason={args.reason}).")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Crowdsourced desk CLI for academic-audit.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_setup = sub.add_parser("setup")
    p_setup.add_argument("--local-only", action="store_true")
    p_setup.set_defaults(func=cmd_setup)

    sub.add_parser("sync").set_defaults(func=cmd_sync)

    p_auth = sub.add_parser("authors")
    p_auth.add_argument("--affiliation", default="")
    p_auth.add_argument("--role", default="")
    p_auth.set_defaults(func=cmd_authors)

    p_list = sub.add_parser("list")
    p_list.add_argument("--track", default="")
    p_list.add_argument("--exclude-track", default="")
    p_list.add_argument("--affiliation", default="")
    p_list.add_argument("--role", default="")
    p_list.add_argument("--full-text-only", action="store_true")
    p_list.add_argument("--only-associated", action="store_true")
    p_list.add_argument("--top", type=int, default=12)
    p_list.add_argument("--local-only", action="store_true")
    p_list.set_defaults(func=cmd_list)

    p_rank = sub.add_parser("rank")
    p_rank.add_argument("--work-id", default="")
    p_rank.add_argument("--track", default="")
    p_rank.add_argument("--exclude-track", default="")
    p_rank.add_argument("--affiliation", default="")
    p_rank.add_argument("--role", default="")
    p_rank.add_argument("--only-associated", action="store_true")
    p_rank.add_argument("--priors", action="store_true")
    p_rank.add_argument("--top", type=int, default=20)
    p_rank.add_argument("--json", action="store_true")
    p_rank.add_argument("--local-only", action="store_true")
    p_rank.set_defaults(func=cmd_rank)

    p_next = sub.add_parser("next")
    p_next.add_argument("--track", default="")
    p_next.add_argument("--exclude-track", default="")
    p_next.add_argument("--affiliation", default="")
    p_next.add_argument("--role", default="")
    p_next.add_argument("--work-id", default="")
    p_next.add_argument("--model", default="local-agent")
    p_next.add_argument("--local-only", action="store_true")
    p_next.add_argument("--strategy", default="weighted", choices=["weighted", "priority", "random", "deterministic"])
    p_next.add_argument("--deterministic", action="store_true")
    p_next.add_argument("--random", action="store_true")
    p_next.set_defaults(func=cmd_next)

    p_co = sub.add_parser("checkout")
    p_co.add_argument("pos_work_id", metavar="work_id")
    p_co.add_argument("--model", default="local-agent")
    p_co.add_argument("--local-only", action="store_true")
    p_co.set_defaults(func=cmd_checkout)

    p_cl = sub.add_parser("claims")
    p_cl.add_argument("--json", action="store_true")
    p_cl.set_defaults(func=cmd_claims)

    p_rn = sub.add_parser("renew")
    p_rn.add_argument("work_id")
    p_rn.set_defaults(func=cmd_renew)

    p_cus = sub.add_parser("custom")
    p_cus.add_argument("--pmcid", default="")
    p_cus.add_argument("--doi", default="")
    p_cus.add_argument("--pdf-url", default="")
    p_cus.add_argument("--xml-url", default="")
    p_cus.add_argument("--file", default="")
    p_cus.add_argument("--title", default="")
    p_cus.add_argument("--journal", default="")
    p_cus.add_argument("--pub-year", type=int, default=0)
    p_cus.add_argument("--track", default="psych-behavior")
    p_cus.add_argument("--work-id", default="")
    p_cus.add_argument(
        "--rights-basis",
        default="",
        choices=["", "open_access", "author_own_work", "open_license", "public_domain", "explicit_permission"],
    )
    p_cus.add_argument("--rights-license", default="")
    p_cus.add_argument("--rights-holder", default="")
    p_cus.add_argument("--model", default="local-agent")
    p_cus.add_argument("--local-only", action="store_true")
    p_cus.set_defaults(func=cmd_custom)

    p_pre = sub.add_parser("precheck")
    p_pre.add_argument("work_id")
    p_pre.add_argument("--scan-figures", action="store_true")
    p_pre.set_defaults(func=cmd_precheck)

    p_ls = sub.add_parser("lab-sweep")
    p_ls.add_argument("--author", default="")
    p_ls.add_argument("--openalex-author", default="")
    p_ls.add_argument("--orcid", default="")
    p_ls.add_argument("--work-id", default="")
    p_ls.add_argument("--topic", default="")
    p_ls.add_argument("--max-papers", type=int, default=35)
    p_ls.add_argument("--max-figures", type=int, default=140)
    p_ls.add_argument("--include-intra-paper", action="store_true")
    p_ls.add_argument("--output-dir", default="")
    p_ls.add_argument("--json", action="store_true")
    p_ls.set_defaults(func=cmd_lab_sweep)

    p_ce = sub.add_parser("citation-exposure")
    p_ce.add_argument("--refresh", action="store_true")
    p_ce.add_argument("--json", action="store_true")
    p_ce.set_defaults(func=cmd_citation_exposure)

    p_sch = sub.add_parser("schema")
    p_sch.add_argument("query", nargs="?", default="")
    p_sch.add_argument("--json", action="store_true")
    p_sch.set_defaults(func=cmd_schema)

    p_quo = sub.add_parser("quote")
    p_quo.add_argument("work_id")
    p_quo.add_argument("query")
    p_quo.add_argument("--source-id", default="")
    p_quo.add_argument("--context", type=int, default=90)
    p_quo.add_argument("--limit", type=int, default=5)
    p_quo.add_argument("--json", action="store_true")
    p_quo.set_defaults(func=cmd_quote)

    p_seal = sub.add_parser("seal")
    p_seal.add_argument("work_id")
    p_seal.add_argument("--model", default="")
    p_seal.add_argument("--contributor", default="")
    p_seal.add_argument("--x-handle", default="")
    p_seal.add_argument("--rebuttal", default="")
    p_seal.add_argument("--live-fetch", action="store_true")
    p_seal.add_argument("--skip-timestamp", action="store_true")
    p_seal.set_defaults(func=cmd_seal)

    p_reb = sub.add_parser("rebuttal")
    p_reb.add_argument("work_id")
    p_reb.add_argument("--id", required=True)
    p_reb.add_argument("--type", required=True, choices=["erratum_issued", "retraction_logged", "raw_data_deposit", "counter_proof", "author_reply"])
    p_reb.add_argument("--author", default="")
    p_reb.set_defaults(func=cmd_rebuttal)

    p_ren = sub.add_parser("render")
    p_ren.add_argument("work_id")
    p_ren.add_argument("--model", default="")
    p_ren.add_argument("--contributor", default="")
    p_ren.add_argument("--x-handle", default="")
    p_ren.set_defaults(func=cmd_render)

    p_ts = sub.add_parser("timestamp")
    p_ts.add_argument("work_id")
    p_ts.add_argument("--rebuttal", default="")
    p_ts.set_defaults(func=cmd_timestamp)

    p_mf = sub.add_parser("manifest")
    p_mf.add_argument("work_id")
    p_mf.add_argument("--model", default="")
    p_mf.add_argument("--contributor", default="")
    p_mf.add_argument("--x-handle", default="")
    p_mf.add_argument("--rebuttal", default="")
    p_mf.set_defaults(func=cmd_manifest)

    p_chk = sub.add_parser("check")
    p_chk.add_argument("work_id")
    p_chk.add_argument("--rebuttal", default="")
    p_chk.add_argument("--live-fetch", action="store_true")
    p_chk.set_defaults(func=cmd_check)

    p_sub = sub.add_parser("submit")
    p_sub.add_argument("work_id")
    p_sub.add_argument("--rebuttal", default="")
    p_sub.add_argument("--model", default="")
    p_sub.add_argument("--contributor", default="")
    p_sub.add_argument("--x-handle", default="")
    p_sub.add_argument("--live-fetch", action="store_true")
    p_sub.add_argument("--no-wait", action="store_true")
    p_sub.set_defaults(func=cmd_submit)

    p_enq = sub.add_parser("enqueue")
    p_enq.add_argument("--pmcid", action="append", default=[])
    p_enq.add_argument("--doi", action="append", default=[])
    p_enq.add_argument("--pdf-url", default="")
    p_enq.add_argument("--query", default="")
    p_enq.add_argument("--track", default="psych-behavior")
    p_enq.add_argument("--limit", type=int, default=5)
    p_enq.add_argument("--title", default="")
    p_enq.add_argument("--journal", default="")
    p_enq.add_argument("--pub-year", type=int, default=0)
    p_enq.set_defaults(func=cmd_enqueue)

    p_sq = sub.add_parser("submit-queue")
    p_sq.add_argument("--no-wait", action="store_true")
    p_sq.set_defaults(func=cmd_submit_queue)

    p_ef = sub.add_parser("econ-feed")
    p_ef.add_argument("--limit", type=int, default=25)
    p_ef.add_argument("--sync-retractions", action="store_true")
    p_ef.add_argument("--offline-json", default="")
    p_ef.add_argument("--json", action="store_true")
    p_ef.set_defaults(func=cmd_econ_feed)

    p_ads = sub.add_parser("author-data-sweep")
    p_ads.add_argument("author_or_orcid")
    p_ads.add_argument("--datasets-dir", default="")
    p_ads.add_argument("--claimed-origin-year", type=int, default=0)
    p_ads.add_argument("--json", action="store_true")
    p_ads.set_defaults(func=cmd_author_data_sweep)

    p_tips = sub.add_parser("tips")
    p_tips.add_argument("--sync", action="store_true")
    p_tips.add_argument("--offline-json", default="")
    p_tips.add_argument("--top", type=int, default=25)
    p_tips.add_argument("--json", action="store_true")
    p_tips.set_defaults(func=cmd_tips)

    p_rel = sub.add_parser("release")
    p_rel.add_argument("work_id")
    p_rel.add_argument(
        "reason",
        nargs="?",
        default="released_by_user",
        choices=[
            "released_by_user",
            "paywalled_supplement",
            "ambiguous_methods",
            "needs_domain_specialist",
            "out_of_time",
            "submitted",
        ],
    )
    p_rel.set_defaults(func=cmd_release)

    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
