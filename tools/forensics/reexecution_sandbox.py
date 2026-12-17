#!/usr/bin/env python3
"""Best-effort isolated Python runner for dataset and code counterfactual mechanism proofs.

Note: monkey-patching Python stdlib network/process hooks is NOT an OS-level security
boundary. Untrusted PR scripts must run only in unprivileged CI without secrets.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from typing import Any

SANDBOX_RUNNER = r'''
import http.client
import json
import os
import runpy
import socket
import subprocess
import sys
import urllib.request

def _blocked(*args, **kwargs):
    raise RuntimeError("Network disabled in academic-audit forensic sandbox")

def _blocked_proc(*args, **kwargs):
    raise RuntimeError("Subprocess spawning disabled in academic-audit forensic sandbox")

socket.socket = _blocked
socket.create_connection = _blocked
urllib.request.urlopen = _blocked
http.client.HTTPConnection = _blocked
http.client.HTTPSConnection = _blocked
subprocess.Popen = _blocked_proc
os.system = _blocked_proc

script_path = sys.argv[1]
sys.argv = [script_path] + sys.argv[2:]
runpy.run_path(script_path, run_name="__main__")
'''


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def _safe_rel_path(base_dir: Path, raw_rel: str) -> Path | None:
    rel = str(raw_rel or "").strip()
    if not rel:
        return None
    p = Path(rel)
    if p.is_absolute() or ".." in p.parts:
        return None
    base_resolved = base_dir.resolve()
    candidate = (base_resolved / p).resolve()
    if not candidate.is_relative_to(base_resolved):
        return None
    return candidate


def run_reexecution_witness(
    bundle_dir: Path,
    spec: dict[str, Any],
    cache_dir: Path | None = None,
    timeout: int = 90,
) -> dict[str, Any]:
    """Run repro.py in a network-disabled temp dir and verify declared vs counterfactual runs."""
    script_rel = str(spec.get("script") or "repro.py")
    script_src = _safe_rel_path(bundle_dir, script_rel)
    if script_src is None:
        return {
            "check_type": "reexecution_sandbox",
            "ok": False,
            "error": f"Unsafe reproduction script path: {script_rel!r}",
            "verdict_code": "REJECTED",
        }
    if not script_src.is_file():
        return {
            "check_type": "reexecution_sandbox",
            "ok": False,
            "error": f"Missing reproduction script: {script_rel}",
            "verdict_code": "REJECTED",
        }

    # Verify SHA-256 of any required dataset inputs before copying into sandbox
    dataset_files: list[tuple[Path, str]] = []
    for ds in spec.get("datasets") or []:
        rel_name = str(ds.get("filename") or "").strip()
        expected_sha = str(ds.get("sha256") or "").strip().lower()
        if not rel_name or not expected_sha:
            return {
                "check_type": "reexecution_sandbox",
                "ok": False,
                "error": "Dataset entry missing filename or sha256",
                "verdict_code": "REJECTED",
            }
        rel_p = Path(rel_name)
        if rel_p.is_absolute() or ".." in rel_p.parts:
            return {
                "check_type": "reexecution_sandbox",
                "ok": False,
                "error": f"Unsafe dataset filename: {rel_name!r}",
                "verdict_code": "REJECTED",
            }
        candidates = []
        for base_cand in (bundle_dir, bundle_dir / "data"):
            safe_cand = _safe_rel_path(base_cand, rel_name)
            if safe_cand is not None:
                candidates.append(safe_cand)
        if cache_dir is not None:
            safe_cache = _safe_rel_path(cache_dir, rel_name)
            if safe_cache is not None:
                candidates.append(safe_cache)
            if len(expected_sha) == 64 and all(c in "0123456789abcdef" for c in expected_sha):
                candidates.append(cache_dir / "verified" / expected_sha)
        found = next((p for p in candidates if p.is_file()), None)
        if found is None:
            return {
                "check_type": "reexecution_sandbox",
                "ok": False,
                "error": f"Dataset file {rel_name!r} not found in bundle or cache",
                "verdict_code": "REJECTED",
            }
        actual_sha = _sha256_file(found).lower()
        if actual_sha != expected_sha:
            return {
                "check_type": "reexecution_sandbox",
                "ok": False,
                "error": f"Dataset SHA-256 mismatch for {rel_name}: expected {expected_sha}, got {actual_sha}",
                "verdict_code": "REJECTED",
            }
        dataset_files.append((found, rel_name))

    tmp = Path(tempfile.mkdtemp(prefix="aca-sandbox-"))
    try:
        work = tmp / "work"
        work.mkdir(parents=True, exist_ok=True)
        dest_script = work / Path(script_rel).name
        shutil.copy2(script_src, dest_script)
        for src_p, rel_name in dataset_files:
            dest_p = _safe_rel_path(work, rel_name)
            if dest_p is None:
                return {
                    "check_type": "reexecution_sandbox",
                    "ok": False,
                    "error": f"Unsafe dataset filename: {rel_name!r}",
                    "verdict_code": "REJECTED",
                }
            dest_p.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_p, dest_p)

        runner_path = tmp / "_sandbox_runner.py"
        runner_path.write_text(SANDBOX_RUNNER, encoding="utf-8", newline="\n")

        minimal_env = {
            "PYTHONIOENCODING": "utf-8",
            "PATH": os.environ.get("PATH", ""),
            "HOME": str(tmp),
        }
        for key in ("SYSTEMROOT", "TEMP", "TMP"):
            if os.environ.get(key):
                minimal_env[key] = os.environ[key]

        proc = subprocess.run(
            [sys.executable, "-I", str(runner_path), str(dest_script)],
            cwd=work,
            env=minimal_env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return {
            "check_type": "reexecution_sandbox",
            "ok": False,
            "error": f"Sandbox execution timed out after {timeout}s",
            "verdict_code": "REJECTED",
        }
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    if proc.returncode != 0:
        return {
            "check_type": "reexecution_sandbox",
            "ok": False,
            "exit_code": proc.returncode,
            "error": (proc.stderr or proc.stdout).strip()[-1000:],
            "verdict_code": "REJECTED",
        }

    # Parse last JSON object from stdout
    stdout_text = proc.stdout.strip()
    try:
        payload = json.loads(stdout_text)
    except json.JSONDecodeError:
        lines = [ln.strip() for ln in stdout_text.splitlines() if ln.strip()]
        try:
            payload = json.loads(lines[-1]) if lines else {}
        except json.JSONDecodeError as exc:
            return {
                "check_type": "reexecution_sandbox",
                "ok": False,
                "error": f"repro.py stdout is not valid JSON: {exc}",
                "verdict_code": "REJECTED",
            }

    declared = payload.get("declared_methods_run")
    counterfactual = payload.get("mechanism_counterfactual_run")
    if not isinstance(declared, dict):
        return {
            "check_type": "reexecution_sandbox",
            "ok": False,
            "error": "repro.py JSON missing declared_methods_run object",
            "verdict_code": "REJECTED",
        }

    metric_key = str(spec.get("target_metric_key") or "statistic")
    pub_target = float(spec["published_target"])
    tol = float(spec.get("tolerance", 0.02))
    div_thresh = float(spec.get("divergence_threshold", max(tol * 3.0, 0.05)))
    expected_mode = str(spec.get("expected_mode") or "mechanism_finding").lower()

    if metric_key not in declared:
        return {
            "check_type": "reexecution_sandbox",
            "ok": False,
            "error": f"declared_methods_run missing metric key {metric_key!r}",
            "verdict_code": "REJECTED",
        }

    decl_val = float(declared[metric_key])
    decl_delta = abs(decl_val - pub_target)

    if expected_mode == "clean_reproduction":
        clean_ok = decl_delta <= tol
        return {
            "check_type": "reexecution_sandbox",
            "ok": clean_ok,
            "feasible": clean_ok,
            "declared_methods_run": declared,
            "published_target": pub_target,
            "declared_abs_delta": round(decl_delta, 6),
            "tolerance": tol,
            "verdict_code": "REPRODUCED_CLEAN" if clean_ok else "UNDECLARED_SUBSET_DEPENDENCE",
        }

    if not isinstance(counterfactual, dict) or metric_key not in counterfactual:
        return {
            "check_type": "reexecution_sandbox",
            "ok": False,
            "error": f"mechanism_counterfactual_run missing metric key {metric_key!r}",
            "verdict_code": "REJECTED",
        }

    cf_val = float(counterfactual[metric_key])
    cf_delta = abs(cf_val - pub_target)
    mechanism_type = str(counterfactual.get("mechanism_type") or spec.get("mechanism_type") or "undeclared_subset").lower()

    # Mechanism verified when literal Methods diverges from published target while counterfactual reproduces it
    mechanism_verified = (decl_delta >= div_thresh) and (cf_delta <= tol)
    if "leak" in mechanism_type:
        finding_code = "PREPROCESSING_DATA_LEAKAGE"
    else:
        finding_code = "UNDECLARED_SUBSET_DEPENDENCE"

    return {
        "check_type": "reexecution_sandbox",
        "ok": True,
        "feasible": not mechanism_verified,
        "mechanism_verified": mechanism_verified,
        "execution": {"python": sys.version.split()[0], "command":["python","-I","_sandbox_runner.py",script_src.name],
                      "script_sha256":_sha256_file(script_src),"stdout_sha256":hashlib.sha256(proc.stdout.encode()).hexdigest(),
                      "datasets":[s.get("sha256") for s in spec.get("datasets") or []]},
        "declared_methods_run": declared,
        "mechanism_counterfactual_run": counterfactual,
        "published_target": pub_target,
        "declared_abs_delta": round(decl_delta, 6),
        "counterfactual_abs_delta": round(cf_delta, 6),
        "tolerance": tol,
        "divergence_threshold": div_thresh,
        "verdict_code": finding_code if mechanism_verified else (
            "REPRODUCED_CLEAN" if decl_delta <= tol else "INCONCLUSIVE"),
    }
