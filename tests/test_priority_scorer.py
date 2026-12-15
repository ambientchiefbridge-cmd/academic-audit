#!/usr/bin/env python3
"""Unit tests for dynamic 3-pillar audit priority scoring and entity association graph."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import desk  # noqa: E402
from priority_scorer import (  # noqa: E402
    compute_audit_finding_weight,
    is_non_empirical_work,
    normalize_journal_key,
    score_catalog_works,
    summarize_adaptive_priors,
)


class TestPriorityScorer(unittest.TestCase):
    def test_journal_alias_normalization(self) -> None:
        self.assertEqual(normalize_journal_key("Front Psychol"), "frontiers in psychology")
        self.assertEqual(normalize_journal_key("Frontiers in Psychology"), "frontiers in psychology")
        self.assertEqual(normalize_journal_key("PLoS One"), "plos one")
        self.assertEqual(normalize_journal_key("Behav Sci (Basel)"), "behavioral sciences")

    def test_impact_detection_and_full_text_penalty(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="prio_test_"))
        try:
            works = [
                {
                    "id": "clin-high-impact",
                    "track": "clinical-trials",
                    "pmcid": "PMC10001",
                    "title": "Randomized double-blind clinical trial of e-cigarette cessation and cardiovascular risk",
                    "journal_name": "BMJ",
                    "pub_year": 2024,
                    "cited_by_count": 900,
                    "authors": [{"name": "Alice Mercer", "orcid": "0000-0001-1111-1111"}],
                    "institutions": [{"name": "Test Medical Center", "ror": "01abc"}],
                },
                {
                    "id": "misc-low-impact",
                    "track": "preclinical-bio",
                    "pmcid": "PMC10002",
                    "title": "Descriptive note on moss taxonomy",
                    "journal_name": "Small Local Notes",
                    "pub_year": 2005,
                    "cited_by_count": 2,
                    "authors": [{"name": "Bob Example", "orcid": None}],
                    "institutions": [],
                },
                {
                    "id": "lawr-metadata-stub",
                    "track": "law-reviews",
                    "pmcid": "",
                    "oa_pdf_url": "",
                    "title": "Corporate Merger Regulation and Antitrust",
                    "journal_name": "Harvard Law Review",
                    "pub_year": 2010,
                    "cited_by_count": 400,
                    "author_role": "federal_district_judge",
                    "authors": [{"name": "Judge Example", "orcid": None}],
                },
            ]
            scored = {x["work_id"]: x for x in score_catalog_works(tmp, works=works, audits=[])}
            self.assertGreater(scored["clin-high-impact"]["impact_score"], scored["misc-low-impact"]["impact_score"])
            self.assertGreater(scored["clin-high-impact"]["detection_score"], scored["misc-low-impact"]["detection_score"])
            self.assertGreater(scored["clin-high-impact"]["priority_score"], scored["misc-low-impact"]["priority_score"])
            # Metadata-only stub without pmcid/oa_pdf_url is heavily penalized below full-text works
            self.assertFalse(scored["lawr-metadata-stub"]["has_full_text"])
            self.assertLess(scored["lawr-metadata-stub"]["priority_score"], 15.0)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_associations_contagion_clean_dampening_and_collision_guard(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="prio_assoc_"))
        try:
            audits = [
                {
                    "work_id": "psyc-finding-1",
                    "track": "psych-behavior",
                    "effective_verdict": "FINDING_CONFIRMED",
                    "verdict_codes": ["REGRESSION_CI_STAT_IMPOSSIBILITY"],
                    "journal_name": "Frontiers in Psychology",
                    "authors": [
                        {"name": "Giorgi Mzhavanadze", "orcid": "0000-0002-0336-311X"},
                        {"name": "Wang Y", "orcid": None},
                        {"name": "Karataev MM", "orcid": None},
                    ],
                    "institutions": [{"name": "Specialty Policy Lab", "ror": "09spec"}],
                    "editors": [{"name": "Majid Murad", "orcid": None}],
                    "funders": ["Smoke-Free Foundation"],
                },
                {
                    "work_id": "psyc-clean-1",
                    "track": "psych-behavior",
                    "effective_verdict": "REPRODUCED_CLEAN",
                    "verdict_codes": ["REPRODUCED_CLEAN"],
                    "journal_name": "PLOS ONE",
                    "authors": [{"name": "Claire Clean", "orcid": "0000-0009-9999-9999"}],
                    "institutions": [{"name": "Clean University", "ror": "09clean"}],
                    "editors": [],
                    "funders": [],
                },
                {
                    "work_id": "psyc-finding-mixed",
                    "track": "psych-behavior",
                    "effective_verdict": "FINDING_CONFIRMED",
                    "verdict_codes": ["DECISION_P_MISMATCH"],
                    "journal_name": "PLOS ONE",
                    "authors": [{"name": "Claire Clean", "orcid": "0000-0009-9999-9999"}],
                    "institutions": [],
                    "editors": [],
                    "funders": [],
                },
            ]
            works = [
                # 1. Shares ORCID + team + editor + institution with psyc-finding-1
                {
                    "id": "psyc-linked-team",
                    "track": "psych-behavior",
                    "pmcid": "PMC20001",
                    "title": "Moderated mediation survey study",
                    "journal_name": "Front Psychol",
                    "pub_year": 2023,
                    "cited_by_count": 20,
                    "authors": [
                        {"name": "Wang Y", "orcid": None},
                        {"name": "Karataev MM", "orcid": None},
                    ],
                    "institutions": [{"name": "Specialty Policy Lab", "ror": "09spec"}],
                    "editors": [{"name": "Majid Murad", "orcid": None}],
                },
                # 2. Shares ORCID only with psyc-finding-1 (0 clean controls)
                {
                    "id": "psyc-linked-author",
                    "track": "psych-behavior",
                    "pmcid": "PMC20002",
                    "title": "Moderated mediation survey study",
                    "journal_name": "Journal of Consumer Policy",
                    "pub_year": 2023,
                    "cited_by_count": 20,
                    "authors": [{"name": "Giorgi Mzhavanadze", "orcid": "0000-0002-0336-311X"}],
                    "institutions": [],
                },
                # 3. Shares ORCID with Claire Clean (1 finding + 1 clean -> dampened below pure finding author)
                {
                    "id": "psyc-linked-dampened",
                    "track": "psych-behavior",
                    "pmcid": "PMC20003",
                    "title": "Moderated mediation survey study",
                    "journal_name": "Journal of Consumer Policy",
                    "pub_year": 2023,
                    "cited_by_count": 20,
                    "authors": [{"name": "Claire Clean", "orcid": "0000-0009-9999-9999"}],
                    "institutions": [],
                },
                # 4. Single-author "Wang Y" ONLY -> collision guard must NOT match as same_author!
                {
                    "id": "psyc-common-wang-y",
                    "track": "psych-behavior",
                    "pmcid": "PMC20004",
                    "title": "Moderated mediation survey study",
                    "journal_name": "Journal of Consumer Policy",
                    "pub_year": 2023,
                    "cited_by_count": 20,
                    "authors": [{"name": "Wang Y", "orcid": None}],
                    "institutions": [],
                },
                # 5. Sibling paper by same team in catalog (for related_work_ids cluster detection)
                {
                    "id": "psyc-team-sibling",
                    "track": "psych-behavior",
                    "pmcid": "PMC20005",
                    "title": "Follow-up survey study",
                    "journal_name": "Journal of Consumer Policy",
                    "pub_year": 2024,
                    "cited_by_count": 10,
                    "authors": [
                        {"name": "Wang Y", "orcid": None},
                        {"name": "Karataev MM", "orcid": None},
                    ],
                    "institutions": [{"name": "Specialty Policy Lab", "ror": "09spec"}],
                },
            ]

            scored = {x["work_id"]: x for x in score_catalog_works(tmp, works=works, audits=audits)}

            # Team + editor + institution + journal linked paper ranks highest
            self.assertGreater(scored["psyc-linked-team"]["association_score"], 25.0)
            team_rels = {c["relation"] for c in scored["psyc-linked-team"]["associations"]["confirmed_links"]}
            self.assertIn("same_team", team_rels)
            self.assertIn("same_handling_editor", team_rels)
            self.assertIn("same_institution", team_rels)
            self.assertIn("same_journal", team_rels)
            self.assertIn("psyc-team-sibling", scored["psyc-linked-team"]["associations"]["related_work_ids"])

            # Pure finding author outscores dampened author (who has 1 finding + 1 clean)
            self.assertGreater(
                scored["psyc-linked-author"]["association_score"],
                scored["psyc-linked-dampened"]["association_score"],
            )
            self.assertTrue(scored["psyc-linked-dampened"]["associations"]["clean_links"])

            # Collision guard: standalone "Wang Y" must NOT produce a false same_author confirmed link
            wang_rels = {c["relation"] for c in scored["psyc-common-wang-y"]["associations"]["confirmed_links"]}
            self.assertNotIn("same_author", wang_rels)
            self.assertEqual(scored["psyc-common-wang-y"]["association_score"], 0.0)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_desk_rank_and_next_priority_writes_profile_without_mutating_catalog(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="prio_desk_"))
        try:
            (tmp / "catalog").mkdir(parents=True, exist_ok=True)
            (tmp / "audits").mkdir(parents=True, exist_ok=True)
            works = [
                {
                    "id": "psyc-pmc111",
                    "track": "psych-behavior",
                    "score": 50,
                    "pmcid": "PMC111",
                    "title": "Brief observation",
                    "journal_name": "Local Notes",
                    "pub_year": 2010,
                    "cited_by_count": 1,
                    "authors": [{"name": "Jane Roe", "orcid": None}],
                },
                {
                    "id": "clin-pmc222",
                    "track": "clinical-trials",
                    "score": 50,
                    "pmcid": "PMC222",
                    "title": "Randomized clinical trial of nicotine vaccine outcomes",
                    "journal_name": "The Lancet",
                    "pub_year": 2024,
                    "cited_by_count": 500,
                    "authors": [{"name": "John Doe", "orcid": "0000-0001-2222-3333"}],
                },
            ]
            catalog_raw = json.dumps({"schema": "academic-audit-works.v1", "works": works}, indent=2) + "\n"
            cat_path = tmp / "catalog" / "works.json"
            cat_path.write_text(catalog_raw, encoding="utf-8", newline="\n")

            def fake_fetch_jats(pmcid: str, cache_dir: Path, **_: object) -> tuple[bytes, Path, str, str]:
                xml = b"<article><body><p>Sample text</p></body></article>"
                p = cache_dir / f"{pmcid}_fullText.xml"
                p.write_bytes(xml)
                return xml, p, "abc123", f"https://example.org/{pmcid}.xml"

            with patch.object(desk, "ROOT", tmp), patch.object(desk, "STATE_DIR", tmp / ".desk"), patch.object(
                desk, "fetch_jats_xml", side_effect=fake_fetch_jats
            ):
                self.assertEqual(desk.main(["rank", "--local-only", "--top", "5"]), 0)
                self.assertEqual(desk.main(["next", "--strategy", "priority", "--local-only", "--model", "test"]), 0)
                self.assertTrue((tmp / ".desk" / "cache" / "clin-pmc222" / "priority_profile.json").is_file())
                self.assertFalse((tmp / "audits" / "psyc-pmc111").exists())
                # Verify catalog/works.json remained untouched byte-for-byte
                self.assertEqual(cat_path.read_text(encoding="utf-8"), catalog_raw)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_non_empirical_demotion_copub_dedup_severity_and_adaptive_eb(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="prio_adaptive_"))
        try:
            self.assertTrue(is_non_empirical_work("The PRISMA 2020 statement: an updated guideline for reporting systematic reviews"))
            self.assertTrue(is_non_empirical_work("LOTUS: Protocol for a double-blind placebo controlled randomized trial"))
            self.assertFalse(is_non_empirical_work("Experiment 1 and Experiment 2 on social framing and decision bias"))

            # Build 6 completed audits (>= 5 activates adaptive Empirical Bayes + UCB exploration):
            # - 2 simultaneous duplicate co-publications of PRISMA 2009 (non-empirical, deduplicated + low weight 0.12)
            # - 2 empirical psych-behavior high-severity findings (DECISION_P_MISMATCH + EVIDENTIAL_FRAGILITY_ANOMALY)
            # - 2 clean humanities audits (0% yield -> dampened below empirical tracks)
            audits = [
                {
                    "work_id": "nutr-prisma-plos",
                    "track": "nutrition-epi",
                    "title": "The PRISMA statement for reporting systematic reviews and meta-analyses of studies",
                    "effective_verdict": "FINDING_CONFIRMED",
                    "verdict_codes": ["CONTINGENCY_MARGIN_IMPOSSIBILITY"],
                    "journal_name": "PLoS Medicine",
                    "authors": [{"name": "David Moher", "orcid": "0000-0003-2434-4206"}],
                },
                {
                    "work_id": "nutr-prisma-bmj",
                    "track": "nutrition-epi",
                    "title": "The PRISMA statement for reporting systematic reviews and meta-analyses of studies",
                    "effective_verdict": "FINDING_CONFIRMED",
                    "verdict_codes": ["CONTINGENCY_MARGIN_IMPOSSIBILITY"],
                    "journal_name": "BMJ",
                    "authors": [{"name": "David Moher", "orcid": "0000-0003-2434-4206"}],
                },
                {
                    "work_id": "psyc-substantive-1",
                    "track": "psych-behavior",
                    "title": "Three experiments on moral framing",
                    "effective_verdict": "FINDING_CONFIRMED",
                    "verdict_codes": ["EVIDENTIAL_FRAGILITY_ANOMALY"],
                    "journal_name": "Psychological Science",
                    "authors": [{"name": "Elena Vasquez", "orcid": "0000-0002-1111-2222"}],
                },
                {
                    "work_id": "psyc-substantive-2",
                    "track": "psych-behavior",
                    "title": "Decision bias in group bargaining",
                    "effective_verdict": "FINDING_CONFIRMED",
                    "verdict_codes": ["DECISION_P_MISMATCH"],
                    "journal_name": "Psychological Science",
                    "authors": [{"name": "Marcus Klein", "orcid": "0000-0002-3333-4444"}],
                },
                {
                    "work_id": "huma-clean-1",
                    "track": "humanities",
                    "title": "Discourse markers in translation",
                    "effective_verdict": "REPRODUCED_CLEAN",
                    "verdict_codes": ["REPRODUCED_CLEAN"],
                    "journal_name": "Language Teaching",
                    "authors": [{"name": "Hannah Author", "orcid": None}],
                },
                {
                    "work_id": "huma-clean-2",
                    "track": "humanities",
                    "title": "Semantics of historical narrative",
                    "effective_verdict": "REPRODUCED_CLEAN",
                    "verdict_codes": ["REPRODUCED_CLEAN"],
                    "journal_name": "Mind & Language",
                    "authors": [{"name": "Owen Author", "orcid": None}],
                },
            ]
            self.assertAlmostEqual(compute_audit_finding_weight(audits[0]), 0.12)
            self.assertAlmostEqual(compute_audit_finding_weight(audits[2]), 1.25)

            works = [
                {
                    "id": "nutr-moher-guideline",
                    "track": "nutrition-epi",
                    "pmcid": "PMC30001",
                    "title": "SPIRIT 2013 explanation and elaboration: guidance for protocols of clinical trials",
                    "journal_name": "BMJ",
                    "pub_year": 2013,
                    "cited_by_count": 20000,
                    "authors": [{"name": "David Moher", "orcid": "0000-0003-2434-4206"}],
                },
                {
                    "id": "psyc-vasquez-sib",
                    "track": "psych-behavior",
                    "pmcid": "PMC30002",
                    "title": "Experiment 1 and Experiment 2 on priming and social framing",
                    "journal_name": "Psychological Science",
                    "pub_year": 2014,
                    "cited_by_count": 120,
                    "authors": [{"name": "Elena Vasquez", "orcid": "0000-0002-1111-2222"}],
                },
                {
                    "id": "prec-unexplored",
                    "track": "preclinical-bio",
                    "pmcid": "PMC30003",
                    "title": "Western blot analysis of tumor apoptosis in xenografts",
                    "journal_name": "Cancer Research",
                    "pub_year": 2015,
                    "cited_by_count": 180,
                    "authors": [{"name": "Dana Biologist", "orcid": None}],
                },
                {
                    "id": "huma-zero-yield",
                    "track": "humanities",
                    "pmcid": "PMC30004",
                    "title": "Historical theory of literary discourse",
                    "journal_name": "Critical Inquiry",
                    "pub_year": 2015,
                    "cited_by_count": 180,
                    "authors": [{"name": "Terry Critic", "orcid": None}],
                },
            ]
            scored = {x["work_id"]: x for x in score_catalog_works(tmp, works=works, audits=audits)}

            # Substantive empirical author sibling outranks mega-cited reporting guideline
            self.assertTrue(scored["nutr-moher-guideline"]["is_non_empirical"])
            self.assertGreater(scored["psyc-vasquez-sib"]["priority_score"], scored["nutr-moher-guideline"]["priority_score"])
            # Duplicate PRISMA co-publications only produce 1 author link (not double-counted)
            moher_links = [c for c in scored["nutr-moher-guideline"]["associations"]["confirmed_links"] if c["relation"] == "same_author"]
            self.assertEqual(len(moher_links), 1)
            # Unexplored empirical track (preclinical-bio) receives UCB exploration bonus and outranks 0-yield humanities
            self.assertGreater(scored["prec-unexplored"]["score_components"]["exploration_ucb"], 2.0)
            self.assertLess(scored["huma-zero-yield"]["score_components"]["adaptive_track_eb"], 0.0)
            self.assertGreater(scored["prec-unexplored"]["priority_score"], scored["huma-zero-yield"]["priority_score"])

            priors = summarize_adaptive_priors(tmp, works=works, audits=audits)
            self.assertTrue(priors["adaptive_active"])
            self.assertEqual(priors["dedup_audits"], 5)  # 6 raw audits minus 1 duplicate PRISMA title
            self.assertEqual(priors["catalog_non_empirical_demoted"], 1)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_non_headline_findings_zero_association_contagion(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="prio_headline_"))
        try:
            audits = [
                {
                    "work_id": "clin-nonhead-1",
                    "track": "clinical-trials",
                    "title": "Localized table typo in baseline characteristics",
                    "effective_verdict": "FINDING_CONFIRMED",
                    "headline_finding_impact": "does_not_affect_headline",
                    "verdict_codes": ["CONTINGENCY_MARGIN_IMPOSSIBILITY"],
                    "journal_name": "BMJ",
                    "authors": [{"name": "Minor Author", "orcid": "0000-0007-1111-1111"}],
                },
                {
                    "work_id": "clin-unclear-1",
                    "track": "clinical-trials",
                    "title": "Unclear arithmetic discrepancy in subgroup row",
                    "effective_verdict": "FINDING_CONFIRMED",
                    "headline_finding_impact": "unclear",
                    "verdict_codes": ["ARITHMETIC_IMPOSSIBILITY"],
                    "journal_name": "BMJ",
                    "authors": [{"name": "Unclear Author", "orcid": "0000-0008-2222-2222"}],
                },
                {
                    "work_id": "clin-headline-1",
                    "track": "clinical-trials",
                    "title": "Primary trial endpoint significance reversed",
                    "effective_verdict": "FINDING_CONFIRMED",
                    "headline_finding_impact": "affects_headline",
                    "verdict_codes": ["DECISION_P_MISMATCH"],
                    "journal_name": "PLOS ONE",
                    "authors": [{"name": "Headline Author", "orcid": "0000-0009-3333-3333"}],
                },
            ]
            self.assertEqual(compute_audit_finding_weight(audits[0]), 0.0)
            self.assertEqual(compute_audit_finding_weight(audits[1]), 0.0)
            self.assertEqual(compute_audit_finding_weight(audits[2]), 1.25)

            works = [
                {
                    "id": "clin-sib-minor",
                    "track": "clinical-trials",
                    "pmcid": "PMC40001",
                    "title": "Cohort outcomes follow-up study",
                    "journal_name": "Lancet",
                    "pub_year": 2023,
                    "cited_by_count": 50,
                    "authors": [{"name": "Minor Author", "orcid": "0000-0007-1111-1111"}],
                },
                {
                    "id": "clin-sib-headline",
                    "track": "clinical-trials",
                    "pmcid": "PMC40002",
                    "title": "Cohort outcomes follow-up study",
                    "journal_name": "Lancet",
                    "pub_year": 2023,
                    "cited_by_count": 50,
                    "authors": [{"name": "Headline Author", "orcid": "0000-0009-3333-3333"}],
                },
            ]
            scored = {x["work_id"]: x for x in score_catalog_works(tmp, works=works, audits=audits)}
            self.assertEqual(scored["clin-sib-minor"]["associations"]["confirmed_links"], [])
            self.assertGreater(len(scored["clin-sib-headline"]["associations"]["confirmed_links"]), 0)
            self.assertGreater(scored["clin-sib-headline"]["association_score"], scored["clin-sib-minor"]["association_score"])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
