"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path({100: 'blob_file100.zip', 101: 'blob_file101.zip'}[index]).read_bytes()

from zipfile import ZipFile
import numpy as np
from scipy.optimize import minimize

z = ZipFile(io.BytesIO(raw(100)))
path = next(n for n in z.namelist() if n.endswith("riclpm_analysis_data.csv"))
data = np.array([[float(r[p+str(t)]) if r[p+str(t)] not in ("","-9999","NA") else np.nan
                  for t in range(1,5) for p in ("EBS","PAE")]
                 for r in csv.DictReader(io.StringIO(z.read(path).decode("utf-8-sig")))])
masks = np.isfinite(data)
out = {"sample":len(data)}
groups = []
for m in np.unique(masks,axis=0):
    a = data[np.all(masks==m,axis=1)][:,m]
    groups.append((m,len(a),a.mean(0),np.cov(a.T,ddof=0)))
def unpack(b):
    B = b[8:12].reshape((2,2))
    A = np.linalg.inv(np.eye(8)-np.kron(np.eye(4,k=-1),B))
    D = np.zeros((8,8))
    R = np.zeros((2,2))
    for j,(x,y,z) in enumerate(b[12:].reshape((5,3))):
        tmp = [[x*x,x*y],[x*y,y*y+z*z]]
        if j==0:
            R[:] = tmp
        else:
            D[2*j-2:2*j,2*j-2:2*j] = tmp
    V = A@D@A.T
    return A,R,V,V+np.tile(R,(4,4))
def loss(b):
    A,R,V,C = unpack(b)
    g = np.zeros_like(b)
    G = np.zeros_like(C)
    total = 0.
    for m,n,y,s in groups:
        u = b[:8][m]-y
        idx = np.ix_(m,m)
        Q = np.linalg.inv(C[idx])
        H = (s+np.outer(u,u))@Q
        total += n*(np.linalg.slogdet(C[idx])[1]+np.trace(H)+len(u)*np.log(2*np.pi))
        G[idx] += n*(Q-Q@H)
        g[:8][m] += 2*n*(Q@u)
    L = A.T@G@A
    M = 2*A.T@G@V
    g[8:12] = sum(M[j:j+2,j-2:j] for j in [2,4,6]).ravel()
    scores = [G.reshape(4,2,4,2).sum((0,2))]+[L[j:j+2,j:j+2] for j in range(0,8,2)]
    for j,(x,y,z) in enumerate(b[12:].reshape((5,3))):
        g[12+3*j:15+3*j] = (2*scores[j]@np.array([[x,0],[y,z]]))[np.tril_indices(2)]
    return total/len(data),g/len(data)
b0 = np.r_[np.nanmean(data,0),.1,0,0,.1,.8,-.1,.6,np.tile([1.,0.,.7],4)]
res = minimize(loss,b0,jac=True,method="BFGS",tol=1e-9)
assert abs(res.jac).max()<1e-5
A,R,V,C = unpack(res.x)
out["aic"] = res.fun*len(data)+2*len(res.x)
out["between"] = R[0,1]
out["corr"] = R[0,1]/np.sqrt(R[0,0]*R[1,1])
for j,v in enumerate(res.x[8:12]):
    out[f"path{j}"] = v
    for t in (0,1,2):
        i,k = 2*t+j%2,2*t+2+j//2
        out[f"std{j}_{t}"] = v*np.sqrt(V[i,i]/V[k,k])
print(json.dumps({"declared_methods_run":out}))
