from base64 import b64decode
"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    data = Path(f"blob_file{index}.bin").read_bytes()
    return b64decode(json.loads(data)["content"]) if index in [10105, 10114] else data

import re
from zipfile import ZipFile
def model_list(label):
    text=raw(10114).decode()
    return set(re.findall("'([^']+)'",text.split(label+" = [",1)[1].split("]",1)[0]))
models=model_list('models_all')&model_list('models_ecs')
with ZipFile(io.BytesIO(raw(501))) as z:
    files=[n for n in z.namelist() if '_CC_' in n and n.endswith('.csv')]
    regions={n.split('_CC_')[0] for n in files}
    for prefix in regions:
        assert {n.split('_CC_')[1][:-4] for n in files if n.startswith(prefix+'_CC_')}==models
    f=next(n for n in z.namelist() if n.endswith('marginals_splines_subnational_lm.csv'))
    r=list(csv.DictReader(io.StringIO(z.read(f).decode())))
points=[(float(x['T_mean'])-273.15,float(x['estimate'])) for x in r]
cross=[a-u*(b-a)/(v-u) for (a,u),(b,v) in zip(points,points[1:]) if u*v<0]
assert len(cross)==2 and points[0][1]>0
out={'models':len(models),'lower':cross[0],'upper':cross[1]}
print(json.dumps({'declared_methods_run':out}))
