#!/usr/bin/env python3
"""Unit and integration tests for pre-audit retraction, EOC, and prior public scrutiny flags."""
from __future__ import annotations

import csv
import email.message
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock
import urllib.error

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from prior_scrutiny import (  # noqa: E402
    extract_jats_prior_notices,
    fetch_pubpeer_feedback,
    parse_crossref_updated_by,
    parse_pubpeer_feedback,
    resolve_prior_scrutiny,
    validate_prior_scrutiny,
)
from render_audit import render_audit  # noqa: E402
from render_site import render_site  # noqa: E402


class TestPriorScrutiny(unittest.TestCase):
    def test_validate_prior_scrutiny(self) -> None:
        self.assertEqual(validate_prior_scrutiny(None), [])
        self.assertEqual(
            validate_prior_scrutiny(
                {
                    "status": "retracted_prior",
                    "kinds": ["retraction", "retraction_watch_notice"],
                    "earliest_date": "2020-06-03",
                    "summary": "Retracted prior to audit completion.",
                    "sources": ["https://doi.org/10.1000/retraction", "10.1000/eoc"],
                }
            ),
            [],
        )
        self.assertTrue(validate_prior_scrutiny("bad"))
        self.assertTrue(validate_prior_scrutiny({"status": "bogus"}))
        self.assertTrue(validate_prior_scrutiny({"status": "retracted_prior", "kinds": ["unknown_kind"]}))
        self.assertTrue(validate_prior_scrutiny({"status": "retracted_prior", "earliest_date": "06/03/2020"}))
        self.assertTrue(validate_prior_scrutiny({"status": "retracted_prior", "summary": "TODO"}))
        self.assertTrue(
            validate_prior_scrutiny({"status": "retracted_prior", "sources": ["not-a-doi-or-url"]})
        )

    def test_parse_crossref_updated_by_respects_audit_date_cutoff(self) -> None:
        updated_by = [
            {
                "type": "expression-of-concern",
                "source": "retraction-watch",
                "label": "Expression of Concern",
                "DOI": "10.1000/eoc-pre",
                "updated": {"date-parts": [[2020, 6, 3]]},
            },
            {
                "type": "retraction",
                "source": "publisher",
                "label": "Retraction Notice",
                "DOI": "10.1000/ret-pre",
                "updated": {"date-time": "2020-06-05T12:00:00Z"},
            },
            {
                "type": "retraction",
                "source": "publisher",
                "label": "Post-Audit Retraction",
                "DOI": "10.1000/ret-post",
                "updated": {"date-parts": [[2026, 12, 20]]},
            },
        ]
        # Before post-audit retraction date: keeps 2020 notices, excludes 2026-12-20 notice
        res = parse_crossref_updated_by(updated_by, audit_published_date="2026-12-10")
        self.assertIn("expression_of_concern", res["kinds"])
        self.assertIn("retraction", res["kinds"])
        self.assertIn("retraction_watch_notice", res["kinds"])
        self.assertEqual(res["earliest_date"], "2020-06-03")
        self.assertIn("https://doi.org/10.1000/eoc-pre", res["sources"])
        self.assertIn("https://doi.org/10.1000/ret-pre", res["sources"])
        self.assertNotIn("https://doi.org/10.1000/ret-post", res["sources"])

        # Exclude all if cutoff precedes earliest notice
        res_early = parse_crossref_updated_by(updated_by, audit_published_date="2020-01-01")
        self.assertEqual(res_early["kinds"], [])
        self.assertEqual(res_early["sources"], [])

    def test_parse_pubpeer_feedback_comments_and_updates_date_gating(self) -> None:
        # 1. Pre-audit comments + epoch-ms & epoch-s updates
        fb = {
            "id": "10.1038/example",
            "total_comments": 3,
            "last_commented_at": "2024-05-10 00:00:00",
            "url": "https://pubpeer.com/publications/ABCD1234",
            "updates": [
                {
                    "type": "CORRECTED",
                    "content": {
                        "timestamp": 1704067200000,  # 2024-01-01 in ms
                        "identifier": {"doi": "10.1038/corr-pre"},
                        "type": "Corrected",
                    },
                },
                {
                    "type": "EXPRESSION OF CONCERN",
                    "content": {
                        "timestamp": 1706745600,  # 2024-02-01 in s
                        "identifier": {"pubmed": "39999999"},
                        "type": "Expression of Concern",
                    },
                },
                {
                    "type": "RETRACTED",
                    "content": {
                        "timestamp": 1797724800000,  # 2026-12-20 in ms (post-audit)
                        "identifier": {"doi": "10.1038/ret-post"},
                        "type": "Retracted",
                    },
                },
            ],
        }
        pre = parse_pubpeer_feedback(fb, audit_published_date="2026-12-10")
        self.assertEqual(pre["comment_count"], 3)
        self.assertIn("pubpeer_or_public_critique", pre["kinds"])
        self.assertIn("published_correction", pre["kinds"])
        self.assertIn("expression_of_concern", pre["kinds"])
        self.assertNotIn("retraction", pre["kinds"])
        self.assertEqual(pre["earliest_date"], "2024-01-01")
        self.assertIn("https://pubpeer.com/publications/ABCD1234", pre["sources"])
        self.assertIn("https://doi.org/10.1038/corr-pre", pre["sources"])
        self.assertIn("https://pubmed.ncbi.nlm.nih.gov/39999999/", pre["sources"])
        self.assertNotIn("https://doi.org/10.1038/ret-post", pre["sources"])

        # 2. Post-audit comment cutoff excludes thread, preserves older ERRATUM if present
        fb_post = {
            "id": "10.1038/example2",
            "total_comments": 2,
            "last_commented_at": "2026-12-20 00:00:00",
            "url": "https://pubpeer.com/publications/EFGH5678",
            "updates": [
                {
                    "type": "ERRATUM",
                    "content": {
                        "timestamp": 1704067200,  # 2024-01-01 in s
                        "identifier": {"doi": "10.1038/err-pre"},
                        "type": "Erratum",
                    },
                }
            ],
        }
        post_cut = parse_pubpeer_feedback(fb_post, audit_published_date="2026-12-10")
        self.assertEqual(post_cut["comment_count"], 0)
        self.assertEqual(post_cut["kinds"], ["published_correction"])
        self.assertIn("https://pubpeer.com/publications/EFGH5678", post_cut["sources"])
        self.assertEqual(parse_pubpeer_feedback(None)["kinds"], [])

    def test_fetch_pubpeer_feedback_retries_on_429(self) -> None:
        hdrs = email.message.Message()
        hdrs["Retry-After"] = "3"
        err_429 = urllib.error.HTTPError(
            "https://pubpeer.com/v3/publications", 429, "Too Many Requests", hdrs, io.BytesIO(b"")
        )
        ok_payload = json.dumps(
            {"status": "good", "feedbacks": [{"id": "10.1038/test", "total_comments": 2}]}
        ).encode("utf-8")

        class _Resp:
            def __enter__(self) -> "_Resp":
                return self

            def __exit__(self, *args: object) -> None:
                return None

            def read(self) -> bytes:
                return ok_payload

        with mock.patch("prior_scrutiny.urllib.request.urlopen", side_effect=[err_429, _Resp()]) as m_open:
            with mock.patch("prior_scrutiny.time.sleep") as m_sleep:
                res, ok = fetch_pubpeer_feedback(["10.1038/TEST"], timeout=10, max_retries=2)
        self.assertTrue(ok)
        self.assertEqual(m_open.call_count, 2)
        m_sleep.assert_called_once_with(4.0)
        self.assertIn("10.1038/test", res)
        self.assertEqual(res["10.1038/test"]["total_comments"], 2)

    def test_extract_jats_prior_notices(self) -> None:
        xml = """
        <article><front><article-meta>
          <related-article related-article-type="retracted-article" xlink:href="10.1000/ret-1"/>
          <related-article related-article-type="corrected-article" xlink:href="10.1000/corr-1"/>
        </article-meta></front></article>
        """
        res = extract_jats_prior_notices(xml)
        self.assertEqual(res["kinds"], ["retraction", "published_correction"])
        self.assertIn("https://doi.org/10.1000/ret-1", res["sources"])
        self.assertIn("https://doi.org/10.1000/corr-1", res["sources"])
        self.assertEqual(extract_jats_prior_notices("")["kinds"], [])

    def test_resolve_prior_scrutiny_precedence_and_sources(self) -> None:
        # Clean unflagged paper
        none_res = resolve_prior_scrutiny(
            {"overall_verdict": "REPRODUCED_CLEAN"},
            work_meta={"title": "Clean Paper", "stratum": "stratified_random", "is_retracted": False},
        )
        self.assertFalse(none_res["flagged"])
        self.assertEqual(none_res["status"], "")

        # Registry EOC + explicit published correction -> EOC outranks prior_scrutiny
        eoc_res = resolve_prior_scrutiny(
            {
                "overall_verdict": "FINDING_CONFIRMED",
                "prior_scrutiny": {
                    "status": "prior_scrutiny",
                    "kinds": ["published_correction"],
                    "earliest_date": "2024-03-01",
                    "sources": ["https://doi.org/10.1000/corr"],
                },
            },
            registry_entry={
                "status": "eoc_prior",
                "kinds": ["expression_of_concern"],
                "earliest_date": "2024-02-01",
                "sources": ["https://doi.org/10.1000/eoc"],
                "summary": "Publisher Expression of Concern issued prior to audit.",
            },
        )
        self.assertTrue(eoc_res["flagged"])
        self.assertEqual(eoc_res["status"], "eoc_prior")
        self.assertEqual(eoc_res["earliest_date"], "2024-02-01")
        self.assertIn("https://doi.org/10.1000/corr", eoc_res["sources"])
        self.assertIn("https://doi.org/10.1000/eoc", eoc_res["sources"])

        # Retraction outranks EOC & nominated stratum
        ret_res = resolve_prior_scrutiny(
            {"overall_verdict": "REPRODUCED_CLEAN"},
            registry_entry={"status": "eoc_prior", "kinds": ["expression_of_concern"]},
            work_meta={"title": "Retracted: Study X", "is_retracted": True, "stratum": "nominated"},
        )
        self.assertTrue(ret_res["flagged"])
        self.assertEqual(ret_res["status"], "retracted_prior")
        self.assertEqual(ret_res["css_class"], "is-retracted-prior")
        self.assertIn("nominated_under_suspicion", ret_res["kinds"])

    def test_render_audit_and_render_site_integration(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cat_dir = root / "catalog"
            cat_dir.mkdir(parents=True, exist_ok=True)
            (cat_dir / "works.json").write_text(json.dumps({"works": []}), encoding="utf-8")
            (cat_dir / "tracks.json").write_text(
                json.dumps(
                    {
                        "tracks": [
                            {"id": "nutrition", "name": "Nutrition"},
                            {"id": "clinical-trials", "name": "Clinical Trials"},
                        ]
                    }
                ),
                encoding="utf-8",
            )
            (cat_dir / "prior_scrutiny.json").write_text(
                json.dumps(
                    {
                        "entries": {
                            "nutr-ret1": {
                                "work_id": "nutr-ret1",
                                "doi": "10.1000/nutr-ret1",
                                "status": "retracted_prior",
                                "kinds": ["retraction", "retraction_watch_notice"],
                                "earliest_date": "2020-06-05",
                                "summary": "Retracted on 2020-06-05 prior to audit.",
                                "sources": ["https://doi.org/10.1000/retraction-notice"],
                            },
                            "clin-scr1": {
                                "work_id": "clin-scr1",
                                "doi": "10.1000/clin-scr1",
                                "status": "prior_scrutiny",
                                "kinds": ["pubpeer_or_public_critique", "published_correction", "nominated_under_suspicion"],
                                "earliest_date": "2025-11-01",
                                "summary": "Correction issued before nominated audit.",
                                "sources": [
                                    "https://doi.org/10.1000/correction-notice",
                                    "https://pubpeer.com/publications/ABCD1234",
                                ],
                            },
                        }
                    }
                ),
                encoding="utf-8",
            )

            bundles = [
                ("nutr-ret1", "nutrition", "REPRODUCED_CLEAN", "REPRODUCED_CLEAN", "stratified_random"),
                ("clin-scr1", "clinical-trials", "FINDING_CONFIRMED", "DECISION_P_MISMATCH", "nominated"),
                ("clin-nov1", "clinical-trials", "FINDING_CONFIRMED", "DECISION_P_MISMATCH", "stratified_random"),
            ]
            for wid, track, verdict, code, stratum in bundles:
                ad = root / "audits" / wid
                ad.mkdir(parents=True, exist_ok=True)
                meta = {
                    "title": f"Study {wid}",
                    "doi": f"10.1000/{wid}",
                    "pmcid": wid.upper(),
                    "journal_name": "Journal of Tests",
                    "journal_issn": "1234-5678",
                    "subfield": "Medicine",
                    "stratum": stratum,
                    "authors": [{"name": "Jane Doe", "orcid": "0000-0002-0000-0001"}],
                    "institutions": [{"name": "Test Institute", "ror": "012345678"}],
                }
                (ad / "proof.json").write_text(
                    json.dumps(
                        {
                            "work_id": wid,
                            "track": track,
                            "overall_verdict": verdict,
                            "plain_summary": f"Summary for {wid}.",
                            "work_meta": meta,
                            "checks": [{"id": "c1", "claimed_verdict": code}],
                        }
                    ),
                    encoding="utf-8",
                )
                (ad / "manifest.json").write_text(
                    json.dumps(
                        {
                            "work_id": wid,
                            "track": track,
                            "overall_verdict": verdict,
                            "published_at_utc": "2026-12-14T00:00:00Z",
                            "stratum": stratum,
                            "work_meta": meta,
                        }
                    ),
                    encoding="utf-8",
                )
                (ad / "source_snapshot.json").write_text(json.dumps({"sources": []}), encoding="utf-8")
                (ad / "report.md").write_text("## Findings\n\nDetailed audit report.\n", encoding="utf-8")

            ret_html = render_audit(root, "nutr-ret1").read_text(encoding="utf-8")
            self.assertIn('class="prior-scrutiny-badge is-retracted-prior"', ret_html)
            self.assertIn('class="prior-scrutiny-strip is-retracted-prior"', ret_html)
            self.assertIn("Retracted prior to audit", ret_html)
            self.assertIn("https://doi.org/10.1000/retraction-notice", ret_html)

            nov_html = render_audit(root, "clin-nov1").read_text(encoding="utf-8")
            self.assertNotIn('<span class="prior-scrutiny-badge', nov_html)
            self.assertNotIn('<div class="prior-scrutiny-strip', nov_html)

            scr_html = render_audit(root, "clin-scr1").read_text(encoding="utf-8")
            self.assertIn("https://pubpeer.com/publications/ABCD1234", scr_html)
            self.assertIn(">PubPeer thread</a>", scr_html)

            render_site(root)
            idx_html = (root / "docs" / "index.html").read_text(encoding="utf-8")
            audits_html = (root / "docs" / "audits" / "index.html").read_text(encoding="utf-8")

            jsonl_rows = {
                row["work_id"]: row
                for row in (
                    json.loads(ln)
                    for ln in (root / "docs" / "data" / "audits.jsonl").read_text(encoding="utf-8").splitlines()
                    if ln.strip()
                )
            }
            self.assertTrue(jsonl_rows["nutr-ret1"]["prior_scrutiny_flagged"])
            self.assertEqual(jsonl_rows["nutr-ret1"]["prior_scrutiny_status"], "retracted_prior")
            self.assertTrue(jsonl_rows["clin-scr1"]["prior_scrutiny_flagged"])
            self.assertEqual(jsonl_rows["clin-scr1"]["prior_scrutiny_status"], "prior_scrutiny")
            self.assertFalse(jsonl_rows["clin-nov1"]["prior_scrutiny_flagged"])

            with (root / "docs" / "data" / "by_journal.csv").open("r", encoding="utf-8") as fh:
                jrows = list(csv.DictReader(fh))
            self.assertEqual(jrows[0]["prior_scrutiny_papers"], "2")

            self.assertIn('<option value="prior:any">Any prior retraction, EOC, or scrutiny (2)</option>', idx_html)
            self.assertIn('<option value="prior:retracted_prior">Retracted prior to audit (1)</option>', idx_html)
            self.assertIn('<option value="prior:prior_scrutiny">Prior correction or public scrutiny (1)</option>', idx_html)
            self.assertIn('<option value="prior:none">No prior scrutiny documented (1)</option>', idx_html)
            self.assertIn("Prior retraction, EOC, or scrutiny", idx_html)

            self.assertIn('data-prior-scrutiny="retracted_prior" data-prior-scrutiny-flagged="1"', audits_html)
            self.assertIn('<span class="prior-mark is-retracted-prior"', audits_html)
            self.assertIn('<span class="prior-mark is-prior-scrutiny"', audits_html)


if __name__ == "__main__":
    unittest.main()
