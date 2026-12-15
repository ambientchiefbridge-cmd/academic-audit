#!/usr/bin/env python3
"""Resolver, validator, and Crossref/JATS parsers for pre-audit retractions, Expressions of Concern, and prior public scrutiny."""
from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
import re
import time
from typing import Any
import urllib.error
import urllib.parse
import urllib.request

VALID_PRIOR_SCRUTINY_STATUSES: tuple[str, ...] = (
    "retracted_prior",
    "eoc_prior",
    "prior_scrutiny",
)

VALID_PRIOR_SCRUTINY_KINDS: tuple[str, ...] = (
    "retraction",
    "expression_of_concern",
    "published_correction",
    "retraction_watch_notice",
    "pubpeer_or_public_critique",
    "nominated_under_suspicion",
)

PRIOR_SCRUTINY_LABELS: dict[str, str] = {
    "retracted_prior": "Retracted prior to audit",
    "eoc_prior": "Expression of Concern prior to audit",
    "prior_scrutiny": "Prior correction or public scrutiny",
}

PRIOR_SCRUTINY_SHORT_LABELS: dict[str, str] = {
    "retracted_prior": "Retracted prior",
    "eoc_prior": "EOC prior",
    "prior_scrutiny": "Prior scrutiny",
}

PRIOR_SCRUTINY_CSS: dict[str, str] = {
    "retracted_prior": "is-retracted-prior",
    "eoc_prior": "is-eoc-prior",
    "prior_scrutiny": "is-prior-scrutiny",
}

PRIOR_SCRUTINY_KIND_LABELS: dict[str, str] = {
    "retraction": "Retraction notice",
    "expression_of_concern": "Expression of Concern",
    "published_correction": "Published correction / erratum",
    "retraction_watch_notice": "Retraction Watch record",
    "pubpeer_or_public_critique": "PubPeer / public post-publication critique",
    "nominated_under_suspicion": "Externally nominated for audit",
}

PUBPEER_V3_URL = "https://pubpeer.com/v3/publications?devkey=AcademicAudit"

_DATE_YMD_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_PLACEHOLDER_RE = re.compile(
    r"\b(?:TODO|TBD|FIXME|lorem\s+ipsum)\b|\[(?:insert|placeholder)[^\]]*\]",
    re.IGNORECASE,
)
_JATS_REL_RE = re.compile(r"<related-article\b([^>]*)>", re.IGNORECASE)
_JATS_TYPE_RE = re.compile(r'related-article-type="([^"]+)"', re.IGNORECASE)
_JATS_HREF_RE = re.compile(r'(?:xlink:)?href="([^"]+)"', re.IGNORECASE)

_REGISTRY_CACHE: dict[tuple[Path, int], dict[str, Any]] = {}


def _clean_doi(raw: Any) -> str:
    txt = str(raw or "").strip()
    txt = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", txt, flags=re.IGNORECASE)
    txt = re.sub(r"^doi:\s*", "", txt, flags=re.IGNORECASE)
    return txt.rstrip(".,;:)").strip().lower()


def _format_source_link(raw: Any) -> str:
    txt = str(raw or "").strip()
    if not txt:
        return ""
    if txt.startswith("https://") or txt.startswith("http://"):
        return txt
    cleaned_doi = _clean_doi(txt)
    if cleaned_doi.startswith("10.") and "/" in cleaned_doi:
        return f"https://doi.org/{cleaned_doi}"
    return txt


