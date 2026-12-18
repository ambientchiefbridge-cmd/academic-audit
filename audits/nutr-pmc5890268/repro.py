"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path({5: 'blob_file5.xlsx', 6: 'blob_file6.xml'}[index]).read_bytes()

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

from math import sqrt
data=sheet(5)[1:]
out={}
for gas in ['CO2','CH4']:
    for zone in ['Slope','Valley','Ridge']:
        base=gas+zone
        for id,period in [('Before','Pre-Drought'),('During','Drought')]:
            rows1=[r for r in data if r['A']==period and r['C']==zone and r['D'].startswith(gas)]
            n=sum(int(r['I']) for r in rows1)
            mean=sum(int(r['I'])*float(r['E']) for r in rows1)/n
            var=sum((int(r['I'])-1)*float(r['F'])**2 + int(r['I'])*(float(r['E'])-mean)**2 for r in rows1)/(n-1)
            out[base+id]=mean
            out[base+id+'SD']=sqrt(var)
            out[base+id+'Equal']=sum(float(r['E']) for r in rows1)/len(rows1)
            out[base+id+'Count']=n
        out[base+'Pct']=100*(out[base+'During']/out[base+'Before']-1)
        out[base+'EqualPct']=100*(out[base+'DuringEqual']/out[base+'BeforeEqual']-1)
out['consumed']=-out['CH4SlopeDuring']
article=' '.join(' '.join(ET.fromstring(raw(6)).itertext()).split())
match=re.search(r'total precipitation in 2015 was only ([0-9]+) mm, compared to a mean and standard error of ([0-9]+)',article)
observed,reference=map(int,match.groups())
out['decline']=100*(1-observed/reference)
alt={'decline':100*observed/reference,
     'CH4ValleyDuring':int(out['CH4ValleyDuring']*100)/100,
     'CH4ValleyBeforeSD':int(out['CH4ValleyBeforeSD']*100)/100}
print(json.dumps({'declared_methods_run':out,'mechanism_counterfactual_run':alt}))
