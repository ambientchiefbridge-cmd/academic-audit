"""One effective view for pages, rollups, notifications and syndication."""
from functools import lru_cache
import hashlib
import json
from pathlib import Path

PASS = "REPRODUCED_CLEAN"
FIND = "FINDING_CONFIRMED"
REVIEW = "REVIEW_REQUIRED"


@lru_cache(maxsize=4)
def _index(root, edition, digest):
    raw = (root/"docs"/"data"/("replay-"+edition)/"index.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError("Reassessment index digest mismatch")
    return json.loads(raw)["entries"]


def lookup(root, wid, manifest):
    pointer = Path(root)/"docs"/"data"/"replay.json"
    if not pointer.is_file():
        return {}
    p = json.loads(pointer.read_bytes())
    entry = _index(Path(root),p["edition"],p["sha256"]).get(wid)
    if not entry:
        return {}
    if not entry["seal_matches"] or entry["payload_sha256"]!=manifest.get("payload_sha256"):
        return {"effective":REVIEW, "reasons":["Reassessment does not match the archived payload."]}
    return {**entry, "edition":p["edition"]}


def effective(root, wid, proof, manifest, rebuttals):
    item = lookup(root,wid,manifest)
    view = dict(proof)
    view["overall_verdict"] = item.get("effective") or proof.get("overall_verdict") or manifest.get("overall_verdict")
    checks = [c for c in proof.get("checks",[]) if "verified_ids" not in item or c["id"] in item["verified_ids"]]
    for new in item.get("additions",[]):
        checks.append({"id":new["id"],"check_type":new["family"],"claimed_verdict":new["result"]})
    if item and item.get("verified",0)<item.get("total",0) and view["overall_verdict"]==PASS:
        view["plain_summary"]=(f"{item['verified']} of {item['total']} saved checks reproduced with matching evidence. "
                              "The remaining checks need review. See the dated check results for individual dispositions.")
    if item.get("summary"):
        view["plain_summary"]=item["summary"]
        if view["overall_verdict"]==FIND:
            view.update(headline_finding_impact="does_not_affect_headline",severity_tier="tier2_table_arithmetic")
    cleared = set()
    for rb in rebuttals:
        if rb.get("claimed_outcome")!="AUDIT_SUPERSEDED_BY_COUNTERPROOF" or rb.get("rebuttal_type")!="counter_proof":
            continue
        ev = rb.get("evidence") or {}
        for c in checks:
            if (ev.get("target_check_id") and ev["target_check_id"]==c.get("id") and
                    c.get("check_type")==ev.get("check_type") and c.get("claimed_verdict")!=PASS):
                cleared.add(c["id"])
    remaining = [c for c in checks if c.get("id") not in cleared]
    superseded = bool(cleared) and not any(c.get("claimed_verdict")!=PASS for c in remaining)
    if superseded:
        view["overall_verdict"] = PASS if len(remaining)>=2 and view["overall_verdict"]!=REVIEW else REVIEW
    if cleared:
        view.update(plain_summary="Counter-proof resolved "+", ".join(sorted(cleared))+". See the remaining checks and original record below.",
                    headline_finding_impact="unclear")
        view.pop("severity_tier",None)
    if view["overall_verdict"]==REVIEW:
        view["plain_summary"]="Review required. "+" ".join(item.get("reasons",[]))+" The original report is preserved."
        view.pop("severity_tier",None)
    view["checks"]=remaining
    return view,item,superseded


def metadata(item,view):
    return {**{k:item[k] for k in ("edition","verified","total","reasons") if k in item},
            "check_ids":[c.get("id") for c in view.get("checks",[])],
            "primary_result":next((c["status"] for c in view.get("examination_inventory",[]) if c.get("role")=="primary"),"unassessed")}
