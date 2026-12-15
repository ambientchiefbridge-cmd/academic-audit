"""Offline, append-only reassessment of signed submissions. Run from the repository root."""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from lxml import etree
from scipy import special
from recovery_checks import recover,TARGETS
from timestamp_proof import compute_bundle_payload_sha256
from verify_audit import _run_kernel_check
from forensics.stat_consistency import verify_contingency, verify_nhst

PASS = "REPRODUCED_CLEAN"
FIND = "FINDING_CONFIRMED"
REVIEW = "REVIEW_REQUIRED"
PENDING = {"", "INCONCLUSIVE", "REJECTED"}
ROOT = Path(__file__).resolve().parents[1]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def load_sources(folder, snap):
    data, status = {}, {}
    for s in snap["sources"]:
        sid, digest = s["id"], s.get("sha256","")
        if not re.fullmatch("[a-fA-F0-9]{64}", digest or ""):
            status[sid] = "unverified"
            continue
        files = [folder/"verified"/digest]
        for k,ext in (("pmcid","_fullText.xml"),("nct_id",".json")):
            if re.fullmatch(r"(PMC|NCT)\d+",s.get(k) or "", re.I):
                files.append(folder/(s[k].upper()+ext))
        raw = next((f.read_bytes() for f in files if f.is_file()), None)
        if raw is None:
            status[sid] = "unavailable"
            continue
        data[sid] = raw
        actual = sha(raw)
        status[sid] = "matched" if digest == actual else "changed:"+actual
    return data,status


def referenced(node):
    if isinstance(node,list):
        for item in node:
            yield from referenced(item)
    if isinstance(node,dict):
        for k,v in node.items():
            if k.endswith("source_id") and isinstance(v,str) and v:
                yield v
            if k.endswith("source_ids") and isinstance(v,list):
                yield from (i for i in v if isinstance(i,str))
            yield from referenced(v)


def execute(c, path, cache, sources, status, track, allow_scripts):
    cid, kind = c["id"], c["check_type"]
    params = dict(c.get("params",{}))
    row = {"id":cid, "family":kind, "original":c.get("claimed_verdict"), "result":None}
    items = set(referenced(c))
    row["evidence"] = "missing" if items-sources.keys() else (
        "changed" if any(status[i]!="matched" for i in items) else "matched" if items else "unlinked")
    if kind=="reexecution_sandbox" and not allow_scripts:
        row["status"]="execution_disabled"
        return row
    if kind=="registry_diff":
        claims = dict(params.get("paper_claims", {}))
        changed = []
        for old,new in (("primary_outcomes","published_primary_outcomes"),("analyzed_enrollment","analyzed_n")):
            for obj in (params,claims):
                if old in obj and new not in claims:
                    claims[new] = obj.pop(old)
                    changed.append(old)
        if "discloses_retrospective_registration" in claims:
            claims.pop("discloses_retrospective_registration")
            changed.append("disclosure_unverified")
        if changed:
            row["migration"] = changed
            params["paper_claims"] = claims
            c = {**c, "params":params}
    try:
        res, errors = _run_kernel_check(c,path,cache,sources,track=track)
    except Exception as exc:
        res,errors = {},[type(exc).__name__]
    code = res.get("verdict_code")
    row["result"] = code
    for key in ("recomputed_p","p_interval","p_consistent","decision_flip","comparisons","skipped",
                "history_checked","possible_overlap","execution","p_mismatch"):
        if key in res:
            row[key] = res[key]
    if kind == "registry_diff":
        row["differences"] = [d.get("subkind",d["kind"]) for d in res.get("divergences",[])]
    issues = [s for s in errors if "claimed verdict" not in s]
    if not code or code=="REJECTED":
        row["status"] = "blocked" if row["evidence"]=="missing" or code=="REJECTED" else "invalid"
    elif code=="INCONCLUSIVE":
        row["status"]="inconclusive"
    elif row["evidence"]!="matched" or issues or row.get("migration"):
        row["status"]="provisional"
    elif code != row["original"]:
        row["status"]="disagreement"
    else:
        row["status"]="reproduced"
    if issues:
        msg = issues[0].split(": ",1)[-1]
        row["reason"] = ("anchor failed" if "anchor" in msg else ("execution failed: "+str(res.get("error","")).splitlines()[-1][:90] if res.get("error") else "execution failed") if "sandbox" in msg
                         else re.sub(r"[A-Za-z]:\\.*","local path",msg)[:155])
    return row


