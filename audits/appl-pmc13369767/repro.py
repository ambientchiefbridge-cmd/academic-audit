"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path({4: 'blob_file4.xlsx', 6: 'blob_file6.xlsx', 7: 'blob_file7.xlsx', 8: 'blob_file8.xlsx'}[index]).read_bytes()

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

power=sheet(4)
tech=sheet(6)
carbon=sheet(7)
assert power[0]['X']==tech[0]['AA']==carbon[0]['X']=='2100'
out={}
sectors=['Commercial','Electricity','Industry','Residential','Transportation']
def levels(tag):
    r=[a for a in carbon[1:] if a['A']==tag and a['C']=='sum' and a['B'] in sectors]
    assert len(r)==5 and set(a['B'] for a in r)==set(sectors)
    return {a['B']:float(a['X']) for a in r}
for case in ('126','245','370','585'):
    prefix='SSP'+case
    c,m,d=[levels(prefix+id) for id in ['_Constant','_CMIP','']]
    out['saving'+case]=1000*(sum(c.values())-sum(m.values()))
    out['delta'+case]=-1000*sum(d.values())
    for sector in sectors:
        out[sector+case]=1000*(m[sector]-c[sector]-d[sector])
regional=sheet(8,4)
groups={r['B'] for r in regional[1:]}
assert all(r['A']=='SSP585' for r in regional[1:])
assert len(regional)-1==len(groups)*len(sectors)
assert {(r['B'],r['C']) for r in regional[1:]}=={(g,s) for g in groups for s in sectors}
out['regions']=len(groups)
for col in 'IJKLMNOPQRSTUVWX':
    date=carbon[0][col]
    assert date==regional[0][col]
    def figure5(tail):
        return 1000*sum(float(r[col]) for r in carbon[1:] if r['A']=='SSP585'+tail and r['B'] in sectors and r['C']=='sum')
    gap=figure5('_Constant')-figure5('_CMIP')
    out['regionalMean'+date]=gap/len(groups)
    out['levelSaving'+date]=gap
    out['changeSaving'+date]=-figure5('')
    out['regionalRaw'+date]=-sum(float(r[col]) for r in regional[1:])
    # Sensitivity only. The sheet specifies Mt without identifying the mass basis.
    out['regionalAsCarbon'+date]=out['regionalRaw'+date]*44/12
def energy(table,col,units,scenario,service,group=''):
    return sum(float(r[col]) for r in table[1:] if r['A']==scenario and r.get(units)=='EJ'
               and service in r['C'] and r['C'].startswith(group))
for case in ('126','585'):
    for service in ('cooling','heating'):
        sign=1 if service=='cooling' else -1
        for prefix,table,col,u in [('demand',power,'X','Y'),('tech',tech,'AA','AB')]:
            a,b=[energy(table,col,u,'SSP'+case+q,service) for q in ('_CMIP','_Constant')]
            out[prefix+case+service]=sign*100*(a/b-1)
        for group in ('comm','resid'):
            a,b=[energy(power,'X','Y','SSP'+case+q,service,group) for q in ('_CMIP','_Constant')]
            out[group+case+service]=sign*(a-b)
            out['rounded'+group+case+service]=sign*(round(a,1)-round(b,1))
alt={'saving585':round(out['delta585'],-2),
     'demand126cooling':out['tech126cooling'],
     'demand126heating':int(out['tech126heating']),
     'resid585cooling':out['roundedresid585cooling']}
print(json.dumps({'declared_methods_run':out,'mechanism_counterfactual_run':alt}))
