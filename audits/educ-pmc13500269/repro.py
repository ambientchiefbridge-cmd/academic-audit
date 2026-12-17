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
from itertools import product

def scores(r):
    def mean(a): return sum(a)/len(a)
    def x(c): return float(r[c])
    return [sum(x(f"f{i}_correct") for i in range(1,6)),
            mean([5-x(f"fs{i}") for i in range(1,7)]),
            mean([6-x(f"c{i}") if i in (2,4,7) else x(f"c{i}") for i in range(1,8)]),
            mean([x(f"r{i}") for i in range(1,6)]+[8-x("r6")]),
            mean([6-x(f"da{i}") if i in (2,4,7,8) else x(f"da{i}") for i in range(1,9)]),
            mean([x("b1")==2,x("b2") in (2,3),x("b3")==3,x("b4")==2,
                  mean([x("b5_"+s) for s in ("budget","record","goal","compare")])])]

out = {}
for wave, file in [(2,0),(3,2)]:
    baseline = rows(1)
    sample = baseline + rows(file)
    y = np.array([scores(r) for r in sample])
    post = np.arange(len(sample)) >= len(baseline)
    group = np.array([float(r["treat"]) for r in sample])
    cl = np.unique([r["class"] for r in sample],return_inverse=True)[1].ravel()
    assert len(set(cl))==4
    sex = np.unique([r["d2_gender"] for r in sample],return_inverse=True)[1].ravel()
    x0 = np.column_stack([np.eye(4)[cl],np.eye(max(sex)+1)[sex,1:],post])
    x = np.column_stack([x0,post*group])
    proj = np.linalg.pinv(x)
    def fit(v):
        b = proj@v
        return b[-1]/np.sqrt(((v-x@b)**2).sum(axis=0)/(len(v)-len(b))*sum(proj[-1]**2))
    obs = fit(y)
    null = x0@np.linalg.lstsq(x0,y,rcond=None)[0]
    p = np.zeros(6)
    for signs in product([-1,1],repeat=4):
        t = fit(null+(y-null)*np.array(signs)[cl,None])
        p += (abs(t)>=abs(obs)-1e-8)/16
    for j,name in enumerate(["fls","fses","cfc","dospert","das","bdq"]):
        out[name+str(wave)] = (proj@y)[-1,j]
        out[name+str(wave)+"p"] = p[j]
print(json.dumps({"declared_methods_run":out}))
