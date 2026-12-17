"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

import numpy as np
from scipy.stats import t

data = rows(12)
script = raw(2)
covars = ["Female", "Sleep.Change", "MVPA_sum.Change", "COVIDSem", "VirNatureGrp"]
design = np.array([[1]+[float(r[v]) for v in covars] for r in data])
assert len({r["randID"] for r in data}) == len(data)
out = {}
for i, col in enumerate(["PSWorryQuest", "MASQ_AnxArous", "MASQ_AnhDep", "RRQ_Rumination"]):
    name = col + ".Change"
    assert (name + " ~ (" + " + ".join(covars) + ")").encode() in script
    y = np.array([float(r[name]) for r in data])
    b, _, rank, _ = np.linalg.lstsq(design, y, rcond=None)
    df = len(y)-rank
    e = y-design @ b
    se = np.sqrt((e@e)/df * np.linalg.inv(design.T @ design)[-1,-1])
    out[f"p{i}"] = float(2*t.sf(abs(b[-1]/se), df))
    out[f"r{i}"] = float(1 - (e@e) / np.sum((y-y.mean())**2))
    out[f"drop{i}"] = -float(b[-1])
print(json.dumps({"declared_methods_run":out}))
