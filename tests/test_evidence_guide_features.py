#!/usr/bin/env python3
"""Offline unit tests for scope metadata, citation integrity, preprint drift, external registry interop, requests, and API exports."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.citation_integrity import (  # noqa: E402
    classify_citation_reliance,
    query_external_check_registries,
    screen_reference_retractions,
    verify_citation_claim_integrity,
)
from forensics.source_anchor import sha256_bytes  # noqa: E402
from forensics.version_diff import (  # noqa: E402
    resolve_work_versions,
    verify_preprint_publication_drift,
)
from priority_scorer import score_catalog_works  # noqa: E402
from render_audit import render_audit  # noqa: E402
from render_site import render_site  # noqa: E402
from scope_metadata import (  # noqa: E402
    get_verifier_git_commit,
    infer_examination_scope,
    validate_examination_scope,
)
from syndicate_checks import build_evidence_guide_records  # noqa: E402
from sync_requests import merge_request_records, sync_requests  # noqa: E402
from verify_audit import verify_audit  # noqa: E402


def _make_report_md(work_id: str) -> str:
    prose = " ".join(["factual"] * 95)
    sections = [
        f"# Audit {work_id}",
        "## Target Work & Canonical Source Anchors\n" + prose,
        "## Audited Claims & Verbatim Quotes\n" + prose,
        "## Deterministic Forensic Verification\n" + prose + "\n\n![Diagram](diagrams/mechanism.svg)",
        "## Counterfactual Mechanism & Sensitivity Analysis\n" + prose,
        "## Falsification Checks & Alternative Explanations\n" + prose,
        "## Limitations & Scope of Verdict\n" + prose,
    ]
    return "\n\n".join(sections) + "\n"


def _write_minimal_bundle(
    tmp_root: Path,
    work_id: str,
    sources_spec: list[dict],
    source_files: dict[str, bytes],
    checks: list[dict],
    overall_verdict: str,
    proof_extra: dict | None = None,
    manifest_extra: dict | None = None,
) -> Path:
    (tmp_root / "catalog").mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "catalog" / "taxonomy.json", tmp_root / "catalog" / "taxonomy.json")
    bdir = tmp_root / "audits" / work_id
    cdir = tmp_root / ".desk" / "cache" / work_id
    (bdir / "diagrams").mkdir(parents=True, exist_ok=True)
    cdir.mkdir(parents=True, exist_ok=True)

    for fname, raw in source_files.items():
        (cdir / fname).write_bytes(raw)

    snap = {
        "schema": "academic-audit-snapshot.v1",
        "work_id": work_id,
        "stratum": "stratified_random",
        "sources": sources_spec,
    }
    (bdir / "source_snapshot.json").write_text(json.dumps(snap, indent=2) + "\n", encoding="utf-8", newline="\n")

    proof = {
        "schema": "academic-audit-proof.v1",
        "work_id": work_id,
        "track": "clinical-trials",
        "overall_verdict": overall_verdict,
        "plain_summary": "This audit checks canonical public text and metadata against deterministic forensic rules for this study.",
        "work_meta": {
            "title": "Sample Study for Verification",
            "doi": "10.1000/sample.target",
            "pmcid": "PMC9999001",
            "journal_name": "Journal of Testing",
            "pub_year": 2024,
            "version_links": {
                "current_version_stage": "published",
                "has_newer_published_version": False,
                "published_doi": "10.1000/sample.target",
                "preprint_doi": "10.1101/2023.01.01.522000",
                "linked_versions": [
                    {
                        "relation": "has_preprint",
                        "scheme": "doi",
                        "value": "10.1101/2023.01.01.522000",
                        "venue": "bioRxiv / medRxiv",
                        "url": "https://doi.org/10.1101/2023.01.01.522000",
                    }
                ],
            },
        },
        "checks": checks,
    }
    if proof_extra:
        proof.update(proof_extra)
    (bdir / "proof.json").write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8", newline="\n")
    (bdir / "report.md").write_text(_make_report_md(work_id), encoding="utf-8", newline="\n")
    (bdir / "diagrams" / "mechanism.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="120" height="40"><rect width="120" height="40" fill="#eee"/></svg>\n',
        encoding="utf-8",
        newline="\n",
    )

    from timestamp_proof import compute_bundle_payload_sha256

    payload_sha, entries = compute_bundle_payload_sha256(bdir)
    files_map = {rel: {"sha256": sha, "bytes": (bdir / rel).stat().st_size} for rel, sha in entries.items()}
    mf = {
        "schema": "academic-audit-manifest.v1",
        "work_id": work_id,
        "track": "clinical-trials",
        "overall_verdict": overall_verdict,
        "verdict_codes": sorted({str(c.get("claimed_verdict") or "") for c in checks}),
        "plain_summary": proof["plain_summary"],
        "published_at_utc": "2026-12-10T16:00:00Z",
        "payload_sha256": payload_sha,
        "work_meta": proof["work_meta"],
        "files": files_map,
    }
    if manifest_extra:
        mf.update(manifest_extra)
    (bdir / "manifest.json").write_text(json.dumps(mf, indent=2) + "\n", encoding="utf-8", newline="\n")
    render_audit(tmp_root, work_id)
    return bdir


class TestEvidenceGuideCapabilities(unittest.TestCase):
    def test_scope_metadata_inference_anti_inflation_and_render(self) -> None:
        proof = {
            "checks": [
                {"id": "c1", "check_type": "nhst", "claimed_verdict": "REPRODUCED_CLEAN"},
                {"id": "c2", "check_type": "funding_coi", "claimed_verdict": "REPRODUCED_CLEAN"},
            ]
        }
        snapshot = {"sources": [{"id": "s1", "kind": "jats_xml"}]}
        scope = infer_examination_scope(proof, snapshot)
        self.assertIn("jats_xml", scope["examined_layers"])
        self.assertIn("statistical_tables", scope["examined_layers"])
        self.assertIn("funding_and_coi", scope["examined_layers"])
        self.assertIn("raw_dataset_reexecution", scope["unexamined_layers"])
        self.assertEqual(validate_examination_scope(scope, proof, snapshot), [])

        inflated = {
            "examined_layers": ["jats_xml", "statistical_tables", "raw_dataset_reexecution"],
            "unexamined_layers": ["figures_and_plots"],
        }
        errs = validate_examination_scope(inflated, proof, snapshot)
        self.assertTrue(any("not backed by bundle sources or checks" in e for e in errs))

        sha = get_verifier_git_commit(ROOT)
        if sha:
            self.assertEqual(len(sha), 40)

    def test_citation_claim_integrity_modes_and_screening(self) -> None:
        self.assertEqual(
            classify_citation_reliance("Prior randomized trials demonstrated significant benefit (p < 0.01) [4]."),
            "substantive_support",
        )
        self.assertEqual(
            classify_citation_reliance("That paper was later retracted due to data fabrication [4]."),
            "retraction_or_critique_discussion",
        )

        # Significance reversal contradiction
        canon_null = {
            "doi": "10.1000/cited.null",
            "abstract_text": "In 120 adults, there was no statistically significant difference between intervention and placebo (p = 0.44).",
        }
        res_sig = verify_citation_claim_integrity(
            mode="claim_contradiction",
            target_citation_quote="Smith et al. demonstrated a statistically significant benefit of therapy (p < 0.01).",
            cited_doi="10.1000/cited.null",
            canonical_cited_obj=canon_null,
            cited_verbatim_quote="there was no statistically significant difference between intervention and placebo (p = 0.44)",
            contradiction_kind="significance_reversal",
        )
        self.assertEqual(res_sig["verdict_code"], "CITATION_CLAIM_CONTRADICTION")

        # Clean control when target accurately reports null result
        res_clean = verify_citation_claim_integrity(
            mode="claim_contradiction",
            target_citation_quote="Smith et al. found no significant difference between intervention and placebo.",
            cited_doi="10.1000/cited.null",
            canonical_cited_obj=canon_null,
            cited_verbatim_quote="there was no statistically significant difference between intervention and placebo (p = 0.44)",
            contradiction_kind="significance_reversal",
        )
        self.assertEqual(res_clean["verdict_code"], "REPRODUCED_CLEAN")

        # Sample size inflation contradiction
        res_n = verify_citation_claim_integrity(
            mode="claim_contradiction",
            target_citation_quote="A cohort of 450 participants confirmed the marker.",
            cited_doi="10.1000/cited.null",
            canonical_cited_obj=canon_null,
            cited_verbatim_quote="In 120 adults, there was no statistically significant difference",
            contradiction_kind="sample_size_inflation",
            target_claimed_n=450,
            cited_actual_n=120,
        )
        self.assertEqual(res_n["verdict_code"], "CITATION_CLAIM_CONTRADICTION")

        # Human clinical misattribution of mouse study
        canon_mouse = {
            "doi": "10.1000/cited.mouse",
            "abstract_text": "We tested compound X in 36 male C57BL/6 mice and cultured murine hepatocytes in vitro.",
        }
        res_hum = verify_citation_claim_integrity(
            mode="claim_contradiction",
            target_citation_quote="A prior clinical trial in patients established safety of compound X.",
            cited_doi="10.1000/cited.mouse",
            canonical_cited_obj=canon_mouse,
            cited_verbatim_quote="tested compound X in 36 male C57BL/6 mice and cultured murine hepatocytes",
            contradiction_kind="human_clinical_misattribution",
        )
        self.assertEqual(res_hum["verdict_code"], "CITATION_CLAIM_CONTRADICTION")

        # Substantive reliance on retracted paper vs discussing retraction
        canon_ret = {"doi": "10.1000/ret.2019", "is_retracted": True}
        res_ret_flag = verify_citation_claim_integrity(
            mode="retracted_source_substantive_reliance",
            target_citation_quote="Previous clinical studies confirmed strong efficacy (p < 0.01) [7].",
            cited_doi="10.1000/ret.2019",
            canonical_cited_obj=canon_ret,
            target_pub_year=2024,
            retraction_notice_year=2021,
        )
        self.assertEqual(res_ret_flag["verdict_code"], "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY")

        res_ret_disc = verify_citation_claim_integrity(
            mode="retracted_source_substantive_reliance",
            target_citation_quote="This work was retracted in 2021 after review [7].",
            cited_doi="10.1000/ret.2019",
            canonical_cited_obj=canon_ret,
            target_pub_year=2024,
            retraction_notice_year=2021,
        )
        self.assertEqual(res_ret_disc["verdict_code"], "REPRODUCED_CLEAN")

        # Mocked OpenAlex batch reference retraction scanner + JATS context extraction
        jats_xml = b"""<article><body><p>Earlier work demonstrated strong efficacy <xref ref-type="bibr" rid="B1">[1]</xref>.</p></body>
        <back><ref-list><ref id="B1"><pub-id pub-id-type="doi">10.1000/ret.2019</pub-id></ref></ref-list></back></article>"""
        mock_oa = {
            "results": [
                {
                    "id": "https://openalex.org/W111",
                    "doi": "https://doi.org/10.1000/ret.2019",
                    "title": "Retracted Study",
                    "publication_year": 2019,
                    "is_retracted": True,
                }
            ]
        }
        with mock.patch("forensics.citation_integrity._http_get_json", return_value=mock_oa):
            screen = screen_reference_retractions(["10.1000/ret.2019"], jats_xml_bytes=jats_xml)
        self.assertEqual(screen["references_checked"], 1)
        self.assertEqual(len(screen["retracted_references"]), 1)
        self.assertEqual(screen["retracted_references"][0]["substantive_support_count"], 1)

    def test_version_linking_and_preprint_drift_kernel_and_gate_a(self) -> None:
        cr_preprint = {
            "type": "posted-content",
            "relation": {
                "is-preprint-of": [{"id-type": "doi", "id": "10.1038/s41591-024-00001-x"}],
            },
        }
        vlinks = resolve_work_versions(
            doi="10.1101/2023.02.10.528000",
            crossref_msg=cr_preprint,
            openalex_obj={"type": "preprint", "locations": []},
            allow_network=False,
        )
        self.assertEqual(vlinks["current_version_stage"], "preprint")
        self.assertTrue(vlinks["has_newer_published_version"])
        self.assertEqual(vlinks["published_doi"], "10.1038/s41591-024-00001-x")

        # Drift detected (significance flip + sample size shift)
        drift = verify_preprint_publication_drift(
            preprint_claims={"primary_outcomes": ["All-cause 30-day mortality"], "sample_n": 240, "focal_p": 0.14},
            published_claims={"primary_outcomes": ["Self-reported fatigue scale"], "sample_n": 160, "focal_p": 0.028, "discloses_version_change": False},
            preprint_quote="In 240 randomized participants, primary mortality did not differ (p = 0.14).",
            published_quote="In 160 analyzed participants, fatigue improved significantly (p = 0.028).",
            published_full_text="In 160 analyzed participants, fatigue improved significantly (p = 0.028).",
        )
        self.assertEqual(drift["verdict_code"], "UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT")
        self.assertEqual(len(drift["divergences"]), 3)

        # Disclosed revision -> REPRODUCED_CLEAN
        drift_disclosed = verify_preprint_publication_drift(
            preprint_claims={"sample_n": 240, "focal_p": 0.14},
            published_claims={"sample_n": 160, "focal_p": 0.028},
            preprint_quote="In 240 randomized participants (p = 0.14).",
            published_quote="In 160 analyzed participants (p = 0.028).",
            published_full_text="These results were updated from the bioRxiv preprint after removing ineligible sites.",
        )
        self.assertEqual(drift_disclosed["verdict_code"], "REPRODUCED_CLEAN")

        # End-to-end Gate A/B/C verification of version_diff + citation_claim_integrity + scope validation
        with tempfile.TemporaryDirectory(prefix="aca-eg-gate-") as td:
            tmp_root = Path(td)
            pub_xml = (
                b"<article><body>"
                b"<p>In 160 analyzed participants, fatigue improved significantly (p = 0.028).</p>"
                b"<p>Prior work by Smith et al. demonstrated a statistically significant benefit (p &lt; 0.01).</p>"
                b"</body></article>"
            )
            pre_txt = b"In 240 randomized participants, primary 30-day mortality did not differ (p = 0.14)."
            cited_json = json.dumps(
                {
                    "schema": "openalex-immutable.v1",
                    "doi": "https://doi.org/10.1000/cited.null",
                    "abstract_text": "In 120 adults, there was no statistically significant difference between arms (p = 0.44).",
                }
            ).encode("utf-8")
            sources_spec = [
                {"id": "pub_xml", "kind": "inline_fixture_xml", "local_file": "pub.xml", "sha256": sha256_bytes(pub_xml)},
                {"id": "pre_txt", "kind": "inline_fixture_xml", "local_file": "pre.txt", "sha256": sha256_bytes(pre_txt)},
                {"id": "cited_oa", "kind": "inline_fixture_xml", "local_file": "cited.json", "sha256": sha256_bytes(cited_json)},
            ]
            checks = [
                {
                    "id": "vdiff_1",
                    "check_type": "version_diff",
                    "claimed_verdict": "UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT",
                    "source_locator": {
                        "source_id": "pub_xml",
                        "source_kind": "jats_xml",
                        "xpath": ".//body//p[1]",
                        "verbatim_quote": "In 160 analyzed participants, fatigue improved significantly (p = 0.028).",
                    },
                    "params": {
                        "preprint_source_id": "pre_txt",
                        "published_source_id": "pub_xml",
                        "preprint_locator": {
                            "source_kind": "authorized_text",
                            "verbatim_quote": "In 240 randomized participants, primary 30-day mortality did not differ (p = 0.14).",
                        },
                        "preprint_claims": {"sample_n": 240, "focal_p": 0.14},
                        "published_claims": {"sample_n": 160, "focal_p": 0.028, "discloses_version_change": False},
                    },
                    "falsification_checks": {
                        "same_study_cohort_verified": True,
                        "version_amendment_disclosure_searched": True,
                        "preprint_quote": "In 240 randomized participants (p = 0.14).",
                        "published_methods_quote": "In 160 analyzed participants (p = 0.028).",
                    },
                },
                {
                    "id": "cite_1",
                    "check_type": "citation_claim_integrity",
                    "claimed_verdict": "CITATION_CLAIM_CONTRADICTION",
                    "source_locator": {
                        "source_id": "pub_xml",
                        "source_kind": "jats_xml",
                        "xpath": ".//body//p[2]",
                        "verbatim_quote": "Prior work by Smith et al. demonstrated a statistically significant benefit (p < 0.01).",
                    },
                    "params": {
                        "mode": "claim_contradiction",
                        "canonical_source_id": "cited_oa",
                        "cited_doi": "10.1000/cited.null",
                        "contradiction_kind": "significance_reversal",
                        "cited_verbatim_quote": "there was no statistically significant difference between arms (p = 0.44)",
                    },
                    "falsification_checks": {
                        "single_reference_attribution_verified": True,
                        "subgroup_or_secondary_outcome_checked": True,
                        "cited_work_quote": "no statistically significant difference between arms (p = 0.44)",
                    },
                },
            ]
            good_sha = "a" * 40
            _write_minimal_bundle(
                tmp_root,
                "clin-pmc9999001",
                sources_spec,
                {"pub.xml": pub_xml, "pre.txt": pre_txt, "cited.json": cited_json},
                checks,
                overall_verdict="FINDING_CONFIRMED",
                manifest_extra={"verifier_git_commit": good_sha},
            )
            ok, errs, _ = verify_audit(tmp_root, "clin-pmc9999001", live_fetch=False, skip_timestamp=True)
            self.assertTrue(ok, f"Expected bundle to pass, got errors: {errs}")
            rendered_html = (tmp_root / "docs" / "audits" / "clin-pmc9999001" / "index.html").read_text(encoding="utf-8")
            self.assertIn('class="scope-strip"', rendered_html)
            self.assertIn("Examined:", rendered_html)
            self.assertNotIn("Not in scope:", rendered_html)
            self.assertIn('class="version-strip"', rendered_html)
            self.assertIn("Audit Map", rendered_html)
            self.assertIn(good_sha[:12], rendered_html)

            # Reject bad verifier_git_commit in manifest
            mf_path = tmp_root / "audits" / "clin-pmc9999001" / "manifest.json"
            mf = json.loads(mf_path.read_text(encoding="utf-8"))
            mf["verifier_git_commit"] = "not-a-sha"
            mf_path.write_text(json.dumps(mf, indent=2) + "\n", encoding="utf-8")
            ok_bad, errs_bad, _ = verify_audit(tmp_root, "clin-pmc9999001", live_fetch=False, skip_timestamp=True)
            self.assertFalse(ok_bad)
            self.assertTrue(any("verifier_git_commit" in e for e in errs_bad))

            # Build Evidence Guide 0.3-draft export and API indexes via render_site
            mf["verifier_git_commit"] = good_sha
            mf_path.write_text(json.dumps(mf, indent=2) + "\n", encoding="utf-8")
            (tmp_root / "catalog" / "works.json").write_text(
                json.dumps(
                    {
                        "works": [
                            {
                                "id": "psyc-pmc8888001",
                                "track": "psych-behavior",
                                "title": "Queued Replication Study",
                                "doi": "10.1000/queued.paper",
                                "pmcid": "PMC8888001",
                                "journal_name": "Journal of Psychology",
                                "pub_year": 2023,
                                "cited_by_count": 40,
                            }
                        ]
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            (tmp_root / "catalog" / "requests.json").write_text(
                json.dumps(
                    {
                        "schema": "academic-audit-requests.v1",
                        "requests": [
                            {
                                "key": "doi:10.1000/queued.paper",
                                "work_id": "psyc-pmc8888001",
                                "doi": "10.1000/queued.paper",
                                "count": 5,
                            }
                        ],
                    }
                )
                + "\n",
                encoding="utf-8",
            )

            eg = build_evidence_guide_records(tmp_root)
            self.assertEqual(eg["record_count"], 1)
            rec = eg["entries"][0]["record"]
            self.assertEqual(rec["schema_version"], "0.3-draft")
            self.assertEqual(rec["provenance"]["mode"], "automated")
            self.assertEqual(rec["result"]["outcome"], "flags_reported")
            self.assertEqual(rec["result"]["evidence"][0]["uri"], "https://academicaudit.site/audits/clin-pmc9999001/")
            self.assertEqual(rec["license"], "https://creativecommons.org/publicdomain/zero/1.0/")

            render_site(tmp_root)
            idx_data = json.loads((tmp_root / "docs" / "data" / "api_checks_index.json").read_text(encoding="utf-8"))
            self.assertIn("doi:10.1000/sample.target", idx_data["identifier_map"])
            self.assertIn("doi:10.1101/2023.01.01.522000", idx_data["identifier_map"])
            self.assertEqual(idx_data["identifier_map"]["doi:10.1101/2023.01.01.522000"][0]["match_relation"], "linked_version")
            self.assertIn("doi:10.1000/queued.paper", idx_data["queue_id_map"])

            chg_data = json.loads((tmp_root / "docs" / "data" / "api_changes.json").read_text(encoding="utf-8"))
            self.assertEqual(chg_data["head_sequence"], 1)
            self.assertEqual(chg_data["items"][0]["action"], "audit_published")

            home_html = (tmp_root / "docs" / "index.html").read_text(encoding="utf-8")
            self.assertIn('id="universal-lookup-form"', home_html)
            queue_html = (tmp_root / "docs" / "queue" / "index.html").read_text(encoding="utf-8")
            self.assertIn('value="requested"', queue_html)
            self.assertIn('id="community-requests-box"', queue_html)

    def test_external_registry_precheck_and_community_request_scoring(self) -> None:
        def fake_http(url: str, timeout: int = 6):
            if "identifier-checks" in url:
                return {
                    "items": [
                        {
                            "publication_id": "pub-1",
                            "fields": {
                                "source_assertion": {
                                    "source_name": "SaneCite",
                                    "source_uri": "https://sanecite.com/data",
                                    "assertion_kind": "source_reported_substantive_support_to_retracted_work",
                                }
                            },
                        }
                    ]
                }
            if "identifier-counts" in url:
                return {"results": [{"status": "ok", "approved_count": 1}, {"status": "ok", "approved_count": 2}]}
            if "api.crossref.org" in url:
                return {"message": {"updated-by": [{"type": "correction", "DOI": "10.1000/erratum.1"}], "relation": {}}}
            return {}

        with mock.patch("forensics.citation_integrity._http_get_json", side_effect=fake_http):
            ext = query_external_check_registries("10.1000/target.1", ref_dois=["10.1000/ref.1"])
        self.assertEqual(len(ext["evidence_guide_target_checks"]), 1)
        self.assertEqual(ext["evidence_guide_ref_flagged_count"], 1)
        self.assertEqual(len(ext["crossref_updates"]), 1)

        # Priority scorer demand boost + monotonic sync merge
        with tempfile.TemporaryDirectory(prefix="aca-req-score-") as td:
            tmp_root = Path(td)
            (tmp_root / "catalog").mkdir(parents=True, exist_ok=True)
            works = [
                {
                    "id": "psyc-pmc100",
                    "track": "psych-behavior",
                    "title": "Experimental Study A",
                    "doi": "10.1000/a",
                    "pmcid": "PMC100",
                    "journal_name": "PLOS ONE",
                    "pub_year": 2023,
                    "cited_by_count": 10,
                },
                {
                    "id": "psyc-pmc200",
                    "track": "psych-behavior",
                    "title": "Experimental Study B",
                    "doi": "10.1000/b",
                    "pmcid": "PMC200",
                    "journal_name": "PLOS ONE",
                    "pub_year": 2023,
                    "cited_by_count": 10,
                },
            ]
            baseline = score_catalog_works(tmp_root, works=works, audits=[], check_local_precheck=False)
            self.assertEqual(baseline[0]["demand_boost"], 0.0)
            self.assertEqual(baseline[0]["priority_score"], baseline[1]["priority_score"])

            incoming_file = tmp_root / "live.json"
            incoming_file.write_text(
                json.dumps({"items": [{"doi": "10.1000/b", "title": "Experimental Study B", "count": 4}]}),
                encoding="utf-8",
            )
            sync_requests(tmp_root, from_file=incoming_file)
            boosted = score_catalog_works(tmp_root, works=works, audits=[], check_local_precheck=False)
            self.assertEqual(boosted[0]["work_id"], "psyc-pmc200")
            self.assertGreater(boosted[0]["demand_boost"], 0.0)
            self.assertLessEqual(boosted[0]["demand_boost"], 3.5)
            self.assertIn("community_requested", boosted[0]["associations"]["association_tags"])

            # Monotonic merge never decreases existing counts
            merged = merge_request_records(
                [{"key": "doi:10.1000/b", "doi": "10.1000/b", "count": 4}],
                [{"key": "doi:10.1000/b", "doi": "10.1000/b", "count": 2}],
            )
            self.assertEqual(merged[0]["count"], 4)


if __name__ == "__main__":
    unittest.main()
