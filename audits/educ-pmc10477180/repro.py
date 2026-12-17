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
from scipy.optimize import minimize_scalar
from scipy.stats import t

assert 'fit<-lmer(RT~language*priming' in raw(4).decode('utf-8-sig')
assert b"1=Chinese" in raw(5)
data = [r for r in rows(3) if all(r[x] not in ("","NA") for x in ("language","priming","RT"))]
z = []
for row in data:
    a,b = int(row["language"])-1,int(row["priming"])-1
    z.append([1,a,b]+[float(row[k]) for k in ("people","Zlength","Zdistance","AoA","score")]+[a*b,float(row["RT"])])
z = np.array(z)
p = z.shape[1]-1
_,ix,counts = np.unique([r["sub"] for r in data],return_inverse=True,return_counts=True)
sums = np.zeros((len(counts),p+1))
np.add.at(sums,ix.ravel(),z)
cross = z.T@z


def solve(ratio, estimates=False):
    gram = cross-sums.T@(sums*(ratio/(1+ratio*counts))[:,None])
    m = gram[:p,:p]
    beta = np.linalg.solve(m,gram[:p,-1])
    mse = (gram[-1,-1]-beta@gram[:p,-1])/(len(z)-p)
    if estimates:
        return beta,beta/np.sqrt(mse*np.diag(np.linalg.inv(m)))
    return np.log1p(ratio*counts).sum()+np.linalg.slogdet(m)[1]+(len(z)-p)*np.log(mse)


best = minimize_scalar(solve,bounds=(0,100),method="bounded",options={"xatol":1e-10})
assert best.success
b,stat = solve(best.x,True)
result = dict(language=b[1],language_t=stat[1],prime=b[2],prime_t=stat[2],
              interaction=b[-1],interaction_t=stat[-1],n=len(z),participants=len(counts))
print(json.dumps({"declared_methods_run":result,"mechanism_counterfactual_run":{"language_t":stat[0]}}))
