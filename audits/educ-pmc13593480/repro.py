"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path({100: 'blob_file100.zip'}[index]).read_bytes()

from zipfile import ZipFile
import numpy as np
from scipy.optimize import minimize

z = ZipFile(io.BytesIO(raw(100)))
r = csv.DictReader(io.StringIO(z.read(next(n for n in z.namelist() if n.endswith("analysis_data.csv"))).decode("utf-8-sig")))
data = np.array([[float(row[s]) for s in r.fieldnames[12:]] for row in r])
assert data.shape==(1687,35)
S = np.cov(data.T,ddof=0)
g = np.repeat(np.arange(5),[5,5,7,8,10])
i = np.arange(35)
free = i[1:][g[1:]==g[:-1]]
t = np.tril_indices(5)
def unpack(b):
    L = np.eye(5)[g]
    L[free,g[free]] = b[:30]
    D = np.zeros((5,5))
    D[t] = b[30:45]
    C = D@D.T
    return L,D,C,L@C@L.T+np.diag(b[45:])
def objective(b):
    L,D,C,A = unpack(b)
    Q = np.linalg.inv(A)
    score = Q-Q@S@Q
    grad = np.r_[2*(score@L@C)[free,g[free]],2*(L.T@score@L@D)[t],score.diagonal()]
    return np.linalg.slogdet(A)[1]+np.trace(S@Q),grad
start = np.r_[np.ones(30),np.eye(5)[t],np.ones(35)*.5]
fit = minimize(objective,start,jac=True,bounds=[(None,None)]*45+[(.01,None)]*35,
               method="L-BFGS-B",options={"ftol":1e-15,"gtol":1e-9})
assert np.max(abs(fit.jac))<1e-5
L,D,C,A = unpack(fit.x)
out = {"chisq":len(data)*(fit.fun-np.linalg.slogdet(S)[1]-35)}
for m in [2,3,4]:
    n = 4 if m==4 else 2
    beta = np.linalg.solve(C[:n,:n],C[:n,m])
    for j,b in enumerate(beta):
        out[f"b{m}{j}"] = b
        out[f"z{m}{j}"] = b*np.sqrt(C[j,j]/C[m,m])
for j in range(2):
    out[f"ind{j}"] = sum(out[f"b{m}{j}"]*out[f"b4{m}"] for m in [2,3])
    out[f"total{j}"] = out[f"ind{j}"]+out[f"b4{j}"]
print(json.dumps({"declared_methods_run":out}))
