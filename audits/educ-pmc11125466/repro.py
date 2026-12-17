"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

import math
import numpy as np
from scipy.stats import rankdata, norm, t

data = rows(772)
gains = np.array([float(r["learningGain"]) for r in data])
assert len(data) == len({r["anonUserID"] for r in data}) and np.isfinite(gains).all()
ranks = rankdata(gains)
out = {}
group, lesson = [np.array([r[s] for r in data]) for s in ("condition", "lesson")]
levels = sorted(set(group))
assert levels == ["ChatGPT", "Human tutor", "No-hint control"]
lessons = sorted(set(lesson))
assert len(lessons) == 4
a = [1.0 * (group == g) for g in levels[1:]]
b = [1.0 * (lesson == j) for j in lessons[1:]]


def residual(columns):
    x = np.column_stack([np.ones(len(gains)), *columns])
    beta, _, rank, _ = np.linalg.lstsq(x, ranks, rcond=None)
    assert rank == len(columns) + 1
    err = ranks - x @ beta
    return err @ err


full = residual(a + b + [x*y for x in a for y in b])
add = residual(a + b)
mse = full / (len(data) - 12)
out["condition"] = float((residual(b) - add) / (2 * mse))
out["subject"] = float((residual(a) - add) / (3 * mse))
out["interaction"] = float((add - full) / (6 * mse))
for i, name in enumerate(levels):
    out[f"gain{i}"] = float(100 * gains[group == name].mean())
    for j, unit in enumerate(lessons):
        out[f"cell{i}{j}"] = float(100 * gains[(group == name) & (lesson == unit)].mean())
p = {}
for i, j in [(0, 1), (0, 2), (1, 2)]:
    x, y = ranks[group == levels[i]], ranks[group == levels[j]]
    se = math.sqrt(ranks.var(ddof=1) * (1 / len(x) + 1 / len(y)))
    p[f"pair{i}{j}"] = float(2 * norm.sf(abs(x.mean() - y.mean()) / se))
largest = 0
for i, key in enumerate(sorted(p, key=p.get)):
    largest = max(largest, min(1, (3-i) * p[key]))
    out[key] = largest

# A separate sensitivity interval for the unranked mean difference.
x, y = [gains[group == g] for g in levels[:2]]
u, v = x.var(ddof=1)/len(x), y.var(ddof=1)/len(y)
df = (u+v)**2 / (u*u/(len(x)-1) + v*v/(len(y)-1))
width = t.ppf(.975, df) * math.sqrt(u+v)
out["interval"] = [float(100 * (x.mean()-y.mean()+sign*width)) for sign in (-1, 1)]
print(json.dumps({"declared_methods_run": out}))
