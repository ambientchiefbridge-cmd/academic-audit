"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path({3: 'blob_file3.zip'}[index]).read_bytes()

from zipfile import ZipFile
archive=ZipFile(io.BytesIO(raw(3)))
def inside(index):
    return archive.read(archive.namelist()[index])
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import re


def sheet(index, page=1):
    with ZipFile(io.BytesIO(inside(index))) as z:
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

assert b'RCP19_diff_annual = sum(RCP19_diff_agg)' in inside(43)
p,q=sheet(23)[1:],sheet(24)[1:]
tech=sheet(48)[1:]
out={}
for year in (2080,2100):
    a,b=[sum(float(r['E']) for r in rows if int(r['B'])==year) for rows in (p,q)]
    bars={r['B']:float(r['D']) for r in tech if int(float(r['A']))==year}
    assert len(bars)==13 and abs(sum(bars.values())-(b-a))<1e-7
    out['generation'+str(year)]=sum(bars.values())
    out['biomass'+str(year)]=bars['Biomass_CCS']
    if year==2080:
        out['drop']=100*(b-a)/a
        alt={'generation2080':sum(round(v) for v in bars.values())}
    else:
        out['demand']=float(next(r['E'] for r in sheet(13)[1:] if r['B']=='2100'))
        out['share']=100*out['demand']/b
out['removal']=float(next(r['CD'] for r in sheet(16,3)[1:] if r['A']=='USA'))
assert sheet(16,3)[0]['CD'].split('.')[0]=='2100'
out['storage']=float(next(r['D'] for r in sheet(11)[1:] if r['B']=='2100'))
print(json.dumps({'declared_methods_run':out,'mechanism_counterfactual_run':alt}))
