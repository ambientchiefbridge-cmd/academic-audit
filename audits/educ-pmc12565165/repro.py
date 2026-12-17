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
a = sheet(0)
Z = np.array([[float(row[s]) for s in list(row)[2:]] for row in a])
X = np.array([Z[:,4:6].mean(1),Z[:,3],Z[:,:3].mean(1),Z[:,9:].mean(1),Z[:,6:9].mean(1)])
out = {}
for j,x in enumerate(X):
    out[f"m{j}"] = x.mean()
    out[f"s{j}"] = x.std(ddof=1)
    for i in range(j):
        out[f"r{j}{i}"] = np.corrcoef(x,X[i])[0,1]
a = Z[:,9:]
out["alpha"] = 16/15*(1-a.var(0).sum()/a.sum(1).var())
print(json.dumps({"declared_methods_run":out}))
