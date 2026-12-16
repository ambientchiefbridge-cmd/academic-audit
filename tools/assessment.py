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


@lru_cache(maxsize=4)
def _reviews(path, digest):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError("Review ledger digest mismatch")
    return json.loads(raw)


def reviews(data, pointer):
    """Only attach a completed review to the exact replay it resolves."""
    if not pointer.get("reviews_sha256"):
        return {}
    path = data / ("reviews-" + pointer["edition"]) / "index.json"
    ledger = _reviews(path, pointer["reviews_sha256"])
    if ledger["edition"] != pointer["edition"] or ledger["replay_index_sha256"] != pointer["sha256"]:
        raise ValueError("Review ledger refers to a different reassessment")
    return ledger


def headlines(data, pointer):
    """Bind the interpretation to both stages of the dated review."""
    if not pointer.get("headline_sha256"):
        return {}
    path = data / ("headline-" + pointer["edition"]) / "index.json"
    ledger = _reviews(path, pointer["headline_sha256"])
    if (ledger["edition"] != pointer["edition"] or ledger["replay_index_sha256"] != pointer["sha256"]
            or ledger["reviews_sha256"] != pointer.get("reviews_sha256")):
        raise ValueError("Headline decisions refer to different review inputs")
    return ledger


CONCLUSIONS = {"overturned":"Claim overturned", "weakened":"Claim weakened", "intact":"Headline intact"}


def conclusions(data, pointer):
    if not pointer.get("conclusions_sha256"):
        return {}
    ledger = _reviews(data / ("conclusions-" + pointer["edition"]) / "index.json", pointer["conclusions_sha256"])
    if ledger["edition"] != pointer["edition"] or ledger["headline_sha256"] != pointer["headline_sha256"]:
        raise ValueError("Conclusions refer to a different headline review")
    return ledger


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
    item = {**entry, "edition":p["edition"]}
    ledger = reviews(pointer.parent, p)
    review = ledger.get("entries", {}).get(wid)
    if review:
        if entry["effective"] != REVIEW or review["payload_sha256"] != entry["payload_sha256"]:
            raise ValueError("Review no longer applies to " + wid)
        item["review"] = {**review, "completed_at_utc":ledger["completed_at_utc"]}
    impact = headlines(pointer.parent, p)
    decision = impact.get("entries", {}).get(wid)
    if decision:
        if decision["payload_sha256"] != entry["payload_sha256"]:
            raise ValueError("Stale headline review for " + wid)
        item["headline"] = {**decision, "completed_at_utc":impact["completed_at_utc"],
                            "reviewed_by":impact["reviewed_by"]}
        ledger = conclusions(pointer.parent, p)
        result = ledger.get("entries", {}).get(wid)
        if result:
            if (result["payload_sha256"] != entry["payload_sha256"] or decision["status"] != "affects_headline"
                    or {k:v["result"] for k,v in result["checks"].items()} != decision["findings"]):
                raise ValueError("Stale conclusion review for " + wid)
            item["headline"].update(followup=result, completed_at_utc=ledger["completed_at_utc"],
                                    status=result["status"], reason=result["reason"],
                                    impact_type=result["conclusion"], corrected_result=result["reason"])
    return item


def apply_headline(view, decision):
    """Attach reviewed evidence only while every implicated finding still stands."""
    findings = {c["id"]:c["claimed_verdict"] for c in view["checks"] if c["claimed_verdict"] != PASS}
    if view["overall_verdict"] != FIND or not findings or findings != decision["findings"]:
        return False
    followup = decision.get("followup", {})
    if followup.get("summary"):
        view["plain_summary"] = followup["summary"]
    if decision["status"] == "affects_headline":
        from headline_impact import resolve_headline_impact
        evidence = {k:decision[k] for k in ("check_id", "primary_claim", "corrected_result", "reason", "reviewed_by")}
        # This is a separate article locator from the later review. Leave the sealed checks untouched.
        locator = {k:decision[k] for k in ("source_id", "source_sha256", "location", "verbatim_quote")}
        checks = [{**c, "additional_locators":[*c.get("additional_locators", []), locator]}
                  if c["id"] == evidence["check_id"] else c for c in view["checks"]]
        candidate = dict(view, checks=checks, headline_evidence=evidence, headline_finding_impact=decision["status"])
        if resolve_headline_impact(candidate)["status"] != decision["status"]:
            raise ValueError("Incomplete headline evidence for " + decision["title"])
        view.update(checks=checks, headline_evidence=evidence, severity_tier="tier1_headline_structural")
    elif decision["status"] != "does_not_affect_headline":
        raise ValueError("Unknown headline decision")
    view.update(headline_finding_impact=decision["status"], headline_finding_note=decision["reason"])
    if decision.get("bibliography"):
        view["work_meta"] = {**decision["bibliography"], **(view.get("work_meta") or {})}
    return True


def effective(root, wid, proof, manifest, rebuttals, *, include_headline=True):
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
    review = item.get("review")
    if review:
        accepted = review["accepted"]
        checks = [{**c, "claimed_verdict":accepted[c["id"]]} for c in proof["checks"] if c["id"] in accepted]
        for extra in item["additions"] + review["additions"]:
            if extra["id"] in accepted:
                checks.append({"id":extra["id"], "check_type":extra["family"], "claimed_verdict":accepted[extra["id"]]})
        view.update(overall_verdict=review["effective"], plain_summary=review["summary"],
                    headline_finding_impact="unclear", headline_finding_note="")
        findings = set(accepted.values()) - {PASS}
        view["severity_tier"] = ("tier3_minor_rounding" if findings == {"MINOR_NHST_DRIFT"}
                                else "tier2_table_arithmetic")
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
    if not (include_headline and not cleared and item.get("headline") and apply_headline(view, item["headline"])):
        item.pop("headline", None)
    return view,item,superseded


def metadata(item,view):
    followup = {}
    headline = item.get("headline")
    impact = {}
    if headline and view.get("headline_finding_note") == headline["reason"]:
        impact["headline_review"] = {k:headline[k] for k in
            ("completed_at_utc", "reviewed_by", "new_finding", "impact_type", "source_url", "source_version")}
        impact["headline_review"]["check_ids"] = list(headline["findings"])
        if headline.get("followup"):
            impact["headline_review"]["conclusion"] = headline["followup"]["conclusion"]
            impact["headline_review"]["claim"] = headline["followup"]["claim"]
    if item.get("review"):
        review = item["review"]
        followup = {"completed_at_utc":review["completed_at_utc"], "effective":review["effective"],
                    "excluded_ids":[cid for cid,d in review["decisions"].items() if d["result"] is None],
                    "additional_check_ids":[c["id"] for c in review["additions"]]}
    return {**impact, **({"review":followup} if followup else {}), **{k:item[k] for k in ("edition","verified","total","reasons") if k in item},
            "check_ids":[c.get("id") for c in view.get("checks",[])],
            "primary_result":next((c["status"] for c in view.get("examination_inventory",[]) if c.get("role")=="primary"),"unassessed")}
