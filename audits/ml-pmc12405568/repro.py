from base64 import b64decode
"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    data = Path(f"blob_file{index}.bin").read_bytes()
    return b64decode(json.loads(data)["content"]) if index in [103, 104, 105, 106, 10111, 10112, 10116] else data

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

from statistics import correlation
from struct import pack
def data(j,p=1):
    return {int(r['A']):r for r in sheet(j,p)[1:]}
t=data(105,2)
h=data(105)
f=data(106)
assert b'corrcoef(x,y)' in raw(10116)
def corr(x,a,y,b,years):
    return correlation([float(x[n][a]) for n in years],[float(y[n][b]) for n in years])
out={'trend':corr(h,'C',t,'C',range(1801,1949))}
c=data(104)
out['qcv']=corr(c,'B',c,'D',range(1500,1949))
out['mdv']=corr(c,'C',c,'E',range(1500,1949))
assert out['qcv']<0<out['mdv']
def means(year):
    values=[float(f[year][col]) for col in 'BDFH']
    for j,val in enumerate(values):
        rec=pack('<HHHHHd',515,14,year-1959,2*j+1,0,val)
        assert rec in raw(103)
    return values
a,b=means(2017),means(2072)
out.update(start=a[-1],end=b[-1])
for j,key in enumerate(['low','middle','higher','high']):
    out[key]=100*(b[j]/a[j]-1)
assert out['end']>625 and out['start']>305
assert out['low']>59.5 and out['middle']>75.5 and out['higher']>76.5
base=round(a[-1],-2)
alt={'start':base,'end':round(base*b[-1]/a[-1],-1)}
print(json.dumps({'declared_methods_run':out,'mechanism_counterfactual_run':alt}))
