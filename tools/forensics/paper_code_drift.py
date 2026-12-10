#!/usr/bin/env python3
"""Deterministic paper-versus-code verification against SHA-256-pinned GitHub repository files and trees."""
from __future__ import annotations

import fnmatch
import re
from typing import Any

GIT_SHA40_RE = re.compile(r"^[0-9a-f]{40}$")
REPO_SLUG_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


def _normalize_ws(text: str) -> str:
    cleaned = str(text or "").replace("\u2212", "-").replace("\u2013", "-").replace("\u00a0", " ")
    return " ".join(cleaned.split())


def extract_numbered_code_slice(
    file_text: str,
    line_start: int | None = None,
    line_end: int | None = None,
) -> tuple[str, int, int, list[tuple[int, str]]]:
    """Return (slice_text, ls, le, numbered_lines) for 1-based inclusive line bounds."""
    all_lines = str(file_text or "").replace("\r\n", "\n").splitlines()
    if not all_lines:
        raise ValueError("Pinned repository file is empty")
    if line_start is None and line_end is None:
        ls, le = 1, len(all_lines)
    else:
        ls = int(line_start if line_start is not None else line_end)
        le = int(line_end if line_end is not None else line_start)
    if ls < 1 or le < ls or le > len(all_lines):
        raise ValueError(f"Code line range [{ls}, {le}] out of bounds for {len(all_lines)}-line file")
    numbered = [(idx, all_lines[idx - 1]) for idx in range(ls, le + 1)]
    slice_text = "\n".join(line for _, line in numbered)
    return slice_text, ls, le, numbered


def build_github_permalink(
    repo: str,
    commit_sha: str,
    file_path: str,
    line_start: int | None = None,
    line_end: int | None = None,
) -> str:
    repo_clean = str(repo or "").strip().strip("/")
    sha_clean = str(commit_sha or "").strip().lower()
    path_clean = str(file_path or "").strip().lstrip("/")
    base = f"https://github.com/{repo_clean}/blob/{sha_clean}/{path_clean}"
    if line_start is not None:
        ls = int(line_start)
        le = int(line_end) if line_end is not None else ls
        return f"{base}#L{ls}" if le == ls else f"{base}#L{ls}-L{le}"
    return base


def _item_present_in_config_text(item: str, text: str, case_insensitive: bool = True) -> bool:
    """Check whether an identifier/model/config item appears as a bounded token in config text."""
    tok = str(item or "").strip()
    if not tok:
        return False
    hay = text.lower() if case_insensitive else text
    needle = tok.lower() if case_insensitive else tok
    # Word/delimiter boundaries prevent 'o3' matching 'foo3bar' while allowing YAML/JSON quotes, slashes, colons, hyphens
    pat = re.compile(r"(?<![A-Za-z0-9_.-])" + re.escape(needle) + r"(?![A-Za-z0-9_.-])")
    return bool(pat.search(hay))


