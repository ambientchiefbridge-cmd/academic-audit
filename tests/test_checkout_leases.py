#!/usr/bin/env python3
"""Unit tests for race-free checkout leases, tie-breaking, renewal, and desk.py conflict guards."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import checkout_leases  # noqa: E402
import desk  # noqa: E402


def _cp(stdout: str = "", returncode: int = 0, stderr: str = "") -> subprocess.CompletedProcess[str]:
    return subprocess.CompletedProcess(["gh"], returncode=returncode, stdout=stdout, stderr=stderr)


class TestCheckoutLeases(unittest.TestCase):
    def test_parse_open_items_ttl_tiebreak_pr_precedence_and_form_body(self) -> None:
        now = datetime(2026, 12, 10, 12, 0, 0, tzinfo=timezone.utc)
        fresh = (now - timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        stale = (now - timedelta(hours=7)).strftime("%Y-%m-%dT%H:%M:%SZ")

        items = [
            # Expired >6h claim must be ignored
            {
                "number": 10,
                "title": "[CLAIM] clin-pmc100",
                "user": {"login": "olduser"},
                "created_at": stale,
                "updated_at": stale,
                "html_url": "https://github.com/org/repo/issues/10",
                "body": "Claimed by `old-model`",
            },
            # Concurrent claims on clin-pmc200: #12 must beat #15
            {
                "number": 15,
                "title": "[CLAIM] clin-pmc200",
                "user": {"login": "lateuser"},
                "created_at": fresh,
                "updated_at": fresh,
                "html_url": "https://github.com/org/repo/issues/15",
                "body": "Agent / model: `late-model`",
            },
            {
                "number": 12,
                "title": "[CLAIM] clin-pmc200",
                "user": {"login": "firstuser"},
                "created_at": fresh,
                "updated_at": fresh,
                "html_url": "https://github.com/org/repo/issues/12",
                "body": "Agent / model: `first-model`",
            },
            # Issue form without work_id in title still parses ### Work ID
            {
                "number": 18,
                "title": "[CLAIM] ",
                "user": {"login": "formuser"},
                "created_at": fresh,
                "updated_at": fresh,
                "html_url": "https://github.com/org/repo/issues/18",
                "body": "### Work ID\n\npsyc-pmc300\n\n### Agent / model or workflow\n\ncursor\n",
            },
            # Open PR takes precedence over claim issue
            {
                "number": 21,
                "title": "[CLAIM] nutr-pmc400",
                "user": {"login": "claimer"},
                "created_at": fresh,
                "updated_at": fresh,
                "html_url": "https://github.com/org/repo/issues/21",
                "body": "",
            },
            {
                "number": 22,
                "title": "[AUDIT] nutr-pmc400: Nutrition cohort check",
                "user": {"login": "prauthor"},
                "created_at": stale,  # Open PRs do not expire at 6h
                "updated_at": stale,
                "html_url": "https://github.com/org/repo/pull/22",
                "pull_request": {"url": "https://api.github.com/repos/org/repo/pulls/22"},
                "body": "",
            },
        ]

        active = checkout_leases.parse_open_items_to_checkouts(items, now_utc=now, lease_hours=6)
        self.assertNotIn("clin-pmc100", active)
        self.assertEqual(active["clin-pmc200"]["number"], 12)
        self.assertEqual(active["clin-pmc200"]["claimed_by"], "firstuser")
        self.assertEqual(active["clin-pmc200"]["model"], "first-model")
        self.assertEqual(active["clin-pmc200"]["minutes_remaining"], 300)
        self.assertEqual(active["psyc-pmc300"]["claimed_by"], "formuser")
        self.assertEqual(active["psyc-pmc300"]["model"], "cursor")
        self.assertEqual(active["nutr-pmc400"]["status"], "pr_open")
        self.assertEqual(active["nutr-pmc400"]["number"], 22)

    def test_acquire_remote_checkout_clean_conflict_renewal_and_race_loss(self) -> None:
        work = {"id": "clin-pmc500", "doi": "10.1000/x", "pmcid": "PMC500"}
        fresh = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

        # 1. Clean checkout succeeds
        calls: list[list[str]] = []

        def gh_clean(args: list[str]) -> subprocess.CompletedProcess[str]:
            calls.append(args)
            if args[:2] == ["issue", "create"]:
                return _cp("https://github.com/org/repo/issues/50\n")
            if args[:2] == ["issue", "list"]:
                return _cp(
                    json.dumps(
                        [
                            {
                                "number": 50,
                                "title": "[CLAIM] clin-pmc500",
                                "author": {"login": "alice"},
                                "createdAt": fresh,
                                "updatedAt": fresh,
                                "url": "https://github.com/org/repo/issues/50",
                                "body": "",
                            }
                        ]
                    )
                )
            return _cp()

        with patch.object(checkout_leases, "fetch_active_checkouts", return_value={}):
            res = checkout_leases.acquire_remote_checkout("clin-pmc500", work, "agent-a", "org/repo", gh_clean, login="alice")
        self.assertTrue(res["ok"])
        self.assertFalse(res["renewed"])
        self.assertEqual(res["issue_number"], 50)

        # 2. Already checked out by another user -> blocked immediately
        other_existing = {
            "clin-pmc500": {
                "work_id": "clin-pmc500",
                "status": "checked_out",
                "number": 50,
                "url": "https://github.com/org/repo/issues/50",
                "claimed_by": "alice",
                "minutes_remaining": 240,
            }
        }
        with patch.object(checkout_leases, "fetch_active_checkouts", return_value=other_existing):
            res_block = checkout_leases.acquire_remote_checkout("clin-pmc500", work, "agent-b", "org/repo", gh_clean, login="bob")
        self.assertFalse(res_block["ok"])
        self.assertEqual(res_block["reason"], "already_checked_out")

        # 3. Same user -> renews existing issue in place without creating a second issue
        renew_calls: list[list[str]] = []

        def gh_renew(args: list[str]) -> subprocess.CompletedProcess[str]:
            renew_calls.append(args)
            return _cp()

        with patch.object(checkout_leases, "fetch_active_checkouts", return_value=other_existing):
            res_ren = checkout_leases.acquire_remote_checkout("clin-pmc500", work, "agent-a", "org/repo", gh_renew, login="alice")
        self.assertTrue(res_ren["ok"])
        self.assertTrue(res_ren["renewed"])
        self.assertTrue(any(c[:2] == ["issue", "comment"] for c in renew_calls))
        self.assertFalse(any(c[:2] == ["issue", "create"] for c in renew_calls))

        # 4. Simultaneous race loss (#101 created after #100 by bob) -> closes #101 automatically
        race_calls: list[list[str]] = []

        def gh_race(args: list[str]) -> subprocess.CompletedProcess[str]:
            race_calls.append(args)
            if args[:2] == ["issue", "create"]:
                return _cp("https://github.com/org/repo/issues/101\n")
            if args[:2] == ["issue", "list"]:
                return _cp(
                    json.dumps(
                        [
                            {
                                "number": 100,
                                "title": "[CLAIM] clin-pmc500",
                                "author": {"login": "bob"},
                                "createdAt": fresh,
                                "updatedAt": fresh,
                                "url": "https://github.com/org/repo/issues/100",
                                "body": "",
                            },
                            {
                                "number": 101,
                                "title": "[CLAIM] clin-pmc500",
                                "author": {"login": "alice"},
                                "createdAt": fresh,
                                "updatedAt": fresh,
                                "url": "https://github.com/org/repo/issues/101",
                                "body": "",
                            },
                        ]
                    )
                )
            return _cp()

        with patch.object(checkout_leases, "fetch_active_checkouts", return_value={}):
            res_race = checkout_leases.acquire_remote_checkout("clin-pmc500", work, "agent-a", "org/repo", gh_race, login="alice")
        self.assertFalse(res_race["ok"])
        self.assertEqual(res_race["reason"], "lost_race")
        self.assertEqual(res_race["existing"]["number"], 100)
        self.assertTrue(any(c[:3] == ["issue", "close", "101"] for c in race_calls))

    def test_desk_checkout_blocks_conflict_and_release_defaults_reason(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="aca-checkout-test-"))
        try:
            (tmp / "catalog").mkdir(parents=True, exist_ok=True)
            (tmp / "audits").mkdir(parents=True, exist_ok=True)
            works = [{"id": "clin-pmc777", "track": "clinical-trials", "score": 80, "title": "Trial 777", "pmcid": "PMC777"}]
            (tmp / "catalog" / "works.json").write_text(json.dumps({"works": works}) + "\n", encoding="utf-8", newline="\n")

            active = {
                "clin-pmc777": {
                    "work_id": "clin-pmc777",
                    "status": "checked_out",
                    "number": 77,
                    "url": "https://github.com/org/repo/issues/77",
                    "claimed_by": "otheruser",
                    "minutes_remaining": 180,
                }
            }
            with patch.object(desk, "ROOT", tmp), patch.object(desk, "STATE_DIR", tmp / ".desk"), patch.object(
                desk, "_active_checkouts_map", return_value=active
            ), patch.object(desk, "_gh_login", return_value="me"):
                rc_co = desk.main(["checkout", "clin-pmc777", "--model", "test"])
                self.assertEqual(rc_co, 1)
                rc_next = desk.main(["next", "--work-id", "clin-pmc777", "--model", "test"])
                self.assertEqual(rc_next, 1)

            with patch.object(desk, "_close_claim_issues", return_value=1) as mock_close:
                rc_rel = desk.main(["release", "clin-pmc777"])
                self.assertEqual(rc_rel, 0)
                mock_close.assert_called_once()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
