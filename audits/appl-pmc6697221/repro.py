"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path({1: 'blob_file1.xlsx'}[index]).read_bytes()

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

existing = sheet(1,1)
future = sheet(1,2)
world = existing[2]
assert world['A']=='WORLD' and future[2]['A']=='World'
# Distinguish the regional panel from the country detail below it.
assert existing[10]['A']==future[10]['A']=='Rest of World'
def amount(row,cols):
    return sum(float(row[c]) for c in cols)
sector = amount(world,'BCDEFGHI')
regional = sum(amount(r,'BCDEFGHI') for r in existing[3:11])
assert abs(sector-regional)<0.01
coal = float(future[2]['B'])
other = amount(future[2],'CDE')
assert abs(coal+other-sum(float(r['F']) for r in future[3:11]))<1e-6
out = dict(existing=sector,planning=coal+other,combined=regional+coal+other,
           coal=coal,noncoal=other,electricity=float(world['B']),industry=float(world['C']),
           transport=amount(world,'DEF'),buildings=amount(world,'GHI'))
for key in ['electricity','industry','transport']:
    out[key+'Pct'] = 100*out[key]/sector
alt = {"noncoal":round(float(future[2]["F"]))-round(coal)}
print(json.dumps({"declared_methods_run":out,"mechanism_counterfactual_run":alt}))
