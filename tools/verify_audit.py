#!/usr/bin/env python3
"""Deterministic 3-Stage Verification Gate for academic-audit paper bundles.

Gate A: Canonical source SHA-256 + verbatim quote/table anchoring + base-branch forensic kernel execution.
Gate B: Adversarial falsification predicates per verdict code + report completeness + sanitized local SVG.
Gate C: Defamation-safe neutral vocabulary + confidentiality redaction + HTML + RFC 3161 TSR + SHA-256 manifest.
"""
from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path
import re
import sys
from typing import Any

from lxml import etree

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.archival_humanities_forensics import verify_archival_humanities_forensics  # noqa: E402
from forensics.baseline_and_figures import (  # noqa: E402
    verify_baseline_table_carlisle,
    verify_blot_splice_and_scale_bar,
    verify_subpanel_duplication,
)
from forensics.bio_reagent_forensics import verify_bio_reagent_forensics  # noqa: E402
from forensics.citation_integrity import verify_citation_claim_integrity  # noqa: E402
from forensics.clinical_psych_algebra import verify_clinical_psych_algebra  # noqa: E402
from forensics.correlation_and_matrix import verify_correlation_matrix_and_regression  # noqa: E402
from forensics.document_provenance import verify_document_provenance  # noqa: E402
from forensics.economics_forensics import verify_economics_forensics  # noqa: E402
from forensics.editorial_and_cartel_forensics import verify_editorial_and_cartel_forensics  # noqa: E402
from forensics.grant_and_ethics_forensics import verify_grant_and_ethics_forensics  # noqa: E402
from forensics.llm_and_reference_forensics import verify_llm_and_reference_forensics  # noqa: E402
from forensics.pdf_vector_forensics import verify_pdf_vector_forensics  # noqa: E402
from forensics.seeded_rng_forensics import verify_seeded_rng_forensics  # noqa: E402
from forensics.stem_metrics_forensics import verify_stem_metrics_forensics  # noqa: E402
from forensics.fabrication_indicators import (  # noqa: E402
    verify_citation_forensics,
    verify_synthetic_data_forensics,
)
from forensics.funding_and_coi import verify_undisclosed_coi  # noqa: E402
from forensics.law_review_forensics import (  # noqa: E402
    verify_bluebook_footnote_laundering,
    verify_legal_authority_misquotation,
    verify_legal_coi_and_recycling,
)
from forensics.law_review_overlap import verify_law_review_overlap  # noqa: E402
from forensics.paper_code_drift import verify_paper_code_drift  # noqa: E402
from forensics.plagiarism_and_mills import verify_spinbot_plagiarism  # noqa: E402
from forensics.plot_digitizer import verify_bar_label_geometry, verify_plot_geometry  # noqa: E402
from forensics.portfolio_and_figures import verify_portfolio_reuse  # noqa: E402
from forensics.reexecution_sandbox import run_reexecution_witness  # noqa: E402
from forensics.regression_consistency import verify_regression_parameter  # noqa: E402
from forensics.registry_diff import verify_trial_registry_alignment  # noqa: E402
from forensics.reproducibility_crisis import verify_evidential_fragility  # noqa: E402
from forensics.source_anchor import (  # noqa: E402
    extract_pdf_pages_text,
    fetch_canonical_caselaw_snapshot,
    fetch_canonical_cms_open_payments_snapshot,
    fetch_canonical_openalex_retraction_snapshot,
    fetch_canonical_openalex_snapshot,
    fetch_clinicaltrials_study,
    fetch_github_pinned_file,
    fetch_jats_xml,
    fetch_oa_pdf,
    fetch_public_url_blob,
    sha256_bytes,
    verify_quote_anchor,
)
from forensics.spreadsheet_forensics import verify_spreadsheet_forensics  # noqa: E402
from forensics.sprite_feasibility import check_bounded_moment_feasibility  # noqa: E402
from forensics.stat_consistency import (  # noqa: E402
    verify_contingency,
    verify_grim,
    verify_grimmer,
    verify_nhst,
)
from forensics.structural_isomorphism import verify_structural_isomorphism  # noqa: E402
from forensics.supplement_conservation import verify_supplement_conservation  # noqa: E402
from forensics.table_ratio_and_subgroup import verify_table_ratio_and_subgroup  # noqa: E402
from forensics.version_diff import (  # noqa: E402
    verify_preprint_author_swap,
    verify_preprint_publication_drift,
    verify_working_paper_raw_data_diff,
)
from plain_summary import validate_plain_summary  # noqa: E402
from safety_and_redact import scan_directory  # noqa: E402
from scope_metadata import GIT_SHA40_RE, validate_examination_scope  # noqa: E402
from headline_impact import validate_headline_impact, validate_severity_tier  # noqa: E402
from prior_scrutiny import validate_prior_scrutiny  # noqa: E402
from timestamp_proof import compute_bundle_payload_sha256, sha256_file, verify_tsr  # noqa: E402
from verify_queue import is_public_https_url  # noqa: E402

REQUIRED_SECTIONS: tuple[str, ...] = (
    "Target Work & Canonical Source Anchors",
    "Audited Claims & Verbatim Quotes",
    "Deterministic Forensic Verification",
    "Counterfactual Mechanism & Sensitivity Analysis",
    "Falsification Checks & Alternative Explanations",
    "Limitations & Scope of Verdict",
)
PLACEHOLDER_RE = re.compile(r"\b(?:TODO|TBD|FIXME|lorem\s+ipsum)\b|\[(?:insert|placeholder)[^\]]*\]", re.IGNORECASE)
SUPPRESSION_RE = re.compile(
    r"\b(?:discrepancies\s+were\s+observed\s+but\s+not\s+counted|"
    r"observed\s+but\s+not\s+counted\s+as\s+(?:a\s+)?findings?|"
    r"not\s+counted\s+as\s+(?:a\s+)?findings?|"
    r"not\s+counted\s+on\s+review|"
    r"rule\s+for\s+non-findings|"
    r"under\s+the\s+brief'?s\s+(?:typo\s+)?rule|"
    r"treated\s+as\s+a\s+single-cell\s+typo(?:\s+under)?)\b",
    re.IGNORECASE,
)
SVG_REF_RE = re.compile(r"diagrams/[A-Za-z0-9._-]+\.svg")
MIN_PROSE_WORDS = 420
ALLOWED_BUNDLE_LICENSES = {
    "cc0-1.0",
    "cc-by-4.0",
    "cc-by-3.0",
    "cc-by-sa-4.0",
    "public-domain",
    "author-authorized-cc0",
}
ALLOWED_RIGHTS_BASES = {
    "open_access",
    "author_own_work",
    "open_license",
    "public_domain",
    "explicit_permission",
}
ALLOWED_BUNDLE_TEXT_EXTS = {".xml", ".txt", ".md", ".tex", ".html", ".json", ".csv"}
MAX_AUTHORIZED_TEXT_BYTES = 2_000_000


def _strip_code_fences(md_text: str) -> str:
    return re.sub(r"```.*?```", " ", md_text, flags=re.S)


def _load_taxonomy(root: Path) -> dict[str, Any]:
    tax_path = root / "catalog" / "taxonomy.json"
    if not tax_path.is_file():
        return {}
    return json.loads(tax_path.read_text(encoding="utf-8")).get("verdicts", {})


