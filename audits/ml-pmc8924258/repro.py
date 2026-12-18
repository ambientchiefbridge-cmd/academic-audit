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

import math
fig=sheet(4,2)
out={}
for key,a,b in zip(['NE','SE','MT','CA','PNW'],'CEGIK','DFHJL'):
    for c in [a,b]:
        assert abs(sum(float(r[c])for r in fig[3:18])-100)<.001
    out[key]=100*(float(fig[-1][b])/float(fig[-1][a])-1)
oak,=[r for r in fig[3:18] if r['B']=='Quercus']
out['oak']=float(oak['D'])-float(oak['C'])
taxa=sheet(4)[4:]
out['taxa']=len(taxa)
early=[r for r in taxa if float(r['E'])<0 and r['B']!='Betula']
late=[r for r in taxa if float(r['E'])>0]
out['earlyN']=len(early)
for key,group,start,end in [('early',early,'E','F'),('late',late,'E','F'),('moderate',early,'C','D')]:
    changes=[float(r[end])-float(r[start]) for r in group]
    out[key+'Min']=min(changes)
    out[key+'Max']=max(changes)
assert next(r for r in early if float(r['F'])-float(r['E'])==out['earlyMin'])['B']=='Acer'
alt={'earlyMin':math.ceil(out['earlyMin'])}
print(json.dumps({'declared_methods_run':out,'mechanism_counterfactual_run':alt}))
