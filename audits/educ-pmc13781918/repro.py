"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path({101: 'blob_file101.zip'}[index]).read_bytes()

from zipfile import ZipFile
import numpy as np
from scipy.stats import zscore,pearsonr

z = ZipFile(io.BytesIO(raw(101)))
data = list(csv.DictReader(io.StringIO(z.read(next(n for n in z.namelist() if n.endswith(".csv"))).decode("utf-8-sig"))))
out = {}
X = np.array([[float(r[s]) for s in ["F_Edu","M_Edu","Income"]] for r in data])
country = np.array([r["Country"] for r in data])
for g in set(country):
    X[country==g] = zscore(X[country==g],ddof=1)
scales = [X.mean(1),np.array([float(r["Sub_SES"]) for r in data])]
for j,name in enumerate(["Support","CAAS","CDSE","CES"],2):
    A = np.array([[float(v) for k,v in r.items() if k.startswith(name+"_")] for r in data])
    m = A.shape[1]
    out[f"a{j}"] = m/(m-1)*(1-A.var(0).sum()/A.sum(1).var())
    scales.append(A.mean(1))
for j,s in enumerate(scales):
    out[f"m{j}"],out[f"s{j}"] = s.mean(),s.std(ddof=1)
    for i in range(j):
        r,p = pearsonr(s,scales[i])
        out[f"r{j}{i}"] = r
        out[f"p{j}{i}"] = p
out["product"] = out["r20"]*out["r32"]*out["r43"]*out["r54"]
out["china"] = int((country=="1").sum())
out["kazakhstan"] = int((country=="2").sum())
out["sample"] = len(data)
for m,c in enumerate(["Gender","Grade","Major"]):
    for level in sorted(set(r[c] for r in data)):
        out[f"d{m}_{level}"] = sum(r[c]==level for r in data)
from scipy.optimize import minimize
Y=np.array([[float(r[t]) for t in list(r)[10:]]for r in data])
S = np.cov(Y.T,ddof=0)
g = np.repeat(np.arange(4),[4,12,6,6])
i = np.arange(28)
free = i[1:][g[1:]==g[:-1]]
t = np.tril_indices(4)
def unpack(b):
    L = np.eye(4)[g]
    L[free,g[free]] = b[:24]
    D = np.zeros((4,4))
    D[t] = b[24:34]
    C = D@D.T
    return L,D,C,L@C@L.T+np.diag(b[34:])
def objective(b):
    L,D,C,A = unpack(b)
    Q = np.linalg.inv(A)
    score = Q-Q@S@Q
    grad = np.r_[2*(score@L@C)[free,g[free]],2*(L.T@score@L@D)[t],score.diagonal()]
    return np.linalg.slogdet(A)[1]+np.trace(S@Q),grad
start = np.r_[np.ones(24),np.eye(4)[t],np.ones(28)*.5]
fit = minimize(objective,start,jac=True,bounds=[(None,None)]*34+[(.01,None)]*28,
               method="L-BFGS-B",options={"ftol":1e-15,"gtol":1e-9})
assert np.max(abs(fit.jac))<1e-5
L,D,C,A = unpack(fit.x)
out["chisq"] = len(data)*(fit.fun-np.linalg.slogdet(S)[1]-28)
for label,g in (("ch","1"),("kz","2")):
    mask = country==g
    cat = np.column_stack([[int(r[t]) for r in data] for t in ("Gender","Grade","University","Major","HIPs")])[mask]
    W = np.array(scales).T[mask]
    Z = zscore(W)
    ctrl = np.column_stack([np.ones(len(Z))]+[col==v for col in cat.T for v in np.unique(col)[1:]])
    for j in [2,3,4,5]:
        B = np.linalg.lstsq(np.column_stack([Z[:,:j],ctrl]),Z[:,j],rcond=None)[0]
        out[f"{label}{j}"] = B[0 if j==2 else j-1]
print(json.dumps({"declared_methods_run":out}))