def _load_canonical_source(
    snapshot: dict[str, Any],
    cache_dir: Path,
    live_fetch: bool = False,
    bundle_dir: Path | None = None,
) -> tuple[dict[str, bytes], list[str]]:
    """Resolve and verify SHA-256 of canonical JATS XML / OA PDF / NCT JSON / authorized sources."""
    sources: dict[str, bytes] = {}
    errors: list[str] = []

    if snapshot.get("local_only") is True and live_fetch:
        errors.append("Gate A: bundle marked local_only=true cannot be merged to public CI")

    for entry in snapshot.get("sources") or []:
        sid = str(entry.get("id") or "").strip()
        kind = str(entry.get("kind") or "jats_xml").lower()
        expected_sha = str(entry.get("sha256") or "").strip().lower()
        if not sid:
            errors.append("Gate A: source_snapshot entry missing id")
            continue
        if kind == "linked_external_source":
            ext_url = str(entry.get("url") or "").strip()
            access_note = " ".join(str(entry.get("access_note") or "").split()).strip()
            if not is_public_https_url(ext_url):
                errors.append(f"Gate A: linked_external_source {sid!r} requires a public https:// url")
                continue
            if len(access_note) < 15:
                errors.append(f"Gate A: linked_external_source {sid!r} requires a non-empty access_note (>=15 chars)")
                continue
            if expected_sha and not re.fullmatch(r"[0-9a-f]{64}", expected_sha):
                errors.append(f"Gate A: linked_external_source {sid!r} optional sha256 must be 64-char lowercase hex")
                continue
            sources[sid] = json.dumps(
                {"kind": "linked_external_source", "url": ext_url, "access_note": access_note},
                sort_keys=True,
                ensure_ascii=False,
            ).encode("utf-8")
            continue
        if not expected_sha:
            errors.append("Gate A: source_snapshot entry missing id or sha256")
            continue

        raw: bytes | None = None
        if kind == "jats_xml":
            pmcid = str(entry.get("pmcid") or "").strip()
            url_override = str(entry.get("url") or "").strip()
            local_file = cache_dir / f"{pmcid.upper()}_fullText.xml" if pmcid else None
            if not live_fetch and local_file and local_file.is_file():
                raw = local_file.read_bytes()
            elif pmcid:
                try:
                    raw, _, _, _ = fetch_jats_xml(pmcid, cache_dir, url_override=url_override, force_refresh=live_fetch)
                except Exception as exc:
                    errors.append(f"Gate A: failed fetching JATS XML for {pmcid}: {exc}")
                    continue
        elif kind == "clinicaltrials_json":
            nct_id = str(entry.get("nct_id") or "").strip()
            local_file = cache_dir / f"{nct_id.upper()}.json" if nct_id else None
            if not live_fetch and local_file and local_file.is_file():
                raw = local_file.read_bytes()
            elif nct_id:
                try:
                    data = fetch_clinicaltrials_study(nct_id, cache_dir, force_refresh=live_fetch)
                    raw = (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
                except Exception as exc:
                    errors.append(f"Gate A: failed fetching ClinicalTrials.gov JSON for {nct_id}: {exc}")
                    continue
        elif kind == "openalex_canonical_json":
            doi_or_id = str(entry.get("doi") or entry.get("openalex_id") or "").strip()
            if not doi_or_id:
                errors.append(f"Gate A: openalex_canonical_json source {sid!r} missing doi or openalex_id")
                continue
            try:
                raw, _, _ = fetch_canonical_openalex_snapshot(doi_or_id, cache_dir, force_refresh=live_fetch)
            except Exception as exc:
                errors.append(f"Gate A: failed fetching OpenAlex canonical snapshot for {doi_or_id}: {exc}")
                continue
        elif kind == "openalex_retraction_json":
            doi_or_id = str(entry.get("doi") or entry.get("openalex_id") or "").strip()
            if not doi_or_id:
                errors.append(f"Gate A: openalex_retraction_json source {sid!r} missing doi or openalex_id")
                continue
            try:
                raw, _, _ = fetch_canonical_openalex_retraction_snapshot(doi_or_id, cache_dir, force_refresh=live_fetch)
            except Exception as exc:
                errors.append(f"Gate A: failed fetching OpenAlex retraction snapshot for {doi_or_id}: {exc}")
                continue
        elif kind == "repo_code_file":
            repo_slug = str(entry.get("repo") or "").strip()
            commit_sha = str(entry.get("commit_sha") or "").strip().lower()
            file_path = str(entry.get("file_path") or "").strip().lstrip("/")
            rel = str(entry.get("local_file") or "").strip()
            local_p = cache_dir / rel if rel else None
            if not live_fetch and local_p and local_p.is_file():
                raw = local_p.read_bytes()
            elif repo_slug and commit_sha and file_path:
                try:
                    raw, _, _, _ = fetch_github_pinned_file(
                        repo_slug,
                        commit_sha,
                        file_path,
                        cache_dir=cache_dir,
                        source_id=sid,
                        force_refresh=live_fetch,
                    )
                except Exception as exc:
                    errors.append(f"Gate A: failed fetching repo_code_file {sid!r} ({repo_slug}@{commit_sha[:10]}:{file_path}): {exc}")
                    continue
            else:
                blob_url = str(entry.get("url") or "").strip()
                if blob_url:
                    try:
                        raw, _, _ = fetch_public_url_blob(blob_url, cache_dir=cache_dir, source_id=sid, force_refresh=live_fetch)
                    except Exception as exc:
                        errors.append(f"Gate A: failed fetching repo_code_file URL {sid!r}: {exc}")
                        continue
                else:
                    errors.append(f"Gate A: repo_code_file source {sid!r} missing repo/commit_sha/file_path or url")
                    continue
        elif kind == "repo_tree_json":
            repo_slug = str(entry.get("repo") or "").strip()
            commit_sha = str(entry.get("commit_sha") or "").strip().lower()
            rel = str(entry.get("local_file") or "").strip()
            local_p = cache_dir / rel if rel else None
            if not live_fetch and local_p and local_p.is_file():
                raw = local_p.read_bytes()
            else:
                tree_url = str(entry.get("url") or "").strip()
                if not tree_url and repo_slug and commit_sha:
                    tree_url = f"https://api.github.com/repos/{repo_slug}/git/trees/{commit_sha}?recursive=1"
                if not tree_url:
                    errors.append(f"Gate A: repo_tree_json source {sid!r} missing repo/commit_sha or url")
                    continue
                try:
                    raw, _, _ = fetch_public_url_blob(tree_url, cache_dir=cache_dir, source_id=sid, force_refresh=live_fetch)
                except Exception as exc:
                    errors.append(f"Gate A: failed fetching repo_tree_json source {sid!r}: {exc}")
                    continue
        elif kind in ("wayback_snapshot", "public_url_blob"):
            blob_url = str(entry.get("url") or "").strip()
            if not blob_url:
                errors.append(f"Gate A: {kind} source {sid!r} missing url")
                continue
            try:
                raw, _, _ = fetch_public_url_blob(blob_url, cache_dir=cache_dir, source_id=sid, force_refresh=live_fetch)
            except Exception as exc:
                errors.append(f"Gate A: failed fetching {kind} source {sid!r}: {exc}")
                continue
        elif kind == "cms_open_payments_json":
            npi = str(entry.get("npi") or "").strip()
            dataset_id = str(entry.get("dataset_id") or "").strip()
            mfr_filter = str(entry.get("manufacturer_filter") or "").strip()
            if not npi or not dataset_id:
                errors.append(f"Gate A: cms_open_payments_json source {sid!r} missing npi or dataset_id")
                continue
            try:
                raw, _, _ = fetch_canonical_cms_open_payments_snapshot(
                    npi=npi,
                    dataset_id=dataset_id,
                    manufacturer_filter=mfr_filter,
                    cache_dir=cache_dir,
                    force_refresh=live_fetch,
                )
            except Exception as exc:
                errors.append(f"Gate A: failed fetching CMS Open Payments snapshot for {sid!r}: {exc}")
                continue
        elif kind == "caselaw_opinion_json":
            cite_str = str(entry.get("citation") or "").strip()
            if not cite_str:
                errors.append(f"Gate A: caselaw_opinion_json source {sid!r} missing citation")
                continue
            local_file = str(entry.get("local_file") or "").strip()
            local_p = (cache_dir / local_file) if local_file else None
            if not live_fetch and local_p and local_p.is_file():
                raw = local_p.read_bytes()
            else:
                try:
                    raw, _, _ = fetch_canonical_caselaw_snapshot(
                        citation=cite_str,
                        cache_dir=cache_dir,
                        force_refresh=live_fetch,
                        case_name_hint=str(entry.get("case_name_hint") or ""),
                    )
                except Exception as exc:
                    errors.append(f"Gate A: failed fetching caselaw_opinion_json for {cite_str!r}: {exc}")
                    continue
        elif kind == "oa_pdf":
            pdf_url = str(entry.get("url") or "").strip()
            mirrors = [str(u) for u in (entry.get("mirror_urls") or []) if u]
            if not pdf_url:
                errors.append(f"Gate A: oa_pdf source {sid!r} missing url")
                continue
            try:
                raw, _, _, _ = fetch_oa_pdf(
                    pdf_url,
                    cache_dir=cache_dir,
                    source_id=sid,
                    mirror_urls=mirrors,
                    force_refresh=live_fetch,
                )
            except Exception as exc:
                errors.append(f"Gate A: failed fetching oa_pdf source {sid!r}: {exc}")
                continue
        elif kind == "authorized_text":
            rel = str(entry.get("bundle_file") or "").strip()
            if not re.fullmatch(r"sources/[A-Za-z0-9._-]+", rel):
                errors.append(f"Gate A: authorized_text source {sid!r} bundle_file must match sources/<filename>: {rel!r}")
                continue
            ext = Path(rel).suffix.lower()
            if ext == ".pdf":
                errors.append(
                    "Gate A: raw PDF binaries cannot be committed in sources/; use oa_pdf with a public URL or --local-only for private local PDF checks"
                )
                continue
            if ext not in ALLOWED_BUNDLE_TEXT_EXTS:
                errors.append(f"Gate A: authorized_text source {sid!r} has disallowed extension {ext!r}")
                continue
            r_basis = str(entry.get("rights_basis") or "").strip().lower()
            r_lic = str(entry.get("rights_license") or "").strip().lower()
            r_decl = str(entry.get("rights_declaration") or "").strip()
            if r_basis not in ALLOWED_RIGHTS_BASES:
                errors.append(f"Gate A: authorized_text source {sid!r} missing valid rights_basis ({sorted(ALLOWED_RIGHTS_BASES)})")
                continue
            if r_lic not in ALLOWED_BUNDLE_LICENSES:
                errors.append(f"Gate A: authorized_text source {sid!r} missing valid open redistribution rights_license ({sorted(ALLOWED_BUNDLE_LICENSES)})")
                continue
            if len(r_decl) < 15:
                errors.append(f"Gate A: authorized_text source {sid!r} requires a non-empty rights_declaration (>=15 chars)")
                continue
            p = (bundle_dir / rel) if bundle_dir is not None else None
            if not p or not p.is_file():
                errors.append(f"Gate A: missing authorized_text file {rel!r}")
                continue
            if p.stat().st_size > MAX_AUTHORIZED_TEXT_BYTES:
                errors.append(f"Gate A: authorized_text file {rel!r} exceeds {MAX_AUTHORIZED_TEXT_BYTES} bytes")
                continue
            raw = p.read_bytes()
        elif kind == "local_private_file":
            if live_fetch:
                errors.append(
                    "Gate A: local_private_file source is restricted to --local-only private runs and cannot be merged to the public archive without a public URL or open redistribution license"
                )
                continue
            rel = str(entry.get("local_file") or "").strip()
            p = cache_dir / rel if rel else None
            if p and p.is_file():
                raw = p.read_bytes()
            else:
                errors.append(f"Gate A: missing local_private_file {rel!r} in cache")
                continue
        elif kind == "inline_fixture_xml":
            # Allowed for local unit tests only when live_fetch is False
            if live_fetch:
                errors.append(f"Gate A: inline_fixture_xml source {sid!r} is disallowed in --live-fetch mode")
                continue
            rel = str(entry.get("local_file") or "")
            p = cache_dir / rel
            if p.is_file():
                raw = p.read_bytes()
            else:
                errors.append(f"Gate A: missing inline fixture file {p}")
                continue
        else:
            rel = str(entry.get("local_file") or "")
            p = cache_dir / rel if rel else None
            if p and p.is_file():
                raw = p.read_bytes()
            else:
                errors.append(f"Gate A: unsupported or uncached source kind {kind!r} ({sid})")
                continue

        if raw is None:
            errors.append(f"Gate A: could not load canonical bytes for source {sid!r}")
            continue

        actual_sha = sha256_bytes(raw).lower()
        if actual_sha != expected_sha:
            errors.append(f"Gate A: SHA-256 mismatch for source {sid!r}: expected {expected_sha}, got {actual_sha}")
            continue
        sources[sid] = raw

    return sources, errors


def _resolve_image_param(
    sources: dict[str, bytes],
    cache_dir: Path,
    source_id: str,
    filename_param: str,
) -> tuple[Path | None, str]:
    """Resolve an image parameter either from a SHA-256 verified source_snapshot blob or local cache_dir."""
    sid = str(source_id or "").strip()
    if sid:
        if sid not in sources:
            return None, f"missing canonical image source_id {sid!r} in source_snapshot.json"
        cache_dir.mkdir(parents=True, exist_ok=True)
        safe = re.sub(r"[^A-Za-z0-9._-]+", "_", sid)
        dest = cache_dir / f"_verified_{safe}.img"
        if not dest.is_file() or dest.read_bytes() != sources[sid]:
            dest.write_bytes(sources[sid])
        return dest, ""
    fname = str(filename_param or "").strip()
    if fname:
        cand = cache_dir / fname
        if cand.is_file():
            return cand, ""
        return None, f"missing cached image file {fname!r}"
    return None, "missing image parameter (provide img_a_source_id/img_b_source_id or img_a/img_b)"


def _run_kernel_check(
    check: dict[str, Any],
    bundle_dir: Path,
    cache_dir: Path,
    sources: dict[str, bytes],
    trusted_kernel_only: bool = False,
    track: str = "",
) -> tuple[dict[str, Any], list[str]]:
    errors: list[str] = []
    ctype = str(check.get("check_type") or "").strip().lower()
    params = check.get("params") or {}

    # 1. Verify verbatim quote anchor if check references a canonical source
    locator = check.get("source_locator")
    anchored_quotes: list[str] = []
    if isinstance(locator, dict):
        sid = str(locator.get("source_id") or "")
        if sid not in sources:
            errors.append(f"Gate A: check {check.get('id')} references unknown source_id {sid!r}")
        else:
            ok, msg = verify_quote_anchor(sources[sid], locator)
            if not ok:
                errors.append(f"Gate A: quote anchor failed for check {check.get('id')}: {msg}")
            else:
                anchored_quotes.append(str(locator.get("verbatim_quote") or ""))
    for idx_extra, extra_loc in enumerate(check.get("additional_locators") or []):
        if not isinstance(extra_loc, dict):
            errors.append(f"Gate A: check {check.get('id')} additional_locators[{idx_extra}] is not an object")
            continue
        esid = str(extra_loc.get("source_id") or "")
        if esid not in sources:
            errors.append(f"Gate A: check {check.get('id')} additional_locators[{idx_extra}] references unknown source_id {esid!r}")
        else:
            ok, msg = verify_quote_anchor(sources[esid], extra_loc)
            if not ok:
                errors.append(f"Gate A: additional quote anchor [{idx_extra}] failed for check {check.get('id')}: {msg}")
            else:
                anchored_quotes.append(str(extra_loc.get("verbatim_quote") or ""))

    from inventory import check_bindings
    errors.extend(f"Gate A: {check.get('id')} {msg}" for msg in check_bindings(check))
    # 2. Execute deterministic base-branch kernel verifier
    try:
        if ctype == "claim_consistency":
            from forensics.claim_consistency import compare
            if params.get("mode") not in ("split", "join") and len(set(anchored_quotes)) < 2:
                errors.append("Gate A: require two distinct anchored sources or cells for a claim comparison")
            res = compare(sources=sources, **params)
        elif ctype == "grim":
            res = verify_grim(**params)
        elif ctype == "grimmer":
            res = verify_grimmer(**params)
        elif ctype == "sprite_milp":
            res = check_bounded_moment_feasibility(**params)
        elif ctype == "nhst":
            res = verify_nhst(**params)
        elif ctype == "contingency":
            res = verify_contingency(**params)
        elif ctype == "registry_diff":
            sid = str(params.get("nct_source_id") or "")
            if sid not in sources:
                return {}, errors + [f"Gate A: registry_diff missing nct_source_id {sid!r} in sources"]
            nct_json = json.loads(sources[sid].decode("utf-8"))
            hist_sid = str(params.get("historical_source_id") or "")
            hist_bytes = sources.get(hist_sid) if hist_sid else None
            if hist_sid and hist_bytes is None:
                return {}, errors + [f"Gate A: registry_diff missing historical_source_id {hist_sid!r} in sources"]
            for explanation in (params.get("paper_claims", {}).get("disclosures") or {}).values():
                if not any(explanation in q for q in anchored_quotes):
                    errors.append("Gate A: each registry explanation requires an anchored quotation")
            res = verify_trial_registry_alignment(
                nct_json,
                params.get("paper_claims") or {},
                historical_snapshot_bytes=hist_bytes,
                paper_received_date=str(params.get("paper_received_date") or ""),
            )
            for version in ("first_public_source_id", "last_precompletion_source_id", "protocol_source_id", "sap_source_id"):
                if params.get(version):
                    other = verify_trial_registry_alignment(json.loads(sources[params[version]]), params["paper_claims"])
                    if other.get("nct_id") != res.get("nct_id"):
                        raise ValueError("Mismatched registration identifiers")
                    res.setdefault("versions", {})[version] = other
                    if other["verdict_code"] != "REPRODUCED_CLEAN":
                        res["verdict_code"] = "INCONCLUSIVE"
        elif ctype == "spreadsheet_forensics":
            ss_mode = str(params.get("mode") or "full").strip().lower()
            if ss_mode == "joule_law" and not str(params.get("dataset_source_id") or "").strip():
                res = verify_spreadsheet_forensics(
                    raw_bytes=b"",
                    mode="joule_law",
                    current_density=params.get("current_density"),
                    voltage=params.get("voltage"),
                    power_density=params.get("power_density"),
                )
            else:
                ds_sid = str(params.get("dataset_source_id") or "")
                if ds_sid not in sources:
                    return {}, errors + [f"Gate A: spreadsheet_forensics missing dataset_source_id {ds_sid!r} in sources"]
                res = verify_spreadsheet_forensics(
                    raw_bytes=sources[ds_sid],
                    filename=str(params.get("filename") or "dataset.xlsx"),
                    group_col=params.get("group_col"),
                    has_header=bool(params.get("has_header", True)),
                    sheet_name=params.get("sheet_name"),
                    mode=ss_mode,
                )
        elif ctype == "correlation_matrix_forensics":
            res = verify_correlation_matrix_and_regression(**params)
        elif ctype == "supplement_conservation":
            res = verify_supplement_conservation(**params)
        elif ctype == "portfolio_reuse":
            pr_mode = str(params.get("mode") or "cross_paper_summary_reuse").strip().lower()
            if pr_mode == "cross_paper_figure_duplication":
                img_a, err_a = _resolve_image_param(
                    sources,
                    cache_dir,
                    str(params.get("img_a_source_id") or ""),
                    str(params.get("img_a") or ""),
                )
                img_b, err_b = _resolve_image_param(
                    sources,
                    cache_dir,
                    str(params.get("img_b_source_id") or ""),
                    str(params.get("img_b") or ""),
                )
                if img_a is None or img_b is None:
                    return {}, errors + [f"Gate A: portfolio_reuse(cross_paper_figure_duplication) {err_a or err_b}"]
                res = verify_portfolio_reuse(
                    mode=pr_mode,
                    img_a_path=img_a,
                    img_b_path=img_b,
                    paper_a_id=str(params.get("paper_a_id") or ""),
                    paper_b_id=str(params.get("paper_b_id") or ""),
                    box_a=tuple(params["box_a"]) if params.get("box_a") else None,
                    box_b=tuple(params["box_b"]) if params.get("box_b") else None,
                    uncredited_or_contradictory_reuse=bool(params.get("uncredited_or_contradictory_reuse", True)),
                    ssim_threshold=float(params.get("ssim_threshold", 0.82)),
                    min_inliers=int(params.get("min_inliers", 12)),
                    allow_inversion=bool(params.get("allow_inversion", True)),
                    allow_scale_warp=bool(params.get("allow_scale_warp", True)),
                    channel_mode=str(params.get("channel_mode") or "auto"),
                    hp_ncc_threshold=float(params.get("hp_ncc_threshold", 0.58)),
                )
            elif pr_mode == "cross_paper_microdata_reuse":
                ds_a = str(params.get("dataset_a_source_id") or "")
                ds_b = str(params.get("dataset_b_source_id") or "")
                if ds_a not in sources:
                    return {}, errors + [f"Gate A: portfolio_reuse(cross_paper_microdata_reuse) missing dataset_a_source_id {ds_a!r}"]
                if ds_b not in sources:
                    return {}, errors + [f"Gate A: portfolio_reuse(cross_paper_microdata_reuse) missing dataset_b_source_id {ds_b!r}"]
                res = verify_portfolio_reuse(
                    mode=pr_mode,
                    dataset_a_bytes=sources[ds_a],
                    dataset_b_bytes=sources[ds_b],
                    dataset_a_filename=str(params.get("dataset_a_filename") or "paper_a.dta"),
                    dataset_b_filename=str(params.get("dataset_b_filename") or "paper_b.dta"),
                    paper_a_id=str(params.get("paper_a_id") or ""),
                    paper_b_id=str(params.get("paper_b_id") or ""),
                    disjoint_cohorts_verified=bool(params.get("disjoint_cohorts_verified", True)),
                    min_shared_rows=int(params.get("min_shared_rows", 15)),
                    min_r2_affine=float(params.get("min_r2_affine", 0.9999)),
                    min_distinct_values=int(params.get("min_distinct_values", 8)),
                )
            else:
                res = verify_portfolio_reuse(**params)
        elif ctype == "plot_geometry":
            pg_mode = str(params.get("mode") or "dot_and_error_bars").strip().lower()
            if pg_mode == "bar_label_pixel_ratio":
                res = verify_bar_label_geometry(
                    bars=list(params.get("bars") or []),
                    axis_zero_px=float(params["axis_zero_px"]),
                    axis_max_px=float(params["axis_max_px"]),
                    axis_max_value=float(params["axis_max_value"]),
                    axis_zero_value=float(params.get("axis_zero_value", 0.0)),
                    pixel_tol_px=float(params.get("pixel_tol_px", 4.0)),
                )
            else:
                pg_params = {k: v for k, v in params.items() if k != "mode"}
                res = verify_plot_geometry(**pg_params)
        elif ctype == "paper_code_drift":
            pcd_mode = str(params.get("mode") or "config_set_mismatch").strip().lower()
            code_sid = str(params.get("code_source_id") or "")
            tree_sid = str(params.get("tree_source_id") or "")
            code_text = ""
            tree_obj: dict[str, Any] | None = None
            if pcd_mode in ("config_set_mismatch", "parameter_or_logic_contradiction"):
                if code_sid not in sources:
                    return {}, errors + [f"Gate A: paper_code_drift ({pcd_mode}) missing code_source_id {code_sid!r} in sources"]
                code_text = sources[code_sid].decode("utf-8", errors="replace")
            elif pcd_mode == "missing_release_artifact":
                if tree_sid not in sources:
                    return {}, errors + [f"Gate A: paper_code_drift (missing_release_artifact) missing tree_source_id {tree_sid!r} in sources"]
                tree_obj = json.loads(sources[tree_sid].decode("utf-8"))
            res = verify_paper_code_drift(
                mode=pcd_mode,
                repo=str(params.get("repo") or ""),
                commit_sha=str(params.get("commit_sha") or ""),
                file_path=str(params.get("file_path") or ""),
                code_file_text=code_text,
                line_start=params.get("line_start"),
                line_end=params.get("line_end"),
                paper_quote=str((locator or {}).get("verbatim_quote") or params.get("paper_quote") or ""),
                paper_claimed_items=params.get("paper_claimed_items"),
                paper_excluded_items=params.get("paper_excluded_items"),
                case_insensitive=bool(params.get("case_insensitive", True)),
                min_discrepancy_count=int(params.get("min_discrepancy_count", 1)),
                paper_value=params.get("paper_value"),
                code_numeric_pattern=str(params.get("code_numeric_pattern") or ""),
                rel_tol=float(params.get("rel_tol", 0.01)),
                abs_tol=float(params.get("abs_tol", 1e-6)),
                required_code_substrings=params.get("required_code_substrings"),
                forbidden_override_substrings=params.get("forbidden_override_substrings"),
                paper_claim_contradicted=bool(params.get("paper_claim_contradicted", True)),
                repo_tree_obj=tree_obj,
                script_path=str(params.get("script_path") or ""),
                expected_artifact_globs=params.get("expected_artifact_globs"),
            )
        elif ctype == "structural_isomorphism":
            si_mode = str(params.get("mode") or "retracted_citation_dependency").strip().lower()
            if si_mode == "retracted_citation_dependency":
                canon_sid = str(params.get("canonical_source_id") or "")
                if canon_sid not in sources:
                    return {}, errors + [f"Gate A: structural_isomorphism missing canonical_source_id {canon_sid!r} in sources"]
                canon_obj = json.loads(sources[canon_sid].decode("utf-8"))
                res = verify_structural_isomorphism(
                    mode=si_mode,
                    cited_entry_quote=str((locator or {}).get("verbatim_quote") or params.get("cited_entry_quote") or ""),
                    cited_doi=str(params.get("cited_doi") or ""),
                    canonical_retraction_obj=canon_obj,
                    target_pub_year=int(params.get("target_pub_year") or 0),
                    retraction_notice_year=params.get("retraction_notice_year"),
                    citation_context_quote=str(params.get("citation_context_quote") or ""),
                    meta_analysis_flip_confirmed=bool(params.get("meta_analysis_flip_confirmed", False)),
                )
            else:
                res = verify_structural_isomorphism(**params)
        elif ctype == "baseline_carlisle":
            res = verify_baseline_table_carlisle(**params)
        elif ctype == "subpanel_duplication":
            img_a, err_a = _resolve_image_param(
                sources,
                cache_dir,
                str(params.get("img_a_source_id") or ""),
                str(params.get("img_a") or ""),
            )
            img_b, err_b = _resolve_image_param(
                sources,
                cache_dir,
                str(params.get("img_b_source_id") or ""),
                str(params.get("img_b") or ""),
            )
            if img_a is None or img_b is None:
                return {}, errors + [f"Gate A: subpanel_duplication {err_a or err_b}"]
            res = verify_subpanel_duplication(
                img_a_path=img_a,
                box_a=tuple(params["box_a"]) if params.get("box_a") else None,
                img_b_path=img_b,
                box_b=tuple(params["box_b"]) if params.get("box_b") else None,
                ssim_threshold=float(params.get("ssim_threshold", 0.82)),
                min_inliers=int(params.get("min_inliers", 12)),
                allow_inversion=bool(params.get("allow_inversion", True)),
                allow_scale_warp=bool(params.get("allow_scale_warp", True)),
                channel_mode=str(params.get("channel_mode") or "auto"),
                hp_ncc_threshold=float(params.get("hp_ncc_threshold", 0.58)),
            )
        elif ctype == "regression_consistency":
            res = verify_regression_parameter(**params)
        elif ctype == "synthetic_data_forensics":
            res = verify_synthetic_data_forensics(**params)
        elif ctype == "evidential_fragility":
            combined_quotes = " ".join(anchored_quotes).replace("\u2212", "-")
            ef_mode = str(params.get("mode") or "p_curve").strip().lower()
            if ef_mode == "p_curve":
                for ft in params.get("focal_tests") or []:
                    sv_abs = abs(float(ft.get("stat_value", 0.0)))
                    sv_tokens = {
                        f"{sv_abs:g}",
                        f"{sv_abs:.2f}",
                        f"{sv_abs:.3f}",
                        f"{sv_abs:.1f}",
                        str(ft.get("stat_value")).lstrip("-"),
                    }
                    if combined_quotes and not any(tok in combined_quotes for tok in sv_tokens if tok):
                        errors.append(
                            f"Gate A: evidential_fragility stat_value {ft.get('stat_value')} ({ft.get('label')}) not found in anchored verbatim quotes"
                        )
            elif ef_mode == "fragility_index":
                tbl = params.get("table_2x2") or []
                if len(tbl) == 2 and len(tbl[0]) == 2 and len(tbl[1]) == 2 and combined_quotes:
                    e1, ne1 = int(tbl[0][0]), int(tbl[0][1])
                    e2, ne2 = int(tbl[1][0]), int(tbl[1][1])
                    for tok in (str(e1), str(e2)):
                        if tok not in combined_quotes:
                            errors.append(
                                f"Gate A: evidential_fragility event count {tok} not found in anchored verbatim quotes"
                            )
                    for row_tot, non_ev in ((e1 + ne1, ne1), (e2 + ne2, ne2)):
                        if str(row_tot) not in combined_quotes and str(non_ev) not in combined_quotes:
                            errors.append(
                                f"Gate A: evidential_fragility arm total/non-event ({row_tot}/{non_ev}) not found in anchored verbatim quotes"
                            )
            res = verify_evidential_fragility(**params)
        elif ctype == "citation_forensics":
            canon_sid = str(params.get("canonical_source_id") or "")
            if canon_sid not in sources:
                return {}, errors + [f"Gate A: citation_forensics missing canonical_source_id {canon_sid!r} in sources"]
            canon_obj = json.loads(sources[canon_sid].decode("utf-8"))
            res = verify_citation_forensics(
                cited_entry_quote=str((locator or {}).get("verbatim_quote") or params.get("cited_entry_quote") or ""),
                cited_doi=str(params.get("cited_doi") or ""),
                claimed_author_surnames=list(params.get("claimed_author_surnames") or []),
                claimed_title=str(params.get("claimed_title") or ""),
                canonical_openalex_obj=canon_obj,
            )
        elif ctype == "citation_claim_integrity":
            canon_sid = str(params.get("canonical_source_id") or "")
            if canon_sid not in sources:
                return {}, errors + [f"Gate A: citation_claim_integrity missing canonical_source_id {canon_sid!r} in sources"]
            raw_canon = sources[canon_sid]
            if raw_canon.lstrip().startswith(b"{"):
                canon_obj = json.loads(raw_canon.decode("utf-8"))
            elif raw_canon.lstrip().startswith(b"<"):
                c_root = etree.fromstring(raw_canon, parser=etree.XMLParser(recover=True))
                canon_obj = {
                    "doi": str(params.get("cited_doi") or ""),
                    "full_text": " ".join(c_root.itertext()),
                    "is_retracted": bool(params.get("canonical_is_retracted", False)),
                }
            else:
                canon_obj = {
                    "doi": str(params.get("cited_doi") or ""),
                    "full_text": raw_canon.decode("utf-8", errors="replace"),
                    "is_retracted": bool(params.get("canonical_is_retracted", False)),
                }
            res = verify_citation_claim_integrity(
                mode=str(params.get("mode") or "claim_contradiction"),
                target_citation_quote=str((locator or {}).get("verbatim_quote") or params.get("target_citation_quote") or ""),
                cited_doi=str(params.get("cited_doi") or ""),
                canonical_cited_obj=canon_obj,
                cited_verbatim_quote=str(params.get("cited_verbatim_quote") or ""),
                contradiction_kind=str(params.get("contradiction_kind") or "significance_reversal"),
                target_claimed_n=params.get("target_claimed_n"),
                cited_actual_n=params.get("cited_actual_n"),
                target_pub_year=int(params.get("target_pub_year") or 0),
                retraction_notice_year=params.get("retraction_notice_year"),
                cited_entry_quote=str(params.get("cited_entry_quote") or ""),
                meta_analysis_flip_confirmed=bool(params.get("meta_analysis_flip_confirmed", False)),
            )
        elif ctype == "version_diff":
            vd_mode = str(params.get("mode") or "text_claim_diff").strip().lower()
            if vd_mode == "working_paper_raw_data_diff":
                wp_ds_sid = str(params.get("working_paper_dataset_source_id") or "")
                pub_ds_sid = str(params.get("published_dataset_source_id") or "")
                if wp_ds_sid and wp_ds_sid not in sources:
                    return {}, errors + [f"Gate A: version_diff missing working_paper_dataset_source_id {wp_ds_sid!r} in sources"]
                if pub_ds_sid and pub_ds_sid not in sources:
                    return {}, errors + [f"Gate A: version_diff missing published_dataset_source_id {pub_ds_sid!r} in sources"]
                pub_sid_opt = str(params.get("published_source_id") or (locator or {}).get("source_id") or "")
                pub_full_text = ""
                if pub_sid_opt and pub_sid_opt in sources:
                    raw_p = sources[pub_sid_opt]
                    if raw_p.lstrip().startswith(b"<"):
                        pub_full_text = " ".join(etree.fromstring(raw_p, parser=etree.XMLParser(recover=True)).itertext())
                    elif raw_p[:5] == b"%PDF-":
                        pub_full_text = " ".join(extract_pdf_pages_text(raw_p))
                    else:
                        pub_full_text = raw_p.decode("utf-8", errors="replace")
                res = verify_working_paper_raw_data_diff(
                    working_paper_stats=params.get("working_paper_stats"),
                    published_stats=params.get("published_stats"),
                    working_paper_bytes=sources.get(wp_ds_sid) if wp_ds_sid else None,
                    working_paper_filename=str(params.get("working_paper_filename") or "wp.dta"),
                    published_bytes=sources.get(pub_ds_sid) if pub_ds_sid else None,
                    published_filename=str(params.get("published_filename") or "pub.dta"),
                    variables=params.get("variables"),
                    discloses_version_change=bool(params.get("discloses_version_change", False)),
                    published_full_text=pub_full_text,
                    n_shift_tol=float(params.get("n_shift_tol", 0.15)),
                    moment_shift_tol=float(params.get("moment_shift_tol", 0.20)),
                )
            elif vd_mode == "preprint_author_swap":
                pub_sid_opt = str(params.get("published_source_id") or (locator or {}).get("source_id") or "")
                pub_full_text = str(params.get("published_full_text") or "")
                if pub_sid_opt and pub_sid_opt in sources and not pub_full_text:
                    raw_p = sources[pub_sid_opt]
                    if raw_p.lstrip().startswith(b"<"):
                        pub_full_text = " ".join(etree.fromstring(raw_p, parser=etree.XMLParser(recover=True)).itertext())
                    elif raw_p[:5] == b"%PDF-":
                        pub_full_text = " ".join(extract_pdf_pages_text(raw_p))
                    else:
                        pub_full_text = raw_p.decode("utf-8", errors="replace")
                res = verify_preprint_author_swap(
                    preprint_authors=list(params.get("preprint_authors") or []),
                    published_authors=list(params.get("published_authors") or []),
                    discloses_authorship_change=bool(params.get("discloses_authorship_change", False)),
                    published_full_text=pub_full_text,
                    min_added_authors=int(params.get("min_added_authors", 2)),
                    min_replaced_fraction=float(params.get("min_replaced_fraction", 0.5)),
                )
            else:
                pre_sid = str(params.get("preprint_source_id") or "")
                pub_sid = str(params.get("published_source_id") or (locator or {}).get("source_id") or "")
                if pre_sid not in sources:
                    return {}, errors + [f"Gate A: version_diff missing preprint_source_id {pre_sid!r} in sources"]
                if pub_sid not in sources:
                    return {}, errors + [f"Gate A: version_diff missing published_source_id {pub_sid!r} in sources"]
                pre_loc = params.get("preprint_locator")
                pre_quote = ""
                if isinstance(pre_loc, dict):
                    ok_pre, msg_pre = verify_quote_anchor(sources[pre_sid], pre_loc)
                    if not ok_pre:
                        errors.append(f"Gate A: preprint quote anchor failed for check {check.get('id')}: {msg_pre}")
                    pre_quote = str(pre_loc.get("verbatim_quote") or "")
                elif len(anchored_quotes) >= 2:
                    pre_quote = anchored_quotes[1]
                else:
                    pre_quote = str(params.get("preprint_quote") or "")
                pub_quote = str((locator or {}).get("verbatim_quote") or params.get("published_quote") or "")
                raw_pub = sources[pub_sid]
                if raw_pub.lstrip().startswith(b"<"):
                    p_root = etree.fromstring(raw_pub, parser=etree.XMLParser(recover=True))
                    pub_full_text = " ".join(p_root.itertext())
                elif raw_pub[:5] == b"%PDF-":
                    pub_full_text = " ".join(extract_pdf_pages_text(raw_pub))
                else:
                    pub_full_text = raw_pub.decode("utf-8", errors="replace")
                res = verify_preprint_publication_drift(
                    preprint_claims=params.get("preprint_claims") or {},
                    published_claims=params.get("published_claims") or {},
                    preprint_quote=pre_quote,
                    published_quote=pub_quote,
                    published_full_text=pub_full_text,
                )
        elif ctype == "economics_forensics":
            ef_mode = str(params.get("mode") or "").strip().lower()
            if ef_mode == "event_study_pretrend_uniformity":
                res = verify_economics_forensics(
                    mode=ef_mode,
                    pretrend_estimates=list(params.get("pretrend_estimates") or []),
                    alpha_hyper=float(params.get("alpha_hyper", 0.0005)),
                    rhos=tuple(float(r) for r in (params.get("rhos") or (0.0, 0.25, 0.50))),
                )
            elif ef_mode == "synthetic_panel_trajectory":
                ds_sid = str(params.get("dataset_source_id") or "")
                if ds_sid not in sources:
                    return {}, errors + [f"Gate A: economics_forensics(synthetic_panel_trajectory) missing dataset_source_id {ds_sid!r}"]
                res = verify_economics_forensics(
                    mode=ef_mode,
                    raw_bytes=sources[ds_sid],
                    filename=str(params.get("filename") or "panel.dta"),
                    entity_col=params.get("entity_col", 0),
                    time_col=params.get("time_col", 1),
                    value_col=params.get("value_col", 2),
                    min_entities_constant_growth=int(params.get("min_entities_constant_growth", 5)),
                    min_cloned_entity_pairs=int(params.get("min_cloned_entity_pairs", 4)),
                    min_periods=int(params.get("min_periods", 4)),
                )
            elif ef_mode == "cross_table_sample_conservation":
                t_sid = str((locator or {}).get("source_id") or params.get("target_source_id") or "")
                t_full = ""
                if t_sid and t_sid in sources:
                    raw_t = sources[t_sid]
                    if raw_t[:5] == b"%PDF-":
                        t_full = " ".join(extract_pdf_pages_text(raw_t))
                    elif raw_t.lstrip().startswith(b"<"):
                        t_full = " ".join(etree.fromstring(raw_t, parser=etree.XMLParser(recover=True)).itertext())
                    else:
                        t_full = raw_t.decode("utf-8", errors="replace")
                res = verify_economics_forensics(
                    mode=ef_mode,
                    paper_quote=str((locator or {}).get("verbatim_quote") or ""),
                    paper_full_text=t_full,
                    table_a_n=params.get("table_a_n"),
                    table_b_n=params.get("table_b_n"),
                    table_a_label=str(params.get("table_a_label") or "Table 1"),
                    table_b_label=str(params.get("table_b_label") or "Table 2"),
                    discloses_sample_restriction=bool(params.get("discloses_sample_restriction", False)),
                )
            elif ef_mode == "historical_or_administrative_ground_truth":
                canon_sid = str(params.get("canonical_source_id") or "")
                if canon_sid not in sources:
                    return {}, errors + [f"Gate A: economics_forensics(historical_or_administrative_ground_truth) missing canonical_source_id {canon_sid!r}"]
                raw_c = sources[canon_sid]
                if raw_c[:5] == b"%PDF-":
                    canon_text = " ".join(extract_pdf_pages_text(raw_c))
                elif raw_c.lstrip().startswith(b"<"):
                    canon_text = " ".join(etree.fromstring(raw_c, parser=etree.XMLParser(recover=True)).itertext())
                else:
                    canon_text = raw_c.decode("utf-8", errors="replace")
                res = verify_economics_forensics(
                    mode=ef_mode,
                    paper_quote=str((locator or {}).get("verbatim_quote") or ""),
                    canonical_record_text=canon_text,
                    canonical_quote=str(params.get("canonical_quote") or ""),
                    claimed_count=params.get("claimed_count"),
                    canonical_ceiling_count=params.get("canonical_ceiling_count"),
                    claimed_effective_year=params.get("claimed_effective_year"),
                    canonical_effective_year=params.get("canonical_effective_year"),
                    claimed_eligible_units=params.get("claimed_eligible_units"),
                    canonical_eligible_units=params.get("canonical_eligible_units"),
                )
            else:
                return {}, errors + [f"Gate A: unsupported economics_forensics mode {ef_mode!r}"]
        elif ctype == "document_provenance":
            doc_sid = str(params.get("document_source_id") or (locator or {}).get("source_id") or "")
            if doc_sid not in sources:
                return {}, errors + [f"Gate A: document_provenance missing document_source_id {doc_sid!r} in sources"]
            res = verify_document_provenance(
                raw_bytes=sources[doc_sid],
                filename=str(params.get("filename") or "document.pdf"),
                claimed_origin_year=params.get("claimed_origin_year"),
                claimed_raw_archival_scan=bool(params.get("claimed_raw_archival_scan", False)),
            )
        elif ctype == "pdf_vector_forensics":
            pv_mode = str(params.get("mode") or "").strip().lower()
            if pv_mode == "vector_curve_cloning":
                pdf_sid = str(params.get("pdf_source_id") or "")
                if pdf_sid and pdf_sid not in sources:
                    return {}, errors + [f"Gate A: pdf_vector_forensics missing pdf_source_id {pdf_sid!r}"]
                res = verify_pdf_vector_forensics(
                    mode=pv_mode,
                    pdf_bytes=sources.get(pdf_sid) if pdf_sid else None,
                    curves=params.get("curves"),
                    min_vertices=int(params.get("min_vertices", 25)),
                    min_abs_r=float(params.get("min_abs_r", 0.999)),
                    window_size=int(params.get("window_size", 24)),
                )
            elif pv_mode == "pdf_xobject_or_mask_tamper":
                pdf_sid = str(params.get("pdf_source_id") or (locator or {}).get("source_id") or "")
                if pdf_sid not in sources:
                    return {}, errors + [f"Gate A: pdf_vector_forensics missing pdf_source_id {pdf_sid!r}"]
                res = verify_pdf_vector_forensics(
                    mode=pv_mode,
                    pdf_bytes=sources[pdf_sid],
                    min_xobject_bytes=int(params.get("min_xobject_bytes", 2048)),
                )
            elif pv_mode == "jcamp_spectral_cloning":
                sp_sid = str(params.get("spectrum_source_id") or "")
                if sp_sid not in sources:
                    return {}, errors + [f"Gate A: pdf_vector_forensics missing spectrum_source_id {sp_sid!r}"]
                res = verify_pdf_vector_forensics(
                    mode=pv_mode,
                    raw_bytes=sources[sp_sid],
                    window_size=int(params.get("window_size", 30)),
                    min_flatline_run=int(params.get("min_flatline_run", 40)),
                )
            else:
                return {}, errors + [f"Gate A: unsupported pdf_vector_forensics mode {pv_mode!r}"]
        elif ctype == "bio_reagent_forensics":
            br_mode = str(params.get("mode") or "").strip().lower()
            if br_mode == "nucleotide_reagent_mismatch":
                t_seq_sid = str(params.get("target_sequence_source_id") or "")
                a_seq_sid = str(params.get("actual_hit_sequence_source_id") or "")
                t_seq = sources[t_seq_sid].decode("utf-8", errors="replace") if (t_seq_sid and t_seq_sid in sources) else str(params.get("canonical_target_sequence") or "")
                a_seq = sources[a_seq_sid].decode("utf-8", errors="replace") if (a_seq_sid and a_seq_sid in sources) else str(params.get("canonical_actual_hit_sequence") or "")
                res = verify_bio_reagent_forensics(
                    mode=br_mode,
                    reagent_kind=str(params.get("reagent_kind") or "primer_pair"),
                    claimed_gene=str(params.get("claimed_gene") or ""),
                    claimed_species=str(params.get("claimed_species") or "Homo sapiens"),
                    forward_seq=str(params.get("forward_seq") or ""),
                    reverse_seq=str(params.get("reverse_seq") or ""),
                    reagent_seq=str(params.get("reagent_seq") or ""),
                    canonical_target_sequence=t_seq,
                    canonical_actual_hit_sequence=a_seq,
                    actual_hit_gene=str(params.get("actual_hit_gene") or ""),
                    claimed_amplicon_bp=params.get("claimed_amplicon_bp"),
                    claimed_non_targeting_control=bool(params.get("claimed_non_targeting_control", False)),
                    min_match_nt=int(params.get("min_match_nt", 18)),
                )
            elif br_mode == "misidentified_cell_line":
                t_sid = str((locator or {}).get("source_id") or params.get("target_source_id") or "")
                t_full = ""
                if t_sid and t_sid in sources:
                    raw_t = sources[t_sid]
                    if raw_t[:5] == b"%PDF-":
                        t_full = " ".join(extract_pdf_pages_text(raw_t))
                    elif raw_t.lstrip().startswith(b"<"):
                        t_full = " ".join(etree.fromstring(raw_t, parser=etree.XMLParser(recover=True)).itertext())
                    else:
                        t_full = raw_t.decode("utf-8", errors="replace")
                cs_sid = str(params.get("cellosaurus_source_id") or "")
                cs_obj = json.loads(sources[cs_sid].decode("utf-8")) if (cs_sid and cs_sid in sources) else None
                res = verify_bio_reagent_forensics(
                    mode=br_mode,
                    cell_line_name=str(params.get("cell_line_name") or ""),
                    claimed_tissue_or_cancer=str(params.get("claimed_tissue_or_cancer") or ""),
                    paper_full_text=t_full,
                    discloses_misidentification=bool(params.get("discloses_misidentification", False)),
                    cellosaurus_record_obj=cs_obj,
                )
            elif br_mode == "geo_sra_accession_mismatch":
                acc_sid = str(params.get("accession_source_id") or "")
                if acc_sid not in sources:
                    return {}, errors + [f"Gate A: bio_reagent_forensics missing accession_source_id {acc_sid!r}"]
                acc_obj = json.loads(sources[acc_sid].decode("utf-8"))
                res = verify_bio_reagent_forensics(
                    mode=br_mode,
                    accession=str(params.get("accession") or acc_obj.get("accession") or ""),
                    canonical_record_obj=acc_obj,
                    claimed_sample_n=params.get("claimed_sample_n"),
                    claimed_organism=str(params.get("claimed_organism") or ""),
                    claimed_tissue_or_disease=str(params.get("claimed_tissue_or_disease") or ""),
                    discloses_subset=bool(params.get("discloses_subset", False)),
                )
            else:
                return {}, errors + [f"Gate A: unsupported bio_reagent_forensics mode {br_mode!r}"]
        elif ctype == "clinical_psych_algebra":
            cp_mode = str(params.get("mode") or "").strip().lower()
            if cp_mode == "survey_sort_and_timestamp_tamper":
                ds_sid = str(params.get("dataset_source_id") or "")
                if ds_sid not in sources:
                    return {}, errors + [f"Gate A: clinical_psych_algebra missing dataset_source_id {ds_sid!r}"]
                res = verify_clinical_psych_algebra(
                    mode=cp_mode,
                    raw_bytes=sources[ds_sid],
                    filename=str(params.get("filename") or "survey.csv"),
                    id_col=params.get("id_col"),
                    start_col=params.get("start_col"),
                    end_col=params.get("end_col"),
                    duration_col=params.get("duration_col"),
                    item_count=int(params.get("item_count") or 0),
                    check_independent_column_sort=bool(params.get("check_independent_column_sort", True)),
                )
            else:
                res = verify_clinical_psych_algebra(**params)
        elif ctype == "stem_metrics_forensics":
            sm_mode = str(params.get("mode") or "").strip().lower()
            if sm_mode == "notebook_and_split_integrity":
                nb_sid = str(params.get("notebook_source_id") or "")
                tr_sid = str(params.get("train_source_id") or "")
                te_sid = str(params.get("test_source_id") or "")
                if nb_sid and nb_sid not in sources:
                    return {}, errors + [f"Gate A: stem_metrics_forensics missing notebook_source_id {nb_sid!r}"]
                if tr_sid and tr_sid not in sources:
                    return {}, errors + [f"Gate A: stem_metrics_forensics missing train_source_id {tr_sid!r}"]
                if te_sid and te_sid not in sources:
                    return {}, errors + [f"Gate A: stem_metrics_forensics missing test_source_id {te_sid!r}"]
                res = verify_stem_metrics_forensics(
                    mode=sm_mode,
                    ipynb_bytes=sources.get(nb_sid) if nb_sid else None,
                    train_bytes=sources.get(tr_sid) if tr_sid else None,
                    test_bytes=sources.get(te_sid) if te_sid else None,
                    train_filename=str(params.get("train_filename") or "train.csv"),
                    test_filename=str(params.get("test_filename") or "test.csv"),
                    min_overlap_rows=int(params.get("min_overlap_rows", 5)),
                    min_overlap_fraction=float(params.get("min_overlap_fraction", 0.01)),
                )
            elif sm_mode == "copied_baseline_table_drift":
                pr_sid = str(params.get("prior_source_id") or "")
                if pr_sid not in sources:
                    return {}, errors + [f"Gate A: stem_metrics_forensics missing prior_source_id {pr_sid!r}"]
                raw_p = sources[pr_sid]
                if raw_p[:5] == b"%PDF-":
                    pr_text = " ".join(extract_pdf_pages_text(raw_p))
                elif raw_p.lstrip().startswith(b"<"):
                    pr_text = " ".join(etree.fromstring(raw_p, parser=etree.XMLParser(recover=True)).itertext())
                else:
                    pr_text = raw_p.decode("utf-8", errors="replace")
                res = verify_stem_metrics_forensics(
                    mode=sm_mode,
                    prior_paper_text=pr_text,
                    comparisons=list(params.get("comparisons") or []),
                    score_tol=float(params.get("score_tol", 0.5)),
                    discloses_reimplementation=bool(params.get("discloses_reimplementation", False)),
                )
            elif sm_mode == "chemical_stoichiometry_and_hrms":
                cif_sid = str(params.get("cif_source_id") or "")
                if cif_sid and cif_sid not in sources:
                    return {}, errors + [f"Gate A: stem_metrics_forensics missing cif_source_id {cif_sid!r}"]
                res = verify_stem_metrics_forensics(
                    mode=sm_mode,
                    formula=str(params.get("formula") or ""),
                    reported_elemental_pct=params.get("reported_elemental_pct"),
                    elemental_tol_pct=float(params.get("elemental_tol_pct", 0.45)),
                    hrms_ion=str(params.get("hrms_ion") or "[M+H]+"),
                    reported_hrms_mz=params.get("reported_hrms_mz"),
                    hrms_tol_ppm=float(params.get("hrms_tol_ppm", 10.0)),
                    cif_bytes=sources.get(cif_sid) if cif_sid else None,
                    reported_cif_r_factor=params.get("reported_cif_r_factor"),
                )
            else:
                res = verify_stem_metrics_forensics(**params)
        elif ctype == "archival_humanities_forensics":
            ah_mode = str(params.get("mode") or "").strip().lower()
            if ah_mode == "cross_language_citation_and_entity_overlap":
                pr_sid = str(params.get("prior_source_id") or "")
                if pr_sid not in sources:
                    return {}, errors + [f"Gate A: archival_humanities_forensics missing prior_source_id {pr_sid!r}"]
                raw_pr = sources[pr_sid]
                if raw_pr[:5] == b"%PDF-":
                    pr_text = " ".join(extract_pdf_pages_text(raw_pr))
                elif raw_pr.lstrip().startswith(b"<"):
                    pr_text = " ".join(etree.fromstring(raw_pr, parser=etree.XMLParser(recover=True)).itertext())
                else:
                    pr_text = raw_pr.decode("utf-8", errors="replace")
                t_sid = str((locator or {}).get("source_id") or params.get("target_source_id") or "")
                t_full = ""
                if t_sid and t_sid in sources:
                    raw_t = sources[t_sid]
                    t_full = " ".join(extract_pdf_pages_text(raw_t)) if raw_t[:5] == b"%PDF-" else raw_t.decode("utf-8", errors="replace")
                res = verify_archival_humanities_forensics(
                    mode=ah_mode,
                    target_passage=str((locator or {}).get("verbatim_quote") or params.get("target_passage") or ""),
                    prior_foreign_passage=str(params.get("prior_foreign_passage") or pr_text),
                    target_pub_year=int(params["target_pub_year"]),
                    prior_pub_year=int(params["prior_pub_year"]),
                    prior_author_surnames=list(params.get("prior_author_surnames") or []),
                    shared_authors=params.get("shared_authors"),
                    target_full_text=t_full,
                    prior_work_title_anchor=str(params.get("prior_work_title_anchor") or ""),
                    explicit_target_sequence=params.get("explicit_target_sequence"),
                    explicit_prior_sequence=params.get("explicit_prior_sequence"),
                    min_lcs=int(params.get("min_lcs", 7)),
                )
            elif ah_mode == "primary_source_quote_verification":
                canon_sid = str(params.get("canonical_source_id") or "")
                if canon_sid not in sources:
                    return {}, errors + [f"Gate A: archival_humanities_forensics missing canonical_source_id {canon_sid!r}"]
                raw_c = sources[canon_sid]
                if raw_c[:5] == b"%PDF-":
                    c_text = " ".join(extract_pdf_pages_text(raw_c))
                elif raw_c.lstrip().startswith(b"<"):
                    c_text = " ".join(etree.fromstring(raw_c, parser=etree.XMLParser(recover=True)).itertext())
                else:
                    c_text = raw_c.decode("utf-8", errors="replace")
                res = verify_archival_humanities_forensics(
                    mode=ah_mode,
                    claimed_quote=str(params.get("claimed_quote") or (locator or {}).get("verbatim_quote") or ""),
                    canonical_primary_source_text=c_text,
                    claimed_source_year=params.get("claimed_source_year"),
                    canonical_source_year=params.get("canonical_source_year"),
                    min_quote_tokens=int(params.get("min_quote_tokens", 8)),
                )
            else:
                return {}, errors + [f"Gate A: unsupported archival_humanities_forensics mode {ah_mode!r}"]
        elif ctype == "spinbot_plagiarism":
            prior_sid = str(params.get("prior_source_id") or "")
            if prior_sid not in sources:
                return {}, errors + [f"Gate A: spinbot_plagiarism missing prior_source_id {prior_sid!r} in sources"]
            prior_raw = sources[prior_sid]
            prior_obj = json.loads(prior_raw.decode("utf-8"))
            prior_passage = str(prior_obj.get("abstract_text") or "")
            prior_pub_year = int(prior_obj.get("publication_year") or params.get("prior_pub_year") or 0)
            target_passage = str((locator or {}).get("verbatim_quote") or "")
            res = verify_spinbot_plagiarism(
                target_passage=target_passage,
                prior_passage=prior_passage,
                target_pub_year=int(params["target_pub_year"]),
                prior_pub_year=prior_pub_year,
                shared_authors=list(params.get("shared_authors") or []),
                documented_synonym_pairs=list(params.get("documented_synonym_pairs") or []),
                retained_anchor_tokens=list(params.get("retained_anchor_tokens") or []),
                first_person_appropriation_tokens=params.get("first_person_appropriation_tokens"),
                min_synonym_pairs=int(params.get("min_synonym_pairs", 4)),
                min_retained_anchors=int(params.get("min_retained_anchors", 4)),
            )
        elif ctype == "law_review_overlap":
            target_sid = str((locator or {}).get("source_id") or params.get("target_source_id") or "")
            if target_sid not in sources:
                return {}, errors + [f"Gate A: law_review_overlap missing target source {target_sid!r}"]
            prior_sid = str(params.get("prior_source_id") or "")
            if prior_sid not in sources:
                return {}, errors + [f"Gate A: law_review_overlap missing prior_source_id {prior_sid!r} in sources"]
            prior_kind = str(params.get("prior_source_kind") or "oa_pdf").lower()
            prior_quote = str(params.get("prior_passage_quote") or "").strip()
            prior_pub_year = int(params.get("prior_pub_year") or 0)
            if prior_kind == "openalex_canonical_json":
                prior_obj = json.loads(sources[prior_sid].decode("utf-8"))
                if not prior_pub_year:
                    prior_pub_year = int(prior_obj.get("publication_year") or 0)
                if not prior_quote:
                    prior_quote = str(prior_obj.get("abstract_text") or prior_obj.get("title") or "")
            prior_loc: dict[str, Any] = {
                "source_kind": prior_kind,
                "verbatim_quote": prior_quote,
            }
            if params.get("prior_page_start") is not None:
                prior_loc["page_start"] = params.get("prior_page_start")
            if params.get("prior_page_end") is not None:
                prior_loc["page_end"] = params.get("prior_page_end")
            if params.get("prior_xpath"):
                prior_loc["xpath"] = params.get("prior_xpath")
            ok_prior, msg_prior = verify_quote_anchor(sources[prior_sid], prior_loc)
            if not ok_prior:
                errors.append(f"Gate A: prior passage anchor failed for check {check.get('id')}: {msg_prior}")
            raw_target = sources[target_sid]
            if raw_target[:5] == b"%PDF-":
                t_pdf_bytes: bytes | None = raw_target
                t_full_text = ""
            else:
                t_pdf_bytes = None
                if raw_target.lstrip().startswith(b"<"):
                    xml_root = etree.fromstring(raw_target, parser=etree.XMLParser(recover=True))
                    t_full_text = " ".join(xml_root.itertext())
                else:
                    t_full_text = raw_target.decode("utf-8", errors="replace")
            default_cutoff = 2022 if track == "humanities" else 2015
            res = verify_law_review_overlap(
                target_passage=str((locator or {}).get("verbatim_quote") or ""),
                prior_passage=prior_quote,
                target_pub_year=int(params["target_pub_year"]),
                prior_pub_year=prior_pub_year,
                shared_authors=list(params.get("shared_authors") or []),
                prior_author_surnames=list(params.get("prior_author_surnames") or []),
                prior_work_title_anchor=str(params.get("prior_work_title_anchor") or ""),
                target_pdf_bytes=t_pdf_bytes,
                target_full_text=t_full_text,
                target_page_start=(locator or {}).get("page_start"),
                target_page_end=(locator or {}).get("page_end"),
                max_historical_pub_year=int(params.get("max_historical_pub_year", default_cutoff)),
                min_passage_words=int(params.get("min_passage_words", 35)),
                min_contiguous_words=int(params.get("min_contiguous_words", 25)),
                check_mode=str(params.get("check_mode") or "unattributed_overlap"),
                allow_pawn_sacrifice=bool(params.get("allow_pawn_sacrifice", False)),
            )
        elif ctype == "bluebook_footnote_laundering":
            target_sid = str((locator or {}).get("source_id") or params.get("target_source_id") or "")
            if target_sid not in sources:
                return {}, errors + [f"Gate A: bluebook_footnote_laundering missing target source {target_sid!r}"]
            prior_sid = str(params.get("prior_source_id") or "")
            if prior_sid not in sources:
                return {}, errors + [f"Gate A: bluebook_footnote_laundering missing prior_source_id {prior_sid!r} in sources"]
            prior_kind = str(params.get("prior_source_kind") or "oa_pdf").lower()
            prior_quote = str(params.get("prior_footnote_quote") or params.get("prior_passage_quote") or "").strip()
            prior_loc: dict[str, Any] = {
                "source_kind": prior_kind,
                "verbatim_quote": prior_quote,
            }
            if params.get("prior_page_start") is not None:
                prior_loc["page_start"] = params.get("prior_page_start")
            if params.get("prior_page_end") is not None:
                prior_loc["page_end"] = params.get("prior_page_end")
            if params.get("prior_xpath"):
                prior_loc["xpath"] = params.get("prior_xpath")
            ok_prior, msg_prior = verify_quote_anchor(sources[prior_sid], prior_loc)
            if not ok_prior:
                errors.append(f"Gate A: prior footnote anchor failed for check {check.get('id')}: {msg_prior}")
            raw_target = sources[target_sid]
            if raw_target[:5] == b"%PDF-":
                t_full_text = "\n".join(extract_pdf_pages_text(raw_target))
            elif raw_target.lstrip().startswith(b"<"):
                xml_root = etree.fromstring(raw_target, parser=etree.XMLParser(recover=True))
                t_full_text = " ".join(xml_root.itertext())
            else:
                t_full_text = raw_target.decode("utf-8", errors="replace")
            default_cutoff = 2022 if track == "humanities" else 2015
            res = verify_bluebook_footnote_laundering(
                target_passage=str((locator or {}).get("verbatim_quote") or ""),
                prior_passage=prior_quote,
                target_pub_year=int(params["target_pub_year"]),
                prior_pub_year=int(params["prior_pub_year"]),
                shared_authors=list(params.get("shared_authors") or []),
                prior_author_surnames=list(params.get("prior_author_surnames") or []),
                prior_work_title_anchor=str(params.get("prior_work_title_anchor") or ""),
                target_full_text=t_full_text,
                local_fn_window=str(params.get("local_fn_window") or ""),
                max_historical_pub_year=int(params.get("max_historical_pub_year", default_cutoff)),
                min_lcs=int(params.get("min_lcs", 6)),
                min_window_ratio=float(params.get("min_window_ratio", 0.70)),
                min_parenthetical_lcs=int(params.get("min_parenthetical_lcs", 4)),
                min_parenthetical_jaccard=float(params.get("min_parenthetical_jaccard", 0.45)),
                documented_shared_errors=params.get("documented_shared_errors"),
            )
        elif ctype == "legal_authority_misquotation":
            case_sid = str(params.get("case_source_id") or "")
            if case_sid not in sources:
                return {}, errors + [f"Gate A: legal_authority_misquotation missing case_source_id {case_sid!r} in sources"]
            canon_case = json.loads(sources[case_sid].decode("utf-8"))
            default_cutoff = 2022 if track == "humanities" else 2015
            res = verify_legal_authority_misquotation(
                mode=str(params.get("mode") or "pin_cite_out_of_bounds"),
                target_quote=str((locator or {}).get("verbatim_quote") or params.get("target_quote") or ""),
                canonical_case_obj=canon_case,
                cited_volume=str(params.get("cited_volume") or ""),
                cited_first_page=str(params.get("cited_first_page") or ""),
                claimed_pin_page=params.get("claimed_pin_page"),
                claimed_case_quote=str(params.get("claimed_case_quote") or ""),
                target_pub_year=int(params.get("target_pub_year") or 0),
                max_historical_pub_year=int(params.get("max_historical_pub_year", default_cutoff)),
            )
        elif ctype == "legal_coi_and_recycling":
            target_sid = str((locator or {}).get("source_id") or params.get("target_source_id") or "")
            if target_sid not in sources:
                return {}, errors + [f"Gate A: legal_coi_and_recycling missing target source {target_sid!r}"]
            raw_target = sources[target_sid]
            if raw_target[:5] == b"%PDF-":
                t_full_text = "\n".join(extract_pdf_pages_text(raw_target))
            elif raw_target.lstrip().startswith(b"<"):
                xml_root = etree.fromstring(raw_target, parser=etree.XMLParser(recover=True))
                t_full_text = " ".join(xml_root.itertext())
            else:
                t_full_text = raw_target.decode("utf-8", errors="replace")
            mode_val = str(params.get("mode") or "undisclosed_case_counsel_coi").strip().lower()
            canon_case: dict[str, Any] | None = None
            prior_full_text = ""
            case_sid = str(params.get("case_source_id") or "")
            if case_sid:
                if case_sid not in sources:
                    return {}, errors + [f"Gate A: legal_coi_and_recycling missing case_source_id {case_sid!r} in sources"]
                canon_case = json.loads(sources[case_sid].decode("utf-8"))
            elif mode_val == "undisclosed_case_counsel_coi":
                return {}, errors + ["Gate A: legal_coi_and_recycling undisclosed_case_counsel_coi requires case_source_id"]
            prior_sid = str(params.get("prior_source_id") or "")
            if prior_sid:
                if prior_sid not in sources:
                    return {}, errors + [f"Gate A: legal_coi_and_recycling missing prior_source_id {prior_sid!r} in sources"]
                raw_prior = sources[prior_sid]
                if raw_prior[:5] == b"%PDF-":
                    prior_full_text = "\n".join(extract_pdf_pages_text(raw_prior))
                elif raw_prior.lstrip().startswith(b"<"):
                    p_root = etree.fromstring(raw_prior, parser=etree.XMLParser(recover=True))
                    prior_full_text = " ".join(p_root.itertext())
                else:
                    prior_full_text = raw_prior.decode("utf-8", errors="replace")
            elif mode_val == "undisclosed_duplicate_or_brief_recycling":
                return {}, errors + ["Gate A: legal_coi_and_recycling undisclosed_duplicate_or_brief_recycling requires prior_source_id"]
            default_cutoff = 2022 if track == "humanities" else 2015
            res = verify_legal_coi_and_recycling(
                mode=mode_val,
                target_pub_year=int(params["target_pub_year"]),
                max_historical_pub_year=int(params.get("max_historical_pub_year", default_cutoff)),
                author_full_name=str(params.get("author_full_name") or ""),
                author_identifying_anchor=str(params.get("author_identifying_anchor") or ""),
                case_discussion_quote=str((locator or {}).get("verbatim_quote") or params.get("case_discussion_quote") or ""),
                star_footnote_text=str(params.get("star_footnote_text") or ""),
                target_full_text=t_full_text,
                canonical_case_obj=canon_case,
                prior_full_text=prior_full_text,
                prior_pub_year=int(params.get("prior_pub_year") or 0),
                shared_author_surname=str(params.get("shared_author_surname") or ""),
                prior_title_anchor=str(params.get("prior_title_anchor") or ""),
                prior_venue_or_docket_anchor=str(params.get("prior_venue_or_docket_anchor") or ""),
                min_matched_words=int(params.get("min_matched_words", 250)),
                min_overlap_ratio=float(params.get("min_overlap_ratio", 0.35)),
            )
        elif ctype == "funding_coi":
            target_sid = str((locator or {}).get("source_id") or params.get("target_source_id") or "")
            if target_sid not in sources:
                return {}, errors + [f"Gate A: funding_coi missing target source {target_sid!r}"]
            comp_sid = str(params.get("comparator_source_id") or "")
            comp_bytes = sources.get(comp_sid) if comp_sid else None
            if comp_sid and comp_bytes is None:
                return {}, errors + [f"Gate A: funding_coi missing comparator_source_id {comp_sid!r}"]
            cms_sid = str(params.get("cms_source_id") or "")
            cms_bytes = sources.get(cms_sid) if cms_sid else None
            if cms_sid and cms_bytes is None:
                return {}, errors + [f"Gate A: funding_coi missing cms_source_id {cms_sid!r}"]
            pat_sid = str(params.get("patent_source_id") or "")
            pat_bytes = sources.get(pat_sid) if pat_sid else None
            if pat_sid and pat_bytes is None:
                return {}, errors + [f"Gate A: funding_coi missing patent_source_id {pat_sid!r}"]
            res = verify_undisclosed_coi(
                target_xml_bytes=sources[target_sid],
                claimed_no_coi_quote=str((locator or {}).get("verbatim_quote") or params.get("claimed_no_coi_quote") or ""),
                check_mode=str(params.get("check_mode") or "intra_xml_industry_funder_omission"),
                expected_fundref_id=str(params.get("expected_fundref_id") or ""),
                industry_parent_terms=params.get("industry_parent_terms"),
                comparator_xml_bytes=comp_bytes,
                shared_orcid=str(params.get("shared_orcid") or ""),
                comparator_coi_quote=str(params.get("comparator_coi_quote") or ""),
                undisclosed_entity_terms=params.get("undisclosed_entity_terms"),
                shared_author_surname=str(params.get("shared_author_surname") or ""),
                cms_payments_json_bytes=cms_bytes,
                author_npi=str(params.get("author_npi") or ""),
                manufacturer_terms=params.get("manufacturer_terms"),
                intervention_terms=params.get("intervention_terms"),
                min_payment_usd=float(params.get("min_payment_usd", 5000.0)),
                paper_pub_year=params.get("paper_pub_year"),
                patent_record_json_bytes=pat_bytes,
                paper_submission_or_pub_date=str(params.get("paper_submission_or_pub_date") or ""),
            )
        elif ctype == "table_ratio_and_subgroup":
            res = verify_table_ratio_and_subgroup(**params)
        elif ctype == "llm_and_reference_forensics":
            lr_mode = str(params.get("mode") or "").strip().lower()
            if lr_mode == "llm_prompt_residue":
                t_sid = str(params.get("target_source_id") or (locator or {}).get("source_id") or "")
                t_full = str(params.get("paper_full_text") or "")
                if t_sid:
                    if t_sid not in sources:
                        return {}, errors + [f"Gate A: llm_and_reference_forensics missing target_source_id {t_sid!r}"]
                    raw_t = sources[t_sid]
                    if raw_t[:5] == b"%PDF-":
                        t_full = " ".join(extract_pdf_pages_text(raw_t))
                    elif raw_t.lstrip().startswith(b"<"):
                        t_full = " ".join(etree.fromstring(raw_t, parser=etree.XMLParser(recover=True)).itertext())
                    else:
                        t_full = raw_t.decode("utf-8", errors="replace")
                res = verify_llm_and_reference_forensics(
                    mode=lr_mode,
                    paper_full_text=t_full,
                    paper_title=str(params.get("paper_title") or ""),
                    matched_excerpt=str((locator or {}).get("verbatim_quote") or params.get("matched_excerpt") or ""),
                    paper_studies_llms_or_prompts=bool(params.get("paper_studies_llms_or_prompts", False)),
                )
            elif lr_mode == "doiless_phantom_reference":
                sids = list(params.get("canonical_search_source_ids") or [])
                single_sid = str(params.get("canonical_source_id") or "")
                if single_sid and single_sid not in sids:
                    sids.append(single_sid)
                search_objs: list[dict[str, Any]] = []
                for sid in sids:
                    if sid not in sources:
                        return {}, errors + [f"Gate A: llm_and_reference_forensics missing canonical_search_source_id {sid!r}"]
                    search_objs.append(json.loads(sources[sid].decode("utf-8")))
                if not search_objs and isinstance(params.get("canonical_search_results"), list):
                    search_objs = list(params["canonical_search_results"])
                res = verify_llm_and_reference_forensics(
                    mode=lr_mode,
                    cited_entry_quote=str((locator or {}).get("verbatim_quote") or params.get("cited_entry_quote") or ""),
                    claimed_title=str(params.get("claimed_title") or ""),
                    claimed_author_surnames=list(params.get("claimed_author_surnames") or []),
                    claimed_year=params.get("claimed_year"),
                    claimed_journal=str(params.get("claimed_journal") or ""),
                    canonical_search_results=search_objs,
                    databases_queried=list(params.get("databases_queried") or []),
                    min_title_jaccard=float(params.get("min_title_jaccard", 0.55)),
                )
            else:
                return {}, errors + [f"Gate A: unsupported llm_and_reference_forensics mode {lr_mode!r}"]
        elif ctype == "grant_and_ethics_forensics":
            ge_mode = str(params.get("mode") or "").strip().lower()
            if ge_mode == "federal_grant_verification":
                gsid = str(params.get("grant_source_id") or "")
                if gsid not in sources:
                    return {}, errors + [f"Gate A: grant_and_ethics_forensics missing grant_source_id {gsid!r}"]
                grant_obj = json.loads(sources[gsid].decode("utf-8"))
                res = verify_grant_and_ethics_forensics(
                    mode=ge_mode,
                    grant_id=str(params.get("grant_id") or ""),
                    canonical_grant_obj=grant_obj,
                    paper_author_surnames=list(params.get("paper_author_surnames") or []),
                    paper_institutions=params.get("paper_institutions"),
                    paper_pub_year=params.get("paper_pub_year"),
                    agency=str(params.get("agency") or "nih"),
                    discloses_subaward_or_collaboration=bool(params.get("discloses_subaward_or_collaboration", False)),
                )
            elif ge_mode == "recycled_ethics_approval_number":
                res = verify_grant_and_ethics_forensics(
                    mode=ge_mode,
                    approval_id=str(params.get("approval_id") or ""),
                    paper_a_meta=dict(params.get("paper_a_meta") or {}),
                    paper_b_meta=dict(params.get("paper_b_meta") or {}),
                    discloses_shared_cohort_or_umbrella_irb=bool(params.get("discloses_shared_cohort_or_umbrella_irb", False)),
                )
            else:
                return {}, errors + [f"Gate A: unsupported grant_and_ethics_forensics mode {ge_mode!r}"]
        elif ctype == "editorial_and_cartel_forensics":
            res = verify_editorial_and_cartel_forensics(**params)
        elif ctype == "blot_splice_and_scale_bar":
            bs_mode = str(params.get("mode") or "").strip().lower()
            if bs_mode == "loading_control_strip_reuse":
                img_a, err_a = _resolve_image_param(
                    sources,
                    cache_dir,
                    str(params.get("img_a_source_id") or ""),
                    str(params.get("img_a") or ""),
                )
                img_b, err_b = _resolve_image_param(
                    sources,
                    cache_dir,
                    str(params.get("img_b_source_id") or ""),
                    str(params.get("img_b") or ""),
                )
                if img_a is None or img_b is None:
                    return {}, errors + [f"Gate A: blot_splice_and_scale_bar(loading_control_strip_reuse) {err_a or err_b}"]
                res = verify_blot_splice_and_scale_bar(
                    mode=bs_mode,
                    img_a_path=img_a,
                    img_b_path=img_b,
                    box_a=tuple(params["box_a"]) if params.get("box_a") else None,
                    box_b=tuple(params["box_b"]) if params.get("box_b") else None,
                    uncredited_or_distinct_conditions=bool(params.get("uncredited_or_distinct_conditions", True)),
                    hp_ncc_threshold=float(params.get("hp_ncc_threshold", 0.78)),
                    ssim_threshold=float(params.get("ssim_threshold", 0.88)),
                    min_margin_over_shifted=float(params.get("min_margin_over_shifted", 0.25)),
                    allow_inversion=bool(params.get("allow_inversion", True)),
                )
            elif bs_mode == "vertical_splice_discontinuity":
                img_p, err_p = _resolve_image_param(
                    sources,
                    cache_dir,
                    str(params.get("img_source_id") or params.get("img_a_source_id") or ""),
                    str(params.get("img") or params.get("img_a") or ""),
                )
                if img_p is None:
                    return {}, errors + [f"Gate A: blot_splice_and_scale_bar(vertical_splice_discontinuity) {err_p}"]
                res = verify_blot_splice_and_scale_bar(
                    mode=bs_mode,
                    img_path=img_p,
                    box=tuple(params["box"]) if params.get("box") else None,
                    discloses_splice_line=bool(params.get("discloses_splice_line", False)),
                    min_z_score=float(params.get("min_z_score", 5.5)),
                    min_row_agreement=float(params.get("min_row_agreement", 0.65)),
                    min_step_gray=float(params.get("min_step_gray", 10.0)),
                )
            else:
                res = verify_blot_splice_and_scale_bar(**params)
        elif ctype == "seeded_rng_forensics":
            res = verify_seeded_rng_forensics(**params)
        elif ctype == "reexecution_sandbox":
            if trusted_kernel_only:
                # In base-branch auto-merge, untrusted contributor repro.py already ran inside Tier-1 isolated CI;
                # validate repro script path/syntax, allowed verdict, and dataset SHA-256 without executing untrusted PR code on main.
                script_rel = str(params.get("script") or "repro.py").strip()
                script_p = Path(script_rel)
                bundle_resolved = bundle_dir.resolve()
                script_src = (bundle_resolved / script_p).resolve()
                if script_p.is_absolute() or ".." in script_p.parts or not script_src.is_relative_to(bundle_resolved):
                    errors.append(f"Gate A: unsafe reexecution_sandbox script path {script_rel!r}")
                elif not script_src.is_file():
                    errors.append(f"Gate A: reexecution_sandbox missing reproduction script {script_rel!r}")
                else:
                    try:
                        ast.parse(script_src.read_text(encoding="utf-8"), filename=script_rel)
                    except SyntaxError as exc:
                        errors.append(f"Gate A: reexecution_sandbox invalid Python syntax in {script_rel!r}: {exc}")
                for ds in params.get("datasets") or []:
                    rel_name = str(ds.get("filename") or "").strip()
                    exp_sha = str(ds.get("sha256") or "").strip().lower()
                    if not rel_name or not exp_sha:
                        errors.append("Gate A: reexecution_sandbox dataset entry missing filename or sha256")
                        continue
                    if not re.fullmatch(r"[0-9a-f]{64}", exp_sha):
                        errors.append(f"Gate A: reexecution_sandbox dataset invalid sha256 for {rel_name!r}")
                        continue
                    ds_p = Path(rel_name)
                    if ds_p.is_absolute() or ".." in ds_p.parts:
                        errors.append(f"Gate A: unsafe reexecution_sandbox dataset path {rel_name!r}")
                        continue
                    cand = next(
                        (
                            p.resolve()
                            for p in (bundle_resolved / ds_p, bundle_resolved / "data" / ds_p)
                            if p.resolve().is_relative_to(bundle_resolved) and p.is_file()
                        ),
                        None,
                    )
                    if cand is not None:
                        act_sha = sha256_file(cand).lower()
                        if act_sha != exp_sha:
                            errors.append(
                                f"Gate A: reexecution_sandbox dataset SHA-256 mismatch for {rel_name}: expected {exp_sha}, got {act_sha}"
                            )
                claimed_sandbox = str(check.get("claimed_verdict") or "").strip()
                allowed_sandbox_verdicts = {
                    "REPRODUCED_CLEAN",
                    "UNDECLARED_SUBSET_DEPENDENCE",
                    "PREPROCESSING_DATA_LEAKAGE",
                }
                if claimed_sandbox not in allowed_sandbox_verdicts:
                    errors.append(
                        f"Gate A: reexecution_sandbox invalid claimed_verdict {claimed_sandbox!r}"
                    )
                res = {
                    "check_type": "reexecution_sandbox",
                    "ok": not errors,
                    "verdict_code": claimed_sandbox if claimed_sandbox in allowed_sandbox_verdicts else "REJECTED",
                    "note": "Verified in Tier-1 isolated PR sandbox; validated bundle files and skipped untrusted execution on trusted main runner",
                }
            else:
                res = run_reexecution_witness(bundle_dir, params, cache_dir=cache_dir)
                if not res.get("ok"):
                    errors.append(f"Gate A: reexecution_sandbox failed for {check.get('id')}: {res.get('error')}")
        else:
            return {}, errors + [f"Gate A: unsupported check_type {ctype!r}"]
    except Exception as exc:
        return {}, errors + [f"Gate A: kernel error in check {check.get('id')} ({ctype}): {exc}"]

    claimed = str(check.get("claimed_verdict") or "").strip()
    actual = str(res.get("verdict_code") or "").strip()
    if actual in ("", "INCONCLUSIVE", "REJECTED"):
        errors.append(f"Gate A: check {check.get('id')} did not establish a comparison")
    if claimed and claimed != actual:
        errors.append(
            f"Gate A: check {check.get('id')} claimed verdict {claimed!r}, but kernel computed {actual!r}"
        )
    return res, errors


def _run_gate_a(
    root: Path,
    work_id: str,
    bundle_dir: Path,
    cache_dir: Path,
    live_fetch: bool = False,
    trusted_kernel_only: bool = False,
) -> tuple[bool, list[str], dict[str, Any]]:
    errors: list[str] = []
    meta: dict[str, Any] = {"kernel_results": [], "verdict": "", "verdict_codes": []}

    snap_path = bundle_dir / "source_snapshot.json"
    proof_path = bundle_dir / "proof.json"
    if not snap_path.is_file():
        return False, ["Gate A: missing source_snapshot.json"], meta
    if not proof_path.is_file():
        return False, ["Gate A: missing proof.json"], meta

    try:
        snapshot = json.loads(snap_path.read_text(encoding="utf-8"))
        proof = json.loads(proof_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return False, [f"Gate A: invalid JSON in snapshot/proof ({exc})"], meta

    if proof.get("work_id") != work_id:
        errors.append(f"Gate A: proof.json work_id {proof.get('work_id')!r} != directory {work_id!r}")

    sources, src_errors = _load_canonical_source(snapshot, cache_dir=cache_dir, live_fetch=live_fetch, bundle_dir=bundle_dir)
    errors.extend(src_errors)

    checks = proof.get("checks") or []
    if not isinstance(checks, list) or not checks:
        errors.append("Gate A: proof.json must contain at least one forensic check")
        return False, errors, meta

    if any(not isinstance(c, dict) for c in checks):
        return False, errors + ["Gate A: check must be an object"], meta
    ids = {str(c.get("id") or "").strip() for c in checks}
    if "" in ids or len(ids) != len(checks):
        errors.append("Gate A: distinct nonempty check IDs required")
    fingerprints = {json.dumps([c.get(k) for k in ("check_type","params","source_locator","additional_locators")],sort_keys=True) for c in checks}
    if len(fingerprints) != len(checks):
        errors.append("Gate A: duplicate comparison")
    computed_codes: list[str] = []
    proof_track = str(proof.get("track") or "").strip().lower()
    for chk in checks:
        res, chk_errs = _run_kernel_check(
            chk,
            bundle_dir=bundle_dir,
            cache_dir=cache_dir,
            sources=sources,
            trusted_kernel_only=trusted_kernel_only,
            track=proof_track,
        )
        errors.extend(chk_errs)
        if res and not chk_errs:
            meta["kernel_results"].append({"id": chk.get("id"), "result": res})
            computed_codes.append(str(res.get("verdict_code") or ""))

    overall = str(proof.get("overall_verdict") or "").strip()
    meta["verdict"] = overall
    defect_codes = sorted({c for c in computed_codes if c and c != "REPRODUCED_CLEAN"})
    meta["verdict_codes"] = defect_codes if defect_codes else ["REPRODUCED_CLEAN"]

    if overall == "FINDING_CONFIRMED":
        if not defect_codes:
            errors.append("Gate A: overall_verdict is FINDING_CONFIRMED but zero checks confirmed a defect")
    elif overall == "REPRODUCED_CLEAN":
        if defect_codes:
            errors.append(f"Gate A: overall_verdict is REPRODUCED_CLEAN but kernel found defects: {defect_codes}")
        if len(computed_codes) < 2:
            errors.append("Gate A: REPRODUCED_CLEAN control bundle requires at least 2 verified checks")
    else:
        errors.append(f"Gate A: invalid overall_verdict {overall!r}; must be FINDING_CONFIRMED or REPRODUCED_CLEAN")

    return not errors, errors, meta


def _run_gate_b(root: Path, bundle_dir: Path) -> tuple[bool, list[str]]:
    errors: list[str] = []
    taxonomy = _load_taxonomy(root)

    proof_path = bundle_dir / "proof.json"
    if proof_path.is_file():
        try:
            proof = json.loads(proof_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Gate B: invalid proof.json ({exc})")
            proof = {}
    else:
        proof = {}

    if "plain_summary" in proof:
        for p_err in validate_plain_summary(str(proof.get("plain_summary") or "")):
            errors.append(f"Gate B: {p_err}")

    if "headline_finding_impact" in proof or "headline_finding_note" in proof:
        for h_err in validate_headline_impact(
            proof.get("headline_finding_impact"),
            overall_verdict=str(proof.get("overall_verdict") or ""),
            note=proof.get("headline_finding_note"),
        ):
            errors.append(f"Gate B: {h_err}")

    if "severity_tier" in proof:
        for t_err in validate_severity_tier(
            proof.get("severity_tier"),
            overall_verdict=str(proof.get("overall_verdict") or ""),
        ):
            errors.append(f"Gate B: {t_err}")

    if "prior_scrutiny" in proof:
        for ps_err in validate_prior_scrutiny(proof.get("prior_scrutiny")):
            errors.append(f"Gate B: {ps_err}")

    if "examination_scope" in proof:
        snap_b: dict[str, Any] = {}
        snap_b_path = bundle_dir / "source_snapshot.json"
        if snap_b_path.is_file():
            try:
                snap_b = json.loads(snap_b_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                snap_b = {}
        for s_err in validate_examination_scope(proof.get("examination_scope"), proof, snap_b):
            errors.append(f"Gate B: {s_err}")

    for chk in proof.get("checks") or []:
        vcode = str(chk.get("claimed_verdict") or "")
        tax_entry = taxonomy.get(vcode)
        if not tax_entry:
            errors.append(f"Gate B: check {chk.get('id')} uses unknown taxonomy verdict {vcode!r}")
            continue
        falsif = chk.get("falsification_checks") or {}
        if not isinstance(falsif, dict):
            errors.append(f"Gate B: check {chk.get('id')} missing falsification_checks dict")
            continue
        for req_field in tax_entry.get("required_falsification_fields") or []:
            val = falsif.get(req_field)
            if val is None or val is False or (isinstance(val, str) and not val.strip()):
                errors.append(
                    f"Gate B: check {chk.get('id')} ({vcode}) missing required falsification field {req_field!r}"
                )

    md_path = bundle_dir / "report.md"
    if not md_path.is_file():
        return False, errors + ["Gate B: missing report.md"]

    raw_bytes = md_path.read_bytes()
    if b"\r" in raw_bytes:
        errors.append("Gate B: report.md contains CR (\\r) line endings; LF required")
    try:
        md_text = raw_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        return False, errors + [f"Gate B: report.md is not valid UTF-8 ({exc})"]

    prose_only = _strip_code_fences(md_text)
    words = re.findall(r"[A-Za-z0-9'-]+", prose_only)
    if len(words) < MIN_PROSE_WORDS:
        errors.append(f"Gate B: report.md prose word count is {len(words)}, minimum is {MIN_PROSE_WORDS}")

    from inventory import validate_inventory
    errors.extend("Gate B: "+msg for msg in validate_inventory(proof, md_text))
    md_lower = md_text.lower()
    for heading in REQUIRED_SECTIONS:
        if heading.lower() not in md_lower:
            errors.append(f"Gate B: report.md missing required section {heading!r}")

    if PLACEHOLDER_RE.search(prose_only):
        errors.append("Gate B: report.md contains placeholder text (TODO/TBD/placeholder)")

    # SVG check
    diag_dir = bundle_dir / "diagrams"
    svgs = sorted(diag_dir.glob("*.svg")) if diag_dir.is_dir() else []
    if not svgs:
        errors.append("Gate B: missing SVG diagram in diagrams/*.svg")
    else:
        for svg in svgs:
            stext = svg.read_text(encoding="utf-8", errors="replace")
            if "<svg" not in stext.lower():
                errors.append(f"Gate B: invalid SVG missing <svg tag: {svg.name}")
            if "<script" in stext.lower() or re.search(r"\son[a-z]+\s*=", stext, re.IGNORECASE):
                errors.append(f"Gate B: unsafe script or event handler inside SVG: {svg.name}")
        refs = SVG_REF_RE.findall(md_text)
        if not refs:
            errors.append("Gate B: report.md must reference at least one local diagrams/*.svg file")
        for ref in refs:
            if not (bundle_dir / ref).is_file():
                errors.append(f"Gate B: report.md references missing diagram {ref}")

    return not errors, errors


def _run_gate_c(
    root: Path,
    work_id: str,
    bundle_dir: Path,
    skip_timestamp: bool = False,
) -> tuple[bool, list[str]]:
    errors: list[str] = []

    # 1. Confidentiality + defamation-safe neutral-language scan (excluding appended rebuttals/ and bundled sources/)
    safety_hits = scan_directory(bundle_dir, check_intent_language=True, exclude_top_dirs={"rebuttals", "sources"})
    sources_dir = bundle_dir / "sources"
    if sources_dir.is_dir():
        for hit in scan_directory(sources_dir, check_intent_language=False):
            safety_hits.append({**hit, "file": f"sources/{hit['file']}"})
    for hit in safety_hits:
        errors.append(f"Gate C: safety/language rule '{hit['rule']}' triggered in {hit['file']} ({hit['match']!r})")

    rpt_path_c = bundle_dir / "report.md"
    if rpt_path_c.is_file():
        rpt_prose_c = _strip_code_fences(rpt_path_c.read_text(encoding="utf-8", errors="replace"))
        sup_match = SUPPRESSION_RE.search(rpt_prose_c)
        if sup_match:
            errors.append(
                f"Gate C: report.md suppresses observed discrepancies ({sup_match.group(0)!r}); "
                "seal every kernel-failing check as FINDING_CONFIRMED with headline_finding_impact"
            )

    # 2. Rendered static page check
    html_path = root / "docs" / "audits" / work_id / "index.html"
    htext = ""
    if not html_path.is_file():
        errors.append(f"Gate C: missing rendered static page docs/audits/{work_id}/index.html")
    else:
        htext = html_path.read_text(encoding="utf-8", errors="replace")
        if "citation_title" not in htext:
            errors.append("Gate C: rendered HTML missing Highwire citation_title meta tag")

    # 3. RFC 3161 cryptographic timestamp check
    payload_sha, included = compute_bundle_payload_sha256(bundle_dir)
    if not skip_timestamp:
        tsr_path = bundle_dir / "timestamp.tsr"
        tproof_path = bundle_dir / "timestamp_proof.json"
        if not tsr_path.is_file() or not tproof_path.is_file():
            errors.append("Gate C: missing timestamp.tsr or timestamp_proof.json")
        else:
            try:
                tproof = json.loads(tproof_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"Gate C: invalid timestamp_proof.json ({exc})")
                tproof = {}
            if tproof.get("payload_sha256") != payload_sha:
                errors.append(
                    f"Gate C: bundle payload SHA-256 ({payload_sha}) does not match timestamp_proof.json ({tproof.get('payload_sha256')})"
                )
            ok_tsr, detail = verify_tsr(tsr_path.read_bytes(), payload_sha, tproof.get("nonce_hex"))
            if not ok_tsr:
                errors.append(f"Gate C: RFC 3161 TSR verification failed: {detail}")

    # 4. Manifest integrity check
    mf_path = bundle_dir / "manifest.json"
    if not mf_path.is_file():
        errors.append("Gate C: missing manifest.json")
    else:
        try:
            mf = json.loads(mf_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Gate C: invalid manifest.json ({exc})")
            mf = {}
        if mf.get("work_id") != work_id:
            errors.append(f"Gate C: manifest.json work_id {mf.get('work_id')!r} != {work_id!r}")
        if "plain_summary" in mf:
            for p_err in validate_plain_summary(str(mf.get("plain_summary") or "")):
                errors.append(f"Gate C: manifest.json {p_err}")
        if "headline_finding_impact" in mf or "headline_finding_note" in mf:
            for h_err in validate_headline_impact(
                mf.get("headline_finding_impact"),
                overall_verdict=str(mf.get("overall_verdict") or ""),
                note=mf.get("headline_finding_note"),
            ):
                errors.append(f"Gate C: manifest.json {h_err}")
        if "severity_tier" in mf:
            for t_err in validate_severity_tier(
                mf.get("severity_tier"),
                overall_verdict=str(mf.get("overall_verdict") or ""),
            ):
                errors.append(f"Gate C: manifest.json {t_err}")
        if "prior_scrutiny" in mf:
            for ps_err in validate_prior_scrutiny(mf.get("prior_scrutiny")):
                errors.append(f"Gate C: manifest.json {ps_err}")
        if "verifier_git_commit" in mf and str(mf.get("verifier_git_commit") or "").strip():
            v_sha = str(mf.get("verifier_git_commit") or "").strip()
            if not GIT_SHA40_RE.fullmatch(v_sha):
                errors.append(f"Gate C: manifest.json verifier_git_commit must be a 40-char lowercase hex SHA, got {v_sha!r}")
        proof_has_summary = False
        proof_obj_c: dict[str, Any] = {}
        proof_path = bundle_dir / "proof.json"
        if proof_path.is_file():
            try:
                proof_obj_c = json.loads(proof_path.read_text(encoding="utf-8"))
                proof_has_summary = bool(str(proof_obj_c.get("plain_summary") or "").strip())
            except (OSError, json.JSONDecodeError):
                proof_has_summary = False
        if "examination_scope" in mf:
            snap_c: dict[str, Any] = {}
            snap_c_path = bundle_dir / "source_snapshot.json"
            if snap_c_path.is_file():
                try:
                    snap_c = json.loads(snap_c_path.read_text(encoding="utf-8"))
                except (OSError, json.JSONDecodeError):
                    snap_c = {}
            for s_err in validate_examination_scope(mf.get("examination_scope"), proof_obj_c, snap_c):
                errors.append(f"Gate C: manifest.json {s_err}")
        if (proof_has_summary or bool(str(mf.get("plain_summary") or "").strip())) and htext and 'class="plain-summary' not in htext:
            errors.append("Gate C: rendered HTML missing plain-summary block")
        files_map = mf.get("files") or {}
        for rel, expected_sha in included.items():
            entry = files_map.get(rel)
            if not isinstance(entry, dict):
                errors.append(f"Gate C: manifest.json missing file entry {rel!r}")
                continue
            if entry.get("sha256") != expected_sha:
                errors.append(f"Gate C: manifest SHA-256 mismatch for {rel!r}")
            actual_size = (bundle_dir / rel).stat().st_size
            if entry.get("bytes") != actual_size:
                errors.append(f"Gate C: manifest byte count mismatch for {rel!r}")

    return not errors, errors


def verify_audit(
    root: Path,
    work_id: str,
    live_fetch: bool = False,
    trusted_kernel_only: bool = False,
    skip_timestamp: bool = False,
    cache_dir: Path | None = None,
) -> tuple[bool, list[str], dict[str, Any]]:
    bundle_dir = root / "audits" / work_id
    if not bundle_dir.is_dir():
        return False, [f"Audit directory not found: audits/{work_id}"], {}

    resolved_cache = cache_dir or (root / ".desk" / "cache" / work_id)
    ok_a, errs_a, meta_a = _run_gate_a(
        root=root,
        work_id=work_id,
        bundle_dir=bundle_dir,
        cache_dir=resolved_cache,
        live_fetch=live_fetch,
        trusted_kernel_only=trusted_kernel_only,
    )
    ok_b, errs_b = _run_gate_b(root=root, bundle_dir=bundle_dir)
    ok_c, errs_c = _run_gate_c(root=root, work_id=work_id, bundle_dir=bundle_dir, skip_timestamp=skip_timestamp)

    if not skip_timestamp and ok_a and ok_b:
        from inventory import publication_requirements
        current = json.loads((bundle_dir/"proof.json").read_bytes())
        errs_b.extend("Gate B: "+msg for msg in publication_requirements(current))
        ok_b = not errs_b
    all_errors = errs_a + errs_b + errs_c
    return (ok_a and ok_b and ok_c), all_errors, meta_a


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify an academic-audit paper bundle across Gates A, B, and C.")
    parser.add_argument("work_id", help="Audit work ID under audits/<work-id>/")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent), help="Repository root")
    parser.add_argument("--ci", action="store_true", help="CI verification mode")
    parser.add_argument("--live-fetch", action="store_true", help="Force live fetch of canonical public sources")
    parser.add_argument("--trusted-kernel-only", action="store_true", help="Skip untrusted contributor repro.py execution")
    parser.add_argument("--skip-timestamp", action="store_true", help="Skip RFC 3161 TSR check (unit tests only)")
    args = parser.parse_args(argv)

    ok, errors, meta = verify_audit(
        root=Path(args.root),
        work_id=args.work_id,
        live_fetch=args.live_fetch,
        trusted_kernel_only=args.trusted_kernel_only,
        skip_timestamp=args.skip_timestamp,
    )
    if ok:
        codes = ",".join(meta.get("verdict_codes") or [])
        print(f"ACCEPTED ({args.work_id}): {meta.get('verdict')} [{codes}]")
        return 0
    print(f"REJECTED ({args.work_id}): {len(errors)} error(s)")
    for err in errors:
        print(f"  - {err}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
