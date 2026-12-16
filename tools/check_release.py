"""Check a generated release and optionally rebuild all article pages from effective records."""
from __future__ import annotations
import argparse
import hashlib
import html
import json
import re
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify_layout(docs, work_ids):
    """Ensure that every published page has its navigation, assets and local targets."""
    import site_layout as layout
    pages = {"index.html", "help/index.html"}
    pages.update(f"{slug}/index.html" for slug, _, _ in layout.PRIMARY + layout.DIRECTORIES + layout.PROJECT)
    pages.update(f"audits/{wid}/index.html" for wid in work_ids)
    require(pages == {p.relative_to(docs).as_posix() for p in docs.rglob("*.html")},
            "Missing or unexpected page in the published site")
    for asset in layout.ASSETS:
        source = Path(layout.__file__).parent / "site_assets" / asset
        require(source.read_bytes() == (docs / "assets" / asset).read_bytes(), f"Stale public asset {asset}")
    for path in pages:
        page = (docs / path).read_text(encoding="utf-8")
        depth = path.count("/")
        prefix = "../" * depth
        css = "report.css" if depth == 2 else "directory.css"
        for marker in ('class="site-header"', 'class="site-footer"', 'id="main"', 'id="top"',
                       f'href="{prefix}assets/{css}"', f'href="{prefix}assets/academic.css"',
                       f'src="{prefix}assets/navigation.js"'):
            require(page.count(marker) == 1, f"{path} missing or duplicate {marker}")
        if depth == 2:
            require('class="report-nav"' in page, f"{path} missing section links")
        for nav in re.findall(r'<(?:nav|aside) class="(?:report-nav|jump-links)".*?</(?:aside|nav)>', page, re.S):
            for target in re.findall(r'href="#([\w-]+)"', nav):
                require(page.count(f'id="{target}"') == 1, f"{path} broken section link #{target}")


