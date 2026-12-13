#!/usr/bin/env python3
"""Deterministic verification gate for [QUEUE] pull requests adding papers to catalog/works.json.

Enforces append-only immutability on existing works, community_added stratum isolation
(protecting stratified_random cohort denominators), valid track and ID schemas,
confidentiality scanning, deduplication, and optional live open-access reachability checks.
"""
from __future__ import annotations

import argparse
import ipaddress
import json
from pathlib import Path
import re
import shutil
import sys
import tempfile
from typing import Any
import urllib.parse

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.source_anchor import (  # noqa: E402
    extract_pdf_pages_text,
    fetch_jats_xml,
    fetch_oa_pdf,
)
from safety_and_redact import scan_text  # noqa: E402

WORK_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{3,47}$")
PMCID_RE = re.compile(r"^PMC\d{4,10}$")
MAX_WORKS_PER_PR = 25


def normalize_doi(doi: str) -> str:
    clean = str(doi or "").strip()
    clean = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", clean, flags=re.IGNORECASE)
    clean = re.sub(r"^doi:\s*", "", clean, flags=re.IGNORECASE).strip()
    return clean.lower()


def serialize_works_json(payload: dict[str, Any]) -> str:
    """Serialize works catalog as valid JSON with one compact work object per line."""
    header = (
        "{\n"
        f'  "schema": {json.dumps(payload.get("schema", "academic-audit-works.v1"), ensure_ascii=False)},\n'
        f'  "generated_at_utc": {json.dumps(payload.get("generated_at_utc", ""), ensure_ascii=False)},\n'
        '  "works": [\n'
    )
    works = list(payload.get("works") or [])
    if not works:
        return header + "  ]\n}\n"
    lines = [
        "    " + json.dumps(w, ensure_ascii=False, separators=(",", ":"))
        for w in works
    ]
    return header + ",\n".join(lines) + "\n  ]\n}\n"


def is_public_https_url(url: str) -> bool:
    raw = str(url or "").strip()
    if not raw:
        return False
    parsed = urllib.parse.urlparse(raw)
    if parsed.scheme.lower() != "https":
        return False
    host = (parsed.hostname or "").strip().lower()
    if not host or host == "localhost" or host.endswith(".local") or host.endswith(".internal"):
        return False
    if "." not in host:
        return False
    try:
        ipaddress.ip_address(host)
        return False
    except ValueError:
        pass
    return True


def _load_valid_tracks(root: Path) -> set[str]:
    tracks_path = root / "catalog" / "tracks.json"
    if not tracks_path.is_file():
        return {
            "clinical-trials",
            "psych-behavior",
            "preclinical-bio",
            "ml-compbio",
            "nutrition-epi",
            "applied-econ",
            "law-reviews",
            "humanities",
            "alzheimers-neuro",
            "education-policy",
        }
    data = json.loads(tracks_path.read_text(encoding="utf-8"))
    return {str(t.get("id") or "").strip() for t in (data.get("tracks") or []) if t.get("id")}


