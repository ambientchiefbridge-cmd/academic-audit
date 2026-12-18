"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

import re
from zipfile import ZipFile
from statistics import mean, stdev
with ZipFile(io.BytesIO(raw(501))) as z:
    def take(name):
        member, = [f for f in z.namelist() if f.endswith(name)]
        return z.read(member).decode('utf-8-sig')
    rows1=list(csv.DictReader(io.StringIO(take('Heron Island benthic cover 2015-2024.csv'))))
    script=take('Benthic cover over time.Rmd')
cols=re.search(r'Total_Hard_Coral= sum\(c\((.+?)\)\)',script)[1].replace(' ','').split(',')
assert len(cols)==len(set(cols))==18
def select(month):
    obs=[r for r in rows1 if r['Date'].startswith(month)]
    v={(r['Site'],r['Transect']):sum(float(r[c]) for c in cols) for r in obs}
    assert len(obs)==len(v)==24
    return v
a,b,m=map(select,['2016-09','2024-09','2024-05'])
assert a.keys()==b.keys()==m.keys()
out={'start':mean(a.values()),'end':mean(b.values()),'may':mean(m.values()),
     'startSE':stdev(a.values())/len(a)**.5,'endSE':stdev(b.values())/len(b)**.5}
out['loss']=100*(1-out['end']/out['start'])
assert abs(out['start']-42.9)>.05 and abs(out['end']-24.3)>.05
for i,site in enumerate(sorted({x[0] for x in a})):
    keys=[q for q in a if q[0]==site]
    assert len(keys)==3
    out['site'+str(i)]=mean(100*(b[q]-a[q])/a[q] for q in keys)
assert site=='Shallow Lagoon'
alt={'site6':mean(100*(round(b[q],1)/round(a[q],1)-1) for q in a if q[0]=='Reef Flat')}
print(json.dumps({'declared_methods_run':out,'mechanism_counterfactual_run':alt}))
