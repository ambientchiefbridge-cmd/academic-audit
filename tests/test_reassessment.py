from pathlib import Path
import json
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from assessment import effective
from calibrate import draw
from inventory import check_bindings, publication_requirements, validate_inventory
from forensics.claim_consistency import compare
from forensics.clinical_psych_algebra import verify_meta_analysis_recalculation
from forensics.registry_diff import verify_trial_registry_alignment
from forensics.regression_consistency import verify_regression_parameter
from forensics.stat_consistency import verify_nhst,verify_contingency


class Reassessment(unittest.TestCase):
    def test_regression_sign_reference_and_null(self):
        self.assertRaises(ValueError, verify_regression_parameter, beta=.161,se=.041,reported_p=.99)
        bad=verify_regression_parameter(beta=.161,se=.041,t_stat=-3.93,reported_p=.99,df_resid=100)
        self.assertEqual(len(bad["anomalies"]),2)
        self.assertTrue(verify_regression_parameter(beta=.161,se=.041,t_stat=3.93)["feasible"])
        self.assertFalse(verify_regression_parameter(beta=.161,se=.041,t_stat=999,reported_p=.99)["feasible"])

    def test_threshold_precision_and_tails(self):
        self.assertTrue(verify_nhst("z",1.94,.05,"<")["decision_flip"])
        self.assertTrue(verify_nhst("z",1.96,.05,"<")["p_consistent"])
        v=verify_nhst("f",3.987,.052,df1=1,df2=72,p_decimals=4)
        self.assertLess(max(v["p_interval"]),.05)
        self.assertTrue(v["decision_flip"])
        self.assertRaises(ValueError,verify_nhst,"z",2,.01,tails=1)
        self.assertTrue(verify_nhst("z",-2,.977,tails=1,alternative="greater")["p_consistent"])
        self.assertFalse(verify_nhst("r",.26,.01,"<",df1=72,alpha=.01)["p_consistent"])

    def test_comparator_required(self):
        self.assertRaises(ValueError,verify_contingency,[[1,2],[3,4]])
        self.assertRaises(ValueError,verify_trial_registry_alignment,{},{"primary_outcomes":["a"]})
        self.assertRaises(ValueError,verify_trial_registry_alignment,{},{"disclosed_in_paper":True})
        v=verify_contingency([[95,180],[33,60]],reported_percentages=[dict(count=128,denominator=368,reported_pct=0,decimals=1)])
        self.assertEqual(v["verdict_code"],"CONTINGENCY_MARGIN_IMPOSSIBILITY")

    def test_families(self):
        p=dict(raw_p=[.01,.03,.8],adjusted_p=[.03,.06,.8],family_size=3,complete_family=True,decimals=3)
        self.assertFalse(compare("holm",p)["differences"])
        self.assertEqual(compare("bh",p)["differences"],["1"])
        self.assertRaises(ValueError,compare,"bh",{**p,"family_size":4})
        self.assertTrue(compare("flow",dict(unit="pairs",reported_total=7,parts=[2,3],partition=True))["differences"])
        self.assertTrue(compare("margin",dict(direction="higher",lower=-.10,margin=-.10,bound_level=.95,
                         required_level=.95,reported_success=True))["differences"])
        self.assertTrue(compare("interaction",dict(independent_groups=True,se1=.1,se2=.1,estimate1=1,
                        estimate2=1,reported_p=.01,decimals=2))["differences"])
        self.assertTrue(compare("design",dict(specified={"cluster":"school"},implemented={"cluster":"pupil"}))["differences"])

    def test_outcomes_and_matching(self):
        x=dict(endpoint="pain",time="week 2",population="ITT",arm="a",role="primary")
        self.assertTrue(compare("endpoints",dict(specified=[x,x],published=[x]))["differences"])
        y=dict(**x,adjustment="crude",scale="absolute",unit="mg",value=2,location="table",decimals=1)
        z=dict(y,location="abstract",value=-2)
        self.assertTrue(compare("matched",dict(left=y,right=z))["differences"])
        self.assertRaises(ValueError,compare,"matched",dict(left=y,right=dict(z,unit="g")))

    def test_group_leakage_and_cardinality(self):
        data={"a":b"id,date\nx,2020-02-03\nx,2020-03-01\n","b":b"id,date\nx,2020-02-02\n"}
        p=dict(keys=["id"],left_source_id="a",right_source_id="b",iso_time="date")
        self.assertEqual(len(compare("split",p,data)["differences"]),2)
        self.assertEqual(compare("join",dict(p,reported_rows=2,unique_left=False,unique_right=True),data)["differences"],[])

    def test_meta_overlap(self):
        studies=[dict(trial_id="same",effect=1,se=.1),dict(trial_id="same",effect=1,se=.2)]
        result=verify_meta_analysis_recalculation(studies,reported_pooled_effect=1)
        self.assertEqual(result["verdict_code"],"INCONCLUSIVE")

    def test_bound_inputs(self):
        c={"id":"a","check_type":"nhst","params":{"reported_p":.001,"p_operator":"<","stat":3.2},
           "source_locator":{"verbatim_quote":"Sig = 0.001, F = 3.2"}}
        self.assertTrue(check_bindings(c))
        c["params"]["p_operator"]="="
        c["input_bindings"]={"stat":{"locator":0,"cell":"t2 r1 c2","literal":"3.2"}}
        self.assertFalse(check_bindings(c))
        c["params"]["stat"]=-3.2
        self.assertTrue(check_bindings(c))
        self.assertTrue(publication_requirements({"checks":[c]}))
        self.assertTrue(validate_inventory({"checks":[c]},"not counted"))

    def test_clearing_only_one(self):
        p={"overall_verdict":"FINDING_CONFIRMED","checks":[{"id":i,"check_type":"nhst",
                   "claimed_verdict":"DECISION_P_MISMATCH"} for i in ("a","b")]}
        rb={"rebuttal_type":"counter_proof","claimed_outcome":"AUDIT_SUPERSEDED_BY_COUNTERPROOF",
            "evidence":{"target_check_id":"a","check_type":"nhst"}}
        with tempfile.TemporaryDirectory() as temp:
            view,_,superseded=effective(Path(temp),"example",p,{},[rb])
            self.assertFalse(superseded)
            self.assertEqual([c["id"] for c in view["checks"]],["b"])
            self.assertEqual(view["overall_verdict"],"FINDING_CONFIRMED")

    def test_frozen_draw(self):
        rows=list(draw({"s":["a","b","c","d"]},"seed",2))
        self.assertEqual(sum(r[-1] for r in rows),2)
        self.assertEqual(rows,list(draw({"s":["d","a","b","c"]},"seed",2)))
        self.assertTrue(all(r[4]==.5 for r in rows))
