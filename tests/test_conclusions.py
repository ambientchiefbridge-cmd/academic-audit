from collections import Counter
import json
from pathlib import Path
import sys
import unittest

from scipy.stats import chi2, f, fisher_exact, norm, t

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from conclusion_reviews import verify
from recheck_conclusions import distribution_test, overlaps


class ConclusionTests(unittest.TestCase):
    def test_original_group(self):
        pointer = json.loads((ROOT / "docs/data/replay.json").read_bytes())
        if pointer["edition"] != "2026-12-15":
            self.skipTest("Later edition active")
        entries = verify(ROOT)
        self.assertEqual(Counter(d["conclusion"] for d in entries.values()), dict(overturned=7, weakened=23, intact=2))
        self.assertEqual(Counter(c["status"] for r in entries.values() for c in r["checks"].values()),
                         dict(reproduced=104, provisional=2))
        self.assertEqual({w for w,v in entries.items() if v["conclusion"]=="intact"},
                         {"nutr-pmc10991684","educ-pmc3433302"})
        self.assertEqual(round((85/121 - 172/320)*100, 1),16.5)

    def test_different_decisions(self):
        self.assertAlmostEqual(2*t.sf(1.479,79.83), .143, places=3)
        self.assertAlmostEqual(2*norm.sf(.676), .499, places=3)
        self.assertGreater(fisher_exact([[30,3096],[13,3113]]).pvalue, .0015)
        self.assertGreater(2*t.sf(1.647,345),.05)
        self.assertLess(chi2.sf(24.99024,11),.01)
        self.assertLess(distribution_test().pvalue,.0001)
        self.assertLess(f.sf(3.57,3,1118),.05)
        self.assertGreater(f.sf(3.57,1,1118),.05)

    def test_failed_independence(self):
        self.assertEqual(list(overlaps().values()), [(957,1032),(1841,1889)])
