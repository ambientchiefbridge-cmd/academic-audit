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

table = rows(4)
script = raw(0)
assert b"instr_pct_total - comparison_df$ug_pct" in script
assert b"instr_pct_out - comparison_df$ug_pct" in script
n = len(rows(10))
out = {}
for r in table:
    name = r["identities"]
    assert n == int(r["instr_denom"])
    total = int(r["instr_count"]) * 100 / n
    visible = int(r["instr_out_count"]) * 100 / n
    student = float(r["ug_pct"])
    out[name] = total
    out[name + "_gap"] = total - student
    out[name + "_seen"] = visible - student
    out[name + "_ratio"] = student / float(r["instr_pct_out"])
    out[name + "_unrounded_ratio"] = student / visible
out["wider"] = sum(abs(out[r["identities"] + "_gap"]) < abs(out[r["identities"] + "_seen"]) for r in table)
print(json.dumps({"declared_methods_run": out}))
