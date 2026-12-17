"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

import re
import numpy as np
from scipy.optimize import minimize

data = rows(5)
rmd = raw(7).decode("utf-8-sig")
out = {"n":len(data), "institutions":len(set(r["Institution"] for r in data))}
for value, column in [("Woman","Gender"), ("Man","Gender"),
                      ("FirstGen","Generation"), ("ConGen","Generation")]:
    out[value] = sum(r[column]==value for r in data)
out["answered"] = sum(r["RaceEth"]!="Prefer not to respond" for r in data)
for key,label in [("white","White"), ("se","Southeast Asian"), ("pacific","Native Hawaiian"),
                  ("latinx","Latinx"), ("black","African American"), ("south","South Asian"),
                  ("east","East Asian"), ("mena","Middle Eastern"), ("native","Alaskan Native")]:
    out[key] = sum(label in row["RaceEth"] for row in data)


# A person contributes only once within a given identity. Separate literal
# delimiters from commas in parenthetical examples on the survey form.
for label, expected in [("White",[784,134]), ("Southeast Asian",[16,19]),
                        ("Native Hawaiian",[1,8])]:
    partition = [0,0]
    for r in data:
        categories = re.sub(r"\([^)]*\)", "", r["RaceEth"]).split(",")
        if any(label in value for value in categories):
            partition[int(len(categories)>1)] += 1
    assert partition == expected
    out[label+"_partition"] = partition


def fit(outcome):
    # Reconstruct the two second-order models in the deposited R Markdown.
    assert outcome+" ~ mindset + brilliance + universality + Gender + URM + Generation" in rmd
    career = outcome == "Persistence"
    names = ["growth","fixed","nonuni","uni","bril"]
    indicators = ["ULTRA_"+name+"_"+str(i) for name in names for i in range(1,6)]
    indicators += ["Career_Science","Career_Research","Career_GradSchool"] if career else ["Grade"]
    control = ["Gender","URM","Generation"]
    complete = [r for r in data if all(r[x] not in ("NA","") for x in indicators+control)]
    x = np.array([[float(r[k]) for k in indicators] +
                  [r["Gender"]=="Woman",r["URM"]=="TRUE",r["Generation"]=="FirstGen"]
                  for r in complete])
    n,p = x.shape
    S = np.cov(x,rowvar=False,bias=True)
    # Observed variables precede the first- and second-order factors.
    growth,fixed,nonuni,uni,bril,mind,univ = range(p,p+7)
    y = p+7 if career else 25
    q = p+7+int(career)
    A = np.zeros((q,q))
    V = np.zeros((q,q))
    V[p-3:p,p-3:p] = S[-3:,-3:]
    paths = []
    for i,latent in enumerate([growth,fixed,nonuni,uni,bril]+([y] if career else [])):
        A[5*i,latent] = 1.
        paths.extend((5*i+j,latent,1.) for j in range(1,3 if i==5 else 5))
    A[growth,mind] = A[uni,univ] = 1.
    paths.extend([(fixed,mind,-1.),(nonuni,univ,-1.)])
    predictors = [mind,bril,univ,p-3,p-2,p-1]
    paths.extend((y,j,0.) for j in predictors)
    variances = [(i,i,S[i,i]*.5) for i in range(p-3)]
    variances.extend((i,i,.25) for i in range(p,q))
    covariances = [(mind,bril,0.),(univ,bril,0.),(mind,univ,0.)]
    theta = np.array([u for _,_,u in paths+variances+covariances])
    ap, bp = np.array([(i,j) for i,j,_ in paths]).T
    av, bv = np.array([(i,j) for i,j,_ in variances+covariances]).T
    I = np.eye(q)
    base = np.linalg.slogdet(S)[1]+p

    def objective(v):
        A[ap,bp] = v[:len(paths)]
        V[av,bv] = V[bv,av] = v[len(paths):]
        trans = np.linalg.inv(I-A)
        implied = trans @ V @ trans.T
        sigma = implied[:p,:p]
        try:
            logdet = 2*np.log(np.diag(np.linalg.cholesky(sigma))).sum()
        except np.linalg.LinAlgError:
            return 1e6,np.zeros_like(v)
        inv = np.linalg.inv(sigma)
        loss = logdet+np.sum(inv*S)-base
        grad = trans[:p].T @ (inv-inv@S@inv)
        dA = 2*grad@implied[:p]
        dV = grad@trans[:p]
        return loss,np.r_[dA[ap,bp],dV[av,bv]*(1+(av!=bv))]

    res = minimize(objective,theta,jac=True,method="BFGS",options={"gtol":1e-8,"maxiter":1000})
    assert max(abs(res.jac)) < 1.e-5
    loss,_ = objective(res.x)
    trans = np.linalg.inv(I-A)
    cov = trans@V@trans.T
    df = p*(p+1)//2-len(theta)-6
    ref = n*(np.log(np.diag(S)[:-3]).sum()+np.linalg.slogdet(S[-3:,-3:])[1]-np.linalg.slogdet(S)[1])
    baseline_df = p*(p-1)//2-3
    result = {"n": n, "df": df, "chisq": n*loss, "r2": 1-V[y,y]/cov[y,y],
              "cfi": 1-(n*loss-df)/(ref-baseline_df),
              "tli": 1-(n*loss/df-1)/(ref/baseline_df-1),
              "rmsea": np.sqrt(max(0,loss/df-1/n))}
    for name,j in zip(["mind","bril","univ","gender","urm","gen"],predictors):
        result[name] = A[y,j]
        result[name+"_std"] = A[y,j]*np.sqrt(cov[j,j]/cov[y,y])
    for key,v in result.items():
        out[outcome+"_"+key] = float(v)


fit("Persistence")
fit("Grade")
print(json.dumps({"declared_methods_run":out}))
