"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path
from base64 import b64decode


def raw(index):
    blob = json.loads(Path(f"blob_file{index}.bin").read_bytes())
    return b64decode(blob["content"])

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

from scipy import stats

data = rows(1)
out = {"n":len(data)}
for name in ("Q3","Q7","Tipsheets","Modification"):
    a = [[float(x["GradeChange"]) for x in data if x[name]==level]
         for level in sorted({r[name] for r in data})]
    if len(a)==2:
        stat, p = stats.ttest_ind(*a, equal_var=True)
        out[name+"D"] = abs(stat)*sum(1/len(v) for v in a)**0.5
        out[name+"Y"] = len(a[1])*100/len(data)
    else:
        stat, p = stats.f_oneway(*a)
        out["eta"] = stat*2/(stat*2+len(data)-3)
    out[name] = abs(stat)
    out[name+"P"] = p
print(json.dumps({"declared_methods_run":out}))
