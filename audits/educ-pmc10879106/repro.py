"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

from scipy.stats import ttest_1samp


def read_csv(i):
    return list(csv.DictReader(io.StringIO(raw(i).decode("latin1")),delimiter=";"))


a,b = read_csv(3),read_csv(2)
assert b"mcnemar.test" in raw(6)
out={}
for i in (1,2):
    x=[r["coding_oe_s"+str(i)] for r in a]
    yes,no=x.count("1"),x.count("2")
    out["n"+str(i)]=yes+no
    out["chi"+str(i)]=(yes-no)**2/(yes+no)
    for j in range(1,8):
        key=f"s{i}_q{j}"
        y=[float(r[key].replace(",",".")) for r in a if r[key]]
        out[key]=sum(y)/len(y)
        out[key+"_p"]=float(ttest_1samp(y,3).pvalue)
for side in ["Downward","Upward"]:
    u,v=[s+"_OE_"+side+"Comparison" for s in ["Inherent","Extrinsic"]]
    pairs=[(r[u],r[v]) for r in b if r[u] and r[v]]
    i,j=pairs.count(("1","0")),pairs.count(("0","1"))
    out[side]=(abs(i-j)-1)**2/(i+j)
    out[side+"_a"]=sum(x=="1" for x,y in pairs)
    out[side+"_b"]=sum(y=="1" for x,y in pairs)
print(json.dumps({"declared_methods_run":out}))
