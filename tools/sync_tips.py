#!/usr/bin/env python3
"""Sync anonymous tipline triage leads from academicaudit.site/api/v1/tips."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
from typing import Any
import urllib.request

DEFAULT_TIPS_URL = "https://academicaudit.site/api/v1/tips"
USER_AGENT = "academic-audit/1.0 (+https://academicaudit.site/)"


def _clean_doi(raw: str) -> str:
    d = str(raw or "").strip()
    d = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", d, flags=re.IGNORECASE)
    d = re.sub(r"^doi:\s*", "", d, flags=re.IGNORECASE)
    return d.rstrip(".,;:)").lower()


def _normalize_tip_key(item: dict[str, Any]) -> str:
    key = str(item.get("key") or "").strip().lower()
    if key:
        return key
    doi = _clean_doi(str(item.get("doi") or ""))
    if doi:
        return f"doi:{doi}"
    wid = str(item.get("work_id") or "").strip().lower()
    if wid:
        return f"work_id:{wid}"
    pmcid = str(item.get("pmcid") or "").strip().lower()
    if pmcid:
        return f"pmcid:{pmcid}"
    pmid = re.sub(r"\D+", "", str(item.get("pmid") or "")).lstrip("0")
    if pmid:
        return f"pmid:{pmid}"
    arxiv = str(item.get("arxiv") or "").strip().lower()
    if arxiv:
        return f"arxiv:{arxiv}"
    return ""


def _merge_unique_str(existing: list[str], incoming: list[str], limit: int) -> list[str]:
    out = list(existing)
    seen = {s.lower() for s in out}
    for val in incoming:
        s = str(val or "").strip()
        if not s or s.lower() in seen:
            continue
        seen.add(s.lower())
        out.append(s)
        if len(out) >= limit:
            break
    return out


def merge_tip_records(
    existing_items: list[dict[str, Any]],
    incoming_items: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Monotonically merge anonymous tipline triage metadata by normalized paper identifier key."""
    merged: dict[str, dict[str, Any]] = {}
    for src in (existing_items or [], incoming_items or []):
        for raw in src:
            if not isinstance(raw, dict):
                continue
            k = _normalize_tip_key(raw)
            if not k:
                continue
            cnt = max(0, int(raw.get("tip_count") or raw.get("count") or 0))
            if cnt <= 0:
                continue
            cats = [str(c).strip().lower() for c in (raw.get("categories") or []) if str(c).strip()]
            locs = [str(x).strip()[:60] for x in (raw.get("locators") or []) if str(x).strip()]
            ev_urls = [str(u).strip()[:420] for u in (raw.get("public_evidence_urls") or []) if str(u).strip()]
            cur = merged.get(k)
            if cur is None:
                merged[k] = {
                    "key": k,
                    "work_id": str(raw.get("work_id") or "").strip().lower(),
                    "doi": _clean_doi(str(raw.get("doi") or "")),
                    "pmcid": str(raw.get("pmcid") or "").strip().upper(),
                    "pmid": re.sub(r"\D+", "", str(raw.get("pmid") or "")).lstrip("0"),
                    "arxiv": str(raw.get("arxiv") or "").strip().lower(),
                    "paper_url": str(raw.get("paper_url") or "").strip()[:420],
                    "title": str(raw.get("title") or "").strip()[:300],
                    "journal_name": str(raw.get("journal_name") or "").strip()[:160],
                    "pub_year": raw.get("pub_year"),
                    "is_oa": bool(raw.get("is_oa", False)),
                    "tip_count": cnt,
                    "categories": _merge_unique_str([], cats, 8),
                    "locators": _merge_unique_str([], locs, 8),
                    "public_evidence_urls": _merge_unique_str([], ev_urls, 5),
                    "first_tipped_utc": str(raw.get("first_tipped_utc") or raw.get("last_tipped_utc") or ""),
                    "last_tipped_utc": str(raw.get("last_tipped_utc") or ""),
                }
            else:
                cur["tip_count"] = max(int(cur["tip_count"]), cnt)
                for fld in ("work_id", "doi", "pmcid", "pmid", "arxiv", "paper_url", "title", "journal_name"):
                    if not cur.get(fld) and raw.get(fld):
                        cur[fld] = str(raw[fld]).strip()
                if cur.get("pub_year") is None and raw.get("pub_year") is not None:
                    cur["pub_year"] = raw.get("pub_year")
                if raw.get("is_oa"):
                    cur["is_oa"] = True
                cur["categories"] = _merge_unique_str(cur["categories"], cats, 8)
                cur["locators"] = _merge_unique_str(cur["locators"], locs, 8)
                cur["public_evidence_urls"] = _merge_unique_str(cur["public_evidence_urls"], ev_urls, 5)
                if raw.get("last_tipped_utc") and str(raw["last_tipped_utc"]) > str(cur.get("last_tipped_utc") or ""):
                    cur["last_tipped_utc"] = str(raw["last_tipped_utc"])
                if raw.get("first_tipped_utc") and (
                    not cur.get("first_tipped_utc") or str(raw["first_tipped_utc"]) < str(cur["first_tipped_utc"])
                ):
                    cur["first_tipped_utc"] = str(raw["first_tipped_utc"])
    out = list(merged.values())
    out.sort(key=lambda r: (-int(r["tip_count"]), str(r.get("last_tipped_utc") or ""), r["key"]))
    return out


def fetch_live_tips(url: str = DEFAULT_TIPS_URL, timeout: int = 5) -> list[dict[str, Any]]:
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8", errors="replace"))
    return list(data.get("items") or data.get("tips") or [])


def sync_tips(
    root: Path,
    from_file: Path | None = None,
    url: str = DEFAULT_TIPS_URL,
    local_cache: bool = False,
    timeout: int = 5,
) -> dict[str, Any]:
    """Fetch and monotonically merge anonymous tipline metadata into catalog/tips.json or .desk/live_tips.json."""
    dest = (root / ".desk" / "live_tips.json") if local_cache else (root / "catalog" / "tips.json")
    existing: list[dict[str, Any]] = []
    if dest.is_file():
        try:
            existing = list(json.loads(dest.read_text(encoding="utf-8")).get("tips") or [])
        except (OSError, json.JSONDecodeError):
            existing = []

    if from_file is not None:
        raw_obj = json.loads(from_file.read_text(encoding="utf-8"))
        incoming = list(raw_obj.get("items") or raw_obj.get("tips") or [])
    else:
        incoming = fetch_live_tips(url=url, timeout=timeout)

    merged = merge_tip_records(existing, incoming)
    payload = {
        "schema": "academic-audit-tips.v1",
        "updated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "tips": merged,
    }
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sync anonymous tipline triage leads.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent), help="Repository root")
    parser.add_argument("--url", default=DEFAULT_TIPS_URL, help="Live tipline API endpoint")
    parser.add_argument("--from-file", default="", help="Optional local JSON file instead of live HTTP fetch")
    parser.add_argument("--local-cache", action="store_true", help="Write to .desk/live_tips.json instead of catalog/tips.json")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    try:
        res = sync_tips(
            root=root,
            from_file=Path(args.from_file) if args.from_file else None,
            url=args.url,
            local_cache=args.local_cache,
        )
    except Exception as exc:
        print(f"Could not sync anonymous tipline leads: {exc}", file=sys.stderr)
        return 1

    tips = res.get("tips") or []
    print(f"Synced {len(tips)} anonymous tipline lead(s).")
    for t in tips[:10]:
        cats = ",".join((t.get("categories") or [])[:2])
        print(f"  - [{t['tip_count']:>3}] {t['key']} | {cats} | {t.get('title') or '(untitled)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
