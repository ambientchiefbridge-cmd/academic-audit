#!/usr/bin/env python3
"""Structured examination-scope inference, validation, and verifier Git commit helpers."""
from __future__ import annotations

from pathlib import Path
import re
import subprocess
from typing import Any

CANONICAL_LAYERS: dict[str, str] = {
    "jats_xml": "JATS full-text XML",
    "oa_pdf": "open-access PDF text",
    "authorized_text": "rights-verified text",
    "linked_external_source": "linked external article (not redistributed)",
    "statistical_tables": "published statistics and tables",
    "summary_reexecution": "rerun using reported summaries",
    "trial_registry": "registry comparison",
    "version_alignment": "preprint-to-journal version alignment",
    "citation_and_references": "citation and reference integrity",
    "funding_and_coi": "funding and competing-interest disclosures",
    "plagiarism_and_overlap": "textual overlap and paraphrasing",
    "supplementary_files": "supplementary spreadsheets and files",
    "raw_dataset_reexecution": "rerun with supplied data files",
    "linked_code_repository": "linked code repository",
    "figures_and_plots": "figure panels and plot geometry",
}

ASSESSMENT_LAYERS: tuple[str, ...] = (
    "statistical_tables",
    "trial_registry",
    "version_alignment",
    "citation_and_references",
    "funding_and_coi",
    "plagiarism_and_overlap",
    "supplementary_files",
    "raw_dataset_reexecution",
    "figures_and_plots",
)

SOURCE_KIND_TO_LAYER: dict[str, str] = {
    "jats_xml": "jats_xml",
    "oa_pdf": "oa_pdf",
    "authorized_text": "authorized_text",
    "linked_external_source": "linked_external_source",

    "caselaw_opinion_json": "citation_and_references",
    "repo_code_file": "linked_code_repository",
    "repo_tree_json": "linked_code_repository",
}

CHECK_TYPE_TO_LAYER: dict[str, str] = {
    "grim": "statistical_tables",
    "grimmer": "statistical_tables",
    "sprite_milp": "statistical_tables",
    "nhst": "statistical_tables",
    "contingency": "statistical_tables",
    "baseline_carlisle": "statistical_tables",
    "regression_consistency": "statistical_tables",
    "synthetic_data_forensics": "statistical_tables",
    "evidential_fragility": "statistical_tables",
    "correlation_matrix_forensics": "statistical_tables",
    "portfolio_reuse": "statistical_tables",
    "registry_diff": "trial_registry",
    "version_diff": "version_alignment",
    "citation_forensics": "citation_and_references",
    "citation_claim_integrity": "citation_and_references",
    "bluebook_footnote_laundering": "citation_and_references",
    "legal_authority_misquotation": "citation_and_references",
    "funding_coi": "funding_and_coi",
    "spinbot_plagiarism": "plagiarism_and_overlap",
    "law_review_overlap": "plagiarism_and_overlap",
    "spreadsheet_forensics": "supplementary_files",
    "supplement_conservation": "statistical_tables",
    "claim_consistency": "statistical_tables",
    "reexecution_sandbox": "raw_dataset_reexecution",
    "paper_code_drift": "linked_code_repository",
    "subpanel_duplication": "figures_and_plots",
    "plot_geometry": "figures_and_plots",
    "document_provenance": "figures_and_plots",
    "pdf_vector_forensics": "figures_and_plots",
    "bio_reagent_forensics": "statistical_tables",
    "clinical_psych_algebra": "statistical_tables",
    "stem_metrics_forensics": "statistical_tables",
    "archival_humanities_forensics": "plagiarism_and_overlap",
    "table_ratio_and_subgroup": "statistical_tables",
    "llm_and_reference_forensics": "citation_and_references",
    "grant_and_ethics_forensics": "funding_and_coi",
    "editorial_and_cartel_forensics": "citation_and_references",
    "blot_splice_and_scale_bar": "figures_and_plots",
    "seeded_rng_forensics": "statistical_tables",
}

GIT_SHA40_RE = re.compile(r"^[0-9a-f]{40}$")


