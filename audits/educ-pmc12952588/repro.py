"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path({103: 'blob_file103.docx', 104: 'blob_file104.xlsx', 105: 'blob_file105.xlsx'}[index]).read_bytes()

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

from scipy.stats import kruskal,chi2_contingency

groups = [[{key.lower():v for key,v in row.items()} for row in sheet(105,j)] for j in range(1,7)]
out = {"size":sum(bool(r.get("StudentID")) for r in sheet(104))}
for term in ["all","broad","error","purpose","trend"]:
    key = "total_"+term
    series = [[float(r[key]) for r in group if r[key]!=""] for group in groups]
    out[term] = float(kruskal(*series).statistic)
counts = [[sum(r[col]=="1" for r in g) for col in ["yes","unsure","idk"]] for g in groups]
out["confidence"] = float(chi2_contingency(counts)[0])
print(json.dumps({"declared_methods_run":out}))