def verify_paper_code_drift(
    *,
    mode: str,
    repo: str,
    commit_sha: str,
    file_path: str = "",
    code_file_text: str = "",
    line_start: int | None = None,
    line_end: int | None = None,
    paper_quote: str = "",
    # config_set_mismatch params
    paper_claimed_items: list[str] | None = None,
    paper_excluded_items: list[str] | None = None,
    case_insensitive: bool = True,
    min_discrepancy_count: int = 1,
    # parameter_or_logic_contradiction params
    paper_value: float | None = None,
    code_numeric_pattern: str = "",
    rel_tol: float = 0.01,
    abs_tol: float = 1e-6,
    required_code_substrings: list[str] | None = None,
    forbidden_override_substrings: list[str] | None = None,
    paper_claim_contradicted: bool = True,
    # missing_release_artifact params
    repo_tree_obj: dict[str, Any] | None = None,
    script_path: str = "",
    expected_artifact_globs: list[str] | None = None,
) -> dict[str, Any]:
    """Deterministically verify a discrepancy between published paper claims and a SHA-256-pinned code repository."""
    repo_clean = str(repo or "").strip().strip("/")
    if not REPO_SLUG_RE.fullmatch(repo_clean):
        raise ValueError(f"repo must be 'owner/repo', got {repo!r}")
    sha_clean = str(commit_sha or "").strip().lower()
    if not GIT_SHA40_RE.fullmatch(sha_clean):
        raise ValueError(f"commit_sha must be a 40-char lowercase hex SHA, got {commit_sha!r}")

    mode_clean = str(mode or "").strip().lower()
    path_clean = str(file_path or script_path or "").strip().lstrip("/")
    if path_clean and (".." in path_clean.split("/") or "\\" in path_clean):
        raise ValueError(f"Invalid repository file_path: {file_path!r}")

    if mode_clean == "config_set_mismatch":
        if not path_clean or not code_file_text:
            raise ValueError("config_set_mismatch requires file_path and code_file_text")
        claimed = [str(x).strip() for x in (paper_claimed_items or []) if str(x).strip()]
        excluded = [str(x).strip() for x in (paper_excluded_items or []) if str(x).strip()]
        if not claimed and not excluded:
            raise ValueError("config_set_mismatch requires non-empty paper_claimed_items or paper_excluded_items")
        slice_text, ls, le, numbered = extract_numbered_code_slice(code_file_text, line_start, line_end)
        missing_claimed = [it for it in claimed if not _item_present_in_config_text(it, slice_text, case_insensitive)]
        present_claimed = [it for it in claimed if it not in missing_claimed]
        present_excluded = [it for it in excluded if _item_present_in_config_text(it, slice_text, case_insensitive)]
        absent_excluded = [it for it in excluded if it not in present_excluded]
        discrepancy_count = len(missing_claimed) + len(present_excluded)
        confirmed = discrepancy_count >= max(1, int(min_discrepancy_count))
        return {
            "check_type": "paper_code_drift",
            "mode": mode_clean,
            "repo": repo_clean,
            "commit_sha": sha_clean,
            "file_path": path_clean,
            "line_start": ls,
            "line_end": le,
            "github_permalink": build_github_permalink(repo_clean, sha_clean, path_clean, ls, le),
            "code_snippet": slice_text,
            "paper_quote": paper_quote,
            "present_claimed_items": present_claimed,
            "missing_claimed_items": missing_claimed,
            "present_excluded_items": present_excluded,
            "absent_excluded_items": absent_excluded,
            "discrepancy_count": discrepancy_count,
            "feasible": not confirmed,
            "verdict_code": "PAPER_CODE_IMPLEMENTATION_DRIFT" if confirmed else "REPRODUCED_CLEAN",
        }

    if mode_clean == "parameter_or_logic_contradiction":
        if not path_clean or not code_file_text:
            raise ValueError("parameter_or_logic_contradiction requires file_path and code_file_text")
        slice_text, ls, le, _ = extract_numbered_code_slice(code_file_text, line_start, line_end)
        norm_slice = _normalize_ws(slice_text)
        norm_full = _normalize_ws(code_file_text)
        findings: list[dict[str, Any]] = []

        # Sub-check A: numeric parameter/constant extraction inside the pinned slice
        extracted_code_value: float | None = None
        if code_numeric_pattern:
            m_num = re.search(code_numeric_pattern, slice_text, flags=re.MULTILINE)
            if not m_num:
                raise ValueError(f"code_numeric_pattern {code_numeric_pattern!r} matched nothing in lines {ls}-{le}")
            raw_num = m_num.group(1) if m_num.lastindex else m_num.group(0)
            extracted_code_value = float(raw_num.replace("_", ""))
            if paper_value is not None:
                pv = float(paper_value)
                delta = abs(extracted_code_value - pv)
                bound = max(float(abs_tol), float(rel_tol) * max(abs(pv), 1e-9))
                if delta > bound:
                    findings.append(
                        {
                            "kind": "numeric_parameter_mismatch",
                            "paper_value": pv,
                            "code_value": extracted_code_value,
                            "abs_delta": round(delta, 6),
                        }
                    )

        # Sub-check B: verbatim required code substrings in slice + absent override substrings in file
        req_subs = [str(s).strip() for s in (required_code_substrings or []) if str(s).strip()]
        forb_subs = [str(s).strip() for s in (forbidden_override_substrings or []) if str(s).strip()]
        missing_req: list[str] = []
        matched_req: list[str] = []
        if req_subs:
            for sub in req_subs:
                if _normalize_ws(sub) in norm_slice:
                    matched_req.append(sub)
                else:
                    missing_req.append(sub)
            if missing_req:
                raise ValueError(f"required_code_substrings not found verbatim in lines {ls}-{le}: {missing_req}")
            present_overrides = [sub for sub in forb_subs if _normalize_ws(sub) in norm_full]
            if bool(paper_claim_contradicted) and not present_overrides:
                findings.append(
                    {
                        "kind": "implementation_logic_contradiction",
                        "matched_code_substrings": matched_req,
                        "override_substrings_absent": forb_subs,
                    }
                )
        elif not code_numeric_pattern:
            raise ValueError(
                "parameter_or_logic_contradiction requires code_numeric_pattern (with paper_value) or required_code_substrings"
            )

        confirmed = bool(findings)
        return {
            "check_type": "paper_code_drift",
            "mode": mode_clean,
            "repo": repo_clean,
            "commit_sha": sha_clean,
            "file_path": path_clean,
            "line_start": ls,
            "line_end": le,
            "github_permalink": build_github_permalink(repo_clean, sha_clean, path_clean, ls, le),
            "code_snippet": slice_text,
            "paper_quote": paper_quote,
            "paper_value": paper_value,
            "code_value": extracted_code_value,
            "matched_code_substrings": matched_req,
            "findings": findings,
            "feasible": not confirmed,
            "verdict_code": "PAPER_CODE_IMPLEMENTATION_DRIFT" if confirmed else "REPRODUCED_CLEAN",
        }

    if mode_clean == "missing_release_artifact":
        if not isinstance(repo_tree_obj, dict) or not isinstance(repo_tree_obj.get("tree"), list):
            raise ValueError("missing_release_artifact requires repo_tree_obj with a 'tree' list from GitHub git/trees API")
        globs = [str(g).strip().lstrip("/") for g in (expected_artifact_globs or []) if str(g).strip()]
        if not globs:
            raise ValueError("missing_release_artifact requires non-empty expected_artifact_globs")
        tree_entries = [e for e in repo_tree_obj["tree"] if isinstance(e, dict) and e.get("path")]
        blob_paths = [str(e["path"]).lstrip("/") for e in tree_entries if str(e.get("type") or "blob") == "blob"]
        all_paths = [str(e["path"]).lstrip("/") for e in tree_entries]
        script_clean = str(script_path or path_clean).strip().lstrip("/")
        if script_clean and script_clean not in set(all_paths):
            raise ValueError(f"Referenced script_path {script_clean!r} not found in pinned commit tree")
        matched_artifacts = sorted(
            {p for p in blob_paths if any(fnmatch.fnmatch(p, pat) for pat in globs)}
        )
        confirmed = len(matched_artifacts) == 0
        return {
            "check_type": "paper_code_drift",
            "mode": mode_clean,
            "repo": repo_clean,
            "commit_sha": sha_clean,
            "file_path": script_clean,
            "line_start": line_start,
            "line_end": line_end,
            "github_permalink": build_github_permalink(repo_clean, sha_clean, script_clean, line_start, line_end) if script_clean else f"https://github.com/{repo_clean}/tree/{sha_clean}",
            "paper_quote": paper_quote,
            "tree_blob_count": len(blob_paths),
            "expected_artifact_globs": globs,
            "matched_artifacts": matched_artifacts[:50],
            "feasible": not confirmed,
            "verdict_code": "PAPER_CODE_IMPLEMENTATION_DRIFT" if confirmed else "REPRODUCED_CLEAN",
        }

    raise ValueError(f"Unsupported paper_code_drift mode: {mode!r}")
