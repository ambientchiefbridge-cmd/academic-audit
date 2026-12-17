"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

from zipfile import ZipFile
import re
import numpy as np
from scipy.stats import t

with ZipFile(io.BytesIO(raw(0))) as z:
    src = z.read("OSF/Code/Zearn Main Manuscript OSF.Rmd").decode()
    interventions = re.findall("'([^']+)'",src.split("intv_var = c(",1)[1].split(")",1)[0])
    controls = re.findall('"([^"]+)"',src.split("control =  c(",1)[1].split(")",1)[0])
    assert len(controls)==18 and len(interventions)==15
    with z.open("OSF/Data/Clean/BCFG-Zearn Megastudy OSF.csv") as f:
        data = csv.reader(io.TextIOWrapper(f, encoding="utf8"))
        names = next(data)
        fields = ["average_student_badges","Interventions","Personalized"] + interventions + controls
        idx = [names.index(k) for k in fields]
        si = names.index("deidentified_school_fixed_effect")
        schools, values = [], []
        for row in data:
            schools.append(row[si])
            values.append([row[j] for j in idx])

a = np.asarray(values,dtype=float)
del values
w = a[:,fields.index("total_associated_students")]
g = np.unique(schools,return_inverse=True)[1].ravel()
denom = np.bincount(g,w)
out = {"teachers":len(g),"schools":len(denom),"students":int(w.sum())}
demeaned = np.array([(x-(np.bincount(g,w*x)/denom)[g])*np.sqrt(w) for x in a.T]).T
for name,cols in [("pooled",[1]),("weekly",list(range(3,18))),("personal",[2])]:
    ix = cols+list(range(18,len(fields)))
    X,y = demeaned[:,ix],demeaned[:,0]
    b = np.linalg.lstsq(X,y,rcond=None)[0]
    intercept = np.average(a[:,0]-a[:,ix]@b,weights=w)
    intercept += np.mean(a[a[:,2 if name=="personal" else 1]==0,18:],axis=0) @ b[-18:]
    out[name+"Base"]=intercept
    df = len(y)-len(ix)-len(denom)
    se = np.sqrt(np.diag(np.linalg.inv(X.T@X))*np.sum((y-X@b)**2)/df)
    p = t.sf(abs(b/se),df)*2
    out[name] = float(b[0])
    out[name+"Pct"] = 100*b[0]/intercept
    out[name+"P"] = p[0]
    if name=="weekly":
        ranked = sorted(p[:15])
        out["bh"] = float(min(15*pv/i for i,pv in enumerate(ranked,1)))
        assert b[0]==max(b[:15]) and p[0]==ranked[0]
        out["coefficients"] = list(b[:15])
print(json.dumps({"declared_methods_run":out}))
