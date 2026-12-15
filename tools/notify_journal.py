#!/usr/bin/env python3
"""Automated journal and publisher integrity notification dispatcher for high-severity findings."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from email.message import EmailMessage
import html
import json
import os
from pathlib import Path
import re
import smtplib
import sys
from typing import Any
import urllib.error
import urllib.parse
import urllib.request

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from headline_impact import resolve_headline_impact  # noqa: E402
from plain_summary import resolve_plain_summary  # noqa: E402
from safety_and_redact import FORBIDDEN_INTENT_PATTERNS  # noqa: E402

_WORKS_CACHE: dict[Path, dict[str, dict[str, Any]]] = {}

PAGES_BASE_URL = "https://academicaudit.site"
REPO_URL = "https://github.com/ambientchiefbridge-cmd/academic-audit"
HIGH_SEVERITY_LEVELS = frozenset(
    {
        "MATHEMATICAL_IMPOSSIBILITY",
        "DECISION_FLIPPING_ERROR",
        "STRUCTURAL_VALIDITY_FAILURE",
        "EXTERNAL_RECORD_CONTRADICTION",
    }
)
CLOUDFLARE_UNCONFIGURED_CODES = (
    "recipient_plan_restricted",
    "sending_disabled",
    "sender_not_configured",
)


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def load_contacts(root: Path) -> dict[str, Any]:
    path = root / "catalog" / "journal_contacts.json"
    if not path.is_file():
        return {
            "schema": "academic-audit-journal-contacts.v1",
            "forward_cutoff_utc": "9999-12-31T23:59:59Z",
            "default_from_address": "notices@academicaudit.site",
            "default_from_name": "Academic Audit Verification Notices",
            "default_reply_to": "notices@academicaudit.site",
            "daily_per_recipient_limit": 5,
            "by_issn": {},
            "by_doi_prefix": {},
            "by_publisher": {},
        }
    return _read_json(path)


def load_notifications_log(root: Path) -> dict[str, Any]:
    path = root / "catalog" / "notifications_log.json"
    if not path.is_file():
        return {"schema": "academic-audit-notifications-log.v1", "events": []}
    data = _read_json(path)
    if not isinstance(data, dict):
        return {"schema": "academic-audit-notifications-log.v1", "events": []}
    if not isinstance(data.get("events"), list):
        data["events"] = []
    return data


def save_notifications_log(root: Path, log_data: dict[str, Any]) -> None:
    path = root / "catalog" / "notifications_log.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "schema": str(log_data.get("schema") or "academic-audit-notifications-log.v1"),
        "events": list(log_data.get("events") or []),
    }
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def parse_iso_utc(ts: str) -> datetime | None:
    raw = str(ts or "").strip()
    if not raw:
        return None
    if raw.endswith("Z"):
        raw = raw[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(raw)
    except ValueError:
        return None
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def _normalize_issn(raw: str) -> str:
    cleaned = re.sub(r"[^0-9Xx]", "", str(raw or "").upper())
    if len(cleaned) == 8:
        return f"{cleaned[:4]}-{cleaned[4:]}"
    return str(raw or "").strip().upper()


def _clean_doi(raw: str) -> str:
    return re.sub(r"^https?://(?:dx\.)?doi\.org/", "", str(raw or "").strip(), flags=re.IGNORECASE).strip()


def _load_catalog_work(root: Path, wid: str) -> dict[str, Any]:
    resolved_root = root.resolve()
    cached = _WORKS_CACHE.get(resolved_root)
    if cached is None:
        works_path = root / "catalog" / "works.json"
        cached = {}
        if works_path.is_file():
            try:
                data = _read_json(works_path)
                for entry in data.get("works") or []:
                    if isinstance(entry, dict) and entry.get("id"):
                        cached[str(entry["id"])] = entry
            except (OSError, json.JSONDecodeError):
                cached = {}
        _WORKS_CACHE[resolved_root] = cached
    return cached.get(wid) or {}


def _merge_work_meta(proof_meta: dict[str, Any], catalog_work: dict[str, Any]) -> dict[str, Any]:
    merged = dict(proof_meta)
    for field in ("title", "doi", "pmcid", "pub_year", "journal_name", "journal_issn", "publisher", "authors"):
        if not merged.get(field) and catalog_work.get(field):
            merged[field] = catalog_work[field]
    if "is_retracted" not in merged and "is_retracted" in catalog_work:
        merged["is_retracted"] = catalog_work["is_retracted"]
    return merged


def _has_superseding_rebuttal(bundle_dir: Path) -> bool:
    reb_dir = bundle_dir / "rebuttals"
    if not reb_dir.is_dir():
        return False
    for rd in sorted(reb_dir.iterdir()):
        rj = rd / "rebuttal.json"
        if not rj.is_file():
            continue
        try:
            data = _read_json(rj)
        except (OSError, json.JSONDecodeError):
            continue
        if str(data.get("claimed_outcome") or "").strip() == "AUDIT_SUPERSEDED_BY_COUNTERPROOF":
            return True
    return False


def _load_taxonomy_verdicts(root: Path) -> dict[str, dict[str, Any]]:
    tax_path = root / "catalog" / "taxonomy.json"
    if not tax_path.is_file():
        return {}
    try:
        data = _read_json(tax_path)
    except (OSError, json.JSONDecodeError):
        return {}
    verdicts = data.get("verdicts")
    return verdicts if isinstance(verdicts, dict) else {}


def _load_timestamp_sha(bundle_dir: Path, manifest: dict[str, Any]) -> str:
    tp_path = bundle_dir / "timestamp_proof.json"
    if tp_path.is_file():
        try:
            tp_data = _read_json(tp_path)
            sha = str(tp_data.get("payload_sha256") or "").strip()
            if sha:
                return sha
        except (OSError, json.JSONDecodeError):
            pass
    return str(manifest.get("payload_sha256") or "").strip()


def check_qualification(
    root: Path,
    wid: str,
    *,
    allow_backfill: bool = False,
    require_affects_headline: bool = False,
) -> tuple[bool, str, dict[str, Any]]:
    bundle_dir = root / "audits" / wid
    proof_path = bundle_dir / "proof.json"
    manifest_path = bundle_dir / "manifest.json"

    contacts_cfg = load_contacts(root)
    log_data = load_notifications_log(root)
    ctx: dict[str, Any] = {
        "work_id": wid,
        "contacts_cfg": contacts_cfg,
        "log_data": log_data,
        "proof": {},
        "manifest": {},
        "work_meta": {},
        "high_sev_checks": [],
        "ts_sha256": "",
    }

    for ev in log_data.get("events") or []:
        if isinstance(ev, dict) and ev.get("work_id") == wid and ev.get("status") == "sent":
            return False, "already_sent", ctx

    if not proof_path.is_file():
        return False, "missing_proof", ctx

    proof = _read_json(proof_path)
    manifest = _read_json(manifest_path) if manifest_path.is_file() else {}
    catalog_work = _load_catalog_work(root, wid)
    proof_meta = proof.get("work_meta") if isinstance(proof.get("work_meta"), dict) else {}
    work_meta = _merge_work_meta(proof_meta, catalog_work)

    from assessment import lookup
    replay = lookup(root,wid,manifest)
    if replay and (replay.get("headline") or replay.get("effective") != "FINDING_CONFIRMED" or replay.get("additions") or replay.get("verified")!=replay.get("total")):
        return False, "reassessment_requires_editorial_review", ctx
    ctx["proof"] = proof
    ctx["manifest"] = manifest
    ctx["work_meta"] = work_meta
    ctx["ts_sha256"] = _load_timestamp_sha(bundle_dir, manifest)

    if str(proof.get("overall_verdict") or "").strip() != "FINDING_CONFIRMED":
        return False, "not_finding_confirmed", ctx

    if _has_superseding_rebuttal(bundle_dir):
        return False, "superseded_by_rebuttal", ctx

    if work_meta.get("is_retracted") is True or catalog_work.get("is_retracted") is True:
        return False, "already_retracted", ctx

    if require_affects_headline:
        impact_info = resolve_headline_impact(proof, manifest)
        if impact_info.get("status") != "affects_headline":
            return False, f"impact_{impact_info.get('status') or 'unspecified'}", ctx

    if not allow_backfill:
        cutoff_dt = parse_iso_utc(str(contacts_cfg.get("forward_cutoff_utc") or ""))
        pub_dt = parse_iso_utc(str(manifest.get("published_at_utc") or ""))
        if cutoff_dt is None or pub_dt is None or pub_dt < cutoff_dt:
            return False, "pre_cutoff_historical", ctx

    taxonomy_verdicts = _load_taxonomy_verdicts(root)
    high_sev_checks: list[dict[str, Any]] = []
    for chk in proof.get("checks") or []:
        if not isinstance(chk, dict):
            continue
        code = str(chk.get("claimed_verdict") or "").strip()
        if not code or code == "REPRODUCED_CLEAN":
            continue
        sev = str((taxonomy_verdicts.get(code) or {}).get("severity") or "").strip()
        if sev in HIGH_SEVERITY_LEVELS:
            enriched = dict(chk)
            enriched["_severity"] = sev
            high_sev_checks.append(enriched)

    ctx["high_sev_checks"] = high_sev_checks
    if not high_sev_checks:
        return False, "no_high_severity_findings", ctx

    return True, "qualifies", ctx


def resolve_journal_contact(
    contacts_cfg: dict[str, Any],
    *,
    journal_issn: Any = "",
    doi: str = "",
    journal_name: str = "",
    publisher: str = "",
) -> tuple[dict[str, Any] | None, str]:
    by_issn = {
        _normalize_issn(k): v
        for k, v in (contacts_cfg.get("by_issn") or {}).items()
        if isinstance(v, dict)
    }
    issn_candidates: list[str] = []
    if isinstance(journal_issn, list):
        issn_candidates.extend(str(item) for item in journal_issn)
    elif isinstance(journal_issn, str) and journal_issn.strip():
        issn_candidates.extend(re.split(r"[,;\s]+", journal_issn.strip()))

    for raw_issn in issn_candidates:
        norm = _normalize_issn(raw_issn)
        if norm and norm in by_issn:
            return dict(by_issn[norm]), "by_issn"

    clean_doi = _clean_doi(doi)
    m_prefix = re.match(r"^(10\.\d+)(?:/|$)", clean_doi)
    if m_prefix:
        prefix = m_prefix.group(1)
        by_doi_prefix = contacts_cfg.get("by_doi_prefix") or {}
        if prefix in by_doi_prefix and isinstance(by_doi_prefix[prefix], dict):
            return dict(by_doi_prefix[prefix]), "by_doi_prefix"

    by_publisher = contacts_cfg.get("by_publisher") or {}
    sorted_keys = sorted((k for k in by_publisher if isinstance(by_publisher[k], dict)), key=len, reverse=True)
    for target in (str(publisher or "").strip(), str(journal_name or "").strip()):
        if not target:
            continue
        for key in sorted_keys:
            pattern = re.compile(rf"(?<![A-Za-z0-9]){re.escape(key)}(?![A-Za-z0-9])", re.IGNORECASE)
            if pattern.search(target):
                return dict(by_publisher[key]), "by_publisher"

    return None, ""


def _format_authors_short(authors: Any) -> str:
    if not isinstance(authors, list):
        return ""
    names = [str(a.get("name") or "").strip() for a in authors if isinstance(a, dict) and str(a.get("name") or "").strip()]
    if not names:
        return ""
    if len(names) <= 4:
        return ", ".join(names)
    return f"{', '.join(names[:4])}, et al."


def _truncate_text(text: str, max_len: int) -> str:
    cleaned = " ".join(str(text or "").split()).strip()
    if len(cleaned) <= max_len:
        return cleaned
    return cleaned[: max_len - 3].rstrip() + "..."


def _scan_forbidden_intent(text: str) -> None:
    for label, pattern in FORBIDDEN_INTENT_PATTERNS:
        m = pattern.search(text)
        if m:
            raise ValueError(f"Gate-C forbidden intent pattern matched ({label}): {m.group(0)!r}")


def compose_journal_notice(
    wid: str,
    proof: dict[str, Any],
    manifest: dict[str, Any],
    contact: dict[str, Any],
    *,
    high_sev_checks: list[dict[str, Any]],
    ts_sha256: str = "",
    work_meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    meta = dict(work_meta or proof.get("work_meta") or {})
    title = _truncate_text(str(meta.get("title") or wid), 240)
    doi = _clean_doi(str(meta.get("doi") or ""))
    pmcid = str(meta.get("pmcid") or "").strip()
    journal_name = str(meta.get("journal_name") or "").strip()
    pub_year = str(meta.get("pub_year") or "").strip()
    authors_line = _format_authors_short(meta.get("authors"))
    office_name = str(contact.get("office_name") or journal_name or "Editorial Office").strip()

    subj_ident = doi or wid
    subj_venue = journal_name or wid
    subject = _truncate_text(
        f"Machine-verified reproducibility discrepancy notice: {subj_ident} ({subj_venue})",
        160,
    )

    plain_summary = resolve_plain_summary(proof, manifest)
    audit_url = f"{PAGES_BASE_URL}/audits/{wid}/"
    bundle_url = f"{REPO_URL}/tree/main/audits/{wid}"
    rebuttal_guide_url = f"{PAGES_BASE_URL}/about/#rebuttals"
    rebuttal_issue_url = f"{REPO_URL}/issues/new?template=rebuttal.yml&title=" + urllib.parse.quote(f"[REBUTTAL] {wid}")
    sha_display = ts_sha256 or str(manifest.get("payload_sha256") or "pending")

    cite_parts: list[str] = [title]
    if authors_line:
        cite_parts.append(authors_line)
    if journal_name:
        cite_parts.append(f"{journal_name} ({pub_year})" if pub_year else journal_name)
    elif pub_year:
        cite_parts.append(pub_year)
    if doi:
        cite_parts.append(f"https://doi.org/{doi}")
    if pmcid:
        cite_parts.append(pmcid)
    citation_line = " | ".join(cite_parts)

    text_lines = [
        f"Dear {office_name},",
        "",
        "Academic Audit has published a deterministic verification report identifying one or more high-severity numerical, structural, or source-record discrepancies in the following publication:",
        "",
        citation_line,
        "",
        "Summary of findings:",
        plain_summary,
        "",
        "Verified checks:",
    ]
    html_checks: list[str] = []
    for chk in high_sev_checks:
        cid = str(chk.get("id") or "").strip()
        code = str(chk.get("claimed_verdict") or "").strip()
        loc = chk.get("source_locator") if isinstance(chk.get("source_locator"), dict) else {}
        quote = _truncate_text(str(loc.get("verbatim_quote") or ""), 240)
        summary = _truncate_text(str(chk.get("counterfactual_summary") or ""), 400)
        line = f"- [{cid}] {code}"
        if summary:
            line += f": {summary}"
        if quote:
            line += f' (Source excerpt: "{quote}")'
        text_lines.append(line)

        li_html = (
            f"<li><code>{html.escape(cid)}</code> (<code>{html.escape(code)}</code>)"
            + (f": {html.escape(summary)}" if summary else "")
            + (f'<br><em>Source excerpt:</em> &ldquo;{html.escape(quote)}&rdquo;' if quote else "")
            + "</li>"
        )
        html_checks.append(li_html)

    text_lines.extend(
        [
            "",
            f"Published audit page: {audit_url}",
            f"Source bundle and machine-checkable proof: {bundle_url}",
            f"RFC 3161 bundle SHA-256: {sha_display}",
            f"Author and editor counter-proof process: {rebuttal_guide_url}",
            f"Submit a rebuttal or correction notice: {rebuttal_issue_url}",
            "",
            "This notice reports deterministic computational checks against published records and offers a public counter-proof channel.",
        ]
    )
    text_body = "\n".join(text_lines)

    summary_html = "<br>".join(html.escape(ln) for ln in plain_summary.splitlines() if ln.strip())
    html_body = (
        "<!doctype html><html><body style=\"font-family: Georgia, serif; color: #141413; line-height: 1.55;\">"
        f"<p>Dear {html.escape(office_name)},</p>"
        "<p>Academic Audit has published a deterministic verification report identifying one or more high-severity "
        "numerical, structural, or source-record discrepancies in the following publication:</p>"
        f"<p><strong>{html.escape(citation_line)}</strong></p>"
        f"<p>{summary_html}</p>"
        f"<ul>{''.join(html_checks)}</ul>"
        "<ul>"
        f"<li>Published audit page: <a href=\"{html.escape(audit_url, quote=True)}\">{html.escape(audit_url)}</a></li>"
        f"<li>Source bundle: <a href=\"{html.escape(bundle_url, quote=True)}\">{html.escape(bundle_url)}</a></li>"
        f"<li>RFC 3161 bundle SHA-256: <code>{html.escape(sha_display)}</code></li>"
        f"<li>Counter-proof process: <a href=\"{html.escape(rebuttal_guide_url, quote=True)}\">{html.escape(rebuttal_guide_url)}</a></li>"
        f"<li>Submit a rebuttal or correction: <a href=\"{html.escape(rebuttal_issue_url, quote=True)}\">{html.escape(rebuttal_issue_url)}</a></li>"
        "</ul>"
        "<p style=\"color: #57564f; font-size: 0.92em;\">This notice reports deterministic computational checks against "
        "published records and offers a public counter-proof channel.</p>"
        "</body></html>"
    )

    _scan_forbidden_intent(f"{subject}\n{text_body}\n{html_body}")
    return {
        "subject": subject,
        "text": text_body,
        "html": html_body,
        "headers": {"X-Academic-Audit-Work-ID": wid},
    }


def _classify_cloudflare_403(body_text: str) -> str:
    lower = body_text.lower()
    for code in CLOUDFLARE_UNCONFIGURED_CODES:
        if code in lower:
            return code
    return ""


def send_via_cloudflare(
    notice: dict[str, Any],
    *,
    to_email: str,
    from_address: str,
    from_name: str,
    reply_to: str,
    account_id: str,
    api_token: str,
    timeout: int = 30,
) -> dict[str, Any]:
    url = f"https://api.cloudflare.com/client/v4/accounts/{urllib.parse.quote(account_id)}/email/sending/send"
    payload = {
        "from": {"address": from_address, "name": from_name},
        "to": [to_email],
        "reply_to": {"address": reply_to, "name": from_name},
        "subject": notice["subject"],
        "text": notice["text"],
        "html": notice["html"],
        "headers": notice.get("headers") or {},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {api_token}",
            "Content-Type": "application/json",
            "User-Agent": "academic-audit-notifier/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
        parsed = json.loads(raw)
        if parsed.get("success") is True:
            result = parsed.get("result") or {}
            return {
                "ok": True,
                "provider": "cloudflare",
                "message_id": str(result.get("message_id") or ""),
            }
        return {
            "ok": False,
            "provider": "cloudflare",
            "error": _truncate_text(raw, 300),
        }
    except urllib.error.HTTPError as exc:
        body_text = exc.read().decode("utf-8", errors="replace")
        reason = _classify_cloudflare_403(body_text) if exc.code == 403 else ""
        out: dict[str, Any] = {
            "ok": False,
            "provider": "cloudflare",
            "error": f"HTTP {exc.code}: {_truncate_text(body_text, 300)}",
        }
        if reason:
            out["unconfigured_reason"] = reason
        return out
    except (urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
        return {"ok": False, "provider": "cloudflare", "error": _truncate_text(str(exc), 300)}


def send_via_resend(
    notice: dict[str, Any],
    *,
    to_email: str,
    from_address: str,
    from_name: str,
    reply_to: str,
    api_key: str,
    timeout: int = 30,
) -> dict[str, Any]:
    payload = {
        "from": f"{from_name} <{from_address}>",
        "to": [to_email],
        "reply_to": reply_to,
        "subject": notice["subject"],
        "text": notice["text"],
        "html": notice["html"],
        "headers": notice.get("headers") or {},
    }
    req = urllib.request.Request(
        "https://api.resend.com/emails",
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "academic-audit-notifier/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
        parsed = json.loads(raw)
        return {
            "ok": True,
            "provider": "resend",
            "message_id": str(parsed.get("id") or ""),
        }
    except urllib.error.HTTPError as exc:
        body_text = exc.read().decode("utf-8", errors="replace")
        return {
            "ok": False,
            "provider": "resend",
            "error": f"HTTP {exc.code}: {_truncate_text(body_text, 300)}",
        }
    except (urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
        return {"ok": False, "provider": "resend", "error": _truncate_text(str(exc), 300)}


def send_via_smtp(
    notice: dict[str, Any],
    *,
    to_email: str,
    from_address: str,
    from_name: str,
    reply_to: str,
    host: str,
    port: int,
    user: str,
    password: str,
    timeout: int = 30,
) -> dict[str, Any]:
    msg = EmailMessage()
    msg["Subject"] = notice["subject"]
    msg["From"] = f"{from_name} <{from_address}>"
    msg["To"] = to_email
    msg["Reply-To"] = reply_to
    for hk, hv in (notice.get("headers") or {}).items():
        msg[str(hk)] = str(hv)
    msg.set_content(notice["text"])
    msg.add_alternative(notice["html"], subtype="html")
    msg_id = str(msg["Message-ID"] or "")

    try:
        if int(port) == 465:
            with smtplib.SMTP_SSL(host, int(port), timeout=timeout) as server:
                if user and password:
                    server.login(user, password)
                server.send_message(msg)
        else:
            with smtplib.SMTP(host, int(port), timeout=timeout) as server:
                server.ehlo()
                server.starttls()
                server.ehlo()
                if user and password:
                    server.login(user, password)
                server.send_message(msg)
        return {"ok": True, "provider": "smtp", "message_id": msg_id}
    except (OSError, smtplib.SMTPException, ValueError) as exc:
        return {"ok": False, "provider": "smtp", "error": _truncate_text(str(exc), 300)}


def select_provider(provider_arg: str = "auto") -> str | None:
    mode = str(provider_arg or "auto").strip().lower()
    cf_ready = bool(os.environ.get("CLOUDFLARE_ACCOUNT_ID", "").strip() and os.environ.get("CLOUDFLARE_EMAIL_API_TOKEN", "").strip())
    resend_ready = bool(os.environ.get("RESEND_API_KEY", "").strip())
    smtp_ready = bool(
        os.environ.get("SMTP_HOST", "").strip()
        and os.environ.get("SMTP_USER", "").strip()
        and os.environ.get("SMTP_PASS", "").strip()
    )

    if mode == "auto":
        if cf_ready:
            return "cloudflare"
        if resend_ready:
            return "resend"
        if smtp_ready:
            return "smtp"
        return None
    if mode == "cloudflare":
        return "cloudflare" if cf_ready else None
    if mode == "resend":
        return "resend" if resend_ready else None
    if mode == "smtp":
        return "smtp" if smtp_ready else None
    raise ValueError(f"Unknown notification provider: {provider_arg!r}")


def _daily_sent_count(log_data: dict[str, Any], recipient_email: str, utc_day: str) -> int:
    target = recipient_email.strip().lower()
    count = 0
    for ev in log_data.get("events") or []:
        if not isinstance(ev, dict):
            continue
        if ev.get("status") != "sent":
            continue
        if str(ev.get("recipient_email") or "").strip().lower() != target:
            continue
        if str(ev.get("recorded_at_utc") or "").startswith(utc_day):
            count += 1
    return count


def _build_event(
    *,
    wid: str,
    doi: str,
    journal_name: str,
    office_name: str,
    recipient_email: str,
    match_method: str,
    web_form_url: str,
    status: str,
    provider: str,
    message_id: str,
    recorded_at_utc: str,
    high_severity_codes: list[str],
    error: str,
) -> dict[str, Any]:
    return {
        "work_id": wid,
        "doi": doi,
        "journal_name": journal_name,
        "office_name": office_name,
        "recipient_email": recipient_email,
        "match_method": match_method,
        "web_form_url": web_form_url,
        "status": status,
        "provider": provider,
        "message_id": message_id,
        "recorded_at_utc": recorded_at_utc,
        "high_severity_codes": high_severity_codes,
        "error": error,
    }


def _dispatch_notice(
    provider_name: str,
    notice: dict[str, Any],
    *,
    to_email: str,
    from_address: str,
    from_name: str,
    reply_to: str,
) -> dict[str, Any]:
    if provider_name == "cloudflare":
        return send_via_cloudflare(
            notice,
            to_email=to_email,
            from_address=from_address,
            from_name=from_name,
            reply_to=reply_to,
            account_id=os.environ.get("CLOUDFLARE_ACCOUNT_ID", "").strip(),
            api_token=os.environ.get("CLOUDFLARE_EMAIL_API_TOKEN", "").strip(),
        )
    if provider_name == "resend":
        return send_via_resend(
            notice,
            to_email=to_email,
            from_address=from_address,
            from_name=from_name,
            reply_to=reply_to,
            api_key=os.environ.get("RESEND_API_KEY", "").strip(),
        )
    if provider_name == "smtp":
        raw_port = os.environ.get("SMTP_PORT", "").strip()
        port = int(raw_port) if raw_port else 587
        return send_via_smtp(
            notice,
            to_email=to_email,
            from_address=from_address,
            from_name=from_name,
            reply_to=reply_to,
            host=os.environ.get("SMTP_HOST", "").strip(),
            port=port,
            user=os.environ.get("SMTP_USER", "").strip(),
            password=os.environ.get("SMTP_PASS", "").strip(),
        )
    raise ValueError(f"Unsupported provider: {provider_name!r}")


def notify_work(
    root: Path,
    wid: str,
    *,
    provider: str = "auto",
    dry_run: bool = False,
    allow_backfill: bool = False,
    test_to: str = "",
    ci_mode: bool = False,
) -> dict[str, Any]:
    del ci_mode  # Reserved for caller symmetry; exit-code behavior is handled in main().
    qualifies, reason, ctx = check_qualification(root, wid, allow_backfill=allow_backfill)
    if not qualifies:
        return {
            "work_id": wid,
            "status": "skipped_not_qualifying",
            "reason": reason,
            "log_written": False,
        }

    contacts_cfg = ctx["contacts_cfg"]
    log_data = ctx["log_data"]
    proof = ctx["proof"]
    manifest = ctx["manifest"]
    work_meta = ctx["work_meta"]
    high_sev_checks = ctx["high_sev_checks"]
    ts_sha256 = ctx["ts_sha256"]

    doi = _clean_doi(str(work_meta.get("doi") or ""))
    journal_name = str(work_meta.get("journal_name") or "").strip()
    publisher = str(work_meta.get("publisher") or "").strip()
    high_sev_codes = sorted({str(c.get("claimed_verdict") or "") for c in high_sev_checks if c.get("claimed_verdict")})
    now_dt = datetime.now(timezone.utc)
    now_iso = now_dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    today_utc = now_iso[:10]

    contact, match_method = resolve_journal_contact(
        contacts_cfg,
        journal_issn=work_meta.get("journal_issn") or "",
        doi=doi,
        journal_name=journal_name,
        publisher=publisher,
    )

    if contact is None and not test_to.strip():
        event = _build_event(
            wid=wid,
            doi=doi,
            journal_name=journal_name,
            office_name="",
            recipient_email="",
            match_method="",
            web_form_url="",
            status="unmapped_journal",
            provider="",
            message_id="",
            recorded_at_utc=now_iso,
            high_severity_codes=high_sev_codes,
            error="No matching verified editorial integrity contact in catalog/journal_contacts.json",
        )
        if not dry_run:
            log_data["events"].append(event)
            save_notifications_log(root, log_data)
        return {**event, "log_written": not dry_run}

    effective_contact = dict(contact or {"office_name": journal_name or wid, "email": "", "web_form_url": ""})
    office_name = str(effective_contact.get("office_name") or "").strip()
    web_form_url = str(effective_contact.get("web_form_url") or "").strip()
    target_email = test_to.strip() or str(effective_contact.get("email") or "").strip()

    if not target_email and web_form_url:
        event = _build_event(
            wid=wid,
            doi=doi,
            journal_name=journal_name,
            office_name=office_name,
            recipient_email="",
            match_method=match_method,
            web_form_url=web_form_url,
            status="manual_form_only",
            provider="",
            message_id="",
            recorded_at_utc=now_iso,
            high_severity_codes=high_sev_codes,
            error="",
        )
        if not dry_run:
            log_data["events"].append(event)
            save_notifications_log(root, log_data)
        return {**event, "log_written": not dry_run}

    if not target_email:
        event = _build_event(
            wid=wid,
            doi=doi,
            journal_name=journal_name,
            office_name=office_name,
            recipient_email="",
            match_method=match_method,
            web_form_url=web_form_url,
            status="unmapped_journal",
            provider="",
            message_id="",
            recorded_at_utc=now_iso,
            high_severity_codes=high_sev_codes,
            error="Matched contact record has neither email nor web_form_url",
        )
        if not dry_run:
            log_data["events"].append(event)
            save_notifications_log(root, log_data)
        return {**event, "log_written": not dry_run}

    daily_limit = int(contacts_cfg.get("daily_per_recipient_limit") or 5)
    if not test_to.strip() and _daily_sent_count(log_data, target_email, today_utc) >= daily_limit:
        event = _build_event(
            wid=wid,
            doi=doi,
            journal_name=journal_name,
            office_name=office_name,
            recipient_email=target_email,
            match_method=match_method,
            web_form_url=web_form_url,
            status="deferred_rate_limit",
            provider="",
            message_id="",
            recorded_at_utc=now_iso,
            high_severity_codes=high_sev_codes,
            error=f"Daily per-recipient cap ({daily_limit}) reached for {today_utc}",
        )
        if not dry_run:
            log_data["events"].append(event)
            save_notifications_log(root, log_data)
        return {**event, "log_written": not dry_run}

    notice = compose_journal_notice(
        wid,
        proof,
        manifest,
        effective_contact,
        high_sev_checks=high_sev_checks,
        ts_sha256=ts_sha256,
        work_meta=work_meta,
    )

    if dry_run:
        return {
            "work_id": wid,
            "doi": doi,
            "journal_name": journal_name,
            "office_name": office_name,
            "recipient_email": target_email,
            "match_method": match_method,
            "web_form_url": web_form_url,
            "status": "dry_run",
            "provider": select_provider(provider) or "",
            "message_id": "",
            "recorded_at_utc": now_iso,
            "high_severity_codes": high_sev_codes,
            "error": "",
            "log_written": False,
            "notice": notice,
        }

    selected_provider = select_provider(provider)
    if not selected_provider:
        event = _build_event(
            wid=wid,
            doi=doi,
            journal_name=journal_name,
            office_name=office_name,
            recipient_email=target_email,
            match_method=match_method,
            web_form_url=web_form_url,
            status="queued_unconfigured",
            provider="",
            message_id="",
            recorded_at_utc=now_iso,
            high_severity_codes=high_sev_codes,
            error="No email provider credentials configured in environment",
        )
        log_data["events"].append(event)
        save_notifications_log(root, log_data)
        return {**event, "log_written": True}

    from_address = os.environ.get("NOTIFY_FROM_ADDRESS", "").strip() or str(
        contacts_cfg.get("default_from_address") or "notices@academicaudit.site"
    )
    from_name = str(contacts_cfg.get("default_from_name") or "Academic Audit Verification Notices")
    reply_to = os.environ.get("NOTIFY_REPLY_TO", "").strip() or str(
        contacts_cfg.get("default_reply_to") or from_address
    )

    dispatch = _dispatch_notice(
        selected_provider,
        notice,
        to_email=target_email,
        from_address=from_address,
        from_name=from_name,
        reply_to=reply_to,
    )

    if dispatch.get("ok"):
        status = "sent"
        err_msg = ""
    elif dispatch.get("unconfigured_reason"):
        status = "queued_unconfigured"
        err_msg = str(dispatch.get("error") or dispatch.get("unconfigured_reason") or "")
    else:
        status = "delivery_error"
        err_msg = str(dispatch.get("error") or "Unknown delivery error")

    event = _build_event(
        wid=wid,
        doi=doi,
        journal_name=journal_name,
        office_name=office_name,
        recipient_email=target_email,
        match_method=match_method,
        web_form_url=web_form_url,
        status=status,
        provider=str(dispatch.get("provider") or selected_provider),
        message_id=str(dispatch.get("message_id") or ""),
        recorded_at_utc=now_iso,
        high_severity_codes=high_sev_codes,
        error=err_msg,
    )
    log_data["events"].append(event)
    save_notifications_log(root, log_data)
    return {**event, "log_written": True}


def flush_queued(
    root: Path,
    *,
    limit: int = 10,
    provider: str = "auto",
    dry_run: bool = False,
) -> list[dict[str, Any]]:
    log_data = load_notifications_log(root)
    latest_by_wid: dict[str, dict[str, Any]] = {}
    sent_wids: set[str] = set()
    for ev in log_data.get("events") or []:
        if not isinstance(ev, dict):
            continue
        wid = str(ev.get("work_id") or "").strip()
        if not wid:
            continue
        latest_by_wid[wid] = ev
        if ev.get("status") == "sent":
            sent_wids.add(wid)

    candidates = [
        wid
        for wid, ev in latest_by_wid.items()
        if wid not in sent_wids and ev.get("status") in {"queued_unconfigured", "deferred_rate_limit"}
    ][: max(0, int(limit))]

    results: list[dict[str, Any]] = []
    for wid in candidates:
        res = notify_work(root, wid, provider=provider, dry_run=dry_run, allow_backfill=True)
        results.append(res)
    return results


def queue_headline_findings(
    root: Path,
    *,
    limit: int = 0,
    provider: str = "auto",
    dry_run: bool = False,
) -> dict[str, Any]:
    """Queue or dispatch notices for all un-logged FINDING_CONFIRMED audits classified affects_headline."""
    log_data = load_notifications_log(root)
    logged_wids = {
        str(ev.get("work_id") or "").strip()
        for ev in (log_data.get("events") or [])
        if isinstance(ev, dict) and ev.get("work_id")
    }
    audits_dir = root / "audits"
    counts: dict[str, int] = {
        "evaluated_affects_headline": 0,
        "already_logged": 0,
        "sent": 0,
        "queued_unconfigured": 0,
        "deferred_rate_limit": 0,
        "manual_form_only": 0,
        "unmapped_journal": 0,
        "skipped_not_qualifying": 0,
        "delivery_error": 0,
    }
    results: list[dict[str, Any]] = []
    processed = 0
    if not audits_dir.is_dir():
        return {"counts": counts, "results": results}

    for bdir in sorted(audits_dir.iterdir()):
        if not bdir.is_dir():
            continue
        ppath = bdir / "proof.json"
        mpath = bdir / "manifest.json"
        if not (ppath.is_file() and mpath.is_file()):
            continue
        try:
            proof = _read_json(ppath)
            manifest = _read_json(mpath)
        except (OSError, json.JSONDecodeError):
            continue
        if str(proof.get("overall_verdict") or "").strip() != "FINDING_CONFIRMED":
            continue
        if _has_superseding_rebuttal(bdir):
            continue
        impact_info = resolve_headline_impact(proof, manifest)
        if impact_info.get("status") != "affects_headline":
            continue

        counts["evaluated_affects_headline"] += 1
        wid = bdir.name
        if wid in logged_wids:
            counts["already_logged"] += 1
            continue
        if limit > 0 and processed >= limit:
            break

        processed += 1
        res = notify_work(root, wid, provider=provider, dry_run=dry_run, allow_backfill=True)
        st = str(res.get("status") or "skipped_not_qualifying")
        counts[st] = counts.get(st, 0) + 1
        results.append(res)
        if not dry_run and res.get("log_written"):
            logged_wids.add(wid)

    return {"counts": counts, "results": results}


def _preview_work(root: Path, wid: str, allow_backfill: bool) -> dict[str, Any]:
    bundle_dir = root / "audits" / wid
    proof_path = bundle_dir / "proof.json"
    if not proof_path.is_file():
        raise FileNotFoundError(f"Missing proof bundle: {proof_path}")

    proof = _read_json(proof_path)
    manifest_path = bundle_dir / "manifest.json"
    manifest = _read_json(manifest_path) if manifest_path.is_file() else {}
    catalog_work = _load_catalog_work(root, wid)
    proof_meta = proof.get("work_meta") if isinstance(proof.get("work_meta"), dict) else {}
    work_meta = _merge_work_meta(proof_meta, catalog_work)
    contacts_cfg = load_contacts(root)
    taxonomy_verdicts = _load_taxonomy_verdicts(root)

    high_sev_checks = [
        chk
        for chk in (proof.get("checks") or [])
        if isinstance(chk, dict)
        and str((taxonomy_verdicts.get(str(chk.get("claimed_verdict") or "").strip()) or {}).get("severity") or "")
        in HIGH_SEVERITY_LEVELS
    ]
    if not high_sev_checks:
        high_sev_checks = [
            chk
            for chk in (proof.get("checks") or [])
            if isinstance(chk, dict) and str(chk.get("claimed_verdict") or "") not in ("", "REPRODUCED_CLEAN")
        ]

    contact, match_method = resolve_journal_contact(
        contacts_cfg,
        journal_issn=work_meta.get("journal_issn") or "",
        doi=str(work_meta.get("doi") or ""),
        journal_name=str(work_meta.get("journal_name") or ""),
        publisher=str(work_meta.get("publisher") or ""),
    )
    effective_contact = dict(contact or {"office_name": work_meta.get("journal_name") or wid, "email": "", "web_form_url": ""})
    notice = compose_journal_notice(
        wid,
        proof,
        manifest,
        effective_contact,
        high_sev_checks=high_sev_checks,
        ts_sha256=_load_timestamp_sha(bundle_dir, manifest),
        work_meta=work_meta,
    )
    qualifies, reason, _ = check_qualification(root, wid, allow_backfill=allow_backfill)
    return {
        "work_id": wid,
        "qualifies": qualifies,
        "qualification_reason": reason,
        "match_method": match_method,
        "contact": effective_contact,
        "notice": notice,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Journal integrity notification dispatcher for Academic Audit.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_prev = sub.add_parser("preview", help="Compose and print the neutral notice for an audit bundle.")
    p_prev.add_argument("work_id", help="Audit work ID under audits/<work_id>")
    p_prev.add_argument("--allow-backfill", action="store_true", help="Report qualification ignoring forward_cutoff_utc.")

    p_send = sub.add_parser("send", help="Check qualification and send or record journal notice.")
    p_send.add_argument("work_id", help="Audit work ID under audits/<work_id>")
    p_send.add_argument("--provider", default="auto", choices=["auto", "cloudflare", "resend", "smtp"])
    p_send.add_argument("--dry-run", action="store_true", help="Compose without dispatching or mutating log.")
    p_send.add_argument("--test-to", default="", help="Override recipient email for controlled verification.")
    p_send.add_argument("--allow-backfill", action="store_true", help="Allow pre-cutoff historical audits.")
    p_send.add_argument("--ci", action="store_true", help="Emit single-line JSON and exit 0 on non-fatal outcomes.")

    p_flush = sub.add_parser("flush-queued", help="Retry queued_unconfigured or deferred_rate_limit notices.")
    p_flush.add_argument("--limit", type=int, default=10, help="Maximum queued notices to process.")
    p_flush.add_argument("--provider", default="auto", choices=["auto", "cloudflare", "resend", "smtp"])
    p_flush.add_argument("--dry-run", action="store_true", help="Preview queued retries without sending.")

    p_qhl = sub.add_parser(
        "queue-headline",
        help="Queue or send notices for all un-logged FINDING_CONFIRMED audits classified affects_headline.",
    )
    p_qhl.add_argument("--limit", type=int, default=0, help="Maximum un-logged affects_headline audits to process (0 = all).")
    p_qhl.add_argument("--provider", default="auto", choices=["auto", "cloudflare", "resend", "smtp"])
    p_qhl.add_argument("--dry-run", action="store_true", help="Preview without dispatching or mutating log.")
    return parser


def main(argv: list[str] | None = None, *, root: Path | None = None) -> int:
    args = build_parser().parse_args(argv)
    repo_root = root or Path(__file__).resolve().parent.parent

    if args.command == "preview":
        info = _preview_work(repo_root, args.work_id, allow_backfill=bool(args.allow_backfill))
        print(f"Work ID: {info['work_id']}")
        print(f"Qualifies (live gate): {info['qualifies']} ({info['qualification_reason']})")
        print(f"Match method: {info['match_method'] or 'unmatched'}")
        print(f"Office: {info['contact'].get('office_name', '')}")
        print(f"Email: {info['contact'].get('email', '')}")
        print(f"Web form: {info['contact'].get('web_form_url', '')}")
        print(f"Subject: {info['notice']['subject']}")
        print("---")
        print(info["notice"]["text"])
        return 0

    if args.command == "send":
        res = notify_work(
            repo_root,
            args.work_id,
            provider=args.provider,
            dry_run=bool(args.dry_run),
            allow_backfill=bool(args.allow_backfill),
            test_to=str(args.test_to or ""),
            ci_mode=bool(args.ci),
        )
        print(json.dumps(res, ensure_ascii=False))
        if args.ci:
            return 0
        return 1 if res.get("status") == "delivery_error" else 0

    if args.command == "flush-queued":
        results = flush_queued(
            repo_root,
            limit=int(args.limit),
            provider=args.provider,
            dry_run=bool(args.dry_run),
        )
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0

    if args.command == "queue-headline":
        summary = queue_headline_findings(
            repo_root,
            limit=int(args.limit),
            provider=args.provider,
            dry_run=bool(args.dry_run),
        )
        print(json.dumps(summary["counts"], ensure_ascii=False, indent=2))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
