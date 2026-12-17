"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

import math
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
from scipy.stats import norm

data = [r for r in rows(3) if r["procedure"]=="final"]
subjects = sorted({x["subject"] for x in data})
out = {}
for freq,offsets in [("h",range(1,16)),("l",[0])]:
    times = np.array([day*201600+270*j for day in range(9) for j in offsets])
    s = np.zeros(len(times))
    for j,t in enumerate(times):
        s[j] = .8*(1-s[:j]@(1.+t-times[:j])**(-.18))
    out[freq] = np.round(s,3)@(1.+21*86400-times)**(-.18)
cells = [(c,f) for c in [0,1] for f in [0,1]]
y = np.zeros((len(subjects),4))
n = y.copy()
w = np.zeros((len(subjects),1))
for r in data:
    i = subjects.index(r["subject"])
    j = cells.index((int(r["condition"]=="test"),int(r["freq"]=="h")))
    y[i,j] += int(r["acc"])
    n[i,j] += 1
    w[i,0] = float(r["wm"])
assert (n==16).all()
C,F = np.array(cells).T
for full in [False,True]:
    z = w-w.mean()
    terms = [1,C,F,z]+([C*F,C*z,F*z,C*F*z] if full else [])
    X = np.stack([n*0+t for t in terms],axis=2)
    def loss(b):
        a = X@b[:-1]
        v = 1./b[-1]**2
        u = np.zeros_like(w)
        for _ in range(20):
            p = expit(a+u)
            h = (n*p*(1-p)).sum(1,keepdims=True)+v
            step = ((y-n*p).sum(1,keepdims=True)-u*v)/h
            u += step.clip(-2,2)
            if abs(step).max()<1.e-11:
                break
        return (n*np.logaddexp(0,a+u)-y*(a+u)).sum()+.5*(v*u*u+np.log(h/v)).sum()
    b = minimize(loss,[0]*len(terms)+[1],method="BFGS",tol=1e-5).x
    i = 7 if full else 1
    D = np.eye(len(b))*0.0004
    H = np.array([[(loss(b+a+c)+loss(b-a-c)-loss(b+a-c)-loss(b-a+c))/(4*.0004**2) for a in D] for c in D])
    se = np.sqrt(np.diag(np.linalg.inv(H)))
    key = "three" if full else "practice"
    out[key] = b[i]
    out[key+"Z"] = b[i]/se[i]
    out[key+"P"] = 2*norm.sf(abs(out[key+"Z"]))
    if not full:
        out["wm"] = b[3]
        out["frequency"] = b[2]
print(json.dumps({"declared_methods_run":out}))
