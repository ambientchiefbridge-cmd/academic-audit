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
from scipy.optimize import minimize

# Standardize measured indicators. Identify each factor with its first loading fixed at one.
groups = [[f"NEU{i}" for i in range(1,13)], ["NonPlanning","Motor","Attentional"],
          [f"SCP{i}" for i in range(1,7)], ["AF","RF","CF"], ["Irritation","Anxiety","Hopeless"],
          [f"PE{i}" for i in range(1,7)], [f"CD{i}" for i in range(1,7)]]
columns = sum(groups,[])
data = np.array([[float(row[c]) for c in columns] for row in rows(0)])
n,p = data.shape
S = np.corrcoef(data.T)
ix = np.repeat(np.arange(7),[len(g) for g in groups])
free = np.where(ix[1:] == ix[:-1])[0]+1
paths = ([3,3,3,4,4,4,4,5,5,6,6,6],[0,1,2,3,0,1,2,4,3,5,3,4])
lower = np.tril_indices(3,-1)
def model(v):
    L = np.eye(7)[ix]
    L[free,ix[free]] = v[:32]
    B = np.zeros((7,7))
    B[paths] = v[32:44]
    A = np.linalg.inv(np.eye(7)-B)
    D = np.diag(v[44:51])
    D[lower] = v[51:54]
    D[lower[::-1]] = v[51:54]
    H = A@D@A.T
    C = L@H@L.T+np.diag(v[54:])
    return L,B,A,D,H,C

def obj(v):
    L,B,A,D,H,C = model(v)
    Q = np.linalg.inv(C)
    G = Q-Q@S@Q
    M = L.T@G@L
    V = A.T@M@A
    val = np.linalg.slogdet(C)[1]+np.sum(Q*S)
    grad = np.r_[(2*G@L@H)[free,ix[free]],(2*A.T@M@H)[paths],np.diag(V),2*V[lower],np.diag(G)]
    return val,grad

init = np.r_[np.ones(32),np.full(12,.15),np.full(7,.52),np.full(3,.05),np.full(p,.37)]
fit = minimize(obj,init,jac=True,method="L-BFGS-B",bounds=[(.2,3)]*32+[(-1,1)]*12+[(.12,1.6)]*7+[(-.48,.48)]*3+[(.005,1)]*p,options={"gtol":1e-8,"ftol":1e-14,"maxiter":600})
assert fit.success and max(abs(fit.jac)) < .0001
_,B,_,_,H,_ = model(fit.x)
sd = np.sqrt(np.diag(H))
std = (B*sd[None,:]/sd[:,None])[paths]
out = {f"b{i}":float(b) for i,b in enumerate(std)}
out["n"] = n
out["chi"] = (n-1)*(fit.fun-np.linalg.slogdet(S)[1]-p)
out["df"] = p*(p+1)//2 - len(fit.x)
out["rmsea"] = np.sqrt((out["chi"]/out["df"]-1)/(n-1))
print(json.dumps({"declared_methods_run":out}))
