"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

import numpy as np
import gzip, struct
from scipy.stats import f

# Decode just the numeric and character vectors in this R XDR data frame.
buf = gzip.decompress(raw(24))
assert buf.startswith(b"RDX3\nX\n")
stream = io.BytesIO(buf)
stream.seek(buf.index(b"qn_data_itt")+len(b"qn_data_itt"))
def integer():
    return struct.unpack(">I",stream.read(4))[0]
assert integer()==787 and integer()==20
def string():
    assert integer() & 255 == 9
    return stream.read(integer()).decode()
def vector():
    kind, size = integer(), integer()
    assert size==74 and kind in (14,16)
    if kind==16:
        return np.array([string() for _ in range(size)])
    return np.frombuffer(stream.read(8*size),dtype=">f8")
cols = [vector() for _ in range(20)]
names = b"names"+struct.pack(">II",16,20)
stream.seek(buf.index(names,stream.tell())+len(names))
data = dict(zip([string() for _ in cols],cols))
arm = data["group"]=="TG"
assert sum(arm)==36
out = {}
for name in ("GEM_Total","EMK_EM_P","EMK_ER_P","SDQ_PB","SDQ_Total","EMK_EM_CH","EMK_ER_CH","EMK_PB_CH"):
    pre = data[name+"_T1"]
    change = (data[name+"_T2"]-pre)*(-1 if name=="SDQ_Total" else 1)
    X = np.column_stack([np.ones(len(arm)),pre,arm])
    b = np.linalg.lstsq(X,change,rcond=None)[0]
    v = sum((change-X@b)**2)/71*np.linalg.inv(X.T@X)[2,2]
    stat = b[2]**2/v
    out[name] = stat
    out[name+"_prob"] = f.sf(stat,1,71)
    out[name+"_gain"] = change[arm].mean()
print(json.dumps({"declared_methods_run":out}))
