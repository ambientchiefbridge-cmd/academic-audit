#!/usr/bin/env python3
"""Unit tests for automated high-severity journal discrepancy notifications."""
from __future__ import annotations

import csv
from datetime import datetime, timezone
from email.message import EmailMessage
import io
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest import mock
import urllib.error

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import notify_journal as nj  # noqa: E402
from render_audit import render_audit  # noqa: E402
from render_site import render_site  # noqa: E402


def _make_temp_repo(cutoff_utc: str = "2026-12-01T00:00:00Z") -> Path:
    tmp = Path(tempfile.mkdtemp(prefix="aca-notify-test-"))
    (tmp / "catalog").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "catalog" / "taxonomy.json", tmp / "catalog" / "taxonomy.json")

    contacts = json.loads((ROOT / "catalog" / "journal_contacts.json").read_text(encoding="utf-8"))
    contacts["forward_cutoff_utc"] = cutoff_utc
    (tmp / "catalog" / "journal_contacts.json").write_text(
        json.dumps(contacts, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    (tmp / "catalog" / "notifications_log.json").write_text(
        json.dumps({"schema": "academic-audit-notifications-log.v1", "events": []}, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    (tmp / "catalog" / "works.json").write_text(
        json.dumps({"works": []}) + "\n", encoding="utf-8", newline="\n"
    )
    return tmp


def _write_audit_bundle(
    root: Path,
    wid: str,
    *,
    overall_verdict: str = "FINDING_CONFIRMED",
    verdict_code: str = "DECISION_P_MISMATCH",
    published_at_utc: str = "2026-12-15T01:00:00Z",
    journal_name: str = "PLOS ONE",
    journal_issn: str = "1932-6203",
    doi: str = "10.1371/journal.pone.0123456",
    publisher: str = "",
    is_retracted: bool = False,
    plain_summary: str = (
        "Reported test statistic and degrees of freedom yield p = 0.081 instead of reported p = 0.021.\n"
        "This reverses the stated statistical significance at alpha = 0.05."
    ),
    rebuttal_outcome: str = "",
) -> Path:
    bdir = root / "audits" / wid
    bdir.mkdir(parents=True, exist_ok=True)
    work_meta = {
        "title": f"Study {wid}",
        "doi": doi,
        "pmcid": "PMC9999999",
        "pub_year": 2024,
        "journal_name": journal_name,
        "journal_issn": journal_issn,
        "publisher": publisher,
        "subfield": "Psychology",
        "is_retracted": is_retracted,
        "authors": [{"name": "Alex Author", "orcid": "0000-0001-0000-0001"}],
    }
    proof = {
        "work_id": wid,
        "track": "social-science",
        "overall_verdict": overall_verdict,
        "plain_summary": plain_summary,
        "work_meta": work_meta,
        "checks": [
            {
                "id": "chk-1",
                "check_type": "nhst",
                "claimed_verdict": verdict_code,
                "source_locator": {"verbatim_quote": "t(24) = 1.82, p = 0.021 in Table 2."},
                "counterfactual_summary": "Exact t(24)=1.82 yields two-sided p = 0.0812.",
            }
        ],
    }
    manifest = {
        "schema": "academic-audit-manifest.v1",
        "work_id": wid,
        "track": "social-science",
        "overall_verdict": overall_verdict,
        "plain_summary": plain_summary,
        "published_at_utc": published_at_utc,
        "payload_sha256": "a" * 64,
        "work_meta": work_meta,
    }
    (bdir / "proof.json").write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8", newline="\n")
    (bdir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    (bdir / "source_snapshot.json").write_text(json.dumps({"sources": []}) + "\n", encoding="utf-8", newline="\n")
    (bdir / "report.md").write_text("## Findings\n\nExact recomputation diverges.\n", encoding="utf-8", newline="\n")

    if rebuttal_outcome:
        rdir = bdir / "rebuttals" / "reb-1"
        rdir.mkdir(parents=True, exist_ok=True)
        (rdir / "rebuttal.json").write_text(
            json.dumps({"rebuttal_id": "reb-1", "claimed_outcome": rebuttal_outcome}) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        (rdir / "rebuttal.md").write_text("Counter-proof details.\n", encoding="utf-8", newline="\n")
    return bdir


class _FakeHTTPResponse:
    def __init__(self, payload: dict) -> None:
        self._bytes = json.dumps(payload).encode("utf-8")

    def read(self) -> bytes:
        return self._bytes

    def __enter__(self) -> "_FakeHTTPResponse":
        return self

    def __exit__(self, *args: object) -> None:
        return None


class TestNotifyJournal(unittest.TestCase):
    def test_real_contacts_registry_schema_and_entries(self) -> None:
        cfg = json.loads((ROOT / "catalog" / "journal_contacts.json").read_text(encoding="utf-8"))
        self.assertEqual(cfg["schema"], "academic-audit-journal-contacts.v1")
        self.assertIsNotNone(nj.parse_iso_utc(cfg["forward_cutoff_utc"]))
        self.assertGreaterEqual(int(cfg["daily_per_recipient_limit"]), 1)

        for section in ("by_issn", "by_doi_prefix", "by_publisher"):
            entries = cfg[section]
            self.assertGreater(len(entries), 0, f"{section} must not be empty")
            for key, rec in entries.items():
                self.assertTrue(rec.get("office_name"), f"{section}[{key}] missing office_name")
                self.assertTrue(str(rec.get("source_url", "")).startswith("https://"), f"{section}[{key}] bad source_url")
                self.assertRegex(str(rec.get("verified_date", "")), r"^\d{4}-\d{2}-\d{2}$")
                email = str(rec.get("email") or "").strip()
                form = str(rec.get("web_form_url") or "").strip()
                self.assertTrue(("@" in email) or form.startswith("https://"), f"{section}[{key}] needs email or web_form_url")

        # Verify exact SAGE double-underscore preserved and PLOS primary ethics inbox set
        self.assertEqual(cfg["by_doi_prefix"]["10.1177"]["email"], "publication__ethics@sagepub.com")
        self.assertEqual(cfg["by_issn"]["1932-6203"]["email"], "pub-ethics@plos.org")
        self.assertEqual(cfg["by_doi_prefix"]["10.1016"]["email"], "")
        self.assertTrue(cfg["by_doi_prefix"]["10.1016"]["web_form_url"].startswith("https://"))

    def test_qualification_gates(self) -> None:
        tmp = _make_temp_repo(cutoff_utc="2026-12-14T23:30:00Z")
        try:
            _write_audit_bundle(tmp, "qual-high", published_at_utc="2026-12-15T00:00:00Z")
            ok, reason, ctx = nj.check_qualification(tmp, "qual-high")
            self.assertTrue(ok, reason)
            self.assertEqual(len(ctx["high_sev_checks"]), 1)

            _write_audit_bundle(tmp, "minor-only", verdict_code="MINOR_NHST_DRIFT", published_at_utc="2026-12-15T00:00:00Z")
            ok, reason, _ = nj.check_qualification(tmp, "minor-only")
            self.assertFalse(ok)
            self.assertEqual(reason, "no_high_severity_findings")

            _write_audit_bundle(
                tmp,
                "clean-paper",
                overall_verdict="REPRODUCED_CLEAN",
                verdict_code="REPRODUCED_CLEAN",
                published_at_utc="2026-12-15T00:00:00Z",
            )
            ok, reason, _ = nj.check_qualification(tmp, "clean-paper")
            self.assertFalse(ok)
            self.assertEqual(reason, "not_finding_confirmed")

            _write_audit_bundle(tmp, "retracted-paper", is_retracted=True, published_at_utc="2026-12-15T00:00:00Z")
            ok, reason, _ = nj.check_qualification(tmp, "retracted-paper")
            self.assertFalse(ok)
            self.assertEqual(reason, "already_retracted")

            _write_audit_bundle(
                tmp,
                "superseded-paper",
                rebuttal_outcome="AUDIT_SUPERSEDED_BY_COUNTERPROOF",
                published_at_utc="2026-12-15T00:00:00Z",
            )
            ok, reason, _ = nj.check_qualification(tmp, "superseded-paper")
            self.assertFalse(ok)
            self.assertEqual(reason, "superseded_by_rebuttal")

            _write_audit_bundle(tmp, "historical-paper", published_at_utc="2026-12-14T10:00:00Z")
            ok, reason, _ = nj.check_qualification(tmp, "historical-paper")
            self.assertFalse(ok)
            self.assertEqual(reason, "pre_cutoff_historical")

            ok_bf, reason_bf, _ = nj.check_qualification(tmp, "historical-paper", allow_backfill=True)
            self.assertTrue(ok_bf, reason_bf)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_contact_resolution_precedence_and_word_boundaries(self) -> None:
        cfg = json.loads((ROOT / "catalog" / "journal_contacts.json").read_text(encoding="utf-8"))

        # ISSN takes priority over DOI prefix / publisher
        c, m = nj.resolve_journal_contact(
            cfg,
            journal_issn="1931-7913",
            doi="10.1038/should-not-win",
            publisher="Elsevier",
        )
        self.assertEqual(m, "by_issn")
        self.assertEqual(c["email"], "lse@ascb.org")

        # DOI prefix fallback when ISSN missing
        c2, m2 = nj.resolve_journal_contact(
            cfg,
            journal_issn="",
            doi="https://doi.org/10.1177/0956797619831612",
            publisher="Unknown",
        )
        self.assertEqual(m2, "by_doi_prefix")
        self.assertEqual(c2["email"], "publication__ethics@sagepub.com")

        # Publisher / journal fallback with word boundary ("Massage" must NOT match "sage")
        c_false, m_false = nj.resolve_journal_contact(
            cfg,
            journal_issn="",
            doi="10.9999/unmapped",
            journal_name="Journal of Massage Research",
            publisher="Independent Press",
        )
        self.assertIsNone(c_false)
        self.assertEqual(m_false, "")

        c3, m3 = nj.resolve_journal_contact(
            cfg,
            journal_issn="",
            doi="10.9999/lancet-like",
            journal_name="The Lancet",
        )
        self.assertEqual(m3, "by_publisher")
        self.assertEqual(c3["office_name"], "Elsevier Publishing Support Center")
        self.assertEqual(c3["email"], "")

    def test_gate_c_rejects_intent_accusations(self) -> None:
        tmp = _make_temp_repo()
        try:
            bdir = _write_audit_bundle(
                tmp,
                "bad-tone",
                plain_summary="These authors committed deliberate fraud across Table 1 and Table 2.",
            )
            proof = json.loads((bdir / "proof.json").read_text(encoding="utf-8"))
            manifest = json.loads((bdir / "manifest.json").read_text(encoding="utf-8"))
            with self.assertRaises(ValueError):
                nj.compose_journal_notice(
                    "bad-tone",
                    proof,
                    manifest,
                    {"office_name": "PLOS Publication Ethics"},
                    high_sev_checks=proof["checks"],
                )
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_cloudflare_dispatch_idempotency_and_403_fallback(self) -> None:
        tmp = _make_temp_repo()
        try:
            _write_audit_bundle(tmp, "cf-ok")
            _write_audit_bundle(tmp, "cf-restricted")

            with mock.patch.dict(
                os.environ,
                {"CLOUDFLARE_ACCOUNT_ID": "acc123", "CLOUDFLARE_EMAIL_API_TOKEN": "tok123"},
                clear=False,
            ):
                with mock.patch("urllib.request.urlopen", return_value=_FakeHTTPResponse({"success": True, "result": {"message_id": "cf-msg-1"}})):
                    res1 = nj.notify_work(tmp, "cf-ok")
                self.assertEqual(res1["status"], "sent")
                self.assertEqual(res1["provider"], "cloudflare")
                self.assertEqual(res1["message_id"], "cf-msg-1")

                # Re-running same work_id must skip idempotently
                res2 = nj.notify_work(tmp, "cf-ok")
                self.assertEqual(res2["status"], "skipped_not_qualifying")
                self.assertEqual(res2["reason"], "already_sent")

                # Cloudflare 403 recipient_plan_restricted -> queued_unconfigured & exit 0 in --ci
                err = urllib.error.HTTPError(
                    url="https://api.cloudflare.com/client/v4/accounts/acc123/email/sending/send",
                    code=403,
                    msg="Forbidden",
                    hdrs=None,
                    fp=io.BytesIO(b'{"success":false,"errors":[{"code":1001,"message":"email.sending.error.email.recipient_plan_restricted"}]}'),
                )
                with mock.patch("urllib.request.urlopen", side_effect=err):
                    buf = io.StringIO()
                    with mock.patch("sys.stdout", buf):
                        rc = nj.main(["send", "cf-restricted", "--ci"], root=tmp)
                self.assertEqual(rc, 0)
                parsed = json.loads(buf.getvalue().strip())
                self.assertEqual(parsed["status"], "queued_unconfigured")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_resend_smtp_manual_unmapped_rate_limit_and_flush(self) -> None:
        tmp = _make_temp_repo()
        try:
            _write_audit_bundle(tmp, "resend-1")
            _write_audit_bundle(tmp, "smtp-1")
            _write_audit_bundle(tmp, "elsevier-1", journal_name="Cell", journal_issn="", doi="10.1016/j.cell.2024.01.001")
            _write_audit_bundle(tmp, "unknown-1", journal_name="Unknown Monograph", journal_issn="", doi="10.9999/nope.1")
            _write_audit_bundle(tmp, "queued-1")

            # Resend path
            with mock.patch.dict(os.environ, {"RESEND_API_KEY": "re_test_key", "CLOUDFLARE_ACCOUNT_ID": "", "CLOUDFLARE_EMAIL_API_TOKEN": ""}, clear=False):
                with mock.patch("urllib.request.urlopen", return_value=_FakeHTTPResponse({"id": "re_msg_42"})):
                    r_res = nj.notify_work(tmp, "resend-1", provider="resend")
                self.assertEqual(r_res["status"], "sent")
                self.assertEqual(r_res["provider"], "resend")
                self.assertEqual(r_res["message_id"], "re_msg_42")

            # SMTP path
            sent_messages: list[EmailMessage] = []

            class FakeSMTP:
                def __init__(self, host: str, port: int, timeout: int = 30) -> None:
                    self.host = host
                    self.port = port

                def __enter__(self) -> "FakeSMTP":
                    return self

                def __exit__(self, *args: object) -> None:
                    return None

                def ehlo(self) -> None:
                    return None

                def starttls(self) -> None:
                    return None

                def login(self, user: str, password: str) -> None:
                    return None

                def send_message(self, msg: EmailMessage) -> None:
                    sent_messages.append(msg)

            with mock.patch.dict(os.environ, {"SMTP_HOST": "smtp.example.com", "SMTP_PORT": "587", "SMTP_USER": "u", "SMTP_PASS": "p"}, clear=False):
                with mock.patch("smtplib.SMTP", FakeSMTP):
                    s_res = nj.notify_work(tmp, "smtp-1", provider="smtp")
                self.assertEqual(s_res["status"], "sent")
                self.assertEqual(len(sent_messages), 1)
                self.assertEqual(sent_messages[0]["X-Academic-Audit-Work-ID"], "smtp-1")
                self.assertTrue(sent_messages[0].is_multipart())

            # Manual web-form publisher
            e_res = nj.notify_work(tmp, "elsevier-1")
            self.assertEqual(e_res["status"], "manual_form_only")
            self.assertTrue(e_res["web_form_url"].startswith("https://"))

            # Unmapped publisher
            u_res = nj.notify_work(tmp, "unknown-1")
            self.assertEqual(u_res["status"], "unmapped_journal")

            # No provider -> queued_unconfigured, then flush_queued sends it
            with mock.patch.dict(os.environ, {"CLOUDFLARE_ACCOUNT_ID": "", "CLOUDFLARE_EMAIL_API_TOKEN": "", "RESEND_API_KEY": "", "SMTP_HOST": "", "SMTP_USER": "", "SMTP_PASS": ""}, clear=False):
                q_res = nj.notify_work(tmp, "queued-1")
            self.assertEqual(q_res["status"], "queued_unconfigured")

            with mock.patch.dict(os.environ, {"RESEND_API_KEY": "re_test_key"}, clear=False):
                with mock.patch("urllib.request.urlopen", return_value=_FakeHTTPResponse({"id": "re_flushed_1"})):
                    flushed = nj.flush_queued(tmp, limit=10, provider="resend")
            self.assertEqual(len(flushed), 1)
            self.assertEqual(flushed[0]["work_id"], "queued-1")
            self.assertEqual(flushed[0]["status"], "sent")

            # Daily per-recipient limit enforcement (3 prior sent to pub-ethics@plos.org; set limit=3 and verify 4th defers)
            cfg_path = tmp / "catalog" / "journal_contacts.json"
            cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
            cfg["daily_per_recipient_limit"] = 3
            cfg_path.write_text(json.dumps(cfg) + "\n", encoding="utf-8")
            _write_audit_bundle(tmp, "cap-hit")
            with mock.patch.dict(os.environ, {"RESEND_API_KEY": "re_test_key"}, clear=False):
                cap_res = nj.notify_work(tmp, "cap-hit", provider="resend")
            self.assertEqual(cap_res["status"], "deferred_rate_limit")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_render_site_csv_and_render_audit_receipt(self) -> None:
        tmp = _make_temp_repo()
        try:
            _write_audit_bundle(tmp, "site-sent", published_at_utc="2026-12-15T02:00:00Z")
            _write_audit_bundle(tmp, "site-form", journal_name="Cell", journal_issn="", doi="10.1016/j.cell.2024.02.002", published_at_utc="2026-12-15T02:00:00Z")
            _write_audit_bundle(tmp, "site-none", published_at_utc="2026-12-15T02:00:00Z")

            log_payload = {
                "schema": "academic-audit-notifications-log.v1",
                "events": [
                    {
                        "work_id": "site-sent",
                        "doi": "10.1371/journal.pone.0123456",
                        "journal_name": "PLOS ONE",
                        "office_name": "PLOS Publication Ethics",
                        "recipient_email": "pub-ethics@plos.org",
                        "match_method": "by_issn",
                        "web_form_url": "",
                        "status": "sent",
                        "provider": "cloudflare",
                        "message_id": "msg-abc",
                        "recorded_at_utc": "2026-12-15T02:01:00Z",
                        "high_severity_codes": ["DECISION_P_MISMATCH"],
                        "error": "",
                    },
                    {
                        "work_id": "site-form",
                        "doi": "10.1016/j.cell.2024.02.002",
                        "journal_name": "Cell",
                        "office_name": "Elsevier Publishing Support Center",
                        "recipient_email": "",
                        "match_method": "by_doi_prefix",
                        "web_form_url": "https://service.elsevier.com/app/home/supporthub/publishing-support-center/",
                        "status": "manual_form_only",
                        "provider": "",
                        "message_id": "",
                        "recorded_at_utc": "2026-12-15T02:02:00Z",
                        "high_severity_codes": ["DECISION_P_MISMATCH"],
                        "error": "",
                    },
                ],
            }
            (tmp / "catalog" / "notifications_log.json").write_text(
                json.dumps(log_payload, indent=2) + "\n", encoding="utf-8", newline="\n"
            )

            render_site(tmp, min_actor_papers=5)
            csv_path = tmp / "docs" / "data" / "notifications.csv"
            self.assertTrue(csv_path.is_file())
            with csv_path.open("r", encoding="utf-8", newline="") as fh:
                reader = csv.DictReader(fh)
                self.assertEqual(
                    reader.fieldnames,
                    ["work_id", "doi", "journal_name", "office_name", "status", "provider", "recorded_at_utc", "message_id", "web_form_url"],
                )
                rows = list(reader)
            self.assertEqual(len(rows), 2)
            self.assertNotIn("pub-ethics@plos.org", csv_path.read_text(encoding="utf-8"))

            html_sent = render_audit(tmp, "site-sent").read_text(encoding="utf-8")
            self.assertIn("Sent to PLOS Publication Ethics on 2026-12-15", html_sent)

            html_form = render_audit(tmp, "site-form").read_text(encoding="utf-8")
            self.assertIn("Elsevier Publishing Support Center integrity portal", html_form)

            html_none = render_audit(tmp, "site-none").read_text(encoding="utf-8")
            self.assertNotIn('<div class="notify-strip"', html_none)
            self.assertNotIn("Editorial notice:", html_none)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
