#!/usr/bin/env python3
"""Sync reader-submitted community audit requests from academicaudit.site/api/v1/requests."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
from typing import Any
import urllib.request

DEFAULT_REQUESTS_URL = "https://academicaudit.site/api/v1/requests"
USER_AGENT = "academic-audit/1.0 (+https://academicaudit.site/)"


def _clean_doi(raw: str) -> str:
    d = str(raw or "").strip()
    d = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", d, flags=re.IGNORECASE)
    d = re.sub(r"^doi:\s*", "", d, flags=re.IGNORECASE)
    return d.rstrip(".,;:)").lower()


def _normalize_req_key(item: dict[str, Any]) -> str:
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
    return ""


def merge_request_records(
    existing_items: list[dict[str, Any]],
    incoming_items: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Monotonically merge community request counts by normalized identifier key."""
    merged: dict[str, dict[str, Any]] = {}
    for src in (existing_items or [], incoming_items or []):
        for raw in src:
            if not isinstance(raw, dict):
                continue
            k = _normalize_req_key(raw)
            if not k:
                continue
            cnt = max(0, int(raw.get("count") or 0))
            if cnt <= 0:
                continue
            cur = merged.get(k)
            if cur is None:
                merged[k] = {
                    "key": k,
                    "work_id": str(raw.get("work_id") or "").strip(),
                    "doi": _clean_doi(str(raw.get("doi") or "")),
                    "pmcid": str(raw.get("pmcid") or "").strip().upper(),
                    "pmid": re.sub(r"\D+", "", str(raw.get("pmid") or "")).lstrip("0"),
                    "title": str(raw.get("title") or "").strip()[:300],
                    "journal_name": str(raw.get("journal_name") or "").strip()[:160],
                    "pub_year": raw.get("pub_year"),
                    "is_oa": bool(raw.get("is_oa", False)),
                    "check_family": str(raw.get("check_family") or "any").strip()[:60],
                    "count": cnt,
                    "updated_at_utc": str(raw.get("updated_at_utc") or ""),
                }
            else:
                cur["count"] = max(int(cur["count"]), cnt)
                for fld in ("work_id", "doi", "pmcid", "pmid", "title", "journal_name"):
                    if not cur.get(fld) and raw.get(fld):
                        cur[fld] = str(raw[fld]).strip()
                if cur.get("pub_year") is None and raw.get("pub_year") is not None:
                    cur["pub_year"] = raw["pub_year"]
                if raw.get("is_oa"):
                    cur["is_oa"] = True
                if str(raw.get("updated_at_utc") or "") > str(cur.get("updated_at_utc") or ""):
                    cur["updated_at_utc"] = str(raw.get("updated_at_utc") or "")
                    if raw.get("check_family"):
                        cur["check_family"] = str(raw["check_family"]).strip()[:60]
    out = list(merged.values())
    out.sort(key=lambda r: (-int(r["count"]), str(r.get("updated_at_utc") or ""), r["key"]))
    return out


def fetch_live_requests(url: str = DEFAULT_REQUESTS_URL, timeout: int = 5) -> list[dict[str, Any]]:
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8", errors="replace"))
    return list(data.get("items") or data.get("requests") or [])


def sync_requests(
    root: Path,
    from_file: Path | None = None,
    url: str = DEFAULT_REQUESTS_URL,
    local_cache: bool = False,
    timeout: int = 5,
) -> dict[str, Any]:
    """Fetch and monotonically merge reader requests into catalog/requests.json or .desk/live_requests.json."""
    dest = (root / ".desk" / "live_requests.json") if local_cache else (root / "catalog" / "requests.json")
    existing: list[dict[str, Any]] = []
    if dest.is_file():
        try:
            existing = list(json.loads(dest.read_text(encoding="utf-8")).get("requests") or [])
        except (OSError, json.JSONDecodeError):
            existing = []

    if from_file is not None:
        raw_obj = json.loads(from_file.read_text(encoding="utf-8"))
        incoming = list(raw_obj.get("items") or raw_obj.get("requests") or [])
    else:
        incoming = fetch_live_requests(url=url, timeout=timeout)

    merged = merge_request_records(existing, incoming)
    payload = {
        "schema": "academic-audit-requests.v1",
        "updated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "requests": merged,
    }
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sync reader-submitted community audit requests.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent), help="Repository root")
    parser.add_argument("--url", default=DEFAULT_REQUESTS_URL, help="Live requests API endpoint")
    parser.add_argument("--from-file", default="", help="Optional local JSON file instead of live HTTP fetch")
    parser.add_argument("--local-cache", action="store_true", help="Write to .desk/live_requests.json instead of catalog/requests.json")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    try:
        res = sync_requests(
            root=root,
            from_file=Path(args.from_file) if args.from_file else None,
            url=args.url,
            local_cache=args.local_cache,
        )
    except Exception as exc:
        print(f"Could not sync community requests: {exc}", file=sys.stderr)
        return 1

    reqs = res.get("requests") or []
    works_path = root / "catalog" / "works.json"
    known_dois: set[str] = set()
    if works_path.is_file():
        try:
            for w in json.loads(works_path.read_text(encoding="utf-8")).get("works") or []:
                d = _clean_doi(str(w.get("doi") or ""))
                if d:
                    known_dois.add(d)
        except (OSError, json.JSONDecodeError):
            pass

    uncataloged_oa = [r for r in reqs if r.get("doi") and r["doi"] not in known_dois and r.get("is_oa")]
    print(f"Synced {len(reqs)} community request(s) (uncataloged open-access DOIs: {len(uncataloged_oa)}).")
    for r in reqs[:10]:
        print(f"  - [{r['count']:>3}] {r['key']} | {r.get('title') or '(untitled)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
