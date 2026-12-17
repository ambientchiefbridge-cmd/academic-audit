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
from scipy import stats

data = [r for r in rows(0,chr(9)) if r["useornot"]=="1"]
out = {}
for name in ("ARITH1","ONETOONE1","NC1","COUNTPROF1","KL1"):
    pre, post, group = np.array([[float(r[name+"PRE"]),float(r[name+"POST"]),float(r["NONSYMvsSYM"])]
                                for r in data if r[name+"PRE"].strip() and r[name+"POST"].strip()]).T
    x = np.column_stack([np.ones(len(group)),pre,group])
    coef = np.linalg.lstsq(x,post,rcond=None)[0]
    df = len(post)-3
    var = sum((post-x@coef)**2)/df*np.linalg.inv(x.T@x)[2,2]
    f = coef[2]**2/var
    out[name] = f
    out[name+"p"] = stats.f.sf(f,1,df)
    out[name+"t"] = stats.ttest_1samp(post-pre,0).statistic
    out[name+"b"] = coef[2]
print(json.dumps({"declared_methods_run":out}))
