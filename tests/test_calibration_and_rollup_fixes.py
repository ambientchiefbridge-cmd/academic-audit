#!/usr/bin/env python3
"""Tests for severity tiers, rollup deduplication/stratification, consortium truncation, deep-artifact scoring, and queue-headline."""
from __future__ import annotations

import csv
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from headline_impact import resolve_severity_tier, validate_severity_tier  # noqa: E402
from notify_journal import queue_headline_findings  # noqa: E402
from priority_scorer import normalize_journal_key, score_catalog_works  # noqa: E402
from render_audit import render_audit  # noqa: E402
from render_site import _split_consortium_authors, render_site  # noqa: E402


class TestCalibrationAndRollupFixes(unittest.TestCase):
    def test_severity_tier_classification_and_validation(self) -> None:
        # Clean control has no severity tier, and explicit tier on REPRODUCED_CLEAN is rejected
        self.assertEqual(resolve_severity_tier({"overall_verdict": "REPRODUCED_CLEAN"})["tier"], "")
        self.assertTrue(validate_severity_tier("tier1_headline_structural", overall_verdict="REPRODUCED_CLEAN"))
        self.assertFalse(validate_severity_tier("tier2_table_arithmetic", overall_verdict="FINDING_CONFIRMED"))

        # Tier 1: affects_headline or structural/integrity code
        t1 = resolve_severity_tier(
            {
                "overall_verdict": "FINDING_CONFIRMED",
                "headline_finding_impact": "affects_headline",
                "checks": [{"id": "c1", "claimed_verdict": "DECISION_P_MISMATCH"}],
            }
        )
        self.assertEqual(t1["tier"], "tier1_headline_structural")

        t1_coi = resolve_severity_tier(
            {
                "overall_verdict": "FINDING_CONFIRMED",
                "headline_finding_impact": "does_not_affect_headline",
                "checks": [{"id": "c1", "claimed_verdict": "UNDISCLOSED_FUNDING_OR_COI"}],
            }
        )
        self.assertEqual(t1_coi["tier"], "tier1_headline_structural")

        # Tier 2: 0 (3%) impossible cell (clin-pmc6626986 pattern)
        t2 = resolve_severity_tier(
            {
                "overall_verdict": "FINDING_CONFIRMED",
                "plain_summary": "Table 2 prints 0 (3%) out of n=30.",
                "checks": [
                    {
                        "id": "c1",
                        "claimed_verdict": "CONTINGENCY_MARGIN_IMPOSSIBILITY",
                        "params": {
                            "reported_percentages": [
                                {"count": 0, "denominator": 30, "reported_pct": 3, "decimals": 0}
                            ]
                        },
                    }
                ],
            }
        )
        self.assertEqual(t2["tier"], "tier2_table_arithmetic")

        # Tier 3: pure <=1.5 pp contingency rounding slip with conserved table totals
        t3 = resolve_severity_tier(
            {
                "overall_verdict": "FINDING_CONFIRMED",
                "plain_summary": "10/402 (2.49%) rounded to 3% instead of 2%.",
                "checks": [
                    {
                        "id": "c1",
                        "claimed_verdict": "CONTINGENCY_MARGIN_IMPOSSIBILITY",
                        "params": {
                            "table": [[10, 392]],
                            "reported_row_totals": [402],
                            "stated_subject_n": 402,
                            "reported_percentages": [
                                {"count": 10, "denominator": 402, "reported_pct": 3, "decimals": 0}
                            ],
                        },
                    }
                ],
            }
        )
        self.assertEqual(t3["tier"], "tier3_minor_rounding")

    def test_journal_aliases_and_institution_and_consortium_rollups(self) -> None:
        self.assertEqual(normalize_journal_key("Lancet (London, England)"), "the lancet")
        self.assertEqual(normalize_journal_key("BMJ (Clinical research ed.)"), "bmj")
        self.assertEqual(normalize_journal_key("", "0099-5355"), "issn:0140-6736")

        tmp = Path(tempfile.mkdtemp(prefix="aca-calib-site-"))
        try:
            (tmp / "catalog").mkdir(parents=True, exist_ok=True)
            (tmp / "catalog" / "works.json").write_text(json.dumps({"works": []}) + "\n", encoding="utf-8")

            # Construct 25-author GBD consortium record with Brauer, Roth, then alphabetical compound surnames
            gbd_authors = [
                {"name": "Michael D Brauer", "orcid": "0000-0001-0000-0001", "position": "first"},
                {"name": "Gregory A. Roth", "orcid": "0000-0001-0000-0002", "position": "middle"},
            ] + [
                {"name": full_name, "orcid": f"0000-0002-0000-{i:04d}", "position": "middle"}
                for i, full_name in enumerate(
                    [
                        "Amirali Aali", "Hazim Ababneh", "Yohannes Habtegiorgis Abate",
                        "Cristiana Abbafati", "Hedayat Abbastabar", "Samar Abd ElHafeez",
                        "Sherief Mohamed Abd-Elsalam", "Parsa Abdi", "Arash Abdollahi",
                        "Meriem Abdoun", "Arman Abdous", "Roberto Ariel Abeldaño Zúñiga",
                        "Mesfin Abebe", "Aidin Abedi", "Kedir Hussein Abegaz",
                        "Olumide A Abiodun", "Rana Kamal Abu Farha", "Hasan Abualruz",
                        "Bilyaminu Abubakar", "Hana J Abukhadijah", "Richard Gyan Aboagye",
                        "Shady Abohashem", "Dariush Abtahi",
                    ]
                )
            ]
            self.assertEqual(len(gbd_authors), 25)
            kept, was_trunc = _split_consortium_authors({"title": "Global burden of disease GBD 2021 analysis", "authors": gbd_authors})
            self.assertTrue(was_trunc)
            self.assertEqual([a["name"] for a in kept], ["Michael D Brauer", "Gregory A. Roth"])

            bundles = [
                {
                    "wid": "clin-lancet1",
                    "verdict": "FINDING_CONFIRMED",
                    "model": "gemini-3-pro",
                    "journal_name": "The Lancet",
                    "journal_issn": "0140-6736",
                    "authors": gbd_authors,
                    "institutions": [{"name": "University of Oxford", "ror": "052gg0110"}],
                    "checks": [
                        {
                            "id": "c1",
                            "claimed_verdict": "CONTINGENCY_MARGIN_IMPOSSIBILITY",
                            "params": {"reported_percentages": [{"count": 0, "denominator": 20, "reported_pct": 5, "decimals": 0}]},
                        }
                    ],
                },
                {
                    "wid": "clin-lancet2",
                    "verdict": "REPRODUCED_CLEAN",
                    "model": "claude-haiku-5-5",
                    "journal_name": "Lancet (London, England)",
                    "journal_issn": "0099-5355",
                    "authors": [{"name": "Jane Researcher", "orcid": "0000-0009-9999-9999"}],
                    "institutions": [
                        {"name": "University of Oxford.", "ror": ""},
                        {"name": "Harvard T.H. Chan School of Public Health", "ror": ""},
                    ],
                    "checks": [{"id": "c1", "claimed_verdict": "REPRODUCED_CLEAN"}],
                },
                {
                    "wid": "nutr-bmj1",
                    "verdict": "FINDING_CONFIRMED",
                    "model": "Antigravity",
                    "journal_name": "BMJ (Clinical research ed.)",
                    "journal_issn": "0007-1447",
                    "authors": [{"name": "Jane Researcher", "orcid": "0000-0009-9999-9999"}],
                    "institutions": [{"name": "Harvard T. H. Chan School of Public Health", "ror": ""}],
                    "checks": [{"id": "c1", "claimed_verdict": "DECISION_P_MISMATCH"}],
                },
            ]
            for b in bundles:
                ad = tmp / "audits" / b["wid"]
                ad.mkdir(parents=True, exist_ok=True)
                wm = {
                    "title": "Global burden of disease GBD 2021 analysis" if b["wid"] == "clin-lancet1" else b["wid"],
                    "journal_name": b["journal_name"],
                    "journal_issn": b["journal_issn"],
                    "stratum": "stratified_random",
                    "authors": b["authors"],
                    "institutions": b["institutions"],
                }
                proof = {
                    "work_id": b["wid"],
                    "track": "clinical-trials",
                    "overall_verdict": b["verdict"],
                    "plain_summary": f"Summary for {b['wid']}.",
                    "work_meta": wm,
                    "checks": b["checks"],
                }
                mf = {
                    "work_id": b["wid"],
                    "track": "clinical-trials",
                    "overall_verdict": b["verdict"],
                    "stratum": "stratified_random",
                    "contributor_model": b["model"],
                    "published_at_utc": "2026-12-15T00:00:00Z",
                    "work_meta": wm,
                }
                (ad / "source_snapshot.json").write_text(json.dumps({"sources": []}) + "\n", encoding="utf-8")
                (ad / "report.md").write_text("# R\n\n## Target Work & Canonical Source Anchors\nOk.\n", encoding="utf-8")
                (ad / "proof.json").write_text(json.dumps(proof) + "\n", encoding="utf-8")
                (ad / "manifest.json").write_text(json.dumps(mf) + "\n", encoding="utf-8")
                render_audit(tmp, b["wid"])

            render_site(tmp, min_actor_papers=1)

            # Individual page shows Tier 2 badge for clin-lancet1
            l1_html = (tmp / "docs" / "audits" / "clin-lancet1" / "index.html").read_text(encoding="utf-8")
            self.assertIn('data-severity-tier="tier2_table_arithmetic"', l1_html)

            # by_journal merges The Lancet (2) and has BMJ (1)
            with (tmp / "docs" / "data" / "by_journal.csv").open("r", encoding="utf-8") as fh:
                j_rows = list(csv.DictReader(fh))
            self.assertEqual(len(j_rows), 2)
            by_j = {r["label"]: r for r in j_rows}
            self.assertEqual(by_j["The Lancet"]["audited_papers"], "2")
            self.assertEqual(by_j["BMJ"]["tier1_findings"], "1")

            # by_journal_by_model exists and splits Lancet by model
            with (tmp / "docs" / "data" / "by_journal_by_model.csv").open("r", encoding="utf-8") as fh:
                jm_rows = list(csv.DictReader(fh))
            self.assertEqual(len(jm_rows), 3)

            # by_institution merges University of Oxford (2) and Harvard T.H. Chan (2)
            with (tmp / "docs" / "data" / "by_institution.csv").open("r", encoding="utf-8") as fh:
                i_rows = list(csv.DictReader(fh))
            self.assertEqual(len(i_rows), 2)
            by_i = {r["key"]: r for r in i_rows}
            self.assertEqual(by_i["052gg0110"]["audited_papers"], "2")
            self.assertEqual(by_i["harvard th chan school of public health"]["audited_papers"], "2")

            # Consortium tail Ab- authors are excluded from by_author_orcid.csv
            with (tmp / "docs" / "data" / "by_author_orcid.csv").open("r", encoding="utf-8") as fh:
                a_keys = {r["key"] for r in csv.DictReader(fh)}
            self.assertIn("0000-0001-0000-0001", a_keys)
            self.assertNotIn("0000-0002-0000-0003", a_keys)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_deep_surface_priority_boost_and_queue_headline(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="aca-deep-notify-"))
        try:
            (tmp / "catalog").mkdir(parents=True, exist_ok=True)
            works = [
                {
                    "id": "clin-xml-only",
                    "track": "clinical-trials",
                    "title": "Randomized trial without public data",
                    "journal_name": "PLoS ONE",
                    "pub_year": 2023,
                    "cited_by_count": 20,
                    "pmcid": "PMC900001",
                },
                {
                    "id": "clin-with-repo",
                    "track": "clinical-trials",
                    "title": "Randomized trial with public data",
                    "journal_name": "PLoS ONE",
                    "pub_year": 2023,
                    "cited_by_count": 20,
                    "pmcid": "PMC900002",
                    "data_deposit_urls": ["https://github.com/example/repro-repo"],
                },
            ]
            (tmp / "catalog" / "works.json").write_text(json.dumps({"works": works}) + "\n", encoding="utf-8")
            ranked = score_catalog_works(tmp, works=works, audits=[], reference_year=2026)
            scores = {x["work_id"]: x["detection_score"] for x in ranked}
            self.assertGreater(scores["clin-with-repo"], scores["clin-xml-only"])

            # queue_headline_findings skips non-affects_headline and queues affects_headline unconfigured
            (tmp / "catalog" / "taxonomy.json").write_text(
                json.dumps(
                    {
                        "verdicts": {
                            "DECISION_P_MISMATCH": {"severity": "DECISION_FLIPPING_ERROR"},
                            "CONTINGENCY_MARGIN_IMPOSSIBILITY": {"severity": "TABLE_ARITHMETIC_ERROR"},
                        }
                    }
                ) + "\n",
                encoding="utf-8",
            )
            (tmp / "catalog" / "journal_contacts.json").write_text(
                json.dumps(
                    {
                        "forward_cutoff_utc": "2026-12-31T00:00:00Z",
                        "by_issn": {"1932-6203": {"office_name": "PLOS Ethics", "email": "pub-ethics@plos.org"}},
                        "by_doi_prefix": {},
                        "by_publisher": {},
                    }
                ) + "\n",
                encoding="utf-8",
            )
            for wid, imp, vcode in [
                ("clin-ahl", "affects_headline", "DECISION_P_MISMATCH"),
                ("clin-intact", "does_not_affect_headline", "CONTINGENCY_MARGIN_IMPOSSIBILITY"),
            ]:
                ad = tmp / "audits" / wid
                ad.mkdir(parents=True, exist_ok=True)
                wm = {"title": wid, "doi": f"10.1371/{wid}", "journal_name": "PLoS ONE", "journal_issn": "1932-6203"}
                (ad / "proof.json").write_text(
                    json.dumps(
                        {
                            "work_id": wid,
                            "track": "clinical-trials",
                            "overall_verdict": "FINDING_CONFIRMED",
                            "headline_finding_impact": imp,
                            "plain_summary": f"Observed deterministic discrepancy in {wid}.",
                            "work_meta": wm,
                            "checks": [{"id": "c1", "check_type":"nhst","source_locator":{"verbatim_quote":"Primary score improved"}, "claimed_verdict": vcode}],
                    "headline_evidence":{"check_id":"c1","primary_claim":"Primary score improved","reason":"The primary comparison changes sign","corrected_result":"negative","reviewed_by":"fixture"},
                        }
                    ) + "\n",
                    encoding="utf-8",
                )
                (ad / "manifest.json").write_text(
                    json.dumps(
                        {
                            "work_id": wid,
                            "track": "clinical-trials",
                            "overall_verdict": "FINDING_CONFIRMED",
                            "published_at_utc": "2026-12-10T00:00:00Z",
                            "work_meta": wm,
                        }
                    ) + "\n",
                    encoding="utf-8",
                )

            out = queue_headline_findings(tmp, dry_run=False)
            self.assertEqual(out["counts"]["evaluated_affects_headline"], 1)
            self.assertEqual(out["counts"]["queued_unconfigured"], 1)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
