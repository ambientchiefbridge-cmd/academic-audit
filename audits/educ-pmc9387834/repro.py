"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path
from base64 import b64decode


def raw(index):
    blob = json.loads(Path(f"blob_file{index}.bin").read_bytes())
    return b64decode(blob["content"])

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import f

code = raw(0).decode("utf-8-sig")
names = ["Prepared_Notes", "Stuided_less", "Understanding", "Studied_same",
         "Less_anxious", "Did_not_study", "External_resources", "Studied_more", "No_Notes"]
for name in ("Prepared_Notes", "Understanding", "External_resources"):
    assert f"lme({name} ~ Exam_Score + FinalGrade + FinalExam" in code

data = list(csv.DictReader(io.StringIO(raw(2).decode("cp1252"))))
data = [r for r in data if float(r["Exam_Score"]) != 0]
_, ix, sizes = np.unique([r["Email"] for r in data], return_inverse=True, return_counts=True)
z = np.array([[1] + [int(r[k]) for k in names] + [float(r["Exam_Score"])] for r in data])
n, p = len(z), len(names)+1
sums = np.zeros((len(sizes), p+1))
np.add.at(sums, ix.ravel(), z)
cross = z.T @ z


def gram(ratio):
    return cross - sums.T @ (sums * (ratio / (1 + sizes*ratio))[:,None])


def rss(g, cols):
    r = g[cols,-1]
    return g[-1,-1] - r @ np.linalg.solve(g[np.ix_(cols,cols)], r)


def profile(ratio):
    g = gram(ratio)
    return (np.log1p(sizes*ratio).sum() + np.linalg.slogdet(g[:p,:p])[1] +
            (n-p)*np.log(rss(g, list(range(p)))/(n-p)))


ratio = minimize_scalar(profile, bounds=(0,30), method="bounded", options={"xatol":1e-10}).x
g = gram(ratio)
mse = rss(g, list(range(p)))/(n-p)
beta = np.linalg.solve(g[:p,:p], g[:p,-1])
cov = mse * np.linalg.inv(g[:p,:p])
df = n-len(sizes)-len(names)
out = {"df": df, "n": n, "clusters": len(sizes), "external_yes": int(z[:,7].sum())}
for col in [1,3,7]:
    name = names[col-1]
    fx = beta[col]**2 / cov[col,col]
    out[name + "_b"] = float(beta[col])
    out[name + "_marginal"] = float(f.sf(fx,1,df))
    previous = list(range(col))
    sequential = (rss(g,previous)-rss(g,previous+[col]))/mse
    out[name + "_F"] = float(sequential)
    out[name + "_p"] = float(f.sf(sequential,1,df))
    # Each possible set of covariates entered before this term in a sequential test.
    other = [j for j in range(1,p) if j != col]
    results = []
    for mask in range(1 << len(other)):
        cols = [0]+[j for i,j in enumerate(other) if mask & (1 << i)]
        results.append((rss(g,cols)-rss(g,cols+[col]))/mse)
    out[name + "_range"] = [float(min(results)), float(max(results))]
print(json.dumps({"declared_methods_run": out}))
