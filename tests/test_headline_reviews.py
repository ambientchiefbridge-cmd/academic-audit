from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

from scipy.stats import f, norm, t

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs" / "data"
sys.path.insert(0, str(ROOT / "tools"))
from assessment import apply_headline, effective, headlines, metadata
from headline_impact import resolve_headline_impact
from impact_ledger import verify


class HeadlineReviews(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pointer = json.loads((DATA / "replay.json").read_bytes())
        if cls.pointer["edition"] != "2026-12-15":
            raise unittest.SkipTest("Later edition active")
        cls.entries = headlines(DATA, cls.pointer)["entries"]

    def test_complete_previous_cohort(self):
        self.assertEqual(verify(ROOT), self.entries)
        previous = json.loads((DATA / "reviews-2026-12-15/index.json").read_bytes())["entries"]
        changed = {w for w, r in previous.items() if r["original"] != r["effective"]}
        self.assertEqual(len(changed), 14)
        self.assertEqual(changed, {w for w,r in self.entries.items() if r["new_finding"]})
        self.assertTrue(all(self.entries[w]["status"] == "does_not_affect_headline" for w in changed))
        self.assertEqual(Counter(r["impact_type"] for r in self.entries.values()),
                         dict(contained=191, decision=13, qualification=18, magnitude=1))
        self.assertEqual(len(set(r["reason"] for r in self.entries.values())), 223)

    def test_digest_and_version(self):
        for key in ["reviews_sha256", "headline_sha256", "sha256"]:
            with self.assertRaises(ValueError):
                headlines(DATA, {**self.pointer, key:"mismatch"})

    def test_review_requires_active_finding_and_linked_claim(self):
        wid = "psyc-pmc11404365"
        folder = ROOT / "audits" / wid
        proof = json.loads((folder / "proof.json").read_bytes())
        manifest = json.loads((folder / "manifest.json").read_bytes())
        sealed = deepcopy(proof)
        view, item, _ = effective(ROOT, wid, proof, manifest, [])
        self.assertEqual(resolve_headline_impact(view)["status"], "affects_headline")
        self.assertEqual(proof, sealed)
        self.assertIn(".143", view["headline_finding_note"])
        before, _, _ = effective(ROOT, wid, proof, manifest, [], include_headline=False)
        self.assertEqual(resolve_headline_impact(before)["status"], "unclear")
        for key in ("check_id", "primary_claim", "verbatim_quote", "corrected_result", "reviewed_by"):
            with self.assertRaises(ValueError):
                apply_headline(deepcopy(before), {**item["headline"],key:""})
        self.assertFalse(apply_headline(before, {**item["headline"], "findings":{"other":"x"}}))
        self.assertEqual(resolve_headline_impact(before)["status"], "unclear")

    def test_partial_counterproof_retires_previous_impact(self):
        wid = "alzh-pmc3498958"
        folder = ROOT / "audits" / wid
        proof = json.loads((folder / "proof.json").read_bytes())
        manifest = json.loads((folder / "manifest.json").read_bytes())
        rb = {"claimed_outcome":"AUDIT_SUPERSEDED_BY_COUNTERPROOF", "rebuttal_type":"counter_proof",
              "evidence":{"target_check_id":"chk-1", "check_type":"nhst"}}
        view, item, superseded = effective(ROOT, wid, proof, manifest, [rb])
        self.assertFalse(superseded)
        self.assertNotIn("headline_review", metadata(item, view))
        self.assertEqual(resolve_headline_impact(view)["status"], "unclear")

    def test_key_calculations(self):
        self.assertLess(-.0536 + norm.isf(.005) * .0149, 0)
        self.assertLess(.004, .01)
        self.assertAlmostEqual(f.sf(3.401, 1, 8), .1024, places=4)
        self.assertAlmostEqual(2 * t.sf(1.479, 79.83), .143, places=3)
        self.assertAlmostEqual(f.sf(2.01, 1, 691), .157, places=3)
        self.assertLess(f.sf(10.59, 1, 505), .002)
        self.assertLess(f.sf(33.09, 1, 505), .000001)
        self.assertEqual(round(100 * 85 / 121 - 53.8, 1), 16.4)
        self.assertEqual(round(100 * (23.4 / 16.4 - 1)), 43)