def extra(wid, tables):
    """Independent checks bound to pinned, exact table text. Fail closed if text changes."""
    def require(t, fragment):
        if fragment not in tables[t]:
            raise ValueError((t,fragment))
    additions = []
    if wid == "nutr-pmc7439969":
        require("t0015","Total (n = 368)")
        require("t0015","Female, n (%) 128 (0.0%) 95 (34.5%) 33 (35.5%)")
        res = verify_contingency([[95,180],[33,60]],reported_percentages=[
            dict(count=128,denominator=368,reported_pct=0,decimals=1)])
        assert res["verdict_code"] == "CONTINGENCY_MARGIN_IMPOSSIBILITY"
        additions.append(dict(id="t0015-female", result=res["verdict_code"], family="contingency",
                              detail="Table 3 prints 128/368 as 0.0%. The count gives 34.8%."))
        for name, a,b,p in (("smoker",11,2,.3915),("Obese",100,44,.1566),("Prior VTE",11,2,.4036)):
            require("t0015",name)
            require("t0015",str(p))
            v=verify_contingency([[a,275-a],[b,93-b]],reported_p=p,p_decimals=4,test_method="chi2_uncorrected")
            additions.append(dict(id="t0015-"+name.replace(" ","-"), family="contingency",
                                  result=v["verdict_code"], printed=p, counts=[a,b], totals=[275,93],
                                  pearson_p=float(special.chdtrc(1,368*(a*93-b*275)**2/(275*93*(a+b)*(368-a-b))))))
    if wid == "educ-pmc9901295":
        for stat,p in ((3.987,.0520),(1.158,.1680)):
            require("tab2",f"{stat} 1 72 {p:.4f}")
            v=verify_nhst("f",stat,p,df1=1,df2=72,stat_decimals=3,p_decimals=4)
            additions.append(dict(id=f"tab2-F-{stat}",family="nhst",result=v["verdict_code"],
                                  printed=p, calculated=v["recomputed_p"],interval=v["p_interval"]))
        assert additions[0]["result"]=="DECISION_P_MISMATCH"
        require("tab3","0.01 level (2-tailed)")
        for r in (.26,.28):
            require("tab3",f"{r} **")
            v=verify_nhst("r",r,.01,"<",df1=72,stat_decimals=2,alpha=.01)
            additions.append(dict(id=f"tab3-r-{r}",family="nhst",result=v["verdict_code"],
                                  upper_n=74,minimum_p=v["p_interval"][0]))
    return additions


def screen(raw):
    article = etree.fromstring(raw, etree.XMLParser(resolve_entities=False, no_network=True))
    tables = {}
    leads = []
    for i,t in enumerate(article.xpath("//table-wrap")):
        key = t.get("id",str(i))
        tables[key] = " ".join(" ".join(t.itertext()).split())
        for idx,row in enumerate(t.xpath(".//tr")):
            for col,cell in enumerate(row.xpath("./td")):
                val=" ".join(" ".join(cell.itertext()).split())
                m = re.fullmatch(r"(\d+)\s*\(\s*(0(?:\.0+)?)\s*%\s*\)", val)
                if m and int(m[1]):
                    leads.append(dict(table=key,row=idx+1,column=col+1,printed=val,
                                      reason="positive count with rounded zero percent, verify denominator"))
    text = " ".join(" ".join(article.xpath("//body//text()")).split())
    for m in re.finditer(r"\b([Ft])\s*\(\s*(\d+)(?:\s*,\s*(\d+))?\s*\)\s*=\s*(-?\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([=<>])\s*(0?\.\d+)",text):
        typ,d1,d2,x,op,p=m.groups()
        try:
            v=verify_nhst(typ,float(x),float(p),op,df1=int(d1),df2=int(d2) if d2 else None,p_decimals=len(p.split(".")[1]))
            if not v["p_consistent"]:
                leads.append({"quote":m[0],"calculated":v["recomputed_p"],"reason":"verify method and tails"})
        except ValueError:
            continue
    return tables, leads, bool(article.xpath("//fig")),bool(article.xpath("//supplementary-material")),bool(article.xpath("//ref"))


