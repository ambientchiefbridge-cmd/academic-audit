"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path
from base64 import b64decode


def raw(index):
    blob = json.loads(Path(f"blob_file{index}.bin").read_bytes())
    return b64decode(blob["content"])

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

import numpy as np

data = np.array([[float(x["Next"]), float(x["Reachout"]), float(x["Running"])-71.5]
                 for x in rows(0)])
out = {}
for i, width in enumerate([np.inf,20,15,10,13,13], 1):
    y, treat, grade = data[abs(data[:,2]) <= width].T
    X = np.column_stack([np.ones(len(y)), treat, grade])
    if i == 6:
        X = np.column_stack([X, treat*grade])
    coeff = np.linalg.lstsq(X, y, rcond=None)[0]
    out[f"n{i}"] = len(y)
    out[f"reach{i}"] = float(coeff[1])
    out[f"intercept{i}"] = float(coeff[0])
    if i == 6:
        out["interaction"] = float(coeff[3])
print(json.dumps({"declared_methods_run":out}))
