"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

import numpy as np

responses = rows(4)
# Apply the duplicate-removal lines in the archived Qmd file.
import re
rules = raw(3).decode().split("## remove duplicated submission")[1].split("### EDA")[0]
for line in rules.splitlines():
    match = re.search(r"filter\(!\(username == (\d+)",line)
    if match:
        age = re.search(r"age == (\d+)",line)
        responses = [r for r in responses if r["username"]!=match.group(1)
                     or (age and r["age"]!=age.group(1))
                     or ("is.na" in line and r["AMG_1"]!="NA")]
exam = {r["id"]:float(r["mc"])+float(r["open"]) for r in rows(5) if "NA" not in r.values()}
out = {"sample":len(responses),"linked":sum(r["username"] in exam for r in responses),"exams":len(exam)}
for name in ["AMG","APG","CMG","CPG","GSL","CSL","TM","Selfeval","Selfefficacy","trim","tm7"]:
    prefix = {"trim":"selfeval","tm7":"tm"}.get(name,name.lower())
    keys = [s for s in responses[0] if s.lower().startswith(prefix) and
            (name,s) not in [("trim","Selfeval_1"),("tm7","TM_2")]]
    arr = np.array([[8-float(r[s]) if s in ["TM_3","TM_7_reversed","TM_8_reversed"]
                     else float(r[s]) for s in keys] for r in responses if all(r[s]!="NA" for s in keys)])
    j = len(keys)
    out[name] = j/(j-1)*(1-arr.var(axis=0).sum()/arr.sum(axis=1).var())
    out[name+"N"] = len(arr)
# Read the final analysis exclusion list from the model block.
qmd = raw(3).decode()
block = qmd.split("m51_data = lm_fscores")[1].split("m51 = lm(")[0]
ids = set(re.findall(r"\d+",block.split("!username %in% c(")[1].split(")")[0]))
assert len(ids)==13
eligible = [r for r in responses if r["username"] in exam and r["gender"]!="NA" and r["full_part"]!="NA"]
out["model"] = len(eligible)
alt = {"model":sum(r["username"] not in ids for r in eligible)}
for flag in (False,True):
    data = []
    for r in eligible:
        if flag and r["username"] in ids:
            continue
        values = [exam[r["username"]]]
        for name in ("selfefficacy","tm_","selfeval"):
            q = [8-float(v) if k in ("TM_3","TM_7_reversed","TM_8_reversed") else float(v) if v!="NA" else np.nan
                 for k,v in r.items() if k.lower().startswith(name) and k not in ("TM_2","Selfeval_1") and v!="NA"]
            values.append(np.mean(q) if len(q)==dict(selfefficacy=8,tm_=7,selfeval=5)[name] else np.nan)
        if np.isfinite(values).all():
            data.append(values)
    y = np.array(data)
    beta = np.linalg.lstsq(np.column_stack([np.ones(len(y)),y[:,1:]]),y[:,0],rcond=None)[0]
    res = alt if flag else out
    res["complete"] = len(y)
    for j,z in enumerate(beta):
        res[f"observed{j}"] = z
print(json.dumps({"declared_methods_run":out,"mechanism_counterfactual_run":alt}))