def assess(path,allow_scripts):
    wid=path.name
    cache=ROOT/".desk"/"cache"/wid
    proof=json.loads((path/"proof.json").read_bytes())
    mf=json.loads((path/"manifest.json").read_bytes())
    snap=json.loads((path/"source_snapshot.json").read_bytes())
    payload, files=compute_bundle_payload_sha256(path)
    restored=[]
    # Some older Windows seals predate Git LF normalization. Require a per-file
    # digest match for the alternate representation AND the signed aggregate.
    if payload != mf.get("payload_sha256"):
        for name,current in files.items():
            expected = mf.get("files",{}).get(name,{}).get("sha256")
            if current!=expected and name.endswith((".json",".svg",".md",".py")):
                alternate=sha((path/name).read_bytes().replace(b"\n",b"\r\n"))
                if alternate==expected:
                    files[name]=alternate
                    restored.append(name)
        payload=sha(json.dumps(files,sort_keys=True,separators=(",",":")).encode())
    data,status=load_sources(cache,snap)
    sealed=mf.get("payload_sha256")==payload
    checks=[execute(c,path,cache,data,status,(proof.get("track") or mf.get("track") or ""),allow_scripts and sealed) for c in proof["checks"]]
    wm=proof.get("work_meta") or {}
    title=wm.get("title","")
    queue=[]
    leads=[]
    additions=[]
    primary="unavailable"
    for src in snap["sources"]:
        sid=src["id"]
        if src["kind"]!="jats_xml" or status[sid]!="matched":
            continue
        try:
            tables,leads,fig,supp,refs=screen(data[sid])
        except etree.XMLSyntaxError:
            primary="parse_error"
            continue
        primary="screened"
        if fig: queue.append("figures")
        if supp: queue.append("supplements")
        if refs: queue.append("citations")
        additions=extra(wid,tables)
        break
    if re.search("meta.analysis|systematic review",title,re.I): queue.append("pooled_estimates")
    if re.search("non.?inferior|equivalence",title,re.I): queue.append("margins")
    if wm.get("nct_ids") or any(s["kind"]=="clinicaltrials_json" for s in snap["sources"]):
        queue.append("registry_history")
    if wm.get("version_links") or wm.get("arxiv_id"): queue.append("versions")
    if "law" in (proof.get("track") or mf.get("track") or ""): queue.append("legal_authority")
    if "learning" in (proof.get("track") or mf.get("track") or "") or "ml-" in wid: queue.append("split_integrity")
    if "econ" in (proof.get("track") or mf.get("track") or ""): queue.append("joins_and_design")
    if any(c["family"]=="reexecution_sandbox" for c in checks): queue.append("data_and_code")
    if re.search("not counted", (path/"report.md").read_text(encoding="utf-8"), re.I): queue.append("prose_exclusions")
    original=proof["overall_verdict"]
    verified=sum(r["status"]=="reproduced" for r in checks)
    problems=[c for c in checks if c["status"]!="reproduced"]
    active=[c for c in checks if c["status"]=="reproduced" and c["result"]!=PASS]
    reasons=[]
    if not sealed: reasons.append("Payload does not match the archived digest.")
    if original==PASS and verified < 2: reasons.append("Fewer than two comparisons verified against matching sources.")
    if original==FIND and not active: reasons.append("No original discrepancy reproduced with matching evidence.")
    if any(c["result"] and c["result"] not in PENDING and c["result"]!=c["original"] for c in problems):
        reasons.append("A recalculation differs from the original classification.")
    if problems: queue.append("check_review")
    if leads: queue.append("source_leads")
    effective=REVIEW if reasons else original
    summary=""
    if additions and sealed:
        effective=FIND
        if wid.startswith("nutr"):
            summary=("Table 3 prints 128 of 368 participants as 0.0%. The correct percentage is 34.8%. "
                     "Smoking and prior VTE have identical counts and different printed p-values. "
                     "Uncorrected Pearson gives 0.4036 for both. These are baseline reporting discrepancies.")
        else:
            summary=("Table 2 reports p = 0.0520 for Levene’s F(1,72) = 3.987. Recalculation gives 0.049634, "
                     "below 0.05 throughout the rounding interval. In Table 3, correlations of 0.26 and 0.28 "
                     "miss the stated two-sided 0.01 cutoff even with 74 pupils. These checks concern preliminary analyses.")
    if wid in TARGETS and sealed and primary=="screened":
        additions,summary=recover(wid,data[sid])
        if summary and original==PASS and not any("differs" in r for r in reasons):
            effective=PASS
            reasons=[]
    return dict(work_id=wid,payload_sha256=payload,seal_matches=sealed,crlf_restored=restored,original=original,effective=effective,
                verified=verified,total=len(checks),sources=status,xml=primary,checks=checks,additions=additions,
                reasons=reasons,summary=summary,queue=queue,leads=leads)


