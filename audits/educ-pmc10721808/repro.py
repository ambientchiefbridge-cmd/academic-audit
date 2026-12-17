"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

import re
from scipy.stats import norm
from zipfile import ZipFile

archive = ZipFile(io.BytesIO(raw(1)))
out = {}
for j,stem in enumerate(["se","ach","asc0"]):
    path = next(p for p in archive.namelist() if p.endswith("08_st_"+stem+"_a.out"))
    text = archive.read(path).decode("latin1").replace("\r","")
    text = text.split("\nMODEL RESULTS")[1].split("STANDARDIZED MODEL RESULTS")[0]
    for i,label in enumerate(["HAUPTSCHULE","MITTELSCHULE","REALSCHULE"]):
        group = text.split("\nGroup "+label)[1].split("\nGroup ")[0]
        for q,(response,predictor) in enumerate([("INT","INT"),("LIN","INT"),("LIN","LIN")],3):
            block = re.split("\n "+response+r"_\w+ +ON\n +INT_ST",group)[1].split("\n\n")[0]
            values = ("INT_ST"+block).split(predictor+"_ST")[1].splitlines()[0].split()
            b,se,t,p = map(float,values)
            key = f"{q}{j}{i}"
            out["b"+key] = b
            out["p"+key] = 2*norm.sf(abs(t))
            out["z"+key] = t
for q in [3,4,5]:
    keys = sorted([k[1:] for k in out if k.startswith("p"+str(q))],key=lambda k:out["p"+k])
    assert len(keys)==9
    last = 1
    for i in range(8,-1,-1):
        key = keys[i]
        last = min(last,out["p"+key]*9/(i+1))
        out["adj"+key] = last
print(json.dumps({"declared_methods_run":out}))
