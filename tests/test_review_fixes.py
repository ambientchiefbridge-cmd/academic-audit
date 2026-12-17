"""Regression tests for fixes: entity normalization, GRIMMER truncation, sandbox hardening, and Gate C checks."""
from __future__ import annotations

import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import desk  # noqa: E402
from forensics.reexecution_sandbox import run_reexecution_witness  # noqa: E402
from forensics.stat_consistency import verify_grim, verify_grimmer  # noqa: E402
import network_graph  # noqa: E402
import render_wordclouds  # noqa: E402
import verify_audit  # noqa: E402


class TestReviewFixes(unittest.TestCase):
    def test_wordclouds_and_network_graph_handle_string_entities(self) -> None:
        records = [
            {
                "work_id": "educ-str-1",
                "title": "String Entities Test Study",
                "effective_verdict": "FINDING_CONFIRMED",
                "headline_finding_impact": "affects_headline",
                "authors": ["Alice Example", {"name": "Bob Example", "orcid": "0000-0001-2345-6789"}],
                "institutions": ["Sinop University, Sinop, Turkey", {"name": "Harvard University", "ror": "03vek6s52"}],
            }
        ]
        counts = render_wordclouds.collect_wordcloud_counts(records)
        self.assertEqual(counts["institutions"]["finding_papers"], 1)
        self.assertEqual(counts["authors"]["unique_entities"], 2)
        self.assertEqual(counts["institutions"]["unique_entities"], 2)
        self.assertIn("sinop university, sinop, turkey", counts["record_institution_keys"]["educ-str-1"])
        self.assertIn("03vek6s52", counts["record_institution_keys"]["educ-str-1"])

        extracted = network_graph._extract_institution_records(records[0], {})
        names = {item[2] for item in extracted}
        self.assertIn("Sinop University, Sinop, Turkey", names)
        self.assertIn("Harvard University", names)

    def test_grim_truncation_default_and_full_grimmer_search(self) -> None:
        g_default = verify_grim(n=211, reported_mean="1.1", decimals=1)
        self.assertEqual(len(g_default["feasible_integer_sums"]), 20)
        self.assertEqual(g_default["feasible_integer_sum_count"], 21)

        g_full = verify_grim(n=211, reported_mean="1.1", decimals=1, max_returned_sums=None)
        self.assertEqual(len(g_full["feasible_integer_sums"]), 21)

        # Real integer vector: 180 ones + 31 twos => n=211, sum=242 (index 20), sum_sq=304, sd=0.354867...
        res = verify_grimmer(
            n=211,
            reported_mean="1.1",
            reported_sd="0.3549",
            mean_decimals=1,
            sd_decimals=4,
        )
        self.assertTrue(res["feasible"])
        self.assertEqual(res["verdict_code"], "REPRODUCED_CLEAN")
        self.assertEqual(res["witness"]["sum_y"], 242)

    def test_grimmer_huge_n_saturation_guard(self) -> None:
        res = verify_grimmer(
            n=500000,
            reported_mean="3",
            reported_sd="1.0",
            mean_decimals=0,
            sd_decimals=1,
        )
        self.assertTrue(res["feasible"])
        self.assertEqual(res["verdict_code"], "REPRODUCED_CLEAN")
        self.assertEqual(res["witness"]["sum_y"], "granularity_saturated")

    def test_reexecution_sandbox_path_env_and_subprocess_hardening(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="aca-test-hardening-"))
        try:
            bad_script = run_reexecution_witness(
                tmp,
                {"script": "../evil.py", "target_metric_key": "statistic", "published_target": 1.0},
            )
            self.assertFalse(bad_script["ok"])
            self.assertEqual(bad_script["verdict_code"], "REJECTED")

            (tmp / "repro.py").write_text("print('{}')\n", encoding="utf-8", newline="\n")
            bad_ds = run_reexecution_witness(
                tmp,
                {
                    "script": "repro.py",
                    "datasets": [{"filename": "../secret.csv", "sha256": "0" * 64}],
                    "target_metric_key": "statistic",
                    "published_target": 1.0,
                },
            )
            self.assertFalse(bad_ds["ok"])
            self.assertEqual(bad_ds["verdict_code"], "REJECTED")

            (tmp / "repro_proc.py").write_text(
                "import subprocess\nsubprocess.Popen(['echo', 'hi'])\n",
                encoding="utf-8",
                newline="\n",
            )
            proc_res = run_reexecution_witness(
                tmp,
                {"script": "repro_proc.py", "target_metric_key": "statistic", "published_target": 1.0},
            )
            self.assertFalse(proc_res["ok"])
            self.assertIn("Subprocess spawning disabled", proc_res.get("error", ""))

            (tmp / "repro_env.py").write_text(
                "import json, os\n"
                "print(json.dumps({'home': os.environ.get('HOME', ''), 'declared_methods_run': {'statistic': 1.0}}))\n",
                encoding="utf-8",
                newline="\n",
            )
            env_res = run_reexecution_witness(
                tmp,
                {
                    "script": "repro_env.py",
                    "expected_mode": "clean_reproduction",
                    "target_metric_key": "statistic",
                    "published_target": 1.0,
                },
            )
            self.assertTrue(env_res["ok"])
            host_home = os.environ.get("HOME", "")
            if host_home:
                self.assertNotEqual(env_res["declared_methods_run"].get("home"), host_home)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_verify_audit_gate_c_rejects_suppression_prose_and_trusted_sandbox_checks(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="aca-test-gatec-"))
        try:
            bundle = tmp / "audits" / "clin-pmc999999"
            (bundle / "diagrams").mkdir(parents=True)
            (bundle / "diagrams" / "mechanism.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg"><rect width="10" height="10"/></svg>',
                encoding="utf-8",
                newline="\n",
            )
            (bundle / "report.md").write_text(
                "## Target Work & Canonical Source Anchors\n\n"
                "The observed mismatch was not counted as a finding under the brief's rule.\n",
                encoding="utf-8",
                newline="\n",
            )
            ok, errors = verify_audit._run_gate_c(tmp, "clin-pmc999999", bundle, skip_timestamp=True)
            self.assertFalse(ok)
            self.assertTrue(any("suppresses observed discrepancies" in e for e in errors), errors)

            # Trusted kernel sandbox check rejects unsafe path and invalid verdict
            _, g_errors = verify_audit._run_kernel_check(
                {
                    "id": "chk-bad-sandbox",
                    "check_type": "reexecution_sandbox",
                    "claimed_verdict": "ARBITRARY_CUSTOM_VERDICT",
                    "params": {"script": "../escape.py", "datasets": []},
                },
                bundle_dir=bundle,
                cache_dir=tmp / "cache",
                sources={},
                trusted_kernel_only=True,
            )
            self.assertTrue(any("unsafe reexecution_sandbox script path" in e for e in g_errors), g_errors)
            self.assertTrue(any("invalid claimed_verdict" in e for e in g_errors), g_errors)

            # Trusted kernel sandbox check rejects syntax errors in repro.py
            (bundle / "bad_repro.py").write_text("def broken(:\n", encoding="utf-8", newline="\n")
            _, g_errors2 = verify_audit._run_kernel_check(
                {
                    "id": "chk-bad-syntax",
                    "check_type": "reexecution_sandbox",
                    "claimed_verdict": "REPRODUCED_CLEAN",
                    "params": {"script": "bad_repro.py", "datasets": []},
                },
                bundle_dir=bundle,
                cache_dir=tmp / "cache",
                sources={},
                trusted_kernel_only=True,
            )
            self.assertTrue(any("invalid Python syntax" in e for e in g_errors2), g_errors2)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_title_html_strip_and_entity_normalization(self) -> None:
        self.assertEqual(
            desk._plain_title("Behavioral moderators of <i>In-utero</i> &amp; stress"),
            "Behavioral moderators of In-utero & stress",
        )
        self.assertEqual(
            desk._normalize_inst_list(["Sinop University", {"name": "Harvard", "ror": "03vek6s52"}]),
            [{"name": "Sinop University", "ror": None}, {"name": "Harvard", "ror": "03vek6s52"}],
        )
        self.assertEqual(
            desk._normalize_author_list(["Jane Doe", {"name": "John Doe", "institutions": ["MIT"]}]),
            [
                {"name": "Jane Doe", "orcid": None, "institutions": []},
                {"name": "John Doe", "institutions": [{"name": "MIT", "ror": None}]},
            ],
        )


if __name__ == "__main__":
    unittest.main()
