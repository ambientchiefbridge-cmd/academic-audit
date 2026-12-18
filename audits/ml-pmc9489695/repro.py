"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path({4: 'blob_file4.xlsx'}[index]).read_bytes()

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

data = sheet(4,2)
assert data[0]['F']=='Duration (yr)' and data[0]['G']=='DeltaT'
pairs = [r for r in data[1:] if 'H' in r and 'I' in r]
assert len(pairs)==len(data)-1
out = {'pairedRecords':len(pairs)}
for key,col in [('years','F'),('warming','G')]:
    v = [float(r[col]) for r in pairs]
    out[key+'Min'] = min(v)
    out[key+'Max'] = max(v)
    out[key+'Mean'] = sum(v)/len(v)
print(json.dumps({'declared_methods_run':out}))
