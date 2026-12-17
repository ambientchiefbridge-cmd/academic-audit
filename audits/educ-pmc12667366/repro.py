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

from collections import Counter

survey = rows(2)
script = raw(1).decode("utf-8-sig")
assert "table(my_data$impact2)" in script and "table(my_data$appropriate2)" in script
assert len({r["ID"] for r in survey}) == len(survey)
courses = sorted({r["instructor"] for r in survey})
out = {"n": len(survey)}
for column, value, name in [
    ("recall2", "1", "recall"), ("impact2", "positive", "positive"),
    ("impact2", "negative", "negative"), ("impact2", "neutral", "neutral"),
    ("appropriate2", "appropriate", "approval")
]:
    selected = [r for r in survey if r[column] not in ("", "NA")]
    out[name] = 100 * sum(r[column] == value for r in selected) / len(selected)
    rates = []
    for course in courses:
        group = [r for r in selected if r["instructor"] == course]
        rates.append(100 * sum(r[column] == value for r in group) / len(group))
    out[name + "_min"] = min(rates)
    out[name + "_max"] = max(rates)
    out[name + "_base"] = len(selected)
out["same"] = sum((r["recall2"] == "1") == (r["impact2"] != "NA") for r in survey)
print(json.dumps({"declared_methods_run": out}))
