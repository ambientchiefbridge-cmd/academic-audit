#!/usr/bin/env python3
"""Offline unit tests for Wave-2 forensics: author-swap diff, blot splice/scale bars, log-ratio/subgroup/recruitment
arithmetic, LLM prompt residue & DOI-less phantom references, NIH/NSF grants & recycled IRB IDs,
review-timeline & editor citation stuffing, and high-stakes clinical/legal citation exposure."""
from __future__ import annotations

import json
import math
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from citation_exposure import _build_rollups_from_sets, classify_high_stakes_citing_work  # noqa: E402
from forensics.baseline_and_figures import verify_blot_splice_and_scale_bar  # noqa: E402
from forensics.editorial_and_cartel_forensics import verify_editorial_and_cartel_forensics  # noqa: E402
from forensics.grant_and_ethics_forensics import verify_grant_and_ethics_forensics  # noqa: E402
from forensics.llm_and_reference_forensics import verify_llm_and_reference_forensics  # noqa: E402
from forensics.source_anchor import ALLOWED_PUBLIC_BLOB_HOSTS, sha256_bytes  # noqa: E402
from forensics.table_ratio_and_subgroup import verify_table_ratio_and_subgroup  # noqa: E402
from forensics.version_diff import verify_preprint_author_swap  # noqa: E402
from verify_audit import _run_gate_a, _run_gate_b  # noqa: E402


