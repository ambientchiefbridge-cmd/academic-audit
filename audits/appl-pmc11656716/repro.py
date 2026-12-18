from base64 import b64decode
"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    data = Path(f"blob_file{index}.bin").read_bytes()
    return b64decode(json.loads(data)["content"]) if index in [10101] else data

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

from statistics import mean, stdev
a=sheet(501,3)[1:]
b=sheet(501,4)[1:]
assert b'sd(perc_diff)/sqrt(length(perc_diff))' in raw(10101)
def series(g):
    return [float(x['B']) for x in a if x['A']==g]
def values(t):
    return {x['A']:float(x['C']) for x in b if x['B']==t}
openwater=values('open')
panel=values('panel')
assert openwater.keys()==panel.keys() and len(panel)==9
d=[100*(panel[j]/openwater[j]-1) for j in panel]
assert max(abs(x-y) for x,y in zip(sorted(d),sorted(series('bulk'))))<1e-7
out={}
for g in ('bulk','dif_co2','dif_ch4','eb_ch4'):
    v=d if g=='bulk' else series(g)
    out[g]=mean(v)*(-1 if g.startswith('dif') else 1)
    out[g+'_se']=stdev(v)/len(v)**.5
assert sum(x>0 for x in d)==5 and 20.89<100*(sum(panel.values())/sum(openwater.values())-1)<20.90
print(json.dumps({'declared_methods_run':out}))
