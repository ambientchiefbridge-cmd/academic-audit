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

records = rows(0)
base = ["Math Anxiety", "Math Performance", "General Trait Anxiety", "Word Performance"]
x, y, general, word = np.array([[float(r[name]) for name in base] for r in records]).T
controls = np.column_stack([np.ones(len(x)), general, word])
xy = np.column_stack([x, y])
resid = xy - controls @ np.linalg.lstsq(controls, xy, rcond=None)[0]
out = {"raw": float(np.corrcoef(x, y)[0,1]), "partial": float(np.corrcoef(resid.T)[0,1]),
       "xmean": float(x.mean()), "ymean": float(y.mean()), "word": float(word.mean())}
for measure in ["Baseline HF-HRV", "Anticipatory HF-HRV - Math", "Task HF-HRV - Math"]:
    h = np.array([float(r[measure]) if r[measure] != "NA" else np.nan for r in records])
    sample = np.isfinite(h)
    design = np.column_stack([controls, x, h, h*x])[sample]
    beta, _, rank, _ = np.linalg.lstsq(design, y[sample], rcond=None)
    err = y[sample] - design @ beta
    df = len(err)-rank
    se = np.sqrt(np.linalg.inv(design.T @ design)[-1,-1]*(err@err)/df)
    stat = beta[-1] / se
    key = measure.split()[0]
    out[key + "_t"] = float(stat)
    out[key + "_p"] = float(2*t.sf(abs(stat), df))
    out[key + "_df"] = int(df)
print(json.dumps({"declared_methods_run": out}))
