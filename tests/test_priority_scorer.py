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
from priority_scorer import normalize_journal_key, score_catalog_works  # noqa: E402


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


if __name__ == "__main__":
    unittest.main()
