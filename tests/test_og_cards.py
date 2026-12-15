#!/usr/bin/env python3
"""Unit tests for per-audit Open Graph / X social preview card generation and caching."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from render_audit import render_audit  # noqa: E402
from render_site import render_site  # noqa: E402
from render_social_cards import (  # noqa: E402
    AUDIT_CARD_STYLE_VER,
    _extract_lead_author_line,
    _format_finding_badge_line,
)


class TestAuditSocialCards(unittest.TestCase):
    def test_lead_author_and_finding_label_helpers(self) -> None:
        self.assertEqual(
            _extract_lead_author_line({"authors": [{"name": "Alice Smith", "position": "first"}]}),
            "Lead author: Alice Smith",
        )
        self.assertEqual(
            _extract_lead_author_line(
                {
                    "authors": [
                        {"name": "Wang T", "position": "first"},
                        {"name": "Li S", "position": "last"},
                    ]
                }
            ),
            "Lead author: Wang T et al.",
        )
        self.assertEqual(
            _extract_lead_author_line({"authors": [], "institutions": [{"name": "Test University"}]}),
            "Institution: Test University",
        )
        self.assertEqual(
            _extract_lead_author_line({"work_id": "clin-123"}),
            "Audit ID: clin-123",
        )

        self.assertEqual(
            _format_finding_badge_line({"verdict_codes": ["REPRODUCED_CLEAN"]}, True),
            "Selected checks passed",
        )
        self.assertEqual(
            _format_finding_badge_line(
                {"verdict_codes": ["CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY", "REPRODUCED_CLEAN"]},
                False,
            ),
            "Correlation / OLS mismatch",
        )
        multi = _format_finding_badge_line(
            {"verdict_codes": ["DECISION_P_MISMATCH", "ARITHMETIC_IMPOSSIBILITY"]},
            False,
        )
        self.assertEqual(multi, "Decision-flipping p-value error (+1 more)")
        self.assertNotIn("_", multi)

    def test_audit_og_card_created_when_missing_preserved_when_existing_and_versioned_v3(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cat_dir = root / "catalog"
            cat_dir.mkdir(parents=True, exist_ok=True)
            (cat_dir / "works.json").write_text(json.dumps({"works": []}), encoding="utf-8")
            (cat_dir / "tracks.json").write_text(
                json.dumps({"tracks": [{"id": "education-policy", "name": "Education Policy"}]}),
                encoding="utf-8",
            )

            wids = ["educ-card1", "educ-sup1"]
            for wid in wids:
                ad = root / "audits" / wid
                ad.mkdir(parents=True, exist_ok=True)
                meta = {
                    "title": f"Study {wid}",
                    "doi": f"10.1000/{wid}",
                    "pmcid": wid.upper(),
                    "journal_name": "Education Journal",
                    "journal_issn": "1234-5678",
                    "subfield": "Education",
                    "stratum": "stratified_random",
                    "authors": [{"name": "Jane Doe", "orcid": "0000-0002-0000-0001"}],
                    "institutions": [{"name": "Test University", "ror": "012345678"}],
                }
                (ad / "proof.json").write_text(
                    json.dumps(
                        {
                            "work_id": wid,
                            "track": "education-policy",
                            "overall_verdict": "FINDING_CONFIRMED",
                            "plain_summary": f"Summary for {wid}.",
                            "work_meta": meta,
                            "checks": [{"id": "c1", "check_type":"nhst", "claimed_verdict": "DECISION_P_MISMATCH"}],
                        }
                    ),
                    encoding="utf-8",
                )
                (ad / "manifest.json").write_text(
                    json.dumps(
                        {
                            "work_id": wid,
                            "track": "education-policy",
                            "overall_verdict": "FINDING_CONFIRMED",
                            "published_at_utc": "2026-12-15T00:00:00Z",
                            "work_meta": meta,
                        }
                    ),
                    encoding="utf-8",
                )
                (ad / "source_snapshot.json").write_text(json.dumps({"sources": []}), encoding="utf-8")
                (ad / "report.md").write_text("## Findings\n\nDetailed report text.\n", encoding="utf-8")

            html_txt = render_audit(root, "educ-card1").read_text(encoding="utf-8")
            self.assertIn(
                f'<meta property="og:image" content="https://academicaudit.site/assets/audits/educ-card1.png?v={AUDIT_CARD_STYLE_VER}">',
                html_txt,
            )
            self.assertIn(
                f'<meta name="twitter:image" content="https://academicaudit.site/assets/audits/educ-card1.png?v={AUDIT_CARD_STYLE_VER}">',
                html_txt,
            )

            render_site(root)
            card1 = root / "docs" / "assets" / "audits" / "educ-card1.png"
            card2 = root / "docs" / "assets" / "audits" / "educ-sup1.png"
            self.assertTrue(card1.is_file())
            self.assertTrue(card2.is_file())
            with Image.open(card1) as im:
                self.assertEqual(im.size, (1200, 630))

            # Sentinel bytes in existing PNG must not be overwritten on subsequent render_site runs
            sentinel = b"SENTINEL_EXISTING_PNG"
            card1.write_bytes(sentinel)
            card2.write_bytes(sentinel)

            # Mark educ-sup1 superseded by rebuttal so only it regenerates
            reb_dir = root / "audits" / "educ-sup1" / "rebuttals" / "reb-1"
            reb_dir.mkdir(parents=True, exist_ok=True)
            (reb_dir / "rebuttal.json").write_text(
                json.dumps({"rebuttal_id": "reb-1", "rebuttal_type":"counter_proof", "evidence":{"target_check_id":"c1","check_type":"nhst"}, "claimed_outcome": "AUDIT_SUPERSEDED_BY_COUNTERPROOF"}),
                encoding="utf-8",
            )
            (reb_dir / "rebuttal.md").write_text("Counterproof.\n", encoding="utf-8")

            render_site(root)
            self.assertEqual(card1.read_bytes(), sentinel)
            self.assertNotEqual(card2.read_bytes(), sentinel)
            with Image.open(card2) as im2:
                self.assertEqual(im2.size, (1200, 630))

            # Explicit force_audit_cards=True must regenerate even untouched existing cards
            render_site(root, force_audit_cards=True)
            self.assertNotEqual(card1.read_bytes(), sentinel)
            with Image.open(card1) as im1_rebuilt:
                self.assertEqual(im1_rebuilt.size, (1200, 630))


if __name__ == "__main__":
    unittest.main()
