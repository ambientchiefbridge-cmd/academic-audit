"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

from math import log10, sqrt
from collections import defaultdict
from scipy.stats import ttest_ind

def times(file, before, after):
    by_sequence = defaultdict(list)
    reader = csv.DictReader(io.StringIO(raw(file).decode("utf8")))
    for r in reader:
        t, s = int(r["trial"]), int(r["seqComp"])
        if s!=1 and (t in before or t in after):
            by_sequence[r["ID"], t, s].append(log10(float(r["RT"])) if float(r["RT"]) else -float("inf"))
    groups = [{},{}]
    for (i,t,s), values in by_sequence.items():
        groups[int(t in after)].setdefault(i,[]).append(5*10**(sum(values)/len(values)))
    a,b = groups
    assert a.keys()==b.keys()
    initial = [sum(v)/len(v) for v in a.values()]
    gains = [x-sum(b[i])/len(b[i]) for i,x in zip(a,initial)]
    return initial,gains

out, alt = {}, {}
for ex,left,right,pre,post in [(1,1,3,range(16,19),range(20,61)),(2,7,5,range(16,19),range(19,61)),(3,9,10,range(2,5),range(6,9))]:
    a = times(left,pre,post)
    b = times(right,pre,post)
    for part,u,v in zip(("training","gain"),a,b):
        t,p = ttest_ind(u,v,equal_var=True)
        key = part+str(ex)
        out[key] = float(t)
        out[key+"p"] = float(p)
        out[key+"d"] = float(t*sqrt(1/len(u)+1/len(v)))
        alt[key+"d"] = float(t*sqrt(2/(len(u)+len(v))))
        out[key+"df"] = len(u)+len(v)-2
print(json.dumps({"declared_methods_run":out,"mechanism_counterfactual_run":alt}))
