#!/usr/bin/env python3
"""Deterministic verification gate for [REBUTTAL] submissions under audits/<work-id>/rebuttals/<rebuttal-id>/."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
from typing import Any

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.document_provenance import verify_document_provenance  # noqa: E402
from forensics.reexecution_sandbox import run_reexecution_witness  # noqa: E402
from forensics.stat_consistency import verify_grim, verify_grimmer, verify_nhst  # noqa: E402
from safety_and_redact import scan_directory  # noqa: E402
from timestamp_proof import compute_bundle_payload_sha256, verify_tsr  # noqa: E402

ALLOWED_REBUTTAL_TYPES = {
    "erratum_issued",
    "retraction_logged",
    "raw_data_deposit",
    "counter_proof",
    "author_reply",
}
ALLOWED_OUTCOMES = {
    "AUDIT_SUPERSEDED_BY_COUNTERPROOF",
    "ERRATUM_OR_RETRACTION_LOGGED",
    "AUTHOR_CONTEXT_RECORDED_FINDING_STANDS",
}
URL_RE = re.compile(r"^https?://", re.IGNORECASE)


def verify_rebuttal(
    root: Path,
    work_id: str,
    rebuttal_id: str,
    trusted_kernel_only: bool = False,
    skip_timestamp: bool = False,
) -> tuple[bool, list[str], dict[str, Any]]:
    errors: list[str] = []
    meta: dict[str, Any] = {}

    parent_dir = root / "audits" / work_id
    if not (parent_dir / "manifest.json").is_file():
        return False, [f"Parent audit audits/{work_id}/manifest.json does not exist"], meta

    reb_dir = parent_dir / "rebuttals" / rebuttal_id
    if not reb_dir.is_dir():
        return False, [f"Rebuttal directory not found: audits/{work_id}/rebuttals/{rebuttal_id}"], meta

    rjson_path = reb_dir / "rebuttal.json"
    rmd_path = reb_dir / "rebuttal.md"
    if not rjson_path.is_file():
        errors.append("Missing rebuttal.json")
    if not rmd_path.is_file():
        errors.append("Missing rebuttal.md")
    if errors:
        return False, errors, meta

    try:
        rdata = json.loads(rjson_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return False, [f"Invalid rebuttal.json: {exc}"], meta

    if rdata.get("work_id") != work_id or rdata.get("rebuttal_id") != rebuttal_id:
        errors.append("rebuttal.json work_id/rebuttal_id mismatch with path")

    rtype = str(rdata.get("rebuttal_type") or "").strip()
    outcome = str(rdata.get("claimed_outcome") or "").strip()
    if rtype not in ALLOWED_REBUTTAL_TYPES:
        errors.append(f"Unsupported rebuttal_type {rtype!r}")
    if outcome not in ALLOWED_OUTCOMES:
        errors.append(f"Unsupported claimed_outcome {outcome!r}")

    # Validate markdown encoding and minimum substance
    raw_md = rmd_path.read_bytes()
    if b"\r" in raw_md:
        errors.append("rebuttal.md contains CR (\\r); LF required")
    md_text = raw_md.decode("utf-8", errors="replace")
    if len(re.findall(r"[A-Za-z0-9'-]+", md_text)) < 80:
        errors.append("rebuttal.md must contain at least 80 words of factual explanation")

    if outcome == "AUDIT_SUPERSEDED_BY_COUNTERPROOF" and rtype != "counter_proof":
        errors.append("Only a targeted counter-proof can resolve a check")
    # Type-specific deterministic checks
    evidence = rdata.get("evidence") or {}
    if rtype in ("erratum_issued", "retraction_logged"):
        notice_url = str(evidence.get("notice_url") or "")
        if not URL_RE.match(notice_url):
            errors.append("erratum_issued/retraction_logged requires a valid http(s) evidence.notice_url")
        if outcome != "ERRATUM_OR_RETRACTION_LOGGED":
            errors.append("erratum_issued/retraction_logged must claim outcome ERRATUM_OR_RETRACTION_LOGGED")
    elif rtype == "counter_proof":
        cp_kind = str(evidence.get("check_type") or "").lower()
        params = evidence.get("params") or {}
        parent = json.loads((parent_dir/"proof.json").read_bytes()) if (parent_dir/"proof.json").is_file() else {}
        target = next((c for c in parent.get("checks",[]) if c.get("id") == evidence.get("target_check_id")), None)
        if not target or target.get("check_type") != cp_kind or target.get("claimed_verdict") in ("REPRODUCED_CLEAN",None):
            errors.append("counter_proof requires a target_check_id for an existing discrepancy of this type")
        elif not evidence.get("correction_basis") or params == target.get("params"):
            errors.append("counter_proof requires changed inputs and a documented correction_basis")
        if cp_kind == "grim":
            res = verify_grim(**params)
            if not res.get("feasible"):
                errors.append("counter_proof GRIM parameters remain mathematically infeasible")
            meta["counter_result"] = res
        elif cp_kind == "grimmer":
            res = verify_grimmer(**params)
            if not res.get("feasible"):
                errors.append("counter_proof GRIMMER parameters remain mathematically infeasible")
            meta["counter_result"] = res
        elif cp_kind == "nhst":
            res = verify_nhst(**params)
            if res.get("verdict_code") != "REPRODUCED_CLEAN":
                errors.append(f"counter_proof NHST did not reproduce cleanly: {res.get('verdict_code')}")
            meta["counter_result"] = res
        elif cp_kind == "reexecution_sandbox":
            if not trusted_kernel_only:
                res = run_reexecution_witness(reb_dir, params)
                if not res.get("ok") or res.get("verdict_code") != "REPRODUCED_CLEAN":
                    errors.append(f"counter_proof sandbox did not reproduce cleanly: {res.get('error') or res.get('verdict_code')}")
                meta["counter_result"] = res
        else:
            errors.append(f"counter_proof unsupported check_type {cp_kind!r}")
    elif rtype == "raw_data_deposit":
        url = str(evidence.get("deposit_url") or "")
        sha = str(evidence.get("dataset_sha256") or "")
        if not URL_RE.match(url) or len(sha) != 64:
            errors.append("raw_data_deposit requires valid evidence.deposit_url and 64-char evidence.dataset_sha256")

    # Document provenance check on any attached PDF or image counter-proof files in rebuttal bundle
    claimed_origin_year = evidence.get("claimed_origin_year")
    claimed_raw_scan = bool(evidence.get("claimed_raw_archival_scan", False))
    attach_reports: list[dict[str, Any]] = []
    for p in sorted(reb_dir.rglob("*")):
        if not p.is_file():
            continue
        if p.suffix.lower() not in {".pdf", ".png", ".jpg", ".jpeg", ".tif", ".tiff"}:
            continue
        try:
            prov = verify_document_provenance(
                raw_bytes=p.read_bytes(),
                filename=p.name,
                claimed_origin_year=int(claimed_origin_year) if claimed_origin_year is not None else None,
                claimed_raw_archival_scan=claimed_raw_scan,
            )
            attach_reports.append(
                {
                    "file": p.relative_to(reb_dir).as_posix(),
                    "verdict_code": prov["verdict_code"],
                    "anomaly_reasons": prov.get("anomaly_reasons") or [],
                }
            )
            if prov["verdict_code"] == "DOCUMENT_PROVENANCE_ANACHRONISM":
                errors.append(
                    f"Rebuttal attachment {p.name!r} failed document provenance verification: {prov.get('anomaly_reasons')}"
                )
        except Exception as exc:
            errors.append(f"Rebuttal attachment {p.name!r} could not be parsed for provenance verification: {exc}")
    if attach_reports:
        meta["attachment_provenance"] = attach_reports

    # Safety & neutral-language scan
    for hit in scan_directory(reb_dir, check_intent_language=True):
        errors.append(f"Safety/language rule '{hit['rule']}' triggered in {hit['file']} ({hit['match']!r})")

    # Timestamp & manifest checks
    payload_sha, included = compute_bundle_payload_sha256(reb_dir)
    if not skip_timestamp:
        tsr_path = reb_dir / "timestamp.tsr"
        tproof_path = reb_dir / "timestamp_proof.json"
        if not tsr_path.is_file() or not tproof_path.is_file():
            errors.append("Missing timestamp.tsr or timestamp_proof.json in rebuttal bundle")
        else:
            tproof = json.loads(tproof_path.read_text(encoding="utf-8"))
            if tproof.get("payload_sha256") != payload_sha:
                errors.append("Rebuttal payload SHA-256 mismatch with timestamp_proof.json")
            ok_tsr, detail = verify_tsr(tsr_path.read_bytes(), payload_sha, tproof.get("nonce_hex"))
            if not ok_tsr:
                errors.append(f"Rebuttal RFC 3161 TSR verification failed: {detail}")

    mf_path = reb_dir / "manifest.json"
    if not mf_path.is_file():
        errors.append("Missing manifest.json in rebuttal bundle")
    else:
        mf = json.loads(mf_path.read_text(encoding="utf-8"))
        files_map = mf.get("files") or {}
        for rel, expected_sha in included.items():
            entry = files_map.get(rel)
            if not isinstance(entry, dict) or entry.get("sha256") != expected_sha:
                errors.append(f"Rebuttal manifest SHA-256 mismatch for {rel!r}")

    meta["outcome"] = outcome
    meta["rebuttal_type"] = rtype
    return not errors, errors, meta


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify a [REBUTTAL] bundle for academic-audit.")
    parser.add_argument("work_id")
    parser.add_argument("rebuttal_id")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--trusted-kernel-only", action="store_true")
    parser.add_argument("--skip-timestamp", action="store_true")
    args = parser.parse_args(argv)

    ok, errors, meta = verify_rebuttal(
        root=Path(args.root),
        work_id=args.work_id,
        rebuttal_id=args.rebuttal_id,
        trusted_kernel_only=args.trusted_kernel_only,
        skip_timestamp=args.skip_timestamp,
    )
    if ok:
        print(f"ACCEPTED REBUTTAL ({args.work_id}/{args.rebuttal_id}): {meta.get('outcome')}")
        return 0
    print(f"REJECTED REBUTTAL ({args.work_id}/{args.rebuttal_id}): {len(errors)} error(s)")
    for err in errors:
        print(f"  - {err}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
