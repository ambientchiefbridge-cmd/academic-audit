"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path
from base64 import b64decode


def raw(index):
    blob = json.loads(Path(f"blob_file{index}.bin").read_bytes())
    return b64decode(blob["content"])

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

import re
import numpy as np
from scipy.stats import ttest_ind
from scipy.optimize import minimize

cells=json.loads(raw(1))["cells"]
source=lambda i:"".join(cells[i]["source"])
ids=set(re.findall(r"\d{4}",source(5).split("]")[0]))
assert len(ids)==48
data=[r for r in rows(4) if r["subID"] in ids and r["visit"] in ("pre","post")]
assert len(data)==96
excluded=re.search(r"isin\(\[(\d+)\]",source(25))[1]
lost=set(re.findall(r"subID == (\d+)\) & \(data_2tp_clean_lmer.visit == '(pre|post)'",source(25)))
valid=[r for r in data if r["subID"]!=excluded and (r["subID"],r["visit"]) not in lost]
assert len(valid)==82
out,other={},{}
variables=["AlphabetKnowledge","Decoding","PhonemeMatching","PhonemeSegmenting","EVTRaw","Retell","Grammar"]


def values(grp,visit,col):
    return np.array([float(r[col]) for r in data if r["group"]==grp and
                     (not visit or r["visit"]==visit) and r[col] not in ("","NA","NaN")])


for col in variables:
    for results,visit in [(out,"pre"),(other,None)]:
        a,b=[values(g,visit,col) for g in ["Letter","Language"]]
        results[col+"_letter"]=a.mean()
        results[col+"_language"]=b.mean()
        results[col+"_p"]=float(ttest_ind(a,b,equal_var=True).pvalue)
        results[col+"_t"]=abs(float(ttest_ind(a,b,equal_var=True).statistic))


def interaction(col):
    # With two visits the marginal covariance is a free 2 by 2 matrix.
    # Profile out its overall scale in the restricted likelihood.
    blocks={}
    for sid in ids:
        rr=sorted([r for r in valid if r["subID"]==sid and r[col] not in ("","NA","NaN")],
                  key=lambda r:r["visit"])
        if not rr:
            continue
        pattern=tuple(int(r["visit"]=="pre") for r in rr)
        block=[]
        for r in rr:
            a=1 if r["visit"]=="post" else -1
            b=1 if r["group"]=="Letter" else -1
            y=(float(r["AlphabetKnowledge_Upper"])+float(r["AlphabetKnowledge_Lower"]))/2 if col=="AlphabetKnowledge" else float(r[col])
            block.append([1,a,b,a*b,y])
        blocks.setdefault(pattern,[]).append(block)
    arrays=[(np.ix_(v,v),np.array(z)) for v,z in blocks.items()]
    n=sum(len(v)*len(a) for v,a in blocks.items())

    def likelihood(theta,full=False):
        s=np.exp(theta[0])
        c=np.tanh(theta[1])*s
        V=np.array([[1,c],[c,s*s]])
        gram=np.zeros((5,5))
        logdet=0.
        for index,z in arrays:
            part=V[index]
            logdet+=len(z)*np.linalg.slogdet(part)[1]
            gram+=np.einsum("nij,ik,nkl->jl",z,np.linalg.inv(part),z)
        M=gram[:4,:4]
        beta=np.linalg.solve(M,gram[:4,-1])
        scale=(gram[-1,-1]-beta@gram[:4,-1])/(n-4)
        if full:
            return float(beta[3]),float(np.sqrt(np.linalg.inv(M)[3,3]*scale))
        return logdet+np.linalg.slogdet(M)[1]+(n-4)*np.log(scale)

    fit=minimize(likelihood,[0,.6],method="Nelder-Mead",options={"xatol":1e-7})
    assert fit.success
    return likelihood(fit.x,True)


for col in variables:
    beta,se=interaction(col)
    out[col+"_beta"]=beta
    out[col+"_se"]=se
    other[col+"_beta"]=-beta  # reversing one contrast reverses the sign
print(json.dumps({"declared_methods_run":out,"mechanism_counterfactual_run":other}))
