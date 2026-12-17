"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

from statistics import correlation, mean, stdev
from math import sqrt

out = {}
for index, code, key, first, second in [(1, 12, "one", "day1_learn", "day2_learn"),
                                        (0, 25, "two", "d1_learn", "d2_learn")]:
    data = rows(index)
    assert b"pairwise.complete.obs" in raw(code)

    def pairs(x, y):
        return [(float(r[x]), float(r[y])) for r in data
                if r[x] not in ("NA", "") and r[y] not in ("NA", "")]

    delta = [x-y for x,y in pairs(first, second)]
    out[key + "_t"] = mean(delta) * sqrt(len(delta)) / stdev(delta)
    out[key + "_n"] = len(delta)
    for name, x, y in [("days", first, second), ("first", first, "semdis"),
                       ("second", second, "semdis")] + (
            [(col, col, second) for col in ("writing", "drawing", "intellect", "openness",
                                            "semdis_free", "semdis_goal")] if index == 0 else []):
        values = pairs(x, y)
        out[key + "_" + name] = correlation(*zip(*values))
        out[key + "_" + name + "_n"] = len(values)
print(json.dumps({"declared_methods_run": out}))
