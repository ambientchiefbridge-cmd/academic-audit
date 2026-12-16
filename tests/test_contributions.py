from __future__ import annotations

import argparse
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import contribution_ci as ci
import desk


class ContributorCheckout(unittest.TestCase):
    """Real local Git remotes with a simulated contributor's GitHub identity."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.cwd = Path(tmp.name)
        self.git("init", "-q")
        run = desk._run
        patch = mock.patch.object(desk, "_run", side_effect=lambda cmd, **kw: run(cmd, cwd=self.cwd, **kw))
        patch.start()
        self.addCleanup(patch.stop)
        self.upstream = "project/academic-audit"
        patch = mock.patch.object(desk, "UPSTREAM_REPO", self.upstream)
        patch.start()
        self.addCleanup(patch.stop)

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.cwd, text=True).strip()

    def fork(self, name="reader/academic-audit", upstream=None):
        return subprocess.CompletedProcess([], 0, json.dumps({
            "full_name": name, "permissions": {"push": True},
            "parent": {"full_name": upstream or self.upstream},
        }), "")

    @mock.patch.object(desk, "_gh")
    def test_new_contributor_preserves_origin_and_reuses_fork(self, gh):
        url = f"https://github.com/{self.upstream}.git"
        self.git("remote", "add", "origin", url)
        self.git("remote", "add", "fork", "https://github.com/other/project.git")
        gh.side_effect = [subprocess.CompletedProcess([], 1, "", "missing"),
                          subprocess.CompletedProcess([], 0, "", ""), self.fork(),
                          subprocess.CompletedProcess([], 0, "ssh", ""), self.fork()]
        expected = ("academic-audit-fork", "reader:audit/paper")
        for _ in range(2):
            self.assertEqual(desk._resolve_push_remote_and_head("audit/paper", "reader"), expected)
        self.assertEqual(self.git("remote", "get-url", "origin"), url)
        self.assertEqual(self.git("remote", "get-url", "fork"), "https://github.com/other/project.git")
        self.assertEqual(self.git("remote", "get-url", expected[0]), "git@github.com:reader/academic-audit.git")
        gh.assert_any_call(["repo", "fork", self.upstream, "--clone=false"])

    @mock.patch.object(desk, "_gh")
    def test_existing_renamed_fork(self, gh):
        self.git("remote", "add", "origin", "https://github.com/reader/my-fork.git")
        gh.return_value = self.fork("reader/my-fork")
        self.assertEqual(desk._resolve_push_remote_and_head("queue/add", "reader"),
                         ("origin", "reader:queue/add"))
        gh.assert_called_once_with(["api", "repos/reader/my-fork"])

    @mock.patch.object(desk, "_gh")
    def test_unrelated_repo_and_fork_failure_block_submission(self, gh):
        self.git("remote", "add", "origin", "https://github.com/reader/academic-audit.git")
        gh.side_effect = [self.fork(upstream="other/project"), self.fork(upstream="other/project"),
                          subprocess.CompletedProcess([], 1, "", "denied")]
        with self.assertRaisesRegex(RuntimeError, "Could not fork"):
            desk._resolve_push_remote_and_head("audit/paper", "reader")
        self.assertEqual(self.git("remote"), "origin")

    def test_missing_login_or_multiple_push_destinations(self):
        self.git("remote", "add", "origin", f"git@github.com:{self.upstream}.git")
        self.assertEqual(desk._resolve_push_remote_and_head("audit/paper", "project"), ("origin", "audit/paper"))
        with self.assertRaisesRegex(RuntimeError, "Sign in"):
            desk._resolve_push_remote_and_head("audit/paper", "")
        self.git("remote", "set-url", "--add", "--push", "origin", f"git@github.com:{self.upstream}.git")
        self.git("remote", "set-url", "--add", "--push", "origin", "git@github.com:other/repo.git")
        self.assertEqual(desk._push_repo("origin"), "")

    @mock.patch.object(desk, "_gh")
    def test_private_setup_never_touches_github(self, gh):
        with contextlib.redirect_stdout(io.StringIO()) as log:
            self.assertEqual(desk.cmd_setup(argparse.Namespace(local_only=True)), 0)
        self.assertEqual(json.loads(log.getvalue())["mode"], "local_only_ready")
        gh.assert_not_called()

    @mock.patch.object(desk, "_gh_login", return_value="reader")
    @mock.patch.object(desk, "_gh", return_value=subprocess.CompletedProcess([], 0, "", ""))
    @mock.patch.object(desk, "_resolve_push_remote_and_head", side_effect=RuntimeError("Fork unavailable"))
    def test_setup_does_not_report_ready_on_fork_failure(self, remote, gh, login):
        with mock.patch.object(desk, "_run", return_value=subprocess.CompletedProcess([], 0, "", "")), \
                contextlib.redirect_stdout(io.StringIO()) as log:
            self.assertEqual(desk.cmd_setup(argparse.Namespace(local_only=False)), 1)
        self.assertEqual(json.loads(log.getvalue()), {"ok": False, "error": "Fork unavailable"})


class CustomPaper(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for attr, value in (("ROOT", self.root), ("STATE_DIR", self.root / ".desk")):
            patch = mock.patch.object(desk, attr, value)
            patch.start()
            self.addCleanup(patch.stop)
        self.args = ["custom", "--doi", "10.1234/example", "--work-id", "example",
                     "--pdf-url", "https://example.org/manuscript.pdf", "--local-only"]

    @mock.patch.object(desk, "fetch_oa_pdf", side_effect=RuntimeError("403"))
    def test_retry_uses_the_supplied_url_and_suggests_a_fallback(self, fetch):
        with contextlib.redirect_stdout(io.StringIO()) as log:
            self.assertEqual(desk.main(self.args), 1)
        self.assertEqual(fetch.call_args.args[0], "https://example.org/manuscript.pdf")
        self.assertTrue(fetch.call_args.kwargs["force_refresh"])
        self.assertIn("--pdf-url", log.getvalue())

    @mock.patch.object(desk, "fetch_oa_pdf")
    def test_existing_sealed_audit_is_untouched(self, fetch):
        bundle = self.root / "audits" / "example"
        bundle.mkdir(parents=True)
        (bundle / "manifest.json").write_text("{}", encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(desk.main(self.args), 1)
        fetch.assert_not_called()
        self.assertFalse((bundle / "source_snapshot.json").exists())


class Publication(unittest.TestCase):
    def setUp(self):
        self.repo = "project/academic-audit"
        self.run = {"head_sha": "a" * 40, "head_branch": "audit/paper", "pull_requests": [],
                    "head_repository": {"full_name": "reader/fork"}}
        self.pr = {"number": 23, "state": "open", "draft": False,
                   "base": {"repo": {"full_name": self.repo}, "ref": "main"},
                   "head": {"repo": self.run["head_repository"], "sha": "a" * 40, "ref": "audit/paper"}}

    @mock.patch.object(ci, "_api")
    def test_fork_without_attached_pr(self, api):
        api.side_effect = [[self.pr], self.pr]
        self.assertEqual(ci.verified_pull(self.repo, self.run), self.pr)
        self.assertEqual(api.call_args.args[0], f"repos/{self.repo}/pulls/23")

    @mock.patch.object(ci, "_api")
    def test_skip_stale_ambiguous_draft_wrong_branch_and_wrong_fork(self, api):
        for change in ({"state": "closed"}, {"draft": True},
                       {"head": dict(self.pr["head"], sha="b" * 40)},
                       {"head": dict(self.pr["head"], ref="other")},
                       {"head": dict(self.pr["head"], repo={"full_name": "another/fork"})},
                       {"base": dict(self.pr["base"], ref="other")}):
            with self.subTest(change=change):
                api.side_effect = [[self.pr], dict(self.pr, **change)]
                self.assertIsNone(ci.verified_pull(self.repo, self.run))
        api.side_effect = [[self.pr, dict(self.pr, number=24)]]
        self.assertIsNone(ci.verified_pull(self.repo, self.run))

    @mock.patch.object(ci, "_api")
    def test_attached_pr_still_checked(self, api):
        self.run["pull_requests"] = [{"number": 23}]
        api.return_value = self.pr
        self.assertEqual(ci.verified_pull(self.repo, self.run), self.pr)
        api.assert_called_once_with(f"repos/{self.repo}/pulls/23")

    @mock.patch.object(ci.subprocess, "run")
    def test_large_receipts_use_stdin_and_cannot_stop_publication(self, run):
        proc = subprocess.CompletedProcess([], 0, "ACCEPTED", "font warning\n" * 30000)
        self.assertEqual(ci.verifier_summary(proc), "ACCEPTED")
        proc.returncode = 1
        proc.stderr += "final error"
        summary = ci.verifier_summary(proc)
        self.assertLessEqual(len(summary), 8000)
        self.assertTrue(summary.endswith("final error"))
        for error in (OSError(7, "too long"), subprocess.TimeoutExpired("gh", 30)):
            run.side_effect = error
            with contextlib.redirect_stdout(io.StringIO()):
                ci.post_comment(self.repo, 23, summary)
            self.assertEqual(run.call_args.args[0][-2:], ["--body-file", "-"])
            self.assertEqual(run.call_args.kwargs["input"], summary)
