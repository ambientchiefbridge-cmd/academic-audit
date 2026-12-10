#!/usr/bin/env python3
"""Race-free distributed checkout and 6-hour lease coordination via GitHub Issues and PRs.

Prevents concurrent contributors or coding agents from auditing the same paper at the same
time using optimistic locking on GitHub `[CLAIM] <work-id>` issues with lowest-issue-number
tie-breaking, open-PR locking, same-user lease renewal, and 6-hour automatic TTL expiry.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
import json
import re
from typing import Any, Callable
import urllib.error
import urllib.request

DEFAULT_LEASE_HOURS = 6
USER_AGENT = "academic-audit/1.0 (+https://github.com/ambientchiefbridge-cmd/academic-audit)"

CLAIM_TITLE_RE = re.compile(r"\[CLAIM\]\s+([a-z0-9][a-z0-9-]*)", re.IGNORECASE)
AUDIT_PR_TITLE_RE = re.compile(
    r"(?:\[AUDIT\]\s+|Add\s+verified\s+audit\s+)([a-z0-9][a-z0-9-]*)",
    re.IGNORECASE,
)
FORM_WORK_ID_RE = re.compile(
    r"###\s*Work\s+ID\s*[\r\n]+`?([a-z0-9][a-z0-9-]*)`?",
    re.IGNORECASE,
)
BODY_MODEL_RE = re.compile(
    r"(?:Agent\s*/\s*model:\s*`([^`]+)`|Claimed\s+by\s+`([^`]+)`|###\s*Agent\s*/\s*model[^\r\n]*[\r\n]+([^\r\n]+))",
    re.IGNORECASE,
)
ISSUE_NUM_URL_RE = re.compile(r"/issues/(\d+)(?:\b|$)")


def _parse_iso_utc(raw: str) -> datetime | None:
    s = str(raw or "").strip()
    if not s:
        return None
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc)
    except ValueError:
        return None


def extract_work_id_from_claim_item(title: str, body: str = "") -> str:
    """Extract canonical work_id from a [CLAIM] issue title or checkout Issue Form body."""
    m = CLAIM_TITLE_RE.search(str(title or ""))
    if m:
        return m.group(1).strip().lower()
    if "[claim]" in str(title or "").lower():
        m_form = FORM_WORK_ID_RE.search(str(body or ""))
        if m_form:
            return m_form.group(1).strip().lower()
    return ""


def _extract_model_from_body(body: str) -> str:
    m = BODY_MODEL_RE.search(str(body or ""))
    if not m:
        return ""
    for grp in m.groups():
        if grp and grp.strip() and grp.strip().lower() != "_no response_":
            return grp.strip().strip("`")[:64]
    return ""


def _extract_login(item: dict[str, Any]) -> str:
    for key in ("user", "author"):
        obj = item.get(key)
        if isinstance(obj, dict) and obj.get("login"):
            return str(obj["login"]).strip()
    return str(item.get("claimed_by") or "").strip()


def parse_open_items_to_checkouts(
    items: list[dict[str, Any]],
    now_utc: datetime | None = None,
    lease_hours: int = DEFAULT_LEASE_HOURS,
) -> dict[str, dict[str, Any]]:
    """Convert open GitHub Issues and PRs into active checkout locks with lowest-number tie-breaking."""
    now = now_utc or datetime.now(timezone.utc)
    ttl = timedelta(hours=lease_hours)
    active: dict[str, dict[str, Any]] = {}

    for item in items:
        if not isinstance(item, dict):
            continue
        title = str(item.get("title") or "")
        body = str(item.get("body") or "")
        num = int(item.get("number") or 0)
        url = str(item.get("html_url") or item.get("url") or "")
        login = _extract_login(item)
        created_s = str(item.get("created_at") or item.get("createdAt") or "")
        updated_s = str(item.get("updated_at") or item.get("updatedAt") or created_s)
        is_pr = bool(item.get("pull_request") is not None or item.get("_is_pr"))

        if is_pr:
            pr_wids: set[str] = set()
            m_pr = AUDIT_PR_TITLE_RE.search(title)
            if m_pr:
                pr_wids.add(m_pr.group(1).strip().lower())
            for f in item.get("files") or []:
                fpath = str(f.get("path") or f.get("filename") or "")
                mf = re.match(r"^audits/([a-z0-9][a-z0-9-]*)/", fpath)
                if mf and "/rebuttals/" not in fpath:
                    pr_wids.add(mf.group(1).strip().lower())
            for wid in pr_wids:
                existing = active.get(wid)
                # PR locks take precedence over claim issues; lowest PR number breaks PR ties
                if existing is None or existing["status"] != "pr_open" or (num and num < existing["number"]):
                    active[wid] = {
                        "work_id": wid,
                        "status": "pr_open",
                        "number": num,
                        "url": url,
                        "claimed_by": login,
                        "model": "",
                        "claimed_at_utc": created_s,
                        "updated_at_utc": updated_s,
                        "expires_at_utc": None,
                        "minutes_remaining": None,
                    }
            continue

        wid = extract_work_id_from_claim_item(title, body)
        if not wid:
            continue
        upd_dt = _parse_iso_utc(updated_s)
        if upd_dt is not None and (now - upd_dt) > ttl:
            continue  # Lease expired
        expires_dt = (upd_dt + ttl) if upd_dt is not None else (now + ttl)
        mins_left = max(0, int((expires_dt - now).total_seconds() // 60))

        existing = active.get(wid)
        if existing is not None:
            if existing["status"] == "pr_open":
                continue
            # Lowest issue number is the canonical winner on concurrent claims
            if existing["number"] and (not num or existing["number"] <= num):
                continue

        active[wid] = {
            "work_id": wid,
            "status": "checked_out",
            "number": num,
            "url": url,
            "claimed_by": login,
            "model": _extract_model_from_body(body),
            "claimed_at_utc": created_s,
            "updated_at_utc": updated_s,
            "expires_at_utc": expires_dt.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "minutes_remaining": mins_left,
        }

    return active


def _http_get_github_json(url: str, token: str = "", timeout: int = 15) -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": USER_AGENT,
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_active_checkouts(
    repo: str,
    gh_fn: Callable[[list[str]], Any] | None = None,
    lease_hours: int = DEFAULT_LEASE_HOURS,
    now_utc: datetime | None = None,
) -> dict[str, dict[str, Any]]:
    """Fetch active [CLAIM] leases and open audit PRs via GitHub API (with zero-auth fallback)."""
    items: list[dict[str, Any]] = []
    token = ""
    if gh_fn is not None:
        tok_res = gh_fn(["auth", "token"])
        if getattr(tok_res, "returncode", 1) == 0 and getattr(tok_res, "stdout", "").strip():
            token = tok_res.stdout.strip().splitlines()[0].strip()

    try:
        api_url = f"https://api.github.com/repos/{repo}/issues?state=open&per_page=100"
        data = _http_get_github_json(api_url, token=token)
        if isinstance(data, list):
            items.extend(data)
    except (urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError):
        if gh_fn is not None:
            res = gh_fn(
                [
                    "issue",
                    "list",
                    "--repo",
                    repo,
                    "--state",
                    "open",
                    "--search",
                    "[CLAIM] in:title",
                    "--limit",
                    "100",
                    "--json",
                    "number,title,author,createdAt,updatedAt,url,body",
                ]
            )
            if getattr(res, "returncode", 1) == 0 and getattr(res, "stdout", "").strip():
                try:
                    items.extend(json.loads(res.stdout))
                except json.JSONDecodeError:
                    pass

    if gh_fn is not None:
        pr_res = gh_fn(
            [
                "pr",
                "list",
                "--repo",
                repo,
                "--state",
                "open",
                "--limit",
                "100",
                "--json",
                "number,title,author,createdAt,updatedAt,url,files",
            ]
        )
        if getattr(pr_res, "returncode", 1) == 0 and getattr(pr_res, "stdout", "").strip():
            try:
                for pr in json.loads(pr_res.stdout):
                    pr["_is_pr"] = True
                    items.append(pr)
            except json.JSONDecodeError:
                pass

    return parse_open_items_to_checkouts(items, now_utc=now_utc, lease_hours=lease_hours)


def format_claim_issue_body(
    wid: str,
    work: dict[str, Any],
    login: str,
    model: str,
    now_utc: datetime | None = None,
    lease_hours: int = DEFAULT_LEASE_HOURS,
) -> str:
    now = now_utc or datetime.now(timezone.utc)
    exp = now + timedelta(hours=lease_hours)
    who = f"@{login}" if login else "community"
    return "\n".join(
        [
            f"Active audit checkout lease ({lease_hours}-hour TTL).",
            "",
            f"- Work ID: `{wid}`",
            f"- Checked out by: `{who}`",
            f"- Agent / model: `{model or 'agent'}`",
            f"- Checked out at (UTC): `{now.strftime('%Y-%m-%dT%H:%M:%SZ')}`",
            f"- Lease expires at (UTC): `{exp.strftime('%Y-%m-%dT%H:%M:%SZ')}`",
            f"- DOI / PMCID: `{work.get('doi') or ''}` / `{work.get('pmcid') or ''}`",
            "",
            f"To release early: `python tools/desk.py release {wid}` or close this issue.",
        ]
    )


def format_lease_conflict_message(wid: str, existing: dict[str, Any]) -> str:
    who = f"@{existing['claimed_by']}" if existing.get("claimed_by") else "another contributor"
    num = existing.get("number")
    ref = f"#{num}" if num else ""
    url = existing.get("url") or ""
    if existing.get("status") == "pr_open":
        return f"Work {wid} already has an open audit pull request {ref} by {who} ({url})."
    mins = existing.get("minutes_remaining")
    rem = f", {mins // 60}h {mins % 60}m remaining" if isinstance(mins, int) else ""
    return f"Work {wid} is already checked out by {who} in {ref}{rem} ({url})."


def acquire_remote_checkout(
    wid: str,
    work: dict[str, Any],
    model: str,
    repo: str,
    gh_fn: Callable[[list[str]], Any],
    login: str = "",
    lease_hours: int = DEFAULT_LEASE_HOURS,
) -> dict[str, Any]:
    """Acquire an optimistic 6-hour checkout lease with lowest-issue-number race resolution."""
    active = fetch_active_checkouts(repo, gh_fn=gh_fn, lease_hours=lease_hours)
    existing = active.get(wid)
    if existing is not None:
        if existing["status"] == "pr_open":
            return {"ok": False, "reason": "pr_open", "existing": existing}
        if login and existing.get("claimed_by", "").lower() == login.lower():
            now_s = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            gh_fn(
                [
                    "issue",
                    "comment",
                    str(existing["number"]),
                    "--repo",
                    repo,
                    "--body",
                    f"Renewed {lease_hours}-hour checkout lease at `{now_s}` (`{model or 'agent'}`).",
                ]
            )
            return {
                "ok": True,
                "renewed": True,
                "issue_number": existing["number"],
                "issue_url": existing["url"],
            }
        return {"ok": False, "reason": "already_checked_out", "existing": existing}

    body = format_claim_issue_body(wid, work, login=login, model=model, lease_hours=lease_hours)
    create_res = gh_fn(
        [
            "issue",
            "create",
            "--repo",
            repo,
            "--title",
            f"[CLAIM] {wid}",
            "--body",
            body,
        ]
    )
    if getattr(create_res, "returncode", 1) != 0:
        return {
            "ok": False,
            "reason": "gh_create_failed",
            "error": (getattr(create_res, "stderr", "") or getattr(create_res, "stdout", "")).strip(),
        }

    created_url = ""
    created_num = 0
    for line in reversed((getattr(create_res, "stdout", "") or "").splitlines()):
        m_num = ISSUE_NUM_URL_RE.search(line.strip())
        if m_num:
            created_url = line.strip()
            created_num = int(m_num.group(1))
            break

    # Post-create tie-breaker check: lowest open unexpired issue number wins simultaneous races
    if created_num:
        check_res = gh_fn(
            [
                "issue",
                "list",
                "--repo",
                repo,
                "--state",
                "open",
                "--search",
                f"[CLAIM] {wid} in:title",
                "--limit",
                "20",
                "--json",
                "number,title,author,createdAt,updatedAt,url,body",
            ]
        )
        if getattr(check_res, "returncode", 1) == 0 and getattr(check_res, "stdout", "").strip():
            try:
                checked = parse_open_items_to_checkouts(json.loads(check_res.stdout), lease_hours=lease_hours)
                winner = checked.get(wid)
                if (
                    winner
                    and winner.get("number")
                    and winner["number"] < created_num
                    and (not login or winner.get("claimed_by", "").lower() != login.lower())
                ):
                    gh_fn(
                        [
                            "issue",
                            "close",
                            str(created_num),
                            "--repo",
                            repo,
                            "--comment",
                            f"Closing concurrent duplicate checkout; active lease belongs to #{winner['number']} (@{winner.get('claimed_by') or 'contributor'}).",
                        ]
                    )
                    return {"ok": False, "reason": "lost_race", "existing": winner}
            except json.JSONDecodeError:
                pass

    return {
        "ok": True,
        "renewed": False,
        "issue_number": created_num,
        "issue_url": created_url,
    }
