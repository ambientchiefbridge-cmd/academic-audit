"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

from decimal import Decimal, ROUND_HALF_UP
from itertools import product
import re
from scipy.stats import t
from scipy.optimize import minimize
import numpy as np

data = rows(0)
rmd = raw(1).decode("utf-8-sig")
out = {"n":len(data)}
for gender in ["Woman","Man"]:
    out[gender] = sum(r["Gender"]==gender for r in data)
    out[gender+"_share"] = 100*out[gender]/len(data)
out["binary_gender_n"] = out["Woman"]+out["Man"]
out["white_indicator"] = sum(r["White"]=="TRUE" for r in data)

# Fit the two-factor measurement model on the complete 10-item records.
assert 'ULTrACFA <- cfa(model = ULTrAMod' in rmd
items = [f"ULTRA_{scale}_{j}" for scale in ("growth","fixed") for j in range(1,6)]
answers = np.array([[float(r[k]) for k in items] for r in data
                    if all(r[k] not in ("","NA") for k in items)])
S = np.cov(answers, rowvar=False, bias=True)
ix = np.arange(10)
factor = ix//5


def model(v):
    L = np.zeros((10,2))
    L[ix,factor] = v[:10]
    phi = np.array([[1.,v[-1]],[v[-1],1.]])
    return L @ phi @ L.T + np.diag(v[10:20]), L, phi


def objective(v):
    sigma, L, phi = model(v)
    inv = np.linalg.inv(sigma)
    loss = np.linalg.slogdet(sigma)[1] + np.sum(inv*S)
    grad = inv-inv@S@inv
    return loss,np.r_[2*(grad@L@phi)[ix,factor],np.diag(grad),2*(L.T@grad@L)[0,1]]


result = minimize(objective,np.r_[np.sqrt(np.diag(S)*.5),np.diag(S)*.5,-.4],
                  jac=True,method="L-BFGS-B",
                  bounds=[(None,None)]*10+[(.001,None)]*10+[(-.999,.999)],
                  options={"ftol":1e-14,"gtol":1e-8})
assert result.success and np.linalg.norm(result.jac)<1.e-4
sigma = model(result.x)[0]
out["cfa_n"] = len(answers)
out["cfa_df"] = 55 - len(result.x)
out["cfa_ml"] = len(answers)*(result.fun-np.linalg.slogdet(S)[1]-10)
residual = (S-sigma)/np.sqrt(np.outer(np.diag(S),np.diag(S)))
out["srmr"] = float(np.sqrt(np.mean(residual[np.tril_indices(10)]**2)))

# Extract arguments without executing arbitrary code from the source file.
pattern = (r"^r\.test\((\d+),\s*r12\s*=\s*([.\d-]+),\s*"
           r"r23\s*=\s*([.\d-]+),\s*r13\s*=\s*([.\d-]+)\)")
calls = re.findall(pattern,rmd,re.MULTILINE)
keys = ["belong","mastery","avoid","handicap","concern","persist","grade"]
assert len(calls) == len(keys)


def williams(n,x,y,z):
    # Two overlapping correlations x and y, with correlation z between predictors.
    det = 1 - x*x - y*y - z*z + 2*x*y*z
    assert det > 0
    denom = 2*(n-1)*det/(n-3) + ((x+y)/2)**2 * (1-z)**3
    return (x-y)*((n-1)*(1+z)/denom)**.5


alternate = {}
for key, arg in zip(keys,calls):
    n = int(arg[0])
    fixed, original, between = map(float,arg[1:])
    intended = williams(n,fixed,original,between)
    as_coded = williams(n,fixed,between,original)
    out[key+"_arguments"] = [n,fixed,original,between]
    out[key+"_p"] = float(2*t.sf(abs(intended),n-3))
    out[key+"_coded_unrounded"] = as_coded
    # The belonging statistic is printed as a magnitude, opposite to the code sign.
    out[key] = abs(intended) if key=="belong" else intended
    # Test conventional one-place rounding from a displayed two-place statistic.
    displayed = Decimal(format(as_coded,".2f")).quantize(Decimal(".1"),rounding=ROUND_HALF_UP)
    alternate[key] = float(abs(displayed) if key=="belong" else displayed)
    corners = [abs(williams(sample,fixed+x,original+y,between+z))
               for sample in (n,len(data))
               for x,y,z in product([-.005,.005],repeat=3)]
    out[key+"_corner_p"] = [float(2*t.sf(max(corners),n-3)),float(2*t.sf(min(corners),n-3))]

print(json.dumps({"declared_methods_run":out,"mechanism_counterfactual_run":alternate}))
