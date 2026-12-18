"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

from zipfile import ZipFile
import numpy as np
from collections import defaultdict
with ZipFile(io.BytesIO(raw(501))) as z:
    fig=z.read(next(f for f in z.namelist() if f.endswith('/fig3.ipynb')))
    assert b'source_epred_time_data.csv' in fig
with ZipFile(io.BytesIO(raw(502))) as z:
    f=next(f for f in z.namelist() if f.endswith('/source_epred_time_data.csv'))
    table=csv.DictReader(io.StringIO(z.read(f).decode()))
    series=defaultdict(list)
    for r in table:
        if r['date'] in ('2015-08-15','2024-08-15'):
            series[r['source'],int(r['date'][:4])].append(float(r['.epred']))
out={}
for key in ('snowmelt','glacier','rock_glacier'):
    a,b=[np.array(series[key,t]) for t in (2015,2024)]
    assert len(a)==len(b)==4000
    delta=b-a
    out[key]=float(b.mean()-a.mean())
    out[key+'_lower'],out[key+'_upper']=map(float,np.quantile(delta,[.025,.975]))
    out[key+'_warming']=float(100*np.mean(delta>0))
print(json.dumps({'declared_methods_run':out}))
