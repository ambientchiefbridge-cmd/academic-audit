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

out = {}
def regress(data, xs, y, key):
    X = np.array([[1]+[float(r[c]) for c in xs] for r in data])
    Y = np.array([float(r[y]) for r in data])
    b = np.linalg.lstsq(X,Y,rcond=None)[0]
    ss = sum((Y-X@b)**2)
    var = ss/(len(data)-len(b))
    ratios = b / np.sqrt(np.diag(np.linalg.inv(X.T@X))*var)
    for i,t in enumerate(ratios[1:]):
        out[key+str(i)] = float(t)
    out[key+"R"] = 1-ss/sum((Y-Y.mean())**2)

for j in (3,4):
    data = rows(j)
    c = list(data[0])
    predictors = c[16:19] if j==3 else c[10:13]
    for i in (8,9):
        regress(data,predictors,c[i],f"m{j}{i}")
    if j==3:
        for i,name in enumerate(predictors):
            regress(data,[c[21],c[27],c[28],c[29]],name,f"parent{i}")
print(json.dumps({"declared_methods_run":out}))
