"""Within-person time effects from the four OSF tables deposited with Dong et al."""
import csv
import json
from math import fsum, isfinite

def repeated(a):
    n = len(a)
    k = len(a[0])
    if (n, k) != (34, 4) or any(len(row) != k for row in a):
        raise ValueError("Unexpected visit matrix")
    if not all(isfinite(v) for row in a for v in row):
        raise ValueError("Missing value")
    centered = [[v - fsum(row) / k for v in row] for row in a]
    time = [fsum(col) / n for col in zip(*centered)]
    effect = n * fsum(mu * mu for mu in time)
    residual = fsum((v - time[j]) ** 2 for row in centered for j, v in enumerate(row))
    return (n - 1) * effect / residual, effect / (effect + residual)

def load(name):
    with open("blob_" + name + ".bin", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 136:
        raise ValueError("Unexpected number of observations")
    return rows

out = {}
for angle in ("75", "150"):
    behavior = load("beh" + angle)
    field = load("signal" + angle)
    ids = [(x["group"], x["id"]) for x in behavior]
    if ids != [(x["group"], x["id"]) for x in field]:
        raise ValueError("Subject order differs between files")
    if len(set(ids)) != 34 or any(ids.count(i) != 4 for i in set(ids)):
        raise ValueError("Unexpected group sizes")
    names = ["pre", "post1", "post2", "post3"]
    if any(r["time"] != names[(i % 68) // 17] for i, r in enumerate(behavior)):
        raise ValueError("Unexpected reference visit order")
    changed = [(r["time"], s["time"]) for r, s in zip(behavior, field) if r["time"] != s["time"]]
    out["time_label_differences_" + angle] = changed
    out["unique_field_keys_" + angle] = len(set((r["group"], r["time"], r["id"]) for r in field))
    for rows, measure in [(behavior, "ACC"), (behavior, "RT"), (field, "GFP200300ms")]:
        # The deposit uses four blocks of 17 subjects in each arm. Validate
        # the identifiers before pooling the arms, as in the one-way analysis.
        wide = {}
        for i, r in enumerate(rows):
            v = wide.setdefault(ids[i], [])
            if len(v) != (i % 68) // 17:
                raise ValueError("Visit or participant sequence changed")
            v.append(float(r[measure]))
        f, eta = repeated(list(wide.values()))
        key = measure[:3] + angle
        out["F_" + key] = f
        out["eta_" + key] = eta
        out["means_" + key] = [fsum(col) / len(wide) for col in zip(*wide.values())]
print(json.dumps({"declared_methods_run": out}, sort_keys=True, allow_nan=False))
