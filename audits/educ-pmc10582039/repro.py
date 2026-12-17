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

ratings = sheet(2)
pairs = sheet(3)
out = {g:len({r["ID"] for r in pairs if r["Group"]==g}) for g in ["Teacher","Parent"]}
subjects = ["Math","Science","Language Arts","Social Studies","Art","Gym","Music"]
Y = []
for sign,level in enumerate(["Visual","Hands-on"]):
    M = np.array([[float(r[s]) for s in subjects] for r in ratings if r["Condition"]==level])
    assert M.shape==(200,7)
    for j in range(7):
        out[f"m{sign}_{j}"] = M[:,j].mean()
        out[f"s{sign}_{j}"] = M[:,j].std(ddof=1)
    Y.append([M[:,:4].mean(),M[:,4:].mean()])
(v,w),(h,i) = Y
out.update(learning=(h+i-v-w)/4,category=(h+v-i-w)/4,interaction=(h-v-i+w)/4)
assert out["category"]<0 and out["interaction"]<0
print(json.dumps({"declared_methods_run":out}))
