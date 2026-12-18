"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path({3: 'blob_file3.xlsx'}[index]).read_bytes()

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

table=sheet(3)
out={}
for key,start in [('temp',6),('rain',16)]:
    months=table[start-1]
    assert months['B']=='Jan' and months['M']=='Dec'
    data=table[start:start+8]
    assert len(data)==8
    records=[(float(r[c]),r['A'],months[c]) for r in data for c in 'BCDEFGHIJKLM']
    out[key+'Min']=min(records)[0]
    out[key+'Max']=max(records)[0]
    out[key+'MinCluster']=int(min(records)[1][0])
    out[key+'MaxCluster']=int(max(records)[1][0])
    out[key+'MaxOther']=max(x for x,label,month in records if label[0]!='1')
    for j in range(4):
        a,b=data[2*j:2*j+2]
        assert a['A']==str(j+1)+' low' and b['A']==str(j+1)+' up'
        assert all(float(a[c])<=float(b[c]) for c in 'BCDEFGHIJKLM')
print(json.dumps({'declared_methods_run':out}))
