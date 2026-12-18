from base64 import b64decode
"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    data = Path({4: 'blob_file4.xlsx', 112: 'blob_file112.bin'}[index]).read_bytes()
    return b64decode(json.loads(data)["content"]) if index in [112] else data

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

r=sheet(4,2)[1:]
assert b'precipWeeks <- precipLengths/7' in raw(112)
def coef(var,days,group='all',axis='lat'):
    name=var+str(days-1)+'d'+str(days)+'dl'
    row,=[x for x in r if (x['A'],x['B'],x['D'])==(name,group,axis)]
    assert int(row['C'])==1000
    return float(row['L'])
e=coef('precip',365,'rural electricity')
out={'electric':10*e,'without':10*coef('precip',365,'rural no electricity')}
for day in (7,365):
    out['water'+str(day)]=-10*coef('precip',day)
    out['heat'+str(day)]=coef('tmax',day)
    assert coef('precip',day,'all','lon')<0<coef('tmax',day,'all','lon')
out['daily7']=7*out['water7']
out['daily365']=7*out['water365']
alt={'electric':e,'daily7':out['water7'],'daily365':out['water365']}
print(json.dumps({'declared_methods_run':out,'mechanism_counterfactual_run':alt}))
