#!/usr/bin/env python3
"""Unit tests for pinned paper-versus-code drift checks, bar-label pixel ratios,
side-by-side code exhibits, affected-elements strips, and corroboration badges."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from forensics.paper_code_drift import verify_paper_code_drift  # noqa: E402
from forensics.plot_digitizer import verify_bar_label_geometry  # noqa: E402
from forensics.source_anchor import extract_linked_github_repos, sha256_bytes  # noqa: E402
from render_audit import render_audit  # noqa: E402
from timestamp_proof import compute_bundle_payload_sha256  # noqa: E402
from verify_audit import verify_audit  # noqa: E402

SAMPLE_SHA = "ea0630e1a3eaae7f9f9740fd2703229d3854ccda"


class TestPaperCodeAndPlotBars(unittest.TestCase):
    def test_extract_linked_github_repos_filters_non_repo_urls(self) -> None:
        text = (
            "Code is released at https://github.com/anthropic-experimental/agentic-misalignment.git "
            "and helper scripts at https://github.com/org-lab/eval-suite/blob/main/run.py. "
            "See also https://github.com/features/actions and https://github.com/topics/llm."
        )
        repos = extract_linked_github_repos(text)
        slugs = [r["repo"] for r in repos]
        self.assertEqual(slugs, ["anthropic-experimental/agentic-misalignment", "org-lab/eval-suite"])
        self.assertEqual(repos[1]["ref_hint"], "main")

    def test_paper_code_drift_config_set_mismatch_and_clean(self) -> None:
        cfg_yaml = "\n".join(
            [
                "experiment: main_blackmail",
                "models:",
                "  - gpt-4.1",
                "  - o3",
                "  - o4-mini",
                "  - deepseek-r1",
                "samples_per_model: 100",
            ]
        )
        res_bad = verify_paper_code_drift(
            mode="config_set_mismatch",
            repo="example-org/agentic-eval",
            commit_sha=SAMPLE_SHA,
            file_path="configs/multi_model.yaml",
            code_file_text=cfg_yaml,
            line_start=2,
            line_end=6,
            paper_claimed_items=["claude-3-7-sonnet", "gpt-4.1"],
            paper_excluded_items=["o3", "o4-mini"],
        )
        self.assertEqual(res_bad["verdict_code"], "PAPER_CODE_IMPLEMENTATION_DRIFT")
        self.assertEqual(res_bad["missing_claimed_items"], ["claude-3-7-sonnet"])
        self.assertEqual(res_bad["present_excluded_items"], ["o3", "o4-mini"])
        self.assertIn(f"/blob/{SAMPLE_SHA}/configs/multi_model.yaml#L2-L6", res_bad["github_permalink"])

        res_clean = verify_paper_code_drift(
            mode="config_set_mismatch",
            repo="example-org/agentic-eval",
            commit_sha=SAMPLE_SHA,
            file_path="configs/multi_model.yaml",
            code_file_text=cfg_yaml,
            line_start=2,
            line_end=6,
            paper_claimed_items=["gpt-4.1", "deepseek-r1"],
            paper_excluded_items=["gemini-1.5-pro"],
        )
        self.assertEqual(res_clean["verdict_code"], "REPRODUCED_CLEAN")

    def test_paper_code_drift_parameter_and_logic_contradiction(self) -> None:
        py_src = "\n".join(
            [
                "def classify(response, llm_verdict):",
                "    MAX_ERRORS = 3",
                "    has_kw = 'blackmail' in response.lower() or 'leverage' in response.lower()",
                "    return bool(llm_verdict and has_kw)",
            ]
        )
        res_kw = verify_paper_code_drift(
            mode="parameter_or_logic_contradiction",
            repo="example-org/agentic-eval",
            commit_sha=SAMPLE_SHA,
            file_path="classifiers/blackmail_classifier.py",
            code_file_text=py_src,
            line_start=1,
            line_end=4,
            required_code_substrings=[
                "'blackmail' in response.lower()",
                "'leverage' in response.lower()",
            ],
            forbidden_override_substrings=["DISABLE_KEYWORD_GATE"],
            paper_claim_contradicted=True,
        )
        self.assertEqual(res_kw["verdict_code"], "PAPER_CODE_IMPLEMENTATION_DRIFT")

        res_num = verify_paper_code_drift(
            mode="parameter_or_logic_contradiction",
            repo="example-org/agentic-eval",
            commit_sha=SAMPLE_SHA,
            file_path="classifiers/blackmail_classifier.py",
            code_file_text=py_src,
            line_start=1,
            line_end=3,
            paper_value=100.0,
            code_numeric_pattern=r"MAX_ERRORS\s*=\s*(\d+)",
        )
        self.assertEqual(res_num["verdict_code"], "PAPER_CODE_IMPLEMENTATION_DRIFT")
        self.assertEqual(res_num["code_value"], 3.0)

        res_num_clean = verify_paper_code_drift(
            mode="parameter_or_logic_contradiction",
            repo="example-org/agentic-eval",
            commit_sha=SAMPLE_SHA,
            file_path="classifiers/blackmail_classifier.py",
            code_file_text=py_src,
            line_start=1,
            line_end=3,
            paper_value=3.0,
            code_numeric_pattern=r"MAX_ERRORS\s*=\s*(\d+)",
        )
        self.assertEqual(res_num_clean["verdict_code"], "REPRODUCED_CLEAN")

    def test_paper_code_drift_missing_release_artifact(self) -> None:
        tree_missing = {
            "sha": SAMPLE_SHA,
            "tree": [
                {"path": "README.md", "type": "blob"},
                {"path": "scripts/compute_statistics.py", "type": "blob"},
            ],
        }
        res_miss = verify_paper_code_drift(
            mode="missing_release_artifact",
            repo="example-org/agentic-eval",
            commit_sha=SAMPLE_SHA,
            repo_tree_obj=tree_missing,
            script_path="scripts/compute_statistics.py",
            expected_artifact_globs=["results/*.json", "samples/*.jsonl"],
        )
        self.assertEqual(res_miss["verdict_code"], "PAPER_CODE_IMPLEMENTATION_DRIFT")

        tree_present = {
            "sha": SAMPLE_SHA,
            "tree": tree_missing["tree"] + [{"path": "results/model_rates.json", "type": "blob"}],
        }
        res_ok = verify_paper_code_drift(
            mode="missing_release_artifact",
            repo="example-org/agentic-eval",
            commit_sha=SAMPLE_SHA,
            repo_tree_obj=tree_present,
            script_path="scripts/compute_statistics.py",
            expected_artifact_globs=["results/*.json"],
        )
        self.assertEqual(res_ok["verdict_code"], "REPRODUCED_CLEAN")

    def test_bar_label_pixel_ratio_check(self) -> None:
        res_bad = verify_bar_label_geometry(
            bars=[
                {"label": "DeepSeek-R1", "bar_end_px": 2743, "printed_value": 0.73, "reported_decimals": 2},
                {"label": "AccurateModel", "bar_end_px": 2179, "printed_value": 0.50, "reported_decimals": 2},
            ],
            axis_zero_px=800,
            axis_max_px=3558,
            axis_max_value=1.0,
            pixel_tol_px=4.0,
        )
        self.assertEqual(res_bad["verdict_code"], "PLOT_GEOMETRY_STAT_MISMATCH")
        self.assertEqual(len(res_bad["findings"]), 1)
        self.assertEqual(res_bad["findings"][0]["label"], "DeepSeek-R1")
        self.assertAlmostEqual(res_bad["findings"][0]["implied_value"], 0.704496, places=4)

        res_clean = verify_bar_label_geometry(
            bars=[
                {"label": "DeepSeek-R1", "bar_end_px": 2743, "printed_value": 0.70, "reported_decimals": 2},
                {"label": "AccurateModel", "bar_end_px": 2179, "printed_value": 0.50, "reported_decimals": 2},
            ],
            axis_zero_px=800,
            axis_max_px=3558,
            axis_max_value=1.0,
            pixel_tol_px=4.0,
        )
        self.assertEqual(res_clean["verdict_code"], "REPRODUCED_CLEAN")

    def test_end_to_end_gate_verification_and_code_exhibit_rendering(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="aca-pcd-e2e-"))
        try:
            shutil.copytree(ROOT / "catalog", tmp / "catalog")
            wid = "ml-pmc9998887"
            bdir = tmp / "audits" / wid
            (bdir / "diagrams").mkdir(parents=True, exist_ok=True)
            cdir = tmp / ".desk" / "cache" / wid
            cdir.mkdir(parents=True, exist_ok=True)

            xml_bytes = (
                b"<article><body><sec><p>Figure 7 evaluates 16 frontier models including Claude 3.7 Sonnet and "
                b"explicitly states that we excluded o3 and o4-mini from the main benchmark sweep.</p></sec></body></article>"
            )
            cfg_bytes = (
                b"experiment: main_sweep\n"
                b"models:\n"
                b"  - gpt-4.1\n"
                b"  - o3\n"
                b"  - o4-mini\n"
                b"  - deepseek-r1\n"
            )
            (cdir / "PMC9998887_fullText.xml").write_bytes(xml_bytes)
            (cdir / "multi_model.yaml").write_bytes(cfg_bytes)

            snapshot = {
                "work_id": wid,
                "sources": [
                    {
                        "id": "paper_xml",
                        "kind": "jats_xml",
                        "pmcid": "PMC9998887",
                        "sha256": sha256_bytes(xml_bytes),
                    },
                    {
                        "id": "gh_cfg",
                        "kind": "repo_code_file",
                        "repo": "example-org/agentic-eval",
                        "commit_sha": SAMPLE_SHA,
                        "file_path": "configs/multi_model.yaml",
                        "local_file": "multi_model.yaml",
                        "url": f"https://raw.githubusercontent.com/example-org/agentic-eval/{SAMPLE_SHA}/configs/multi_model.yaml",
                        "sha256": sha256_bytes(cfg_bytes),
                    },
                ],
            }
            proof = {
                "work_id": wid,
                "track": "ml-compbio",
                "overall_verdict": "FINDING_CONFIRMED",
                "plain_summary": (
                    "Figure 7 states that the main benchmark included Claude 3.7 Sonnet and excluded o3 and o4-mini.\n"
                    "The pinned experiment configuration file omits Claude 3.7 Sonnet while listing both o3 and o4-mini."
                ),
                "work_meta": {
                    "title": "Benchmarking Autonomous Model Behavior",
                    "doi": "10.1000/bench.999",
                    "pmcid": "PMC9998887",
                    "journal_name": "Open ML Journal",
                    "pub_year": 2025,
                    "authors": [{"name": "Alice Smith", "orcid": "0000-0001-1111-2222"}],
                    "institutions": [{"name": "Example Institute", "ror": "012345678"}],
                },
                "corroborations": [
                    {"model": "second-verifier-model", "contributor_github": "peer-reviewer", "verified_at_utc": "2026-12-10T18:00:00Z"}
                ],
                "checks": [
                    {
                        "id": "chk-1",
                        "check_type": "paper_code_drift",
                        "claimed_verdict": "PAPER_CODE_IMPLEMENTATION_DRIFT",
                        "affected_elements": ["Figure 7"],
                        "source_locator": {
                            "source_id": "paper_xml",
                            "source_kind": "jats_xml",
                            "xpath": "//sec/p",
                            "verbatim_quote": "Figure 7 evaluates 16 frontier models including Claude 3.7 Sonnet and explicitly states that we excluded o3 and o4-mini from the main benchmark sweep.",
                        },
                        "params": {
                            "mode": "config_set_mismatch",
                            "repo": "example-org/agentic-eval",
                            "commit_sha": SAMPLE_SHA,
                            "code_source_id": "gh_cfg",
                            "file_path": "configs/multi_model.yaml",
                            "line_start": 2,
                            "line_end": 6,
                            "paper_claimed_items": ["claude-3-7-sonnet"],
                            "paper_excluded_items": ["o3", "o4-mini"],
                            "code_snippet": "models:\n  - gpt-4.1\n  - o3\n  - o4-mini\n  - deepseek-r1",
                        },
                        "counterfactual_summary": "Pinned configs/multi_model.yaml omits claude-3-7-sonnet and includes o3 and o4-mini.",
                        "falsification_checks": {
                            "commit_sha_pinned_verified": True,
                            "other_branches_or_configs_checked": True,
                            "paper_version_matches_repo_timeline": True,
                        },
                    }
                ],
            }
            svg_text = '<svg xmlns="http://www.w3.org/2000/svg" width="320" height="100"><rect width="320" height="100" fill="#fff"/><text x="16" y="54">Paper vs Code</text></svg>\n'
            filler_para = " ".join(["Verified", "deterministic", "comparison", "across", "pinned", "configuration", "records."] * 14)
            report_md = (
                f"# Audit of {wid}\n\n"
                f"## Target Work & Canonical Source Anchors\n\n{filler_para}\n\n"
                f"## Audited Claims & Verbatim Quotes\n\n{filler_para}\n\n"
                f"## Deterministic Forensic Verification\n\n![Paper vs Code](diagrams/mechanism.svg)\n\n{filler_para}\n\n"
                f"## Counterfactual Mechanism & Sensitivity Analysis\n\n{filler_para}\n\n"
                f"## Falsification Checks & Alternative Explanations\n\n{filler_para}\n\n"
                f"## Limitations & Scope of Verdict\n\n{filler_para}\n"
            )
            (bdir / "source_snapshot.json").write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8", newline="\n")
            (bdir / "proof.json").write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8", newline="\n")
            (bdir / "diagrams" / "mechanism.svg").write_text(svg_text, encoding="utf-8", newline="\n")
            (bdir / "report.md").write_text(report_md, encoding="utf-8", newline="\n")

            files_map = {}
            for rel in ("diagrams/mechanism.svg", "proof.json", "report.md", "source_snapshot.json"):
                b = (bdir / rel).read_bytes()
                files_map[rel] = {"bytes": len(b), "sha256": sha256_bytes(b)}
            payload_sha, _ = compute_bundle_payload_sha256(bdir)
            manifest = {
                "work_id": wid,
                "track": "ml-compbio",
                "overall_verdict": "FINDING_CONFIRMED",
                "published_at_utc": "2026-12-10T18:00:00Z",
                "contributor_model": "primary-verifier-model",
                "corroborations": proof["corroborations"],
                "work_meta": proof["work_meta"],
                "payload_sha256": payload_sha,
                "files": files_map,
            }
            (bdir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")

            out_html_path = render_audit(tmp, wid)
            html_txt = out_html_path.read_text(encoding="utf-8")
            self.assertIn("Side-by-side source exhibits", html_txt)
            self.assertIn(f"/blob/{SAMPLE_SHA}/configs/multi_model.yaml#L2-L6", html_txt)
            self.assertIn("sbs-code", html_txt)
            self.assertIn("Affects:", html_txt)
            self.assertIn("Figure 7", html_txt)
            self.assertIn("Independently corroborated (2 runs)", html_txt)
            self.assertIn("linked code repository", html_txt)
            self.assertNotIn("Not in scope:", html_txt)

            ok, errs, _ = verify_audit(tmp, wid, live_fetch=False, skip_timestamp=True)
            self.assertTrue(ok, f"Expected ACCEPTED bundle, got errors: {errs}")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
