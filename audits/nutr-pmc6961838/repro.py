"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path({1: 'blob_file1.xlsx', 2: 'blob_file2.xlsx'}[index]).read_bytes()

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

intake=sheet(1)[1:]
a=sheet(2,2)
assert a[1]['F']=='b.km' and a[1]['G']=='n.murre'
event=[r for r in a[2:] if 201505<=int(r['B'])*100+int(r['C'])<=201604]
assert len(event)==len({(r['A'],r['B'],r['C'])for r in event})
out={'rehab':len(intake),'emaciated':100*sum(r.get('P','').strip()=='Emaciated' for r in intake)/len(intake),
     'oiled':100*sum(r.get('P','').strip()=='Oiled' for r in intake)/len(intake)}
names=['Chukchi Sea','Aleutian Islands','Bering Sea','Gulf of AK','Southeast AK','Salish Sea','Northern WA','Southern WA','Northern OR','Southern OR','Northern CA']
assert set(names)==set(r['A']for r in event)
for j,name in enumerate(names):
    region=[r for r in event if r['A']==name]
    for key,col in [('surveys','D'),('birds','G'),('km','F')]:
        out[key+str(j)]=sum(float(r[col]) for r in region)
# Table 1 supplies the DOI, Beach Watch and BeachCOMBERS rows outside S2.
out['allSurveys']=sum(int(r['D'])for r in event)+164+975+403
out['allBirds']=sum(int(r['G'])for r in event)+20240+2927+5071
out['total']=out['allBirds']+out['rehab']+200+300+21435+383
out['distance']=sum(float(r['F'])for r in event)+381+1516+1125
alt={'distance':sum(float(r['F'])for r in event if r['A'] not in ('Gulf of AK','Salish Sea'))+359+2075+381+1516+1125}
print(json.dumps({'declared_methods_run':out,'mechanism_counterfactual_run':alt}))
