from base64 import b64decode
"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    data = Path(f"blob_file{index}.bin").read_bytes()
    return b64decode(json.loads(data)["content"]) if index in [106, 107, 111, 112] else data

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

import itertools
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
def fit(table,cols):
    a=np.array([[float(r[c]) for c in cols]for r in table])
    ok=np.isfinite(a).all(axis=1)
    y=np.array([int(r['CAT']) for r in table])[ok]
    mu=np.nanmean(a,0)
    sd=np.nanstd(a,0,ddof=1)
    x=(a[ok]-mu)/sd
    def obj(t):
        lo=t[0]+x@t[2:]
        gap=np.exp(t[1])
        l=expit(lo)
        h=expit(lo+gap)
        p=np.where(y==1,l,np.where(y==2,h-l,1-h))
        den=np.maximum(1e-15,p)
        dl=np.where(y==1,1,np.where(y==2,-1,0))*l*(1-l)/den
        dh=np.where(y==2,1,np.where(y==3,-1,0))*h*(1-h)/den
        return -np.log(den).sum(),-np.r_[(dl+dh).sum(),dh.sum()*gap,(dl+dh)@x]
    res=minimize(obj,np.array([-1.,.8,0.,0.,0.,0.]),jac=True,method='BFGS',options={'gtol':1e-7})
    assert np.linalg.norm(res.jac)<.001
    return 2*res.fun+12+84/48,cols,res.x,mu,sd,ok.sum()
t=rows(107)
_,cols,b,mu,sd,n=fit(t,('scrapers','OSDS_Eff','Sediment','RainMax3dS'))
assert n==49 and b'PM(i,j) = P2;' in raw(112)
pred=[]
for f,w in [(30,600000),(250,600000),(30,2500),(250,2500)]:
    grid=np.linspace(0,6,300)
    z=-mu/sd+np.array([grid[np.argmin(abs(np.round(grid*10*sd[0])-f))],grid[np.argmin(abs(grid*sd[1]-w**.5))],mu[2]/sd[2],mu[3]/sd[3]])
    h=expit(b[0]+z@b[2:]);mm=expit(b[0]+np.exp(b[1])+z@b[2:]);pred.append((h,mm-h,1-mm))

v=np.array([float(r['TCEnd']) for r in t])
out={'initial':100*pred[0][2],'both':100*pred[3][0],'mean':v.mean(),'se':v.std(ddof=1)/len(v)**.5,'minimum':v.min(),'maximum':v.max(),'reefs':len(v)}
alt={}
for j,label in enumerate(('fish','water'),1):
    out[label]=100*pred[j][1]
    alt[label]=100*sum(pred[j][:2])
    assert 3 < pred[3][0]/pred[j][0] < 6
print(json.dumps({'declared_methods_run':out,'mechanism_counterfactual_run':alt}))