def _make_textured_blot_strip(seed: int, h: int = 48, w: int = 160, offset_right: float = 0.0) -> np.ndarray:
    """Create a realistic 8-bit grayscale Western blot band strip with optional right-half step."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float64)
    # 5 synthetic Gaussian protein bands across lanes
    img = np.full((h, w), 215.0, dtype=np.float64) + rng.normal(0.0, 2.2, size=(h, w))
    for cx in (20.0, 50.0, 82.0, 112.0, 142.0):
        amp = float(rng.uniform(90.0, 150.0))
        cy = 24.0 + float(rng.uniform(-1.8, 1.8))
        band = amp * np.exp(-(((xx - cx) ** 2) / (2.0 * 6.5 ** 2) + ((yy - cy) ** 2) / (2.0 * 3.8 ** 2)))
        img -= band
    if offset_right != 0.0:
        img[:, w // 2 :] += offset_right
    return np.clip(img, 0, 255).astype(np.uint8)


class Wave2ForensicsTests(unittest.TestCase):
    def test_allowed_public_hosts_include_grant_and_court_hosts(self) -> None:
        self.assertIn("api.reporter.nih.gov", ALLOWED_PUBLIC_BLOB_HOSTS)
        self.assertIn("api.nsf.gov", ALLOWED_PUBLIC_BLOB_HOSTS)
        self.assertIn("www.courtlistener.com", ALLOWED_PUBLIC_BLOB_HOSTS)

    def test_preprint_author_swap(self) -> None:
        # Undisclosed swap of first & last authors + majority roster turnover -> flagged
        res_swap = verify_preprint_author_swap(
            preprint_authors=["Alice Garcia", "Bob Chen", "Carol Patel"],
            published_authors=["Xavier Morales", "Yuna Kim", "Bob Chen", "Zane Alverez"],
        )
        self.assertEqual(res_swap["verdict_code"], "UNDISCLOSED_PREPRINT_PUBLICATION_DRIFT")
        self.assertFalse(res_swap["feasible"])
        self.assertGreaterEqual(len(res_swap["divergences"]), 1)

        # Adding middle consortium authors while keeping all original authors -> clean
        res_expand = verify_preprint_author_swap(
            preprint_authors=["Alice Garcia", "Bob Chen", "Carol Patel"],
            published_authors=["Alice Garcia", "Dana Brooks", "Evan Lee", "Bob Chen", "Carol Patel"],
        )
        self.assertEqual(res_expand["verdict_code"], "REPRODUCED_CLEAN")
        self.assertTrue(res_expand["feasible"])

        # Explicit authorship update disclosure -> clean
        res_disclosed = verify_preprint_author_swap(
            preprint_authors=["Alice Garcia", "Bob Chen"],
            published_authors=["Xavier Morales", "Yuna Kim", "Zane Alverez"],
            published_full_text="Note: Authorship was updated after additional experimental validation.",
        )
        self.assertEqual(res_disclosed["verdict_code"], "REPRODUCED_CLEAN")

    def test_blot_loading_control_splice_and_scale_bar(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            strip_a = _make_textured_blot_strip(seed=11)
            strip_b_clone = 255 - np.fliplr(strip_a)  # flipped & contrast-inverted reuse
            strip_c_diff = _make_textured_blot_strip(seed=99)

            pa = tdir / "strip_a.png"
            pb = tdir / "strip_b.png"
            pc = tdir / "strip_c.png"
            Image.fromarray(strip_a, mode="L").save(pa)
            Image.fromarray(strip_b_clone.astype(np.uint8), mode="L").save(pb)
            Image.fromarray(strip_c_diff, mode="L").save(pc)

            res_reuse = verify_blot_splice_and_scale_bar(
                mode="loading_control_strip_reuse",
                img_a_path=pa,
                img_b_path=pb,
                uncredited_or_distinct_conditions=True,
            )
            self.assertEqual(res_reuse["verdict_code"], "BLOT_SPLICE_OR_SCALE_CONTRADICTION")
            self.assertTrue(res_reuse["inverted"])
            self.assertEqual(res_reuse["transform"], "fliph")

            res_distinct = verify_blot_splice_and_scale_bar(
                mode="loading_control_strip_reuse",
                img_a_path=pa,
                img_b_path=pc,
                uncredited_or_distinct_conditions=True,
            )
            self.assertEqual(res_distinct["verdict_code"], "REPRODUCED_CLEAN")

            # Vertical splice discontinuity: strong abrupt background step across seam vs clean vs explicit divider
            spliced = _make_textured_blot_strip(seed=21, offset_right=-38.0)
            ps = tdir / "spliced.png"
            Image.fromarray(spliced, mode="L").save(ps)

            res_splice = verify_blot_splice_and_scale_bar(
                mode="vertical_splice_discontinuity",
                img_path=ps,
                discloses_splice_line=False,
            )
            self.assertEqual(res_splice["verdict_code"], "BLOT_SPLICE_OR_SCALE_CONTRADICTION")

            # Explicit crisp white dividing line added by author -> must not false-positive
            with_divider = spliced.copy()
            with_divider[:, 78:81] = 255
            pdiv = tdir / "with_divider.png"
            Image.fromarray(with_divider, mode="L").save(pdiv)
            res_div = verify_blot_splice_and_scale_bar(
                mode="vertical_splice_discontinuity",
                img_path=pdiv,
                discloses_splice_line=False,
            )
            self.assertEqual(res_div["verdict_code"], "REPRODUCED_CLEAN")

            # Smooth un-spliced strip -> clean
            res_clean_gel = verify_blot_splice_and_scale_bar(
                mode="vertical_splice_discontinuity",
                img_path=pa,
            )
            self.assertEqual(res_clean_gel["verdict_code"], "REPRODUCED_CLEAN")

            # Scale bar magnification contradiction: bad cross-panel ratio & impossible 45 um FOV vs 250 um
            res_scale_bad = verify_blot_splice_and_scale_bar(
                mode="scale_bar_magnification_contradiction",
                scale_bar_px=100.0,
                scale_bar_um=50.0,
                panel_b_scale_bar_px=100.0,
                panel_b_scale_bar_um=50.0,
                claimed_magnification_ratio=4.0,
                panel_width_px=500.0,
                claimed_fov_um=40.0,
            )
            self.assertEqual(res_scale_bad["verdict_code"], "BLOT_SPLICE_OR_SCALE_CONTRADICTION")
            self.assertEqual(len(res_scale_bad["contradictions"]), 2)

            res_scale_ok = verify_blot_splice_and_scale_bar(
                mode="scale_bar_magnification_contradiction",
                scale_bar_px=100.0,
                scale_bar_um=20.0,
                panel_b_scale_bar_px=100.0,
                panel_b_scale_bar_um=5.0,
                claimed_magnification_ratio=4.0,
                panel_width_px=500.0,
                claimed_fov_um=100.0,
            )
            self.assertEqual(res_scale_ok["verdict_code"], "REPRODUCED_CLEAN")

    def test_table_ratio_subgroup_and_rare_disease(self) -> None:
        # Linear midpoint instead of log midpoint OR reported p contradicts CI excluding 1.0
        bad_or = verify_table_ratio_and_subgroup(
            mode="log_ratio_ci_midpoint",
            ratio=2.50,
            ci_low=1.40,
            ci_high=2.70,
            decimals=2,
            reported_p=0.18,
            ratio_kind="aOR",
        )
        self.assertEqual(bad_or["verdict_code"], "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY")
        kinds = {a["kind"] for a in bad_or["anomalies"]}
        self.assertIn("log_ci_asymmetry_impossible", kinds)
        self.assertIn("ci_p_decision_contradiction", kinds)

        # Valid Wald OR = exp(0.6) = 1.822 -> 1.82, SE = 0.2 -> [1.23, 2.70]
        good_or = verify_table_ratio_and_subgroup(
            mode="log_ratio_ci_midpoint",
            ratio=1.82,
            ci_low=1.23,
            ci_high=2.70,
            decimals=2,
            reported_p=0.003,
        )
        self.assertEqual(good_or["verdict_code"], "REPRODUCED_CLEAN")

        # Disclosed exact Fisher asymmetric CI -> clean as long as contained
        fisher_ok = verify_table_ratio_and_subgroup(
            mode="log_ratio_ci_midpoint",
            ratio=2.50,
            ci_low=1.40,
            ci_high=2.70,
            asymmetric_method_disclosed=True,
        )
        self.assertEqual(fisher_ok["verdict_code"], "REPRODUCED_CLEAN")

        # Subgroup weighted mean and pooled SD violation
        bad_sg = verify_table_ratio_and_subgroup(
            mode="subgroup_weighted_mean_conservation",
            subgroups=[
                {"n": 40, "mean": 10.00, "sd": 2.00},
                {"n": 60, "mean": 20.00, "sd": 2.00},
            ],
            total_n=100,
            total_mean=18.50,  # True weighted mean is 16.00
            total_sd=2.10,     # True pooled SD exceeds 5.2
        )
        self.assertEqual(bad_sg["verdict_code"], "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY")

        # Exact ANOVA weighted mean and pooled SD match
        m1, s1, n1 = 10.0, 2.0, 40
        m2, s2, n2 = 20.0, 3.0, 60
        mtot = (n1 * m1 + n2 * m2) / (n1 + n2)
        ss_tot = (n1 - 1) * s1 * s1 + (n2 - 1) * s2 * s2 + n1 * (m1 - mtot) ** 2 + n2 * (m2 - mtot) ** 2
        sd_tot = round(math.sqrt(ss_tot / (n1 + n2 - 1)), 2)
        good_sg = verify_table_ratio_and_subgroup(
            mode="subgroup_weighted_mean_conservation",
            subgroups=[{"n": n1, "mean": m1, "sd": s1}, {"n": n2, "mean": m2, "sd": s2}],
            total_n=100,
            total_mean=round(mtot, 2),
            total_sd=sd_tot,
        )
        self.assertEqual(good_sg["verdict_code"], "REPRODUCED_CLEAN")

        # Rare-disease recruitment ceiling
        bad_rare = verify_table_ratio_and_subgroup(
            mode="rare_disease_recruitment_ceiling",
            claimed_n=320,
            catchment_population=500000,
            annual_incidence_per_100k=0.8,  # 4 cases/yr -> 8 expected over 2 yrs
            recruitment_years=2.0,
        )
        self.assertEqual(bad_rare["verdict_code"], "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY")

        good_rare = verify_table_ratio_and_subgroup(
            mode="rare_disease_recruitment_ceiling",
            claimed_n=12,
            catchment_population=500000,
            annual_incidence_per_100k=0.8,
            recruitment_years=2.0,
        )
        self.assertEqual(good_rare["verdict_code"], "REPRODUCED_CLEAN")

    def test_llm_residue_and_doiless_phantom_reference(self) -> None:
        # Unedited assistant boilerplate -> flagged
        bad_llm = verify_llm_and_reference_forensics(
            mode="llm_prompt_residue",
            paper_title="Effects of soil salinity on rice seedling germination",
            paper_full_text="Introduction. Certainly, here is a revised version of your introduction discussing salinity stress.",
        )
        self.assertEqual(bad_llm["verdict_code"], "LLM_GENERATION_RESIDUE_ARTIFACT")

        # Guarded: inside quotes / prompt example -> clean
        quoted_llm = verify_llm_and_reference_forensics(
            mode="llm_prompt_residue",
            paper_title="Diagnostic imaging in pediatric orthopedics",
            paper_full_text='Methods. When prompted for advice, the system answered: "Certainly, here is a revised summary of pediatric fracture rules."',
        )
        self.assertEqual(quoted_llm["verdict_code"], "REPRODUCED_CLEAN")

        # Guarded: paper studying ChatGPT / LLMs -> clean
        study_llm = verify_llm_and_reference_forensics(
            mode="llm_prompt_residue",
            paper_title="Evaluating ChatGPT refusal patterns in clinical triage",
            paper_full_text="Results. In 18% of runs, the model printed I'm sorry, but as an AI I cannot provide medical prescriptions.",
        )
        self.assertEqual(study_llm["verdict_code"], "REPRODUCED_CLEAN")

        # DOI-less phantom ref queried across >=2 indexes with 0 matches -> flagged
        phantom = verify_llm_and_reference_forensics(
            mode="doiless_phantom_reference",
            cited_entry_quote="Johnson K, Patel R. Neural autophagy modulation by xanthine analogs. J Neurobiol 2019; 42:101-112.",
            claimed_title="Neural autophagy modulation by xanthine analogs",
            claimed_author_surnames=["Johnson", "Patel"],
            claimed_year=2019,
            canonical_search_results=[{"results": []}, {"message": {"items": []}}],
            databases_queried=["openalex", "crossref"],
        )
        self.assertEqual(phantom["verdict_code"], "PHANTOM_OR_MISMATCHED_CITATION")

        # Single database miss alone must NOT trigger phantom flag
        single_db = verify_llm_and_reference_forensics(
            mode="doiless_phantom_reference",
            cited_entry_quote="Johnson K. Niche local journal monograph.",
            claimed_title="Local watershed macroinvertebrate survey of West Texas creeks",
            claimed_author_surnames=["Johnson"],
            canonical_search_results=[{"results": []}],
            databases_queried=["openalex"],
        )
        self.assertEqual(single_db["verdict_code"], "REPRODUCED_CLEAN")

        # Real matching canonical record -> clean
        real_ref = verify_llm_and_reference_forensics(
            mode="doiless_phantom_reference",
            cited_entry_quote="Smith A. Synaptic plasticity in aging mice. 2018.",
            claimed_title="Synaptic plasticity in aging mice",
            claimed_author_surnames=["Smith"],
            claimed_year=2018,
            canonical_search_results=[
                {
                    "results": [
                        {
                            "title": "Synaptic plasticity in aging mice",
                            "publication_year": 2018,
                            "authorships": [{"author": {"display_name": "Alice Smith"}}],
                        }
                    ]
                }
            ],
            databases_queried=["openalex", "crossref"],
        )
        self.assertEqual(real_ref["verdict_code"], "REPRODUCED_CLEAN")

    def test_grant_and_recycled_ethics(self) -> None:
        # NIH RePORTER: missing ID -> flagged
        nih_missing = verify_grant_and_ethics_forensics(
            mode="federal_grant_verification",
            grant_id="R01CA999999",
            canonical_grant_obj={"meta": {"total": 0}, "results": []},
            paper_author_surnames=["Lopez", "Kim"],
            agency="nih",
        )
        self.assertEqual(nih_missing["verdict_code"], "GRANT_OR_ETHICS_RECORD_CONTRADICTION")

        # NSF disjoint PI + disjoint org + expired long before study
        nsf_bad = verify_grant_and_ethics_forensics(
            mode="federal_grant_verification",
            grant_id="1942100",
            canonical_grant_obj={
                "response": {
                    "award": [
                        {
                            "id": "1942100",
                            "piFirstName": "Mary",
                            "piLastName": "Henderson",
                            "awardeeName": "Oregon State University",
                            "startDate": "2010-01-01",
                            "expDate": "2013-12-31",
                        }
                    ]
                }
            },
            paper_author_surnames=["Zhang", "Gupta"],
            paper_institutions=["Baylor College of Medicine"],
            paper_pub_year=2025,
            agency="nsf",
        )
        self.assertEqual(nsf_bad["verdict_code"], "GRANT_OR_ETHICS_RECORD_CONTRADICTION")

        # Valid NIH grant with matching PI
        nih_ok = verify_grant_and_ethics_forensics(
            mode="federal_grant_verification",
            grant_id="R01AG055123",
            canonical_grant_obj={
                "results": [
                    {
                        "project_num": "5R01AG055123-03",
                        "principal_investigators": [{"last_name": "Kim"}],
                        "organization": {"org_name": "University of Michigan"},
                        "project_start_date": "2020-09-01",
                        "project_end_date": "2025-08-31",
                    }
                ]
            },
            paper_author_surnames=["Lopez", "Kim"],
            paper_institutions=["University of Michigan"],
            paper_pub_year=2024,
            agency="nih",
        )
        self.assertEqual(nih_ok["verdict_code"], "REPRODUCED_CLEAN")

        # Recycled IRB / ethics protocol across disjoint groups & incompatible species
        recycled_bad = verify_grant_and_ethics_forensics(
            mode="recycled_ethics_approval_number",
            approval_id="IRB-2021-04492",
            paper_a_meta={
                "work_id": "paper-a",
                "authors": ["Wei Chen", "Hao Sun"],
                "institutions": ["Fudan Hospital"],
                "species_or_population": "human breast cancer patients",
            },
            paper_b_meta={
                "work_id": "paper-b",
                "authors": ["David Brown", "Sara Jones"],
                "institutions": ["Leeds BioCenter"],
                "species_or_population": "male C57BL/6 mice",
            },
        )
        self.assertEqual(recycled_bad["verdict_code"], "GRANT_OR_ETHICS_RECORD_CONTRADICTION")

        umbrella_ok = verify_grant_and_ethics_forensics(
            mode="recycled_ethics_approval_number",
            approval_id="IRB-2021-04492",
            paper_a_meta={"work_id": "paper-a", "authors": ["Wei Chen"], "species_or_population": "human cohort"},
            paper_b_meta={"work_id": "paper-b", "authors": ["Hao Sun"], "species_or_population": "human cohort"},
            discloses_shared_cohort_or_umbrella_irb=True,
        )
        self.assertEqual(umbrella_ok["verdict_code"], "REPRODUCED_CLEAN")

    def test_editorial_timeline_and_citation_stuffing(self) -> None:
        inv_tl = verify_editorial_and_cartel_forensics(
            mode="review_timeline_impossibility",
            received_date="2024-06-15",
            accepted_date="2024-05-30",
        )
        self.assertEqual(inv_tl["verdict_code"], "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY")

        fast_rct = verify_editorial_and_cartel_forensics(
            mode="review_timeline_impossibility",
            received_date="2024-06-10",
            accepted_date="2024-06-11",
            article_kind="rct",
        )
        self.assertEqual(fast_rct["verdict_code"], "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY")

        # Invited editorial accepted in 1 day -> clean
        editorial_ok = verify_editorial_and_cartel_forensics(
            mode="review_timeline_impossibility",
            received_date="2024-06-10",
            accepted_date="2024-06-11",
            article_kind="editorial",
            is_invited_or_editorial=True,
        )
        self.assertEqual(editorial_ok["verdict_code"], "REPRODUCED_CLEAN")

        # Special-issue same-day batch acceptance stamp
        batch = [{"work_id": f"w{i}", "received_date": "2024-03-01", "accepted_date": "2024-03-04"} for i in range(9)]
        batch_bad = verify_editorial_and_cartel_forensics(
            mode="review_timeline_impossibility",
            special_issue_batch_dates=batch,
        )
        self.assertEqual(batch_bad["verdict_code"], "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY")

        # Handling editor citation stuffing (7 / 14 = 50% refs to disjoint editor)
        refs = [{"authors": ["E. Gatekeeper"], "title": f"Paper {i}"} for i in range(7)] + [
            {"authors": ["Other Author"], "title": f"Other {i}"} for i in range(7)
        ]
        stuffed = verify_editorial_and_cartel_forensics(
            mode="editor_or_reviewer_citation_stuffing",
            reference_records=refs,
            target_author_surnames=["Smith", "Lee"],
            handling_editor_surnames=["Gatekeeper"],
        )
        self.assertEqual(stuffed["verdict_code"], "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY")

        # Self-citation exclusion: when target author IS the surname, never flagged
        self_ok = verify_editorial_and_cartel_forensics(
            mode="editor_or_reviewer_citation_stuffing",
            reference_records=refs,
            target_author_surnames=["Gatekeeper"],
            handling_editor_surnames=["Gatekeeper"],
        )
        self.assertEqual(self_ok["verdict_code"], "REPRODUCED_CLEAN")

    def test_high_stakes_citation_exposure(self) -> None:
        self.assertIn(
            "clinical_guideline_or_policy",
            classify_high_stakes_citing_work(
                "Updated AHA/ACC Clinical Practice Guideline for Heart Failure",
                venue="Circulation",
            ),
        )
        self.assertIn(
            "legal_opinion_or_scholarship",
            classify_high_stakes_citing_work(
                "Daubert Gatekeeping in Toxic Tort Litigation",
                venue="712 F.3d 1044",
                work_type="opinion",
            ),
        )
        rollups = _build_rollups_from_sets(
            seeds=[
                {
                    "work_id": "seed-1",
                    "title": "Seed Paper",
                    "track": "clinical-trials",
                    "pmcid": "PMC100",
                    "pmc_num": "100",
                    "doi": "10.1000/s1",
                    "is_audited": True,
                    "is_retracted": False,
                    "verdict_codes": ["DECISION_P_MISMATCH"],
                }
            ],
            works=[
                {"id": "seed-1", "track": "clinical-trials", "pmcid": "PMC100", "title": "Seed"},
                {"id": "w-guide", "track": "clinical-trials", "pmcid": "PMC200", "title": "Cochrane Systematic Review of Trial Seed"},
            ],
            per_seed_hop1={"100": {"200"}},
            hop1_union={"200"},
            within_two_steps={"200"},
            non_pmc_cites={},
            hop1_expanded_count=1,
            source_mode="offline_unit_test",
            citing_works_meta=[
                {"id": "court-1", "title": "Smith v. Pharma Corp", "venue": "945 F.3d 220", "type": "opinion", "hop": 1}
            ],
        )
        self.assertEqual(rollups["summary"]["high_stakes_guideline_citations"], 1)
        self.assertEqual(rollups["summary"]["high_stakes_legal_citations"], 1)
        self.assertEqual(rollups["high_stakes_exposure"]["guideline_citations"], 1)
        self.assertEqual(rollups["high_stakes_exposure"]["legal_citations"], 1)

    def test_gate_a_and_b_end_to_end_new_checks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cache_dir = root / "cache"
            cache_dir.mkdir()
            (root / "audits" / "w2-demo" / "diagrams").mkdir(parents=True)
            (root / "catalog").mkdir()
            (root / "catalog" / "taxonomy.json").write_text(
                (ROOT / "catalog" / "taxonomy.json").read_text(encoding="utf-8"),
                encoding="utf-8",
                newline="\n",
            )

            xml_bytes = (
                b"<article><front><article-meta>"
                b"<history><date date-type='received'><year>2024</year><month>06</month><day>10</day></date>"
                b"<date date-type='accepted'><year>2024</year><month>05</month><day>20</day></date></history>"
                b"</article-meta></front><body><p>"
                b"Table 1 reports adjusted OR 2.50 (95% CI, 1.40-2.70; p = 0.002). "
                b"Certainly, here is a revised version of your abstract for resubmission."
                b"</p></body></article>"
            )
            xml_file = cache_dir / "PMC9999999_fullText.xml"
            xml_file.write_bytes(xml_bytes)

            bdir = root / "audits" / "w2-demo"
            (bdir / "source_snapshot.json").write_text(
                json.dumps(
                    {
                        "sources": [
                            {
                                "id": "main_xml",
                                "kind": "jats_xml",
                                "pmcid": "PMC9999999",
                                "url": "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9999999",
                                "sha256": sha256_bytes(xml_bytes),
                            }
                        ]
                    },
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
                newline="\n",
            )
            (bdir / "diagrams" / "mechanism.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" width="200" height="80"><rect width="200" height="80" fill="#fff"/></svg>\n',
                encoding="utf-8",
                newline="\n",
            )
            prose_pad = " ".join(["verification"] * 440)
            report_text = "\n".join(
                [
                    "# Audit of Wave-2 Checks",
                    "",
                    "## Target Work & Canonical Source Anchors",
                    "Canonical JATS XML anchored via SHA-256.",
                    "## Audited Claims & Verbatim Quotes",
                    "OR 2.50 (95% CI, 1.40-2.70; p = 0.002).",
                    "## Deterministic Forensic Verification",
                    "![Mechanism](diagrams/mechanism.svg)",
                    "## Counterfactual Mechanism & Sensitivity Analysis",
                    "Log midpoint sqrt(1.40 * 2.70) = 1.944 contradicts 2.50.",
                    "## Falsification Checks & Alternative Explanations",
                    "Checked symmetric Wald CI and non-LLM study context.",
                    "## Limitations & Scope of Verdict",
                    prose_pad,
                    "",
                ]
            )
            (bdir / "report.md").write_text(report_text, encoding="utf-8", newline="\n")

            proof_obj = {
                "work_id": "w2-demo",
                "track": "clinical-trials",
                "overall_verdict": "FINDING_CONFIRMED",
                "plain_summary": (
                    "Reported odds ratios and timeline metadata fail deterministic consistency checks against the canonical source record."
                ),
                "work_meta": {
                    "id": "w2-demo",
                    "title": "Randomized trial of biomarker intervention",
                    "doi": "10.1000/w2demo",
                    "pmcid": "PMC9999999",
                },
                "checks": [
                    {
                        "id": "chk_ratio",
                        "check_type": "table_ratio_and_subgroup",
                        "claimed_verdict": "RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY",
                        "source_locator": {
                            "source_id": "main_xml",
                            "source_kind": "jats_xml",
                            "verbatim_quote": "OR 2.50 (95% CI, 1.40-2.70; p = 0.002)",
                        },
                        "params": {
                            "mode": "log_ratio_ci_midpoint",
                            "ratio": 2.50,
                            "ci_low": 1.40,
                            "ci_high": 2.70,
                            "decimals": 2,
                        },
                        "falsification_checks": {
                            "asymmetric_ci_or_subgroup_missingness_checked": "Confirmed standard logistic regression Wald OR and 95% CI in Methods.",
                            "rounding_precision_and_catchment_verified": "2-decimal half-step bounds checked.",
                            "table_or_methods_quote": "OR 2.50 (95% CI, 1.40-2.70; p = 0.002)",
                        },
                        "counterfactual_summary": "Implied log midpoint is 1.944 versus reported 2.50.",
                    },
                    {
                        "id": "chk_llm",
                        "check_type": "llm_and_reference_forensics",
                        "claimed_verdict": "LLM_GENERATION_RESIDUE_ARTIFACT",
                        "source_locator": {
                            "source_id": "main_xml",
                            "source_kind": "jats_xml",
                            "verbatim_quote": "Certainly, here is a revised version of your abstract for resubmission.",
                        },
                        "params": {
                            "mode": "llm_prompt_residue",
                            "target_source_id": "main_xml",
                            "paper_title": "Randomized trial of biomarker intervention",
                        },
                        "falsification_checks": {
                            "outside_quotes_and_non_llm_study_verified": "Confirmed trial does not study LLMs and phrase is unquoted in body text.",
                            "verbatim_manuscript_excerpt": "Certainly, here is a revised version of your abstract for resubmission.",
                        },
                        "counterfactual_summary": "Unedited AI assistant prefatory phrasing remains in published body text.",
                    },
                    {
                        "id": "chk_tl",
                        "check_type": "editorial_and_cartel_forensics",
                        "claimed_verdict": "EDITORIAL_TIMELINE_OR_CARTEL_ANOMALY",
                        "source_locator": {
                            "source_id": "main_xml",
                            "source_kind": "jats_xml",
                            "verbatim_quote": "Table 1 reports adjusted OR",
                        },
                        "params": {
                            "mode": "review_timeline_impossibility",
                            "received_date": "2024-06-10",
                            "accepted_date": "2024-05-20",
                        },
                        "falsification_checks": {
                            "invited_or_transferred_manuscript_checked": "Original empirical submission with no transferred-manuscript note.",
                            "editor_or_timeline_quote": "Received 2024-06-10; Accepted 2024-05-20.",
                        },
                        "counterfactual_summary": "Accepted date precedes received date by 21 days.",
                    },
                ],
            }
            (bdir / "proof.json").write_text(json.dumps(proof_obj, indent=2) + "\n", encoding="utf-8", newline="\n")

            ok_a, errs_a, _ = _run_gate_a(root, "w2-demo", bdir, cache_dir, live_fetch=False)
            self.assertTrue(ok_a, f"Gate A failed: {errs_a}")
            ok_b, errs_b = _run_gate_b(root, bdir)
            self.assertTrue(ok_b, f"Gate B failed: {errs_b}")


if __name__ == "__main__":
    unittest.main()
