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

from statistics import mean, stdev
from math import sqrt
from scipy.stats import t, pearsonr

data = rows(1)
out = {"n": len(data)}
for name, column in [("importance", "IA_importance"), ("time", "IA_should_be")]:
    a = [float(r[column]) for r in data if r[column]]
    out[name] = mean(a)
    out[name + "_half"] = float(t.ppf(.975, len(a)-1)*stdev(a)/sqrt(len(a)))
    for other in ("explicit_link", "Perc_lowerdiv", "comfort.average"):
        paired = [(float(r[column]),float(r[other])) for r in data if r[column] and r[other]]
        corr, p = pearsonr(*zip(*paired))
        key = name + "_" + other.replace(".", "_")
        out[key] = float(corr)
        out[key + "_p"] = float(p)
        out[key + "_df"] = len(paired)-2
print(json.dumps({"declared_methods_run":out}))
