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

import numpy as np
def highbreak(vals):
    a=np.sort(vals)
    n=len(a)
    s=np.r_[0,np.cumsum(a)]
    q=np.r_[0,np.cumsum(a*a)]
    def loss(j,t):
        return q[t]-q[j]-(s[t]-s[j])**2/(t-j)
    j=np.arange(1,n-1)
    _,idx=min((np.min(loss(0,j[:t-1])+loss(j[:t-1],t))+loss(t,n),t) for t in range(2,n))
    return a[idx-1]

def panel(j):
    a=sheet(3,j)[1:]
    data = {r['A']:r for r in a}
    assert len(data)==len(a)
    return data
out = {}
for period,offset,zone in [('day',0,'Cold'), ('night',1,'Arid')]:
    baseline = panel(3+offset)
    driver = panel(9+offset)
    joint = panel(11+offset)
    assert baseline.keys()==driver.keys()==joint.keys()
    n=len(baseline)
    values={key:float(r['C']) for key,r in baseline.items()}
    cut=highbreak(list(values.values()))
    high={key for key,v in values.items() if v>cut}
    group={key for key,r in baseline.items() if r['B']==zone}
    out[period+'cut']=float(cut)
    out[period+'high']=100*len(high)/n
    out[period+'regional']=100*len(high & group)/len(group)
    out[period+'roundedCount']=sum(v>round(float(cut),2) for v in values.values())
    out[period+'climate']=sum(r['D']=='Climate' for r in driver.values())
    out[period+'coverage']=100*out[period+'climate']/n
    for label in ('Minimal','Warming'):
        out[period+label]=100*sum(r['D']==label for r in joint.values())/n
    cities=set(driver)
    if offset==0:
        dayCities=cities
        out['n']=n
    else:
        assert cities==dayCities
for r in sheet(3,13)[1:]:
    if r['C']=='1':
        out[r['A'].split()[-1]+r['B']]=float(r['D'])
print(json.dumps({'declared_methods_run':out}))
