#!/usr/bin/env python3
"""Export Academic Audit verified bundles to Evidence Guide 0.3-draft check records (CC0-1.0)."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import sys
from typing import Any
import urllib.error
import urllib.request

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from plain_summary import resolve_plain_summary  # noqa: E402
from scope_metadata import infer_examination_scope  # noqa: E402

PAGES_BASE_URL = "https://academicaudit.site"
REPO_URL = "https://github.com/ambientchiefbridge-cmd/academic-audit"
CC0_URI = "https://creativecommons.org/publicdomain/zero/1.0/"
USER_AGENT = "academic-audit/1.0 (+https://academicaudit.site/)"

CHECK_TYPE_TO_EG_FAMILY: dict[str, str] = {
    "grim": "statistical_consistency",
    "grimmer": "statistical_consistency",
    "sprite_milp": "statistical_consistency",
    "nhst": "statistical_consistency",
    "contingency": "statistical_consistency",
    "baseline_carlisle": "statistical_consistency",
    "regression_consistency": "statistical_consistency",
    "synthetic_data_forensics": "data_integrity",
    "evidential_fragility": "statistical_consistency",
    "correlation_matrix_forensics": "statistical_consistency",
    "portfolio_reuse": "data_integrity",
    "spreadsheet_forensics": "data_integrity",
    "supplement_conservation": "data_integrity",
    "economics_forensics": "data_integrity",
    "bio_reagent_forensics": "methodological_check",
    "clinical_psych_algebra": "statistical_consistency",
    "stem_metrics_forensics": "computational_reproducibility",
    "archival_humanities_forensics": "citation_integrity",
    "citation_forensics": "citation_integrity",
    "citation_claim_integrity": "citation_integrity",
    "bluebook_footnote_laundering": "citation_integrity",
    "legal_authority_misquotation": "citation_integrity",
    "structural_isomorphism": "citation_integrity",
    "reexecution_sandbox": "computational_reproducibility",
    "paper_code_drift": "computational_reproducibility",
    "subpanel_duplication": "image_integrity",
    "plot_geometry": "image_integrity",
    "document_provenance": "image_integrity",
    "pdf_vector_forensics": "image_integrity",
    "registry_diff": "reporting_completeness",
    "version_diff": "reporting_completeness",
    "funding_coi": "reporting_completeness",
    "legal_coi_and_recycling": "reporting_completeness",
    "spinbot_plagiarism": "methodological_check",
    "law_review_overlap": "methodological_check",
    "table_ratio_and_subgroup": "statistical_consistency",
    "llm_and_reference_forensics": "citation_integrity",
    "grant_and_ethics_forensics": "reporting_completeness",
    "editorial_and_cartel_forensics": "methodological_check",
    "blot_splice_and_scale_bar": "image_integrity",
    "seeded_rng_forensics": "data_integrity",
}


def _clean_doi(raw: str) -> str:
    d = str(raw or "").strip()
    d = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", d, flags=re.IGNORECASE)
    d = re.sub(r"^doi:\s*", "", d, flags=re.IGNORECASE)
    return d.strip()


def _infer_family(proof: dict[str, Any]) -> str:
    checks = proof.get("checks") or []
    for chk in checks:
        if str(chk.get("claimed_verdict") or "") not in ("", "REPRODUCED_CLEAN"):
            ctype = str(chk.get("check_type") or "").strip().lower()
            if ctype in CHECK_TYPE_TO_EG_FAMILY:
                return CHECK_TYPE_TO_EG_FAMILY[ctype]
    for chk in checks:
        ctype = str(chk.get("check_type") or "").strip().lower()
        if ctype in CHECK_TYPE_TO_EG_FAMILY:
            return CHECK_TYPE_TO_EG_FAMILY[ctype]
    return "methodological_check"


def build_evidence_guide_records(root: Path) -> dict[str, Any]:
    from prior_scrutiny import load_prior_scrutiny_registry
    registry = load_prior_scrutiny_registry(root)
    """Build Evidence Guide 0.3-draft exchange records for all published audits with public work identifiers."""
    audits_dir = root / "audits"
    records: list[dict[str, Any]] = []
    if audits_dir.is_dir():
        for d in sorted(audits_dir.iterdir()):
            mf_path = d / "manifest.json"
            pf_path = d / "proof.json"
            snap_path = d / "source_snapshot.json"
            if not (d.is_dir() and mf_path.is_file() and pf_path.is_file()):
                continue
            try:
                manifest = json.loads(mf_path.read_text(encoding="utf-8"))
                proof = json.loads(pf_path.read_text(encoding="utf-8"))
                snapshot = json.loads(snap_path.read_text(encoding="utf-8")) if snap_path.is_file() else {}
            except (OSError, json.JSONDecodeError):
                continue

            work_meta = proof.get("work_meta") or manifest.get("work_meta") or {}
            doi = _clean_doi(str(work_meta.get("doi") or ""))
            pmcid = str(work_meta.get("pmcid") or "").strip().upper()
            pmid = re.sub(r"\D+", "", str(work_meta.get("pmid") or "")).lstrip("0")
            if not (doi or pmid or pmcid):
                continue

            work_id = d.name
            report_url = f"{PAGES_BASE_URL}/audits/{work_id}/"
            payload_sha = str(manifest.get("payload_sha256") or "")
            published_at = str(manifest.get("published_at_utc") or "")
            performed_date = published_at[:10] if len(published_at) >= 10 else datetime.now(timezone.utc).strftime("%Y-%m-%d")

            rebuttals_dir = d / "rebuttals"
            rebuttals = [json.loads(f.read_bytes()) for f in rebuttals_dir.glob("*/rebuttal.json")]
            from assessment import effective
            proof, item, superseded = effective(root, work_id, proof, manifest, rebuttals)
            effective_verdict = proof["overall_verdict"]
            if effective_verdict in {"REVIEW_REQUIRED", "INCONCLUSIVE"}:
                continue
            scope_info = infer_examination_scope(proof, snapshot)
            plain_summary = resolve_plain_summary(proof, manifest)
            # Keep summary compact and free of raw article quotes per Evidence Guide disclosure rules
            summary_clean = " ".join(plain_summary.split())[:600]

            target_obj: dict[str, Any] = {"id": "paper", "kind": "work"}
            if doi:
                target_obj["doi"] = doi
            if pmid:
                target_obj["pmid"] = pmid
            if pmcid:
                target_obj["pmcid"] = pmcid

            verifier_commit = str(manifest.get("verifier_git_commit") or "").strip()
            tool_comp: dict[str, Any] = {
                "kind": "tool",
                "name": "academic-audit-verifier",
                "version": "1.0.0",
                "version_status": "reported",
            }
            if re.fullmatch(r"[0-9a-f]{40}", verifier_commit):
                tool_comp["commit"] = verifier_commit
                tool_comp["commit_url"] = f"{REPO_URL}/commit/{verifier_commit}"
            components: list[dict[str, Any]] = [tool_comp]
            contrib_model = str(manifest.get("contributor_model") or "").strip()
            if contrib_model:
                components.append(
                    {
                        "kind": "model",
                        "name": contrib_model,
                        "version": None,
                        "version_status": "reported",
                    }
                )

            if effective_verdict == "FINDING_CONFIRMED":
                outcome = "flags_reported"
                findings = [
                    {
                        "id": str(chk.get("id") or f"check_{idx + 1}"),
                        "code": str(chk.get("claimed_verdict") or ""),
                        "check_type": str(chk.get("check_type") or ""),
                    }
                    for idx, chk in enumerate(proof.get("checks") or [])
                    if str(chk.get("claimed_verdict") or "") not in ("", "REPRODUCED_CLEAN")
                ]
                ev_text = (
                    f"Deterministic base-branch forensic kernel verification bundle "
                    f"(work_id={work_id}, payload_sha256={payload_sha[:16] or 'unsealed'})."
                )
            else:
                outcome = "no_flags_reported"
                findings = []
                ev_text = (
                    f"Completed deterministic verification checks within stated scope "
                    f"({scope_info.get('scope_summary', '')})."
                )

            from prior_scrutiny import resolve_prior_scrutiny
            status = resolve_prior_scrutiny(proof,manifest,registry_entry=registry["by_work_id"].get(work_id),
                                            work_meta=proof.get("work_meta") or {})
            record = {
                "publication_status": status["status"],
                "is_retracted": status["status"]=="retracted_prior" or bool((proof.get("work_meta") or {}).get("is_retracted")),
                "check_ids": [c.get("id") for c in proof.get("checks",[])],
                "schema_version": "0.3-draft",
                "source_record_id": f"academic-audit:{work_id}",
                "targets": [target_obj],
                "check": {
                    "family": _infer_family(proof),
                    "method": {
                        "name": "Academic Audit Deterministic Forensic Kernel",
                        "uri": f"{PAGES_BASE_URL}/methods/",
                    },
                    "target_refs": ["paper"],
                    "coverage": str(scope_info.get("scope_summary") or ""),
                },
                "provenance": {
                    "mode": "automated",
                    "producer": {
                        "name": "Academic Audit",
                        "url": f"{PAGES_BASE_URL}/",
                    },
                    "performed_at": performed_date,
                    "components": components,
                },
                "execution": {"status": "completed"},
                "result": {
                    "outcome": outcome,
                    "summary": summary_clean,
                    "findings": findings,
                    "evidence": [
                        {
                            "status": "available",
                            "role": "method_output",
                            "uri": report_url,
                            "text": ev_text,
                        }
                    ],
                },
                "license": CC0_URI,
            }
            records.append(
                {
                    "idempotency_key": f"academic-audit-{work_id}-{payload_sha[:16] or 'v1'}",
                    "work_id": work_id,
                    "report_url": report_url,
                    "record": record,
                }
            )

    return {
        "schema_version": "academic-audit-evidence-guide-export/1",
        "target_exchange_schema": "0.3-draft",
        "license": CC0_URI,
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "record_count": len(records),
        "entries": records,
    }


def submit_bulk_entries(
    export_payload: dict[str, Any],
    api_key: str,
    api_base: str = "https://api.evidence.guide/checks/v1",
    dry_run: bool = True,
    batch_size: int = 100,
) -> list[dict[str, Any]]:
    """POST exported 0.3-draft records to Evidence Guide bulk dry-run or live submission route."""
    if not api_key.strip():
        raise ValueError("EVIDENCE_GUIDE_CHECKS_API_KEY is required for dry-run or live submission")
    endpoint = f"{api_base.rstrip('/')}/checks/bulk/dry-run" if dry_run else f"{api_base.rstrip('/')}/checks/bulk"
    entries = list(export_payload.get("entries") or [])
    responses: list[dict[str, Any]] = []
    for start in range(0, len(entries), max(1, min(1000, batch_size))):
        chunk = [
            {"idempotency_key": e["idempotency_key"], "record": e["record"]}
            for e in entries[start : start + batch_size]
        ]
        body = json.dumps({"entries": chunk}, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(
            endpoint,
            data=body,
            method="POST",
            headers={
                "Authorization": f"Bearer {api_key.strip()}",
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": USER_AGENT,
            },
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            responses.append(json.loads(resp.read().decode("utf-8", errors="replace")))
    return responses


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Export or syndicate Academic Audit records to Evidence Guide 0.3-draft format.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent), help="Repository root")
    parser.add_argument("--output", default="", help="Output path (defaults to docs/data/evidence_guide_export.json)")
    parser.add_argument("--write-export", action="store_true", help="Write static JSON export")
    parser.add_argument("--dry-run", action="store_true", help="Run POST /checks/bulk/dry-run with EVIDENCE_GUIDE_CHECKS_API_KEY")
    parser.add_argument("--submit", action="store_true", help="Run POST /checks/bulk with EVIDENCE_GUIDE_CHECKS_API_KEY")
    parser.add_argument("--api-base", default="https://api.evidence.guide/checks/v1", help="Private Checks API base URL")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    payload = build_evidence_guide_records(root)
    if args.write_export or args.output or (not args.dry_run and not args.submit):
        out_path = Path(args.output) if args.output else (root / "docs" / "data" / "evidence_guide_export.json")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(f"Wrote {payload['record_count']} Evidence Guide 0.3-draft record(s) to {out_path}")

    if args.dry_run or args.submit:
        api_key = os.environ.get("EVIDENCE_GUIDE_CHECKS_API_KEY", "").strip()
        if not api_key:
            print("ERROR: set EVIDENCE_GUIDE_CHECKS_API_KEY in environment before --dry-run or --submit", file=sys.stderr)
            return 1
        res = submit_bulk_entries(payload, api_key=api_key, api_base=args.api_base, dry_run=not args.submit)
        print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
