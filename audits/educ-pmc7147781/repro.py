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
    return table

import numpy as np
from scipy.stats import ttest_ind,ttest_rel

a,b,x,y = np.array([[float(r[c]) for c in "BCFG"] for r in sheet(0)[2:]]).T
out = {}
for j,z in enumerate([a,b,x,y]):
    out[f"mean{j}"] = z.mean()
    out[f"sd{j}"] = z.std(ddof=1)
for j,z in enumerate([b-a,y-x]):
    out[f"gain{j}"] = z.mean()
    out[f"up{j}"] = int(sum(z>0))
    out[f"down{j}"] = int(sum(z<0))
    out[f"t{j}"] = ttest_rel(z,z*0).statistic
out["difference"] = (b-a).mean()-(y-x).mean()
out["t"] = ttest_ind(b-a,y-x).statistic
print(json.dumps({"declared_methods_run":out}))
