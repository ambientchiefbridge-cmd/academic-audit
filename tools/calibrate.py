"""Freeze a prospective frame, select masked replication tasks and score numeric agreement."""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from scipy import special

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_bytes())


def draw(groups, seed, per_group):
    for stratum, members in sorted(groups.items()):
        order = sorted(members,key=lambda w:hashlib.sha256((seed+"\n"+w).encode()).digest())
        n = min(per_group,len(order))
        for i,w in enumerate(order):
            yield [stratum,w,len(order),n,n/len(order),i+1,int(i<n)]


def csvfile(file, header, rows):
    with file.open("w",encoding="utf-8",newline="") as f:
        out = csv.writer(f,lineterminator="\n")
        out.writerow(header)
        out.writerows(rows)


def independent(kind,p):
    """No original conclusion or computed answer is an input."""
    if kind=="nhst" and p.get("tails",2)==2:
        x,d=p["stat"],p.get("df1")
        test=p["test_type"].lower()
        if test=="t": return float(2*special.stdtr(d,-abs(x)))
        if test=="z": return float(2*special.ndtr(-abs(x)))
        if test=="f": return float(special.fdtrc(d,p["df2"],x))
        if test in ("chi2","chisq","x2"): return float(special.chdtrc(d,x))
        if test=="r": return float(special.betainc(d/2,.5,max(0.,1-x*x)))
    if kind=="contingency" and p.get("reported_percentages"):
        r=p["reported_percentages"][0]
        return 100*r["count"]/r["denominator"]
    return None


def main(seed, count):
    pointer=read(ROOT/"docs/data/replay.json")
    dest=ROOT/"docs/data"/("replay-"+pointer["edition"])
    index=read(dest/"index.json")["entries"]
    catalog=ROOT/"catalog/works.json"
    groups=defaultdict(list)
    excluded=Counter()
    for w in read(catalog)["works"]:
        if w["id"] in index: excluded["already_audited"]+=1
        elif w.get("stratum")!="stratified_random": excluded["other_cohort"]+=1
        elif not w.get("pmcid"): excluded["no_pmcid"]+=1
        else: groups[w["track"]].append(w["id"])
    frame=list(draw(groups, seed, count))
    header=["stratum","work_id","frame_n","draw_n","probability","rank","selected"]
    csvfile(dest/"frame.csv",header,frame)
    strata=defaultdict(list)
    for w,rec in index.items():
        mf=read(ROOT/"audits"/w/"manifest.json")
        key=(rec["original"],mf.get("track") or "unknown",mf.get("published_at_utc","")[:10],
             mf.get("contributor_model") or "unknown","2-3" if rec["total"]<=3 else "4-6" if rec["total"]<=6 else "7+")
        strata[" | ".join(key)].append(w)
    sample=list(draw(strata,seed+"/calibration",1))
    csvfile(dest/"calibration-frame.csv",header,sample)
    checks=[]
    counts=defaultdict(Counter)
    for _,w,*rest in sample:
        if not rest[-1]: continue
        p=read(ROOT/"audits"/w/"proof.json")
        rows={c["id"]:c for c in read(dest/(w+".json"))["checks"]}
        for c in p["checks"]:
            kind=c["check_type"]
            params=c.get("params") or {}
            try:
                answer=independent(kind,params)
            except (KeyError,ValueError,TypeError,ZeroDivisionError):
                answer=None
            rec=rows[c["id"]]
            counts[kind]["selected"]+=1
            counts[kind][rec["status"]]+=1
            if answer is None: continue
            if kind=="nhst" and "recomputed_p" in rec:
                agrees=abs(answer-rec["recomputed_p"])<1e-7
            elif kind=="contingency":
                r=params["reported_percentages"][0]
                agrees=abs(answer-r["reported_pct"])<=.5*10**-r.get("decimals",1)+1e-10
            else: continue
            counts[kind]["arithmetic_agreement" if agrees else "arithmetic_difference"]+=1
            checks.append([w,c["id"],kind,answer,agrees,rec["status"]])
    csvfile(dest/"independent.csv",["work_id","id","family","calculated","agrees","replay_status"],checks)
    queue=[]
    for w,row in index.items():
        item=read(dest/(w+".json"))
        for reason in row["queue"]:
            queue.append([w,reason,row["effective"],len(item["leads"])])
    csvfile(dest/"review-queue.csv",["work_id","reason","effective","source_leads"],queue)
    results={"seed":seed,"catalog_sha256":hashlib.sha256(catalog.read_bytes()).hexdigest(),
             "prospective":{"eligible":len(frame),"excluded":excluded,"selected":sum(r[-1] for r in frame),
                            "completed_at_draw":0,"weight":"frame_n/draw_n within each track. Estimate only after resolving nonresponse."},
             "calibration":{"selected":len(strata),"independent_calculations":len(checks),"families":counts,
             "limits":"Masked arithmetic from saved inputs. NHST compared to replay, first percentage to printed value. No independent human ground truth or population error estimate."}}
    (dest/"calibration.json").write_text(json.dumps(results,indent=2,sort_keys=True)+"\n",encoding="utf-8",newline="\n")
    print(len(frame),len(strata),len(checks))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed",required=True)
    parser.add_argument("--per-track",type=int,default=5)
    args=parser.parse_args()
    if args.per_track<=0: parser.error("Use a positive sample size")
    main(args.seed,args.per_track)