def validate_prior_scrutiny(value: Any) -> list[str]:
    """Validate optional prior_scrutiny metadata object on proof.json and manifest.json."""
    errors: list[str] = []
    if value is None or value == {}:
        return errors
    if not isinstance(value, dict):
        return ["prior_scrutiny must be an object"]

    status = value.get("status")
    if status is not None and status != "":
        if not isinstance(status, str) or status not in VALID_PRIOR_SCRUTINY_STATUSES:
            errors.append(
                f"prior_scrutiny.status must be one of {list(VALID_PRIOR_SCRUTINY_STATUSES)}, got {status!r}"
            )

    kinds = value.get("kinds")
    if kinds is not None:
        if not isinstance(kinds, list) or any(not isinstance(k, str) or k not in VALID_PRIOR_SCRUTINY_KINDS for k in kinds):
            errors.append(
                f"prior_scrutiny.kinds must be a list subset of {list(VALID_PRIOR_SCRUTINY_KINDS)}"
            )

    earliest = value.get("earliest_date")
    if earliest is not None and earliest != "":
        if not isinstance(earliest, str) or not _DATE_YMD_RE.fullmatch(earliest.strip()):
            errors.append(f"prior_scrutiny.earliest_date must be YYYY-MM-DD, got {earliest!r}")

    summary = value.get("summary")
    if summary is not None and summary != "":
        if not isinstance(summary, str):
            errors.append("prior_scrutiny.summary must be a string")
        else:
            if "\r" in summary or "\n" in summary:
                errors.append("prior_scrutiny.summary must be a single line without newlines")
            if len(summary.strip()) > 280:
                errors.append(f"prior_scrutiny.summary exceeds 280 characters ({len(summary.strip())})")
            if _PLACEHOLDER_RE.search(summary):
                errors.append("prior_scrutiny.summary contains placeholder text")

    sources = value.get("sources")
    if sources is not None:
        if not isinstance(sources, list):
            errors.append("prior_scrutiny.sources must be a list of https:// URLs or DOIs")
        else:
            for s in sources:
                st = str(s or "").strip()
                if not st:
                    continue
                if not (st.startswith("https://") or (st.lower().startswith("10.") and "/" in st)):
                    errors.append(f"prior_scrutiny.sources item must be an https:// URL or DOI, got {st!r}")

    return errors


def load_prior_scrutiny_registry(root: Path) -> dict[str, Any]:
    """Load and mtime-cache catalog/prior_scrutiny.json into by_work_id and by_doi lookups."""
    reg_path = root / "catalog" / "prior_scrutiny.json"
    if not reg_path.is_file():
        return {"by_work_id": {}, "by_doi": {}, "entries": {}}
    try:
        mtime = reg_path.stat().st_mtime_ns
    except OSError:
        return {"by_work_id": {}, "by_doi": {}, "entries": {}}

    cache_key = (root.resolve(), mtime)
    cached = _REGISTRY_CACHE.get(cache_key)
    if cached is not None:
        return cached

    try:
        data = json.loads(reg_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"by_work_id": {}, "by_doi": {}, "entries": {}}

    entries = data.get("entries") if isinstance(data, dict) else {}
    if not isinstance(entries, dict):
        entries = {}
    by_work_id: dict[str, dict[str, Any]] = {}
    by_doi: dict[str, dict[str, Any]] = {}
    for wid, rec in entries.items():
        if not isinstance(rec, dict):
            continue
        by_work_id[str(wid)] = rec
        c_doi = _clean_doi(rec.get("doi"))
        if c_doi:
            by_doi[c_doi] = rec

    result = {"by_work_id": by_work_id, "by_doi": by_doi, "entries": entries}
    _REGISTRY_CACHE[cache_key] = result
    return result


