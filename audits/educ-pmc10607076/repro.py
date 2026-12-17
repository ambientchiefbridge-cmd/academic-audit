"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

from math import sqrt
from statistics import mean, stdev, variance
from scipy.stats import t

out = {}
for j, index in enumerate([0, 2, 1], 1):
    data = rows(index)
    x, y = [[float(r["testAcc"]) for r in data if r["Group"] == s] for s in ("1", "2")]
    a, b = len(x), len(y)
    assert a + b == len(data)
    df = a+b-2
    pooled = ((a-1)*variance(x) + (b-1)*variance(y)) / df
    stat = (mean(x)-mean(y)) / sqrt(pooled*(1/a + 1/b))
    g = [float(r["gamma"]) for r in data if r["Group"] == "1" and r["gamma"] not in ("", "NA","NaN")]
    out.update({f"jol{j}": mean(x), f"control{j}": mean(y), f"t{j}": stat,
                f"p{j}": float(t.sf(stat, df)), f"g{j}": mean(g)*sqrt(len(g))/stdev(g),
                f"n{j}": len(g)})
print(json.dumps({"declared_methods_run": out}))
