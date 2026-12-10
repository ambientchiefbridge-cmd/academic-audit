#!/usr/bin/env python3
"""Unit tests for the collision-safe article, researcher, and institution network graph builder."""
from __future__ import annotations

from pathlib import Path
import sys
import tempfile
import shutil
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from network_graph import build_network_graph, extract_network_hub_rows  # noqa: E402


class TestNetworkGraph(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="aca-net-test-"))
        (self.tmp / "catalog").mkdir(parents=True, exist_ok=True)

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _sample_records_and_works(self) -> tuple[list[dict], list[dict]]:
        records = [
            {
                "work_id": "psyc-pmc1001",
                "track": "psych-behavior",
                "effective_verdict": "FINDING_CONFIRMED",
                "verdict_codes": ["DECISION_P_MISMATCH"],
                "title": "Finding Paper One",
                "journal_name": "Journal Alpha",
                "pub_year": 2023,
                "authors": [
                    {"name": "Elena Martinez", "orcid": "0000-0001-0001-0001"},
                    {"name": "Jordan Smith", "orcid": "0000-0002-0002-0001"},
                ],
                "institutions": [
                    {"name": "Alpha Research Institute", "ror": "0alpha001"},
                    {"name": "Mixed Control University", "ror": "0mixed002"},
                ],
                "editors": [{"name": "Sam Editor", "orcid": "0000-0009-9999-0001"}],
            },
            {
                "work_id": "psyc-pmc1002",
                "track": "psych-behavior",
                "effective_verdict": "REPRODUCED_CLEAN",
                "verdict_codes": ["REPRODUCED_CLEAN"],
                "title": "Clean Control Paper",
                "journal_name": "Journal Beta",
                "pub_year": 2024,
                "authors": [
                    {"name": "Jordan Smith", "orcid": "0000-0002-0002-0002"},
                    {"name": "Priya Patel", "orcid": "0000-0003-0003-0001"},
                ],
                "institutions": [
                    {"name": "Mixed Control University", "ror": "0mixed002"},
                    {"name": "Clean Only College", "ror": "0clean003"},
                ],
                "editors": [],
            },
        ]
        works = [
            {
                "id": "psyc-pmc1001",
                "track": "psych-behavior",
                "pmcid": "PMC1001",
                "title": "Finding Paper One",
                "journal_name": "Journal Alpha",
                "pub_year": 2023,
                "cited_by_count": 40,
                "authors": records[0]["authors"],
                "institutions": records[0]["institutions"],
                "editors": records[0]["editors"],
            },
            {
                "id": "psyc-pmc1002",
                "track": "psych-behavior",
                "pmcid": "PMC1002",
                "title": "Clean Control Paper",
                "journal_name": "Journal Beta",
                "pub_year": 2024,
                "cited_by_count": 20,
                "authors": records[1]["authors"],
                "institutions": records[1]["institutions"],
            },
            {
                "id": "psyc-pmc2001",
                "track": "psych-behavior",
                "pmcid": "PMC2001",
                "title": "Queued Sibling by Same Researcher Initials",
                "journal_name": "Journal Alpha",
                "pub_year": 2025,
                "cited_by_count": 15,
                # Europe PMC surname+initials format matching Elena Martinez (single canonical person)
                "authors": [{"name": "Martinez E"}],
                # Plain institution name without ROR should unify to inst:0alpha001
                "institutions": [{"name": "Alpha Research Institute"}],
            },
            {
                "id": "psyc-pmc2002",
                "track": "psych-behavior",
                "pmcid": "PMC2002",
                "title": "Queued Paper with Ambiguous Homonym Name",
                "journal_name": "Journal Gamma",
                "pub_year": 2025,
                "cited_by_count": 10,
                # Jordan Smith maps to two distinct ORCIDs (0000-0002-0002-0001 and ...0002) -> must NOT merge!
                "authors": [{"name": "Jordan Smith"}],
                "institutions": [{"name": "Unrelated Place", "ror": "0other009"}],
            },
        ]
        return records, works

    def test_clustering_clean_dampening_and_homonym_guard(self) -> None:
        records, works = self._sample_records_and_works()
        graph = build_network_graph(self.tmp, records=records, works=works)
        nodes_by_id = {n["id"]: n for n in graph["nodes"]}

        # Queued sibling linked to Elena Martinez via initials + Alpha Research Institute via name->ROR
        self.assertIn("art:psyc-pmc2001", nodes_by_id)
        self.assertEqual(nodes_by_id["art:psyc-pmc2001"]["status"], "queued")

        # Ambiguous homonym Jordan Smith without ORCID must NOT falsely link pmc2002 to either ORCID
        self.assertNotIn("art:psyc-pmc2002", nodes_by_id)
        self.assertIn("res:orcid:0000-0002-0002-0001", nodes_by_id)
        self.assertIn("res:orcid:0000-0002-0002-0002", nodes_by_id)

        # Alpha Research Institute (1 finding, 0 clean, 1 researcher-bridged queued) >
        # Mixed Control University (1 finding, 1 clean -> dampened) >
        # Clean Only College (0 findings, 1 clean -> 0.0)
        alpha = nodes_by_id["inst:0alpha001"]
        mixed = nodes_by_id["inst:0mixed002"]
        clean_only = nodes_by_id["inst:0clean003"]
        self.assertGreater(alpha["concentration_index"], mixed["concentration_index"])
        self.assertGreater(mixed["concentration_index"], clean_only["concentration_index"])
        self.assertEqual(clean_only["concentration_index"], 0.0)

        # Researcher Elena Martinez linked to both finding and queued paper via initials unification
        elena = nodes_by_id["res:orcid:0000-0001-0001-0001"]
        self.assertEqual(elena["finding_count"], 1)
        self.assertEqual(elena["queued_count"], 1)
        self.assertEqual(elena["mapped_queued_count"], 1)
        self.assertEqual(elena["top_queued_work_id"], "psyc-pmc2001")

        # Hub CSV extractor ranks highest-concentration hubs first
        hub_rows = extract_network_hub_rows(graph)
        self.assertTrue(len(hub_rows) >= 4)
        self.assertGreaterEqual(hub_rows[0]["concentration_index"], hub_rows[-1]["concentration_index"])

    def test_deterministic_bounded_coordinates(self) -> None:
        records, works = self._sample_records_and_works()
        g1 = build_network_graph(self.tmp, records=records, works=works)
        g2 = build_network_graph(self.tmp, records=records, works=works)

        self.assertEqual(g1, g2)
        self.assertTrue(len(g1["regions"]) >= 1)
        self.assertTrue(len(g1["bg_points"]) >= 18)
        nodes_by_id = {n["id"]: n for n in g1["nodes"]}
        elena = nodes_by_id["res:orcid:0000-0001-0001-0001"]
        alpha = nodes_by_id["inst:0alpha001"]
        self.assertEqual(alpha["primary_track"], "psych-behavior")
        self.assertEqual(elena["primary_institution_id"], "inst:0alpha001")
        # Researcher nested closely around primary institution inside latent space
        dist = ((elena["x"] - alpha["x"]) ** 2 + (elena["y"] - alpha["y"]) ** 2) ** 0.5
        self.assertLess(dist, 0.25)
        for n in g1["nodes"]:
            self.assertGreaterEqual(n["x"], -1.0)
            self.assertLessEqual(n["x"], 1.0)
            self.assertGreaterEqual(n["y"], -1.0)
            self.assertLessEqual(n["y"], 1.0)


if __name__ == "__main__":
    unittest.main()