def verify(root=ROOT):
    docs=root/"docs"
    data=docs/"data"
    def load(name):
        return json.loads((data/name).read_bytes())
    pointer=load("replay.json")
    base="replay-"+pointer["edition"]+"/"
    digest=hashlib.sha256((data/base/"index.json").read_bytes()).hexdigest()
    require(digest==pointer["sha256"],"Reassessment digest mismatch")
    index=load(base+"index.json")["entries"]
    from review_ledger import verify as verify_reviews
    reviewed=verify_reviews(root)
    from impact_ledger import verify as verify_impacts
    impacts=verify_impacts(root)
    from conclusion_reviews import verify as verify_conclusions
    followups=verify_conclusions(root)
    api=load("api_checks_index.json")
    current=api["audits_by_id"]
    verify_layout(docs, current)
    check={r["id"]:r for r in load("check_index.json")}
    changes=load("api_changes.json")
    graph={r["work_id"]:r for r in load("network_graph.json")["nodes"] if r.get("status") in ("clean","finding","review","inconclusive")}
    require(set(current)==set(check)==set(graph),"Missing or extra records in public surfaces")
    require(len(changes["items"])==api["head_sequence"]==changes["head_sequence"],"Sequence count mismatch")
    events={r["work_id"]:r for r in changes["items"] if r["action"]=="audit_reassessed" and base in r["reassessment_url"]}
    require(set(events)==set(index),"Change feed missing an edition entry")
    resolutions={r["work_id"]:r for r in changes["items"] if r["action"]=="audit_review_completed"
                 and "reviews-"+pointer["edition"]+"/" in r["review_url"]}
    require(set(resolutions)==set(reviewed),"Incomplete review history")
    impact_events={r["work_id"]:r for r in changes["items"] if r["action"]=="audit_headline_reviewed"
                   and "headline-"+pointer["edition"]+"/" in r["review_url"]}
    require(set(impact_events)==set(impacts),"Incomplete headline history")
    followup_events={r["work_id"]:r for r in changes["items"] if r["action"]=="audit_conclusion_reviewed"
                     and "conclusions-"+pointer["edition"]+"/" in r["review_url"]}
    require(set(followup_events)==set(followups),"Incomplete conclusion history")
    counts=Counter()
    labels={"REPRODUCED_CLEAN":("clean","Selected checks passed"),
            "FINDING_CONFIRMED":("finding","Confirmed discrepancy"),
            "INCONCLUSIVE":("inconclusive","Inconclusive"),
            "REVIEW_REQUIRED":("review","Review required")}
    for w,r in current.items():
        outcome=r["effective_verdict"]
        status,label=labels[outcome]
        counts[status]+=1
        require(graph[w]["status"]==status and check[w]["verdict"]==outcome,w+" inconsistent verdict")
        require(r["is_retracted"]==check[w]["is_retracted"],w+" inconsistent publication status")
        require(r["examination_scope"]==check[w]["examination_scope"],w+" inconsistent scope")
        require(outcome=="FINDING_CONFIRMED" or not r.get("headline_finding_impact"),w+" impact without finding")
        if w not in index:
            continue
        row=index[w]
        detail=load(base+w+".json")
        require(events[w]["effective_verdict"]==row["effective"]==detail["effective"],w+" inconsistent replay")
        require(detail["payload_sha256"]==row["payload_sha256"]==r["payload_sha256"],w+" payload mismatch")
        require(len(detail["checks"])==row["total"],w+" missing replay checks")
        require([c["id"] for c in detail["checks"] if c["status"]=="reproduced"]==row["verified_ids"],w+" inconsistent check IDs")
        article=(docs/"audits"/w/"index.html").read_text(encoding="utf-8")
        require(label in article or r.get("superseded_by_rebuttal"),w+" incorrect page status")
        if w in impacts:
            decision=impacts[w]
            event=impact_events[w]
            require(event["sequence"]>resolutions.get(w,events[w])["sequence"] and
                    event["headline_finding_impact"]==decision["status"] and
                    event["check_ids"]==list(decision["findings"]), w+" bad headline event")
            if w in followups:
                result=followups[w]
                later=followup_events[w]
                require(later["sequence"]>event["sequence"] and later["conclusion"]==result["conclusion"],
                        w+" incorrect conclusion history")
                decision={**decision,"reason":result["reason"],"status":result["status"]}
            if set(decision["findings"]).issubset(r["reassessment"]["check_ids"]):
                require(decision["status"]==r["headline_finding_impact"]==check[w]["headline_finding_impact"],
                        w+" inconsistent impact")
                require(decision["reason"]==r["headline_finding_note"]==check[w]["headline_finding_note"] and
                        html.escape(decision["reason"]) in article and 'id="headline-review"' in article,
                        w+" missing headline explanation")
                require(r["reassessment"]["headline_review"]["new_finding"]==decision["new_finding"],
                        w+" wrong prior status")
            else:
                require("headline_review" not in r["reassessment"],w+" stale decision after counter-proof")
        if w in reviewed:
            decision=reviewed[w]
            event=resolutions[w]
            require(event["sequence"]>events[w]["sequence"] and event["effective_verdict"]==decision["effective"],w+" bad review event")
            require(event["check_ids"]==list(decision["accepted"]),w+" wrong event checks")
            require("Review completed" in article and "reviews-"+pointer["edition"]+"/index.json" in article,w+" missing review")
            require(r["reassessment"]["review"]["effective"]==decision["effective"],w+" stale review metadata")
            if not r.get("superseded_by_rebuttal"):
                require(outcome==decision["effective"],w+" stale review decision")
                require(set(r["reassessment"]["check_ids"])==set(decision["accepted"]),w+" stale scope")
        require(base+w+".json" in article,w+" missing edition link")
        require((docs/"assets"/"audits"/(w+".png")).is_file(),w+" missing preview")
    for status,_ in labels.values():
        require(counts[status]==api.get(status+"_count",0),"Wrong aggregate "+status)
    return dict(counts)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild-articles",action="store_true")
    args=parser.parse_args()
    if args.rebuild_articles:
        from render_site import load_published_audits
        from render_audit import render_audit
        for rec in load_published_audits(ROOT):
            render_audit(ROOT,rec["work_id"],model_name=rec.get("contributor_model") or "")
    print(verify())