def _derive_examined_layer_set(
    proof: dict[str, Any],
    snapshot: dict[str, Any] | None = None,
) -> set[str]:
    examined: set[str] = set()
    for entry in (snapshot or {}).get("sources") or []:
        if not isinstance(entry, dict):
            continue
        kind = str(entry.get("kind") or "").strip().lower()
        layer = SOURCE_KIND_TO_LAYER.get(kind)
        if layer:
            examined.add(layer)

    for chk in proof.get("checks") or []:
        if not isinstance(chk, dict):
            continue
        ctype = str(chk.get("check_type") or "").strip().lower()
        params = chk.get("params") or {}
        if ctype == "reexecution_sandbox" and not params.get("datasets"):
            examined.add("summary_reexecution")
        elif ctype == "supplement_conservation":
            ids = {loc.get("source_id") for loc in [chk.get("source_locator") or {}, *(chk.get("additional_locators") or [])]}
            actual = [s for s in (snapshot or {}).get("sources", []) if s.get("id") in ids]
            examined.add("statistical_tables")
            if any(s.get("kind") in ("public_url_blob", "oa_pdf", "authorized_text")
                   and re.search("supp|appendix|table_s", str(s.get("id")) + str(s.get("url")), re.I) for s in actual):
                examined.add("supplementary_files")
        elif ctype == "structural_isomorphism":
            params = chk.get("params") or {}
            mode = str(params.get("mode") or "retracted_citation_dependency").strip().lower()
            if mode == "retracted_citation_dependency" or "citation" in mode:
                examined.add("citation_and_references")
            else:
                examined.add("statistical_tables")
        elif ctype == "legal_coi_and_recycling":
            params = chk.get("params") or {}
            mode = str(params.get("mode") or "undisclosed_case_counsel_coi").strip().lower()
            if mode == "undisclosed_duplicate_or_brief_recycling":
                examined.add("plagiarism_and_overlap")
            else:
                examined.add("funding_and_coi")
        elif ctype == "economics_forensics":
            params = chk.get("params") or {}
            mode = str(params.get("mode") or "").strip().lower()
            if mode == "historical_or_administrative_ground_truth":
                examined.add("citation_and_references")
            elif mode == "synthetic_panel_trajectory":
                examined.add("supplementary_files")
            else:
                examined.add("statistical_tables")
        else:
            layer = CHECK_TYPE_TO_LAYER.get(ctype)
            if layer:
                examined.add(layer)
    return examined


def infer_examination_scope(
    proof: dict[str, Any],
    snapshot: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Deterministically infer examined and unexamined layers from a bundle's sources and checks."""
    derived = _derive_examined_layer_set(proof, snapshot)
    examined_layers = [k for k in CANONICAL_LAYERS if k in derived]
    unexamined_layers = [k for k in ASSESSMENT_LAYERS if k not in derived]

    unexamined_notes: dict[str, str] = {}
    raw_scope = proof.get("examination_scope")
    if isinstance(raw_scope, dict) and isinstance(raw_scope.get("unexamined_notes"), dict):
        for k, v in raw_scope["unexamined_notes"].items():
            kk = str(k).strip()
            vv = " ".join(str(v or "").split()).strip()[:120]
            if kk in unexamined_layers and vv:
                unexamined_notes[kk] = vv

    examined_labels = [CANONICAL_LAYERS[k] for k in examined_layers]
    unexamined_labels = [CANONICAL_LAYERS[k] for k in unexamined_layers]

    exam_str = ", ".join(examined_labels) if examined_labels else "no canonical layers recorded"
    unexam_str = ", ".join(unexamined_labels[:5]) if unexamined_labels else "none"
    scope_summary = f"Examined: {exam_str}. Not in scope: {unexam_str}."

    out: dict[str, Any] = {
        "schema": "academic-audit-scope.v1",
        "examined_layers": examined_layers,
        "source_kinds_available": sorted({s.get("kind","") for s in (snapshot or {}).get("sources",[])}),
        "unexamined_layers": unexamined_layers,
        "examined_labels": examined_labels,
        "unexamined_labels": unexamined_labels,
        "scope_summary": scope_summary,
    }
    if unexamined_notes:
        out["unexamined_notes"] = unexamined_notes
    return out


def validate_examination_scope(
    scope: Any,
    proof: dict[str, Any],
    snapshot: dict[str, Any] | None = None,
) -> list[str]:
    """Validate explicit examination_scope metadata and block unbacked examined_layers claims."""
    errors: list[str] = []
    if not isinstance(scope, dict):
        return ["examination_scope must be a JSON object"]

    raw_examined = scope.get("examined_layers")
    raw_unexamined = scope.get("unexamined_layers")
    if not isinstance(raw_examined, list):
        errors.append("examination_scope.examined_layers must be a list")
        raw_examined = []
    if raw_unexamined is not None and not isinstance(raw_unexamined, list):
        errors.append("examination_scope.unexamined_layers must be a list when provided")
        raw_unexamined = []

    examined_clean = [str(x).strip() for x in raw_examined]
    unexamined_clean = [str(x).strip() for x in (raw_unexamined or [])]

    for layer in examined_clean:
        if layer not in CANONICAL_LAYERS:
            errors.append(f"examination_scope.examined_layers contains unknown layer {layer!r}")
    for layer in unexamined_clean:
        if layer not in CANONICAL_LAYERS:
            errors.append(f"examination_scope.unexamined_layers contains unknown layer {layer!r}")

    overlap = sorted(set(examined_clean) & set(unexamined_clean))
    if overlap:
        errors.append(f"examination_scope overlaps between examined_layers and unexamined_layers: {overlap}")

    inferred = set(infer_examination_scope(proof, snapshot)["examined_layers"])
    unbacked = sorted(layer for layer in examined_clean if layer in CANONICAL_LAYERS and layer not in inferred)
    if unbacked:
        errors.append(
            f"examination_scope claims examined_layers not backed by bundle sources or checks: {unbacked}"
        )

    return errors


def get_verifier_git_commit(root: Path) -> str:
    """Return the 40-character lowercase Git commit SHA of root, or '' outside a Git repo."""
    try:
        res = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    if res.returncode != 0:
        return ""
    sha = res.stdout.strip().lower()
    return sha if GIT_SHA40_RE.fullmatch(sha) else ""