def verify_queue_additions(
    root: Path,
    base_data: dict[str, Any],
    head_data: dict[str, Any],
    live_fetch: bool = False,
    cache_dir: Path | None = None,
) -> tuple[bool, list[str], list[dict[str, Any]]]:
    """Validate that head_data only appends valid community_added works onto base_data."""
    errors: list[str] = []

    if not isinstance(head_data, dict) or head_data.get("schema") != "academic-audit-works.v1":
        return False, ["head works.json missing schema='academic-audit-works.v1'"], []

    head_works = head_data.get("works")
    if not isinstance(head_works, list):
        return False, ["head works.json missing list field 'works'"], []

    base_works = base_data.get("works") if isinstance(base_data, dict) else []
    if not isinstance(base_works, list):
        base_works = []

    base_by_id: dict[str, dict[str, Any]] = {}
    existing_pmcids: set[str] = set()
    existing_dois: set[str] = set()
    for bw in base_works:
        if not isinstance(bw, dict):
            continue
        bid = str(bw.get("id") or "")
        if bid:
            base_by_id[bid] = bw
        pmc = str(bw.get("pmcid") or "").strip().upper()
        if pmc:
            existing_pmcids.add(pmc)
        ndoi = normalize_doi(str(bw.get("doi") or ""))
        if ndoi:
            existing_dois.add(ndoi)

    head_by_id: dict[str, dict[str, Any]] = {}
    for idx, hw in enumerate(head_works):
        if not isinstance(hw, dict):
            errors.append(f"works[{idx}] is not a JSON object")
            continue
        hid = str(hw.get("id") or "")
        if not hid:
            errors.append(f"works[{idx}] missing non-empty id")
            continue
        if hid in head_by_id:
            errors.append(f"duplicate work id in head catalog: {hid}")
            continue
        head_by_id[hid] = hw

    for bid, bw in base_by_id.items():
        if bid not in head_by_id:
            errors.append(f"existing work deleted from catalog/works.json: {bid}")
            continue
        if json.dumps(bw, sort_keys=True, ensure_ascii=False) != json.dumps(head_by_id[bid], sort_keys=True, ensure_ascii=False):
            errors.append(f"existing work modified in catalog/works.json: {bid}")

    added: list[dict[str, Any]] = [hw for hid, hw in head_by_id.items() if hid not in base_by_id]
    if not added:
        errors.append("queue PR must add at least 1 new work")
    elif len(added) > MAX_WORKS_PER_PR:
        errors.append(f"queue PR adds {len(added)} works, exceeding maximum of {MAX_WORKS_PER_PR} per PR")

    valid_tracks = _load_valid_tracks(root)
    seen_new_pmcids: set[str] = set()
    seen_new_dois: set[str] = set()

    tmp_cache_owned = False
    if live_fetch and cache_dir is None:
        cache_dir = Path(tempfile.mkdtemp(prefix="aca-verify-queue-"))
        tmp_cache_owned = True

    try:
        for w in added:
            wid = str(w.get("id") or "")
            track = str(w.get("track") or "")
            if not WORK_ID_RE.fullmatch(wid):
                errors.append(f"{wid or '<missing>'}: id must match ^[a-z0-9][a-z0-9-]{{3,47}}$")
            if track not in valid_tracks:
                errors.append(f"{wid}: invalid track {track!r} (allowed: {sorted(valid_tracks)})")
            else:
                allowed_prefixes = {
                    f"{track.split('-')[0][:4]}-",
                    f"{track.replace('-', '')[:4]}-",
                }
                if not any(wid.startswith(p) for p in allowed_prefixes):
                    errors.append(f"{wid}: id must start with one of {sorted(allowed_prefixes)}")

            if track == "law-reviews":
                py = w.get("pub_year")
                if isinstance(py, bool) or not isinstance(py, int) or not (1850 <= py <= 2015):
                    errors.append(f"{wid}: law-reviews work must have integer pub_year between 1850 and 2015")

            if track == "humanities":
                py = w.get("pub_year")
                if isinstance(py, bool) or not isinstance(py, int) or not (2000 <= py <= 2022):
                    errors.append(f"{wid}: humanities work must have integer pub_year between 2000 and 2022")

            if w.get("stratum") != "community_added":
                errors.append(f"{wid}: stratum must be 'community_added' (got {w.get('stratum')!r})")

            score = w.get("score")
            if isinstance(score, bool) or not isinstance(score, int) or not (50 <= score <= 95):
                errors.append(f"{wid}: score must be an integer between 50 and 95 (got {score!r})")

            title = str(w.get("title") or "").strip()
            if not (5 <= len(title) <= 400):
                errors.append(f"{wid}: title length must be between 5 and 400 characters")

            journal = str(w.get("journal_name") or "").strip()
            if len(journal) > 200:
                errors.append(f"{wid}: journal_name exceeds 200 characters")

            safety_hits = scan_text(json.dumps(w, ensure_ascii=False), check_intent_language=False)
            if safety_hits:
                rules = sorted({h["rule"] for h in safety_hits})
                errors.append(f"{wid}: failed confidentiality/safety scan ({', '.join(rules)})")

            pmcid = str(w.get("pmcid") or "").strip().upper()
            ndoi = normalize_doi(str(w.get("doi") or ""))
            oa_pdf_url = str(w.get("oa_pdf_url") or "").strip()

            if pmcid:
                if not PMCID_RE.fullmatch(pmcid):
                    errors.append(f"{wid}: invalid pmcid format {pmcid!r}")
                elif pmcid in existing_pmcids or pmcid in seen_new_pmcids:
                    errors.append(f"{wid}: duplicate pmcid already in catalog ({pmcid})")
                else:
                    seen_new_pmcids.add(pmcid)

            if ndoi:
                if ndoi in existing_dois or ndoi in seen_new_dois:
                    errors.append(f"{wid}: duplicate doi already in catalog ({ndoi})")
                else:
                    seen_new_dois.add(ndoi)

            has_valid_pmcid = bool(pmcid and PMCID_RE.fullmatch(pmcid))
            has_valid_pdf = bool(oa_pdf_url and is_public_https_url(oa_pdf_url))
            if oa_pdf_url and not has_valid_pdf:
                errors.append(f"{wid}: oa_pdf_url must be a public https:// URL (got {oa_pdf_url!r})")
            if not has_valid_pmcid and not has_valid_pdf:
                errors.append(f"{wid}: must provide a valid open-access pmcid (PMC...) or public https:// oa_pdf_url")

            if live_fetch and cache_dir is not None and not errors:
                if has_valid_pmcid:
                    try:
                        xml_bytes, _, _, _ = fetch_jats_xml(pmcid, cache_dir)
                        if b"<article" not in xml_bytes[:16384].lower():
                            errors.append(f"{wid}: fetched JATS XML for {pmcid} did not contain <article root")
                    except Exception as exc:
                        errors.append(f"{wid}: live JATS XML fetch failed for {pmcid}: {exc}")
                elif has_valid_pdf:
                    try:
                        pdf_bytes, _, pdf_sha, _ = fetch_oa_pdf(
                            oa_pdf_url,
                            cache_dir=cache_dir,
                            source_id=f"pdf_{wid}",
                        )
                        pages = extract_pdf_pages_text(pdf_bytes)
                        if not pages or not any(p.strip() for p in pages):
                            errors.append(f"{wid}: live oa_pdf_url had zero extractable text pages")
                        expected_sha = str(w.get("oa_pdf_sha256") or "").strip().lower()
                        if expected_sha and pdf_sha.lower() != expected_sha:
                            errors.append(
                                f"{wid}: oa_pdf_sha256 mismatch (expected {expected_sha}, got {pdf_sha.lower()})"
                            )
                    except Exception as exc:
                        errors.append(f"{wid}: live oa_pdf_url fetch failed: {exc}")
    finally:
        if tmp_cache_owned and cache_dir is not None:
            shutil.rmtree(cache_dir, ignore_errors=True)

    return len(errors) == 0, errors, added


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify [QUEUE] additions to catalog/works.json.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--base-file", required=True)
    parser.add_argument("--head-file", required=True)
    parser.add_argument("--live-fetch", action="store_true")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    base_data = json.loads(Path(args.base_file).read_text(encoding="utf-8"))
    head_data = json.loads(Path(args.head_file).read_text(encoding="utf-8"))
    ok, errors, added = verify_queue_additions(root, base_data, head_data, live_fetch=args.live_fetch)
    if ok:
        ids = ", ".join(str(w.get("id") or "") for w in added)
        print(f"ACCEPTED QUEUE ADDITION ({len(added)} works): {ids}")
        return 0
    print("REJECTED QUEUE ADDITION:")
    for err in errors:
        print(f"  - {err}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
