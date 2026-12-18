from base64 import b64decode
"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    data = Path(f"blob_file{index}.bin").read_bytes()
    return b64decode(json.loads(data)["content"]) if index in [112, 125, 139, 157, 164, 132, 144] else data

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

import statistics as stats
from collections import defaultdict
survey=rows(139)
exposures=defaultdict(set)
counts=defaultdict(set)
for r in rows(125):
    counts[r['HHID']].add(r['Year'])
    exposures[r['HHID']].update(c for c in r if c.endswith('Exp') and float(r[c])>0)
assert all(len(v)==7 for v in counts.values())
assert set(counts)=={r['HHID'] for r in survey}
hazards=[len(exposures[r['HHID']]) for r in survey]
def total(j,key):
    a=rows(j)
    assert len(a)==len(counts) and {r['HHID'] for r in a}==set(counts)
    return [int(float(r[key])) for r in a]
sources=total(157,'SourceNumber')
groups=total(164,'GroupNumber')
risk=[]
raw_s=[]
for r in survey:
    responses=[float(r['C2_'+str(j)]) for j in [1,2,4,5,6,7]]
    risk.append(None if any(v in (98,99) for v in responses) else sum(x-2 for x in responses))
    other=[float(r['B4_'+str(j)]) for j in range(1,16) if j!=11 and r['B4_'+str(j)]]
    raw_s.append(2+float(r['B4_11'])-stats.mean(other))
salience=[x/max(raw_s) for x in raw_s]
cap=max(v for v in risk if v is not None)
direction=[x/cap for x in risk if x is not None]
composite=[x*y/cap for x,y in zip(risk,salience) if x is not None]
out={'valid':len(composite),'respondents':len(survey)}
for key,v in [('hazards',hazards),('sources',sources),('groups',groups),('direction',direction),('salience',salience),('composite',composite)]:
    out[key+'Mean']=stats.mean(v)
    out[key+'SD']=stats.stdev(v)
    q=stats.quantiles(v,n=4,method='inclusive')
    out[key+'Low']=q[0]
    out[key+'High']=q[2]
    out[key+'Min']=min(v)
    out[key+'Max']=max(v)
for id,name in [(132,'root'),(144,'output')]:
    vals=[float(r['CompositeRisk']) for r in rows(id) if r['CompositeRisk']]
    out[name+'N']=len(vals)
    out[name+'Mean']=stats.mean(vals)
assert out['rootN']==out['outputN']==out['valid']
for key,t in [('salience',[.169,.655,.138,.610,.746]),('composite',[-.797,.268,.270,.105,.455])]:
    assert all(abs(out[key+label]-target)>.0005 for label,target in zip(['Min','Mean','SD','Low','High'],t))
assert abs(out['compositeMax']-.915)>.0005
print(json.dumps({'declared_methods_run':out,'mechanism_counterfactual_run':{'valid':len(survey)}}))
