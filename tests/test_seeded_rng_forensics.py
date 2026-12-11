"""Tests for seeded_rng_forensics deterministic kernel, shortlist precheck, and Gate A/B integration."""

from __future__ import annotations

import json
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from forensics.seeded_rng_forensics import (  # noqa: E402
    extract_jats_numeric_sequences,
    fix_mojibake_math,
    generate_stream,
    scan_jats_and_supplements_for_seeded_rng,
    scan_sequences_for_seeded_rng,
    scan_vector_axes_with_jitter_pivot,
    verify_seeded_rng_forensics,
)
from forensics.source_anchor import sha256_bytes  # noqa: E402
from verify_audit import _run_gate_a, _run_gate_b  # noqa: E402


class SeededRngForensicsTests(unittest.TestCase):
    def test_affine_verification_across_generators(self) -> None:
        generators = [
            ("numpy_legacy:normal", 42, 120, 10.0, 2.5, 3),
            ("numpy_legacy:uniform", 7, 45, 100.0, 50.0, 3),
            ("numpy_pcg64:normal", 123, 80, -5.0, 1.8, 3),
            ("numpy_mt19937:uniform", 99, 60, 0.0, 10.0, 3),
            ("python_random:gauss", 1337, 25, 25.0, 4.0, 3),
            ("stata_mt64:uniform", 123456789, 30, 1.0, 9.0, 4),
            ("stata_mt64:invnormal", 2024, 15, 50.0, 12.0, 3),
            ("stata_kiss32:uniform", 314, 18, 2.0, 8.0, 4),
        ]
        for gen, seed, off, a, b, dec in generators:
            with self.subTest(generator=gen):
                raw = generate_stream(gen, seed, off + 24)[off : off + 24]
                tokens = [f"{a + b * float(v):.{dec}f}" for v in raw]
                res = verify_seeded_rng_forensics(
                    mode="affine",
                    generator=gen,
                    seed=seed,
                    offset=off,
                    values=tokens,
                    simulation_or_jitter_disclosed=False,
                )
                self.assertEqual(res["verdict_code"], "SEEDED_RNG_DATA_GENERATION")
                self.assertTrue(res["matched"])
                self.assertGreaterEqual(res["excess_bits"], 10.0)
                self.assertLessEqual(res["max_ulp_error"], 1.05)
                self.assertIn("y =", res["replay_call"])

                # Verify replay_call reproduces within tolerance for stdlib/NumPy generators
                if gen.startswith(("numpy_", "python_random:")):
                    ns = {"np": np, "random": random}
                    exec(res["replay_call"], ns)
                    replayed = np.asarray(ns["y"], dtype=np.float64)
                    obs = np.array([float(t) for t in tokens], dtype=np.float64)
                    self.assertLessEqual(float(np.max(np.abs(obs - replayed))), 0.55 * (10.0 ** (-dec)))

    def test_negative_controls_return_clean(self) -> None:
        # Unsearched wrong seed / wrong generator
        rng = np.random.default_rng(7777777)
        obs = [f"{10.0 + 2.0 * float(v):.3f}" for v in rng.standard_normal(24)]
        res = verify_seeded_rng_forensics(
            mode="affine",
            generator="numpy_legacy:normal",
            seed=42,
            offset=0,
            values=obs,
        )
        self.assertEqual(res["verdict_code"], "REPRODUCED_CLEAN")
        self.assertFalse(res["matched"])

        # Smooth deterministic curve
        smooth = [f"{1.25 * i + 3.0:.2f}" for i in range(20)]
        res_scan = verify_seeded_rng_forensics(mode="scan_and_verify", values=smooth)
        self.assertEqual(res_scan["verdict_code"], "REPRODUCED_CLEAN")
        self.assertFalse(res_scan["matched"])

    def test_disclosed_simulation_and_jitter_guard(self) -> None:
        raw = generate_stream("numpy_legacy:normal", 42, 40)[10:34]
        tokens = [f"{5.0 + 1.5 * float(v):.3f}" for v in raw]

        res_sim = verify_seeded_rng_forensics(
            mode="affine",
            generator="numpy_legacy:normal",
            seed=42,
            offset=10,
            values=tokens,
            simulation_or_jitter_disclosed=True,
        )
        self.assertEqual(res_sim["verdict_code"], "REPRODUCED_CLEAN")
        self.assertTrue(res_sim["matched"])
        self.assertTrue(res_sim["benign_disclosure"])

        res_jit = verify_seeded_rng_forensics(
            mode="affine",
            generator="numpy_legacy:normal",
            seed=42,
            offset=10,
            values=tokens,
            is_jitter_axis=True,
        )
        self.assertEqual(res_jit["verdict_code"], "REPRODUCED_CLEAN")
        self.assertTrue(res_jit["benign_disclosure"])

    def test_cubic_trend_plus_noise_detection_and_verification(self) -> None:
        n = 30
        x = np.linspace(-2.0, 2.0, n)
        z = generate_stream("numpy_legacy:normal", 100, 100)[40 : 40 + n]
        y_vals = 0.25 * (x**3) - 0.5 * (x**2) + 2.0 * x + 3.0 + 0.4 * z
        tokens = [f"{float(v):.4f}" for v in y_vals]

        res = verify_seeded_rng_forensics(
            mode="trend",
            generator="numpy_legacy:normal",
            seed=100,
            offset=40,
            values=tokens,
            covariate=x.tolist(),
        )
        self.assertEqual(res["verdict_code"], "SEEDED_RNG_DATA_GENERATION")
        self.assertEqual(res["trend_degree"], 3)
        self.assertLessEqual(res["max_ulp_error"], 1.05)
        self.assertGreaterEqual(res["excess_bits"], 20.0)

        # Unspecified seed/generator scan via scan_and_verify
        res_scan = verify_seeded_rng_forensics(
            mode="scan_and_verify",
            values=tokens,
            covariate=x.tolist(),
        )
        self.assertEqual(res_scan["verdict_code"], "SEEDED_RNG_DATA_GENERATION")
        self.assertEqual(res_scan["seed"], 100)
        self.assertEqual(res_scan["offset"], 40)

    def test_shortlist_fingerprint_and_coarse_correlation_scan(self) -> None:
        # High-precision sequence recovered via 4-point fingerprint lookup
        z_hi = generate_stream("numpy_pcg64:normal", 42, 800)[706:730]
        tokens_hi = [f"{12.0 + 3.5 * float(v):.3f}" for v in z_hi]

        # Coarse 1-decimal sequence recovered via vectorized sliding correlation fallback
        z_coarse = generate_stream("python_random:gauss", 123, 500)[215:245]
        tokens_coarse = [f"{20.0 + 4.0 * float(v):.1f}" for v in z_coarse]

        hits = scan_sequences_for_seeded_rng(
            [
                {"label": "hi_col", "values": tokens_hi},
                {"label": "coarse_col", "values": tokens_coarse},
            ],
            margin_bits=12.0,
        )
        by_label = {h["sequence_label"]: h for h in hits}
        self.assertIn("hi_col", by_label)
        self.assertEqual(by_label["hi_col"]["generator"], "numpy_pcg64:normal")
        self.assertEqual(by_label["hi_col"]["seed"], 42)
        self.assertEqual(by_label["hi_col"]["offset"], 706)

        self.assertIn("coarse_col", by_label)
        self.assertEqual(by_label["coarse_col"]["generator"], "python_random:gauss")
        self.assertEqual(by_label["coarse_col"]["seed"], 123)
        self.assertEqual(by_label["coarse_col"]["offset"], 215)

    def test_jitter_seed_pivot_catches_deep_offset_data_axis(self) -> None:
        # Non-shortlist seed=42 at deep offset=3050 (> SHORTLIST_STREAM_LENGTH=2048), or custom seed=7777
        rng = np.random.RandomState(7777)
        jitter_draws = rng.random_sample(30)
        # Consume 2500 values then take 28 normal draws for the data y-axis
        _ = rng.standard_normal(2500)
        data_draws = np.random.RandomState(7777).standard_normal(3100)[3000:3028]

        panel_axes = [
            {
                "label": "fig2_x_jitter",
                "is_jitter_axis": True,
                "known_generator": "numpy_legacy:uniform",
                "known_seed": 7777,
                "values": [f"{1.0 + 0.2 * float(v):.4f}" for v in jitter_draws],
            },
            {
                "label": "fig2_y_data",
                "is_jitter_axis": False,
                "values": [f"{50.0 + 8.0 * float(v):.3f}" for v in data_draws],
            },
        ]
        res = scan_vector_axes_with_jitter_pivot(panel_axes, pivot_search_length=4096)
        self.assertTrue(res["jitter_hits_tier3"])
        self.assertEqual(len(res["data_hits"]), 1)
        hit = res["data_hits"][0]
        self.assertEqual(hit["generator"], "numpy_legacy:normal")
        self.assertEqual(hit["seed"], 7777)
        self.assertEqual(hit["offset"], 3000)
        self.assertTrue(hit["pivoted_from_jitter"])
        self.assertEqual(hit["verdict_code"], "SEEDED_RNG_DATA_GENERATION")

    def test_jats_dual_value_and_mojibake_extraction_and_scan(self) -> None:
        self.assertEqual(fix_mojibake_math("âˆ'1.25 Â± 0.30"), "-1.25 ± 0.30")

        z_mean = generate_stream("numpy_legacy:normal", 42, 400)[150:166]
        z_sd = generate_stream("numpy_legacy:uniform", 42, 400)[80:96]

        rows_xml = []
        for i in range(16):
            mean_val = 2.0 * float(z_mean[i]) - 1.5
            sd_val = 1.0 + 0.5 * float(z_sd[i])
            mean_str = f"{mean_val:.3f}".replace("-", "âˆ'")
            sd_str = f"{sd_val:.3f}"
            p_cell = "&lt;0.001" if i % 2 == 0 else "0.014"
            rows_xml.append(
                f"<tr><td>Group {i+1}</td><td>{mean_str} Â± {sd_str}</td><td>{p_cell}</td></tr>"
            )
        xml_doc = (
            "<article><body><p>Observed biomarker Cohort A outcomes.</p>"
            "<table-wrap><label>Table 1</label><caption>Summary values</caption>"
            "<table><thead><tr><th>Arm</th><th>Mean +/- SD</th><th>P</th></tr></thead>"
            f"<tbody>{''.join(rows_xml)}</tbody></table></table-wrap></body></article>"
        ).encode("utf-8")

        extracted = extract_jats_numeric_sequences(xml_doc)
        self.assertFalse(extracted["simulation_context_detected"])
        labels = {s["label"]: s for s in extracted["sequences"]}
        self.assertIn("Table 1.sub1.col2.primary", labels)
        self.assertIn("Table 1.sub1.col2.secondary", labels)
        self.assertNotIn("Table 1.sub1.col3.primary", labels)  # >= half were <0.001 censored

        leads = scan_jats_and_supplements_for_seeded_rng(xml_doc)
        self.assertEqual(leads["total_flagged"], 2)
        hit_labels = {h["sequence_label"]: h for h in leads["hits"]}
        self.assertEqual(hit_labels["Table 1.sub1.col2.primary"]["seed"], 42)
        self.assertEqual(hit_labels["Table 1.sub1.col2.primary"]["offset"], 150)
        self.assertEqual(hit_labels["Table 1.sub1.col2.secondary"]["seed"], 42)
        self.assertEqual(hit_labels["Table 1.sub1.col2.secondary"]["offset"], 80)

    def test_desk_schema_cli_lists_seeded_rng_forensics(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "desk.py"), "schema", "seeded_rng_forensics"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            timeout=30,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr or proc.stdout)
        self.assertIn("SEEDED_RNG_DATA_GENERATION", proc.stdout)
        self.assertIn("non_simulation_and_non_jitter_verified", proc.stdout)

    def test_gate_ab_verification_and_missing_falsification_rejection(self) -> None:
        raw_vals = generate_stream("numpy_legacy:normal", 42, 120)[50:70]
        tokens = [f"{10.0 + 2.0 * float(v):.3f}" for v in raw_vals]
        quote_str = "Table 1 values: " + ", ".join(tokens)

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "catalog").mkdir()
            (root / "catalog" / "taxonomy.json").write_text(
                (ROOT / "catalog" / "taxonomy.json").read_text(encoding="utf-8"),
                encoding="utf-8",
            )

            wid = "clin-pmc8880001"
            bdir = root / "audits" / wid
            cdir = root / ".desk" / "cache" / wid
            (bdir / "diagrams").mkdir(parents=True)
            cdir.mkdir(parents=True)

            xml_bytes = f"<article><body><p>{quote_str}</p></body></article>".encode("utf-8")
            (cdir / "PMC8880001_fullText.xml").write_bytes(xml_bytes)
            snap = {
                "schema": "academic-audit-snapshot.v1",
                "work_id": wid,
                "stratum": "stratified_random",
                "retrieved_at_utc": "2026-12-10T00:00:00Z",
                "sources": [
                    {
                        "id": "main_xml",
                        "kind": "jats_xml",
                        "pmcid": "PMC8880001",
                        "url": "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8880001/fullTextXML",
                        "sha256": sha256_bytes(xml_bytes),
                    }
                ],
            }
            (bdir / "source_snapshot.json").write_text(json.dumps(snap, indent=2) + "\n", encoding="utf-8", newline="\n")
            (bdir / "diagrams" / "mechanism.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" width="120" height="40"><rect width="120" height="40" fill="#fff"/></svg>\n',
                encoding="utf-8",
                newline="\n",
            )
            prose = " ".join(["verification"] * 440)
            report = "\n".join(
                [
                    "# Audit",
                    "![Mechanism](diagrams/mechanism.svg)",
                    "## Target Work & Canonical Source Anchors",
                    prose,
                    "## Audited Claims & Verbatim Quotes",
                    f"`{quote_str}`",
                    "## Deterministic Forensic Verification",
                    "Verified exact numpy_legacy:normal seed 42 offset 50.",
                    "## Counterfactual Mechanism & Sensitivity Analysis",
                    "Observed column matches affine-scaled draws from a fixed seed.",
                    "## Falsification Checks & Alternative Explanations",
                    "Confirmed no simulation or jitter disclosure appears in prose.",
                    "## Limitations & Scope of Verdict",
                    "Scope covers the published JATS table column only.",
                    "",
                ]
            )
            (bdir / "report.md").write_text(report, encoding="utf-8", newline="\n")

            proof_obj = {
                "work_id": wid,
                "track": "clinical-trials",
                "overall_verdict": "FINDING_CONFIRMED",
                "plain_summary": "The twenty reported Table 1 measurements match draws 50 through 69 of NumPy legacy RandomState seed 42 under an affine transformation without simulation disclosure.",
                "work_meta": {
                    "id": wid,
                    "title": "Synthetic Trial Table Example",
                    "doi": "10.1000/rngdemo",
                    "pmcid": "PMC8880001",
                },
                "checks": [
                    {
                        "id": "chk_rng",
                        "check_type": "seeded_rng_forensics",
                        "claimed_verdict": "SEEDED_RNG_DATA_GENERATION",
                        "source_locator": {
                            "source_id": "main_xml",
                            "source_kind": "jats_xml",
                            "verbatim_quote": quote_str,
                        },
                        "params": {
                            "mode": "affine",
                            "generator": "numpy_legacy:normal",
                            "seed": 42,
                            "offset": 50,
                            "values": tokens,
                            "simulation_or_jitter_disclosed": False,
                        },
                        "falsification_checks": {
                            "non_simulation_and_non_jitter_verified": "Confirmed Methods and Table 1 describe empirical participant measurements with no simulation or jitter mention.",
                            "rounding_and_search_margin_verified": "Three-decimal half-step tolerance satisfied across all 20 entries with 180+ excess bits.",
                            "verbatim_source_table_or_file_anchor": quote_str,
                        },
                        "counterfactual_summary": "Empirical noise would not stay within 0.0005 of affine-scaled seed-42 normal draws across 20 consecutive entries.",
                    }
                ],
            }
            (bdir / "proof.json").write_text(json.dumps(proof_obj, indent=2) + "\n", encoding="utf-8", newline="\n")

            ok_a, errs_a, _ = _run_gate_a(root, wid, bdir, cdir, live_fetch=False)
            self.assertTrue(ok_a, f"Gate A failed: {errs_a}")
            ok_b, errs_b = _run_gate_b(root, bdir)
            self.assertTrue(ok_b, f"Gate B failed: {errs_b}")

            # Verify Gate B rejects missing required_falsification_fields
            bad_proof = json.loads(json.dumps(proof_obj))
            del bad_proof["checks"][0]["falsification_checks"]["non_simulation_and_non_jitter_verified"]
            (bdir / "proof.json").write_text(json.dumps(bad_proof, indent=2) + "\n", encoding="utf-8", newline="\n")
            ok_b_bad, errs_b_bad = _run_gate_b(root, bdir)
            self.assertFalse(ok_b_bad)
            self.assertTrue(any("non_simulation_and_non_jitter_verified" in e for e in errs_b_bad))


if __name__ == "__main__":
    unittest.main()
