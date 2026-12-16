"""Helpers called from the trusted default branch after pull request CI."""
from __future__ import annotations

import json
import re
import subprocess


def _api(path: str):
    return json.loads(subprocess.check_output(["gh", "api", path], text=True))


def verified_pull(repo: str, run: dict) -> dict | None:
    """Resolve the exact open PR, including fork runs with no attached PR number."""
    sha = run.get("head_sha") or ""
    source = (run.get("head_repository") or {}).get("full_name")
    ref = run.get("head_branch")
    if not re.fullmatch("[0-9a-f]{40}", sha) or not source or not ref:
        return None

    def matches(pr):
        head, base = pr.get("head") or {}, pr.get("base") or {}
        return (pr.get("state") == "open" and pr.get("draft") is False
                and head.get("sha") == sha and head.get("ref") == ref
                and (head.get("repo") or {}).get("full_name") == source
                and base.get("ref") == "main"
                and (base.get("repo") or {}).get("full_name") == repo)

    attached = run.get("pull_requests") or []
    if not attached:
        associated = _api(f"repos/{repo}/commits/{sha}/pulls?per_page=100")
        attached = [p for p in associated if matches(p)]
    if len(attached) != 1:
        return None
    pr = _api(f"repos/{repo}/pulls/{int(attached[0]['number'])}")
    return pr if matches(pr) else None


def verifier_summary(proc: subprocess.CompletedProcess) -> str:
    """Keep the verdict readable even when a PDF library floods stderr."""
    output = proc.stdout.strip()
    if proc.returncode or not output:
        output = (output + "\n" + proc.stderr.strip()).strip()
    if len(output) > 8000:
        output = output[:2000] + "\n[diagnostics truncated]\n" + output[-5900:]
    return output


def post_comment(repo: str, number: int, body: str) -> None:
    """A receipt is informational. Its delivery must never block publication."""
    try:
        result = subprocess.run(
            ["gh", "pr", "comment", str(number), "--repo", repo, "--body-file", "-"],
            input=body[:16000], text=True, timeout=30, check=False,
        )
        if result.returncode == 0:
            return
    except (OSError, subprocess.TimeoutExpired):
        pass
    print(f"::warning::Could not post the verification receipt for PR #{number}.")
