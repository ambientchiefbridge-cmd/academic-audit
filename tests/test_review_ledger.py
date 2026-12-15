from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

import numpy as np
from scipy.stats import norm, t, fisher_exact

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs/data"
sys.path.insert(0, str(ROOT / "tools"))
from assessment import effective, reviews
from review_count_model import poisson
from review_ledger import validate_entry, verify


class ReviewChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ledger = json.loads((DATA / "reviews-2026-12-15/index.json").read_bytes())

    def test_coverage(self):
        entries = self.ledger["entries"]
        self.assertEqual(len(entries), 99)
        self.assertEqual(sum(len(x["decisions"]) for x in entries.values()), 251)
        self.assertEqual(sum(x["effective"] == "FINDING_CONFIRMED" for x in entries.values()), 47)
        self.assertEqual(sum(x["effective"] == "REPRODUCED_CLEAN" for x in entries.values()), 52)
        if json.loads((DATA / "replay.json").read_bytes())["edition"] == "2026-12-15":
            self.assertEqual(entries, verify(ROOT))

    def test_no_partial_or_silent_changes(self):
        w = "educ-pmc8545464"
        entry = self.ledger["entries"][w]
        replay = json.loads((DATA / "replay-2026-12-15" / (w + ".json")).read_bytes())
        for key in ["decisions", "accepted"]:
            damaged = deepcopy(entry)
            damaged[key].popitem()
            self.assertRaises(ValueError, validate_entry, w, damaged, replay)
        self.assertNotIn("chk-5", entry["accepted"])
        pointer = dict(edition="2026-12-15", reviews_sha256="missing", sha256=self.ledger["replay_index_sha256"])
        self.assertRaises(ValueError, reviews, DATA, pointer)

    def test_completed_review_preserves_source(self):
        if json.loads((DATA / "replay.json").read_bytes())["edition"] != "2026-12-15":
            self.skipTest("Later edition active")
        wid = "clin-pmc4452757"
        folder = ROOT / "audits" / wid
        proof = json.loads((folder / "proof.json").read_bytes())
        manifest = json.loads((folder / "manifest.json").read_bytes())
        view, replay, _ = effective(ROOT, wid, proof, manifest, [])
        self.assertEqual(proof["overall_verdict"], "REPRODUCED_CLEAN")
        self.assertEqual(replay["effective"], "REVIEW_REQUIRED")
        self.assertEqual(view["overall_verdict"], "FINDING_CONFIRMED")
        self.assertEqual(view["checks"][-1]["id"], "review-interval-label")
        manifest["payload_sha256"] = "new"
        self.assertEqual(effective(ROOT, wid, proof, manifest, [])[0]["overall_verdict"], "REVIEW_REQUIRED")

    def test_arm_only_fit(self):
        y = np.array([1., 2., 3., 1., 6., 5.])
        means, cov = poisson(y, np.repeat(np.eye(2), 3, axis=0))
        np.testing.assert_allclose(means, [2., 4.])
        np.testing.assert_allclose(means**2 * cov.diagonal(), [2/9, 14/9])
        model = self.ledger["entries"]["psyc-pmc10545115"]["model"]
        self.assertEqual(sum(a["n"] for a in model["arms"].values()), 3518)
        for name, a in model["arms"].items():
            self.assertEqual(round(a["mean"], 1), a["printed_mean"])
            self.assertAlmostEqual(a["robust_se"], a["sd"] * np.sqrt(a["n"] - 1) / a["n"], places=6)
            if name in {"warning", "tax"}:
                self.assertLess(a["max_width_hc0_hc1_log"], a["minimum_printed_width"])
            else:
                self.assertTrue(a["matches_at_one_decimal"])

    def test_direction_and_correction(self):
        for wid in ["psyc-pmc13559156", "psyc-pmc13759068"]:
            checks = json.loads((ROOT / "audits" / wid / "proof.json").read_bytes())["checks"]
            if wid.endswith("13559156"):
                corrected = [min(1, 4 * t.cdf(c["params"]["stat"], 38)) for c in checks]
                self.assertEqual(np.round(corrected, 2).tolist(), [.80, 1., .32, .02])
            else:
                for c in checks:
                    p = c["params"]
                    self.assertAlmostEqual(t.isf(p["reported_p"], 48), p["stat"], delta=.05 if p["stat"]==15.7 else .005)

    def test_precision_and_thresholds(self):
        self.assertAlmostEqual(fisher_exact([[7, 4], [3, 33]]).pvalue, .0004755, places=7)
        self.assertGreater(t.sf(4.035, 531), .00001)
        self.assertGreater(2 * t.sf(1.625, 151), .10)
        self.assertLess(.2225/.0925, 2.425)
        for z in [2.23, 2.41, 2.37]:
            self.assertGreater(2 * norm.sf(z + .005), .01)
        half = .08756 * t.isf(.025, 14) / t.isf(.0107/2, 14)
        self.assertEqual(np.round([.08756 - half, .08756 + half], 3).tolist(), [.024, .151])

    def test_joint_log_rounding(self):
        # A single latent log OR must explain both limits and the reported P simultaneously.
        for m, lo, hi, p in [(1.47, 1.38, 1.57, 4.2e-31), (1.30, 1.17, 1.45, 2.4e-6),
                             (1.63, 1.34, 1.98, 1.26e-6), (1.47, 1.26, 1.70, 4.46e-7),
                             (1.47, 1.26, 1.70, 4.5e-8)]:
            k = norm.isf(.025)/norm.isf(p/2)
            low = max(m-.005, (lo-.005)**(1/(1-k)), (hi-.005)**(1/(1+k)))
            high = min(m+.005, (lo+.005)**(1/(1-k)), (hi+.005)**(1/(1+k)))
            self.assertEqual(low < high, p != 4.5e-8)
