"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

from zipfile import ZipFile
from xml.etree import ElementTree as ET
import re


def sheet(index, page=1):
    with ZipFile(io.BytesIO(raw(index))) as z:
        strings = ["".join(t.itertext()) for t in ET.fromstring(z.read("xl/sharedStrings.xml"))] if "xl/sharedStrings.xml" in z.namelist() else []
        table = []
        for _, row in ET.iterparse(z.open(f"xl/worksheets/sheet{page}.xml")):
            if not row.tag.endswith("}row"):
                continue
            fields = {}
            for cell in row.findall("{*}c"):
                v = cell.findtext("{*}v")
                if cell.get("t") == "inlineStr":
                    v = "".join(cell.itertext())
                if v is not None:
                    fields[re.match("[A-Z]+", cell.get("r"))[0]] = strings[int(v)] if cell.get("t")=="s" else v
            if fields:
                table.append(fields)
            row.clear()
    return [{name:r.get(col, "") for col,name in table[0].items()} for r in table[1:]]
import numpy as np
from scipy import stats

records = sheet(1, 2)
u = "NORM_UniqueActions_Total_final"
f = "NORM_PropKeyFunction_final"
e = "ZIP_Education-25_Num"
m = "ZIP_MedIncome"
def select(*cols):
    return np.array([[float(r[c]) for c in cols] for r in records if all(r[c] not in ("","NA") for c in cols)]).T

out = {}
for key, col in (("age","Age"),("income",m)):
    x,y = select(col,u)
    out[key], out[key+"P"] = stats.pearsonr(x,y)
    out[key+"DF"] = len(x)-2
x,y,a = select(m,u,"Age")
def residual(x):
    return x - np.polyval(np.polyfit(a,x,1),a)
out["partial"] = stats.pearsonr(residual(x),residual(y))[0]
out["partialDF"] = len(a)-3
x,z,y = select(f,e,u)
for label, group in (("low",z==1),("high",z>1)):
    out[label], out[label+"P"] = stats.pearsonr(x[group],y[group])
    out[label+"DF"] = int(group.sum())-2
X = np.column_stack([np.ones(len(y)),x,z,x*z])
b = np.linalg.lstsq(X,y,rcond=None)[0]
var = np.sum((y-X@b)**2)/(len(y)-4)
se = (var*np.linalg.inv(X.T@X)[3,3])**0.5
out["interaction"] = 2*stats.t.sf(abs(b[3]/se),len(y)-4)
print(json.dumps({"declared_methods_run":out,"mechanism_counterfactual_run":{"partialDF":out["incomeDF"]}}))
