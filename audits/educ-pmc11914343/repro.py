"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

import numpy as np
from scipy.stats import t

source = raw(6).decode("utf-8-sig")
records = list(csv.reader(io.StringIO(raw(3).decode("utf-8-sig")),delimiter=" "))
names = records[0]
assert all(len(r)==len(names)+1 for r in records[1:])  # R row names
data = [dict(zip(names,r[1:])) for r in records[1:]]
keep = [r for r in data if not {"NA","-99999"}.intersection(r.values())]
x = ["invRT.d_pseudo","invRT.d_word","invRT.d_digit","invRT.s_digit","PPVT_rawr","ZF_rawr"]
out,alt,available = {},{},{}
for grade in ("3","5"):
    # Reproduce the external mask on the shorter data frame.
    by_position = [r for r,original in zip(keep,data) if original["Grade"]==grade]
    aligned = [r for r in keep if r["Grade"]==grade]
    for result,group in [(out,aligned),(alt,by_position)]:
        result[grade+"_counts"] = [len(group),sum(r["Grade"]!=grade for r in group)]
    outcomes = ["invRT.s_pseudo","NWR_raws","invRT.s_word","WR_raws","TRF_WcorpS"]
    for j,y in enumerate(outcomes):
        assert y+" ~ "+" + ".join(x)+', na.omit(RP2data), subset = RP2data$Grade=="'+grade+'"' in source
        complete = [r for r in data if r["Grade"]==grade and
                    all(r[k] not in ("NA","-99999") for k in x+[y])]
        key = "g"+grade+"_"+str(j)
        for result,group in [(out,aligned),(alt,by_position),(available,complete)]:
            a = np.array([[float(r[k]) for k in x+[y]] for r in group])
            z = (a-a.mean(axis=0))/a.std(axis=0,ddof=1)
            X,Y = z[:,:-1],z[:,-1]
            b = np.linalg.lstsq(X,Y,rcond=None)[0]
            df = len(group)-7
            rss = np.sum((Y-X@b)**2)
            se = np.sqrt(np.diag(np.linalg.inv(X.T@X))*rss/df)
            result[key+"_r2"] = float(1-rss/(Y@Y))
            result[key+"_beta"] = float(b[3])
            result[key+"_p"] = float(2*t.sf(abs(b[3]/se[3]),df))
            result[key+"_vocab_p"] = float(2*t.sf(abs(b[4]/se[4]),df))
print(json.dumps({"declared_methods_run":out, "mechanism_counterfactual_run":alt,"model_complete":available}))