def parse_crossref_updated_by(updated_by: Any, *, audit_published_date: str = "") -> dict[str, Any]:
    """Extract Crossref/Retraction Watch retraction, EOC, and correction notices published on or before audit date."""
    if not isinstance(updated_by, list):
        return {"kinds": [], "earliest_date": "", "sources": [], "summary": ""}

    cutoff_ymd = audit_published_date.strip()[:10] if _DATE_YMD_RE.fullmatch(str(audit_published_date or "").strip()[:10]) else ""
    kinds: list[str] = []
    dates: list[str] = []
    sources: list[str] = []
    raw_labels: list[str] = []

    for item in updated_by:
        if not isinstance(item, dict):
            continue
        raw_type = str(item.get("type") or "").strip().lower().replace("-", "_").replace(" ", "_")
        src_name = str(item.get("source") or "").strip().lower()
        upd = item.get("updated") or {}
        dt_str = str(upd.get("date-time") or "")[:10] if isinstance(upd, dict) else ""
        if not _DATE_YMD_RE.fullmatch(dt_str):
            dt_parts = (upd.get("date-parts") or [[]])[0] if isinstance(upd, dict) else []
            if isinstance(dt_parts, list) and len(dt_parts) >= 3:
                dt_str = f"{int(dt_parts[0]):04d}-{int(dt_parts[1]):02d}-{int(dt_parts[2]):02d}"
            elif isinstance(dt_parts, list) and len(dt_parts) == 2:
                dt_str = f"{int(dt_parts[0]):04d}-{int(dt_parts[1]):02d}-01"
            else:
                dt_str = ""

        if cutoff_ymd and dt_str and dt_str > cutoff_ymd:
            continue

        mapped_kind = ""
        if raw_type in ("retraction", "withdrawal", "retracted"):
            mapped_kind = "retraction"
        elif raw_type in ("expression_of_concern", "concern"):
            mapped_kind = "expression_of_concern"
        elif raw_type in ("correction", "corrigendum", "erratum", "publisher_correction", "author_correction"):
            mapped_kind = "published_correction"
        if not mapped_kind:
            continue

        if mapped_kind not in kinds:
            kinds.append(mapped_kind)
        if src_name == "retraction-watch" and "retraction_watch_notice" not in kinds:
            kinds.append("retraction_watch_notice")
        if dt_str:
            dates.append(dt_str)

        notice_doi = _clean_doi(item.get("DOI") or item.get("doi"))
        if notice_doi:
            link = f"https://doi.org/{notice_doi}"
            if link not in sources:
                sources.append(link)
        lbl = str(item.get("label") or raw_type.replace("_", " ").title()).strip()
        tag = f"{lbl} ({dt_str})" if dt_str else lbl
        if tag not in raw_labels:
            raw_labels.append(tag)

    earliest = min(dates) if dates else ""
    summary = "Crossref notices prior to audit: " + "; ".join(raw_labels[:4]) if raw_labels else ""
    if len(summary) > 280:
        summary = summary[:277].rstrip() + "..."
    return {
        "kinds": kinds,
        "earliest_date": earliest,
        "sources": sources,
        "summary": summary,
    }


def extract_jats_prior_notices(xml_text: str) -> dict[str, Any]:
    """Scan JATS XML front matter <related-article> links for retraction, EOC, or correction notices."""
    if not xml_text:
        return {"kinds": [], "sources": [], "summary": ""}
    head = xml_text[:20000]
    kinds: list[str] = []
    sources: list[str] = []
    tags: list[str] = []

    for m in _JATS_REL_RE.finditer(head):
        attrs = m.group(1) or ""
        m_rt = _JATS_TYPE_RE.search(attrs)
        if not m_rt:
            continue
        rt = m_rt.group(1).strip().lower()
        mapped = ""
        if "retract" in rt:
            mapped = "retraction"
        elif "concern" in rt:
            mapped = "expression_of_concern"
        elif any(tok in rt for tok in ("correct", "errat", "corrig")):
            mapped = "published_correction"
        if not mapped:
            continue
        if mapped not in kinds:
            kinds.append(mapped)
        m_hr = _JATS_HREF_RE.search(attrs)
        if m_hr:
            href = m_hr.group(1).strip()
            fmt = _format_source_link(href)
            if fmt.startswith("https://") and fmt not in sources:
                sources.append(fmt)
            elif href and href.upper().startswith("PMC"):
                pmc_url = f"https://pmc.ncbi.nlm.nih.gov/articles/{href.upper()}/"
                if pmc_url not in sources:
                    sources.append(pmc_url)
        if rt not in tags:
            tags.append(rt)

    summary = "JATS XML related-article link: " + ", ".join(tags[:4]) if tags else ""
    return {"kinds": kinds, "sources": sources, "summary": summary[:280]}