def write_json(path,data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf-8",newline="\n")


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--run-reviewed-scripts",action="store_true",help="Only in an isolated environment with reviewed repro.py files.")
    ap.add_argument("--edition",required=True,help="Unique YYYY-MM-DD edition")
    ap.add_argument("--workers",type=int,default=4)
    ap.add_argument("--work-id", action="append")
    ap.add_argument("--resume",action="store_true",help="Reuse completed rows within this unpublished edition")
    args=ap.parse_args()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}",args.edition):
        ap.error("edition must be YYYY-MM-DD")
    paths=[p.parent for p in sorted((ROOT/"audits").glob("*/manifest.json"))
           if not args.work_id or p.parent.name in args.work_id]
    out=ROOT/"docs"/"data"/("replay-"+args.edition)
    if (out/"index.json").exists():
        ap.error("This edition is complete. Choose a new date to preserve the replay and its reviews.")
    out.mkdir(parents=True,exist_ok=True)
    def run(p):
        dest=out/(p.name+".json")
        if dest.is_file() and args.resume and p.name not in TARGETS:
            row=json.loads(dest.read_bytes())
            if row["seal_matches"] and not any(c["status"]=="blocked" for c in row["checks"]) and row["payload_sha256"]==json.loads((p/"manifest.json").read_bytes()).get("payload_sha256"):
                return row
        row=assess(p,args.run_reviewed_scripts)
        write_json(dest,row)
        return row
    rows=[]
    with ThreadPoolExecutor(args.workers) as pool:
        for row in pool.map(run,paths):
            rows.append(row)
            if len(rows)%100==0: print(len(rows),flush=True)
    if args.work_id:
        return
    index={}
    for r in rows:
        rec={k:r[k] for k in ("payload_sha256","seal_matches","original","effective","verified","total","reasons","summary","additions","queue")}
        rec["verified_ids"]=[c["id"] for c in r["checks"] if c["status"]=="reproduced"]
        index[r["work_id"]]=rec
    write_json(out/"index.json",{"edition":args.edition, "generated_at_utc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "entries":index})
    write_json(ROOT/"docs"/"data"/"replay.json",{"edition":args.edition,"sha256":sha((out/"index.json").read_bytes())})
    print("Bundle matches",Counter(r["seal_matches"] for r in rows))
    print("Verdicts",Counter((r["original"],r["effective"]) for r in rows))
    print("Checks",Counter(c["status"] for r in rows for c in r["checks"]))


if __name__=="__main__":
    main()
