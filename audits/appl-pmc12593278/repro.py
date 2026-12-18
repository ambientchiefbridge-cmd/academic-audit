from base64 import b64decode
"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    data = Path(f"blob_file{index}.bin").read_bytes()
    return b64decode(json.loads(data)["content"]) if index in [101, 119] else data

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

from statistics import mean
r=sheet(101)[1:]
assert len(r)==42 and b'Summer_CH4_model <- lm' in raw(119)
def m(t,season,col,year=''):
    values=[float(v[col]) for v in r if v['D']==t and v['C']==season and year in v['B']]
    assert len(values) in (3,6,9)
    return mean(values)
out={}
for t in ('CR','FR','F'):
    for season in ('Summer','Winter'):
        out[t+season]=m(t,season,'E')
    out[t]=out[t+'Summer']+out[t+'Winter']
    if t!='F':
        out[t+'Mean']=m(t,'Summer','F')
        for year in ('2021','2022','2023'):
            out[t+year]=m(t,'Summer','F',year)
        assert out[t+'Summer']/out[t]>.96
out['reduction']=100*(1-out['FRMean']/out['CRMean'])
out['winter']=100*out['FWinter']/out['F']
out['n2o']=100*265*m('F','Winter','G')/out['F']
out['lower']=sum(out['FR'+y]<out['CR'+y] for y in ('2021','2022','2023'))
print(json.dumps({'declared_methods_run':out}))