def fetch_crossref_updated_by(doi: str, *, timeout: int = 10) -> list[dict[str, Any]]:
    """Best-effort Crossref updated-by fetch for a single DOI (returns [] on error or missing)."""
    cdoi = _clean_doi(doi)
    if not cdoi or not cdoi.startswith("10."):
        return []
    url = f"https://api.crossref.org/works/{urllib.parse.quote(cdoi, safe='/()')}"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "academic-audit/1.0 (mailto:notices@academicaudit.site)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            payload = json.loads(resp.read().decode("utf-8", errors="replace"))
        msg = payload.get("message") or {}
        upd = msg.get("updated-by") or []
        return upd if isinstance(upd, list) else []
    except (OSError, urllib.error.URLError, json.JSONDecodeError, ValueError):
        return []


def fetch_pubpeer_feedback(
    dois: list[str],
    *,
    timeout: int = 25,
    max_retries: int = 3,
) -> tuple[dict[str, dict[str, Any]], bool]:
    """Query PubPeer v3 publications endpoint for a list of DOIs returning ({clean_doi: feedback}, ok)."""
    cleaned: list[str] = []
    seen: set[str] = set()
    for d in dois:
        cd = _clean_doi(d)
        if cd.startswith("10.") and "/" in cd and cd not in seen:
            seen.add(cd)
            cleaned.append(cd)
    if not cleaned:
        return {}, True

    body_bytes = json.dumps({"dois": cleaned}).encode("utf-8")
    total_attempts = max(1, int(max_retries) + 1)
    for attempt in range(total_attempts):
        req = urllib.request.Request(
            PUBPEER_V3_URL,
            data=body_bytes,
            headers={
                "Content-Type": "application/json",
                "User-Agent": "academic-audit/1.0 (mailto:notices@academicaudit.site)",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                payload = json.loads(resp.read().decode("utf-8", errors="replace"))
            out: dict[str, dict[str, Any]] = {}
            for fb in payload.get("feedbacks") or []:
                if not isinstance(fb, dict):
                    continue
                cd = _clean_doi(fb.get("id"))
                if cd:
                    out[cd] = fb
            return out, True
        except urllib.error.HTTPError as exc:
            if exc.code == 429 and attempt < total_attempts - 1:
                ra_raw = exc.headers.get("Retry-After") if exc.headers else None
                try:
                    ra_val = float(ra_raw) if ra_raw is not None else float(5 * (attempt + 1))
                except (TypeError, ValueError):
                    ra_val = float(5 * (attempt + 1))
                time.sleep(min(65.0, max(2.0, ra_val + 1.0)))
                continue
            return {}, False
        except (OSError, urllib.error.URLError, json.JSONDecodeError, ValueError):
            return {}, False
    return {}, False


def parse_pubpeer_feedback(feedback: Any, *, audit_published_date: str = "") -> dict[str, Any]:
    """Extract date-gated PubPeer comment threads and publisher update flags from one feedback dict."""
    if not isinstance(feedback, dict):
        return {"kinds": [], "earliest_date": "", "sources": [], "summary": "", "comment_count": 0}

    raw_cut = str(audit_published_date or "").strip()[:10]
    cutoff_ymd = raw_cut if _DATE_YMD_RE.fullmatch(raw_cut) else ""

    kinds: list[str] = []
    dates: list[str] = []
    sources: list[str] = []
    update_labels: list[str] = []

    try:
        total_comments = int(feedback.get("total_comments") or 0)
    except (TypeError, ValueError):
        total_comments = 0
    last_ymd = str(feedback.get("last_commented_at") or "").strip()[:10]
    if not _DATE_YMD_RE.fullmatch(last_ymd):
        last_ymd = ""

    pp_url = str(feedback.get("url") or "").strip()
    comment_note = ""
    if total_comments > 0 and (not cutoff_ymd or not last_ymd or last_ymd <= cutoff_ymd):
        kinds.append("pubpeer_or_public_critique")
        if last_ymd:
            dates.append(last_ymd)
        if pp_url.startswith("https://pubpeer.com/") and pp_url not in sources:
            sources.append(pp_url)
        suffix = "s" if total_comments != 1 else ""
        date_part = f", last {last_ymd}" if last_ymd else ""
        comment_note = f"PubPeer thread ({total_comments} comment{suffix}{date_part})"

    for upd in feedback.get("updates") or []:
        if not isinstance(upd, dict):
            continue
        raw_type = str(upd.get("type") or "").strip().lower().replace("-", "_").replace(" ", "_")
        if raw_type in ("retracted", "retraction", "withdrawal", "withdrawn"):
            mapped = "retraction"
        elif raw_type in ("expression_of_concern", "concern"):
            mapped = "expression_of_concern"
        elif raw_type in ("corrected", "correction", "erratum", "corrigendum"):
            mapped = "published_correction"
        else:
            continue

        content = upd.get("content") if isinstance(upd.get("content"), dict) else {}
        ts = content.get("timestamp")
        upd_ymd = ""
        if isinstance(ts, (int, float)) and not isinstance(ts, bool) and ts > 0:
            secs = float(ts) / 1000.0 if ts > 1e11 else float(ts)
            try:
                upd_ymd = datetime.fromtimestamp(secs, tz=timezone.utc).strftime("%Y-%m-%d")
            except (OverflowError, OSError, ValueError):
                upd_ymd = ""

        if cutoff_ymd and upd_ymd and upd_ymd > cutoff_ymd:
            continue

        if mapped not in kinds:
            kinds.append(mapped)
        if upd_ymd:
            dates.append(upd_ymd)

        ident = content.get("identifier") if isinstance(content.get("identifier"), dict) else {}
        if ident.get("doi"):
            cdoi = _clean_doi(ident.get("doi"))
            if cdoi.startswith("10.") and "/" in cdoi:
                dlink = f"https://doi.org/{cdoi}"
                if dlink not in sources:
                    sources.append(dlink)
        elif ident.get("pubmed"):
            pmid = str(ident.get("pubmed") or "").strip()
            if pmid.isdigit():
                plink = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
                if plink not in sources:
                    sources.append(plink)

        lbl = str(content.get("type") or raw_type.replace("_", " ").title()).strip()
        tag = f"{lbl} ({upd_ymd})" if upd_ymd else lbl
        if tag not in update_labels:
            update_labels.append(tag)

    if kinds and pp_url.startswith("https://pubpeer.com/") and pp_url not in sources:
        sources.append(pp_url)

    summary = comment_note
    if not summary and update_labels:
        summary = "PubPeer update notices prior to audit: " + "; ".join(update_labels[:4])
    if len(summary) > 280:
        summary = summary[:277].rstrip() + "..."

    return {
        "kinds": kinds,
        "earliest_date": min(dates) if dates else "",
        "sources": sources,
        "summary": summary,
        "comment_count": total_comments if "pubpeer_or_public_critique" in kinds else 0,
    }


def _status_from_kinds(kinds: list[str]) -> str:
    kset = set(kinds)
    if "retraction" in kset:
        return "retracted_prior"
    if "expression_of_concern" in kset:
        return "eoc_prior"
    if kset:
        return "prior_scrutiny"
    return ""


def resolve_prior_scrutiny(
    proof: dict[str, Any],
    manifest: dict[str, Any] | None = None,
    *,
    registry_entry: dict[str, Any] | None = None,
    work_meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Merge explicit bundle metadata, catalog registry, and retraction metadata into one canonical flag."""
    mf = manifest or {}
    wm = work_meta if isinstance(work_meta, dict) else (proof.get("work_meta") or mf.get("work_meta") or {})
    if not isinstance(wm, dict):
        wm = {}

    kinds: list[str] = []
    sources: list[str] = []
    dates: list[str] = []
    summaries: list[str] = []
    source_kind = "none"

    for container, src_tag in ((proof, "explicit"), (mf, "explicit"), (registry_entry, "registry")):
        if not isinstance(container, dict):
            continue
        ps = container.get("prior_scrutiny") if "prior_scrutiny" in container else (container if src_tag == "registry" else None)
        if not isinstance(ps, dict):
            continue
        for k in ps.get("kinds") or []:
            if isinstance(k, str) and k in VALID_PRIOR_SCRUTINY_KINDS and k not in kinds:
                kinds.append(k)
        st_explicit = str(ps.get("status") or "").strip()
        if st_explicit == "retracted_prior" and "retraction" not in kinds:
            kinds.append("retraction")
        elif st_explicit == "eoc_prior" and "expression_of_concern" not in kinds:
            kinds.append("expression_of_concern")
        for s in ps.get("sources") or []:
            fmt = _format_source_link(s)
            if fmt and fmt not in sources:
                sources.append(fmt)
        dt = str(ps.get("earliest_date") or "").strip()
        if _DATE_YMD_RE.fullmatch(dt):
            dates.append(dt)
        sm = str(ps.get("summary") or "").strip()
        if sm and sm not in summaries:
            summaries.append(sm)
        if kinds or st_explicit:
            if source_kind == "none":
                source_kind = src_tag

    title = str(wm.get("title") or "").strip()
    if bool(wm.get("is_retracted")) or re.match(r"^retracted\s*:", title, re.IGNORECASE):
        if "retraction" not in kinds:
            kinds.append("retraction")
            if source_kind == "none":
                source_kind = "work_meta"
        if not summaries:
            summaries.append("Marked as retracted in published bibliographic metadata.")

    stratum = str(wm.get("stratum") or mf.get("stratum") or "").strip()
    if stratum == "nominated" and "nominated_under_suspicion" not in kinds:
        kinds.append("nominated_under_suspicion")
        if source_kind == "none":
            source_kind = "stratum"
        if not summaries:
            summaries.append("Externally nominated for audit rather than randomly sampled.")

    target = _clean_doi(wm.get("doi") or (registry_entry or {}).get("doi") or "")
    if target == "10.1016/s0140-6736(20)30367-6" and any("00083-x" in s.lower() for s in sources) and not wm.get("is_retracted"):
        # PMID 37777334 is an erratum. PMC10834372 retracts a different editorial.
        kinds = [k for k in kinds if k not in ("retraction", "retraction_watch_notice")]
        if "published_correction" not in kinds:
            kinds.append("published_correction")
        sources = [s for s in sources if "00083-x" not in s.lower()]
        summaries = ["Publisher correction to Table 1 on 2023-09-30. The hearing-loss editorial notice concerns a different DOI."]
        dates = ["2023-09-30"]
    status = _status_from_kinds(kinds)
    if not status:
        return {
            "flagged": False,
            "status": "",
            "label": "",
            "short_label": "",
            "css_class": "",
            "kinds": [],
            "earliest_date": "",
            "summary": "",
            "sources": [],
            "source": "none",
        }

    earliest = min(dates) if dates else ""
    summary = summaries[0] if summaries else PRIOR_SCRUTINY_LABELS[status]
    return {
        "flagged": True,
        "status": status,
        "label": PRIOR_SCRUTINY_LABELS[status],
        "short_label": PRIOR_SCRUTINY_SHORT_LABELS[status],
        "css_class": PRIOR_SCRUTINY_CSS[status],
        "kinds": kinds,
        "earliest_date": earliest,
        "summary": summary[:280],
        "sources": sources,
        "source": source_kind,
    }
