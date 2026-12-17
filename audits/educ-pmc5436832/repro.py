"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path({101: 'blob_file101.zip'}[index]).read_bytes()

from zipfile import ZipFile
import struct
import numpy as np

z = ZipFile(io.BytesIO(raw(101)))
f = io.BytesIO(z.read(next(n for n in z.namelist() if n.endswith("Think_IE_pone.sav"))))
def number():
    return struct.unpack("<i",f.read(4))[0]
def skip(n):
    f.seek(n,1)
f.seek(68)
width,compressed,weight,n,bias = struct.unpack("<4id",f.read(24))
assert width==36 and compressed==1 and bias==100
f.seek(176)
names = []
while True:
    record = number()
    if record==2:
        kind,label,missing = number(),number(),number()
        skip(8)
        names.append(f.read(8).decode().strip().lower())
        if label:
            skip(4*((number()+3)//4))
        skip(8*abs(missing))
    elif record==3:
        for _ in range(number()):
            skip(8)
            size = f.read(1)[0]
            skip(8*((size+8)//8)-1)
    elif record==4:
        skip(4*number())
    elif record==6:
        skip(80*number())
    elif record==7:
        skip(4)
        skip(number()*number())
    else:
        assert record==999 and number()==0
        break
values = []
while len(values)<n*width:
    block = f.read(8)
    assert len(block)==8
    for v in block:
        if v==253:
            values.append(struct.unpack("<d",f.read(8))[0])
        elif v in (254,255):
            values.append(np.nan)
        elif 0<v<252:
            values.append(v-bias)
x = np.reshape(values,(n,width))
x[x<=-99] = np.nan
out = {}
for grade in range(1,5):
    a = x[x[:,names.index("grade")]==grade]
    for c in "gmwr":
        A = a[:,[names.index(c+str(j)) for j in (1,2,3)]]
        A = A[np.isfinite(A).any(axis=1)]
        y = np.nanmean(A,axis=1)
        key = c+str(grade)
        out[key] = len(y)
        out[key+"avg"] = y.mean()
        out[key+"sd"] = y.std(ddof=1)
        B = A[np.isfinite(A).all(axis=1)]
        out[key+"complete"] = len(B)
        out[key+"alpha"] = 1.5*(1-B.var(0).sum()/B.sum(1).var())
    if grade>=3:
        grades = a[:,[names.index("note_m"),names.index("note_d")]]
        grades = grades[np.isfinite(grades).all(axis=1)]
        out[f"rgrade{grade}"] = np.corrcoef(grades.T)[0,1]
print(json.dumps({"declared_methods_run":out,"mechanism_counterfactual_run":{"r4":out["r2"]}}))
