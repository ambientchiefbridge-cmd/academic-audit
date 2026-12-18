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

from scipy.stats import linregress
annual = sheet(4,5)[1:]
area = sheet(4,3)[3:]
years = [int(r['A']) for r in annual]
assert years==list(range(1985,2020))
assert all(x['A']==y['A'] and abs(float(x['B'])-float(y['D']))<1e-6 for x,y in zip(annual,area))
def avg(v):
    return sum(v)/len(v)
out = {}
for c in 'BCDEFGIK':
    for label,a,b in [('early',1985,2013),('late',2014,2019),('all',1985,2019)]:
        yr,v = zip(*[(y,float(r[c])) for y,r in zip(years,annual) if a<=y<=b and r.get(c,'nan').lower()!='nan'])
        fit = linregress(yr,v)
        for metric,num in [('slope',fit.slope),('p',fit.pvalue),('r2',fit.rvalue**2),('mean',avg(v))]:
            out[c+label+metric]=float(num)
out['heatP']=100*out['Glatep']
out['kelpLoss']=100*(1-out['Blatemean']/out['Bearlymean'])
out['rawHeatP']=100*out['Flatep']
alt={'Clatep':int(100*out['Clatep'])/100}
print(json.dumps({'declared_methods_run':out,'mechanism_counterfactual_run':alt}))
