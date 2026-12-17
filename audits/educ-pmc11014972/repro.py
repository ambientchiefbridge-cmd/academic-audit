"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

from scipy.stats import pearsonr, spearmanr

out = {}
for j, (table, code, measure) in enumerate([(2, 0, "Act_fluency"), (5, 3, "Sem_fluency")], 1):
    data = rows(table)
    assert b"cor.test(masterdata$ASRT,masterdata$ef1)" in raw(code)
    y = [float(r["ASRT"]) for r in data]
    for col in [measure, "ef1"] + (["ef2"] if j == 2 else []):
        x = [float(r[col]) for r in data]
        key = "s" + str(j) + "_" + col
        out[key], out[key+"_p"] = map(float, pearsonr(y,x))
        out[key+"_rank"], out[key+"_rank_p"] = map(float,spearmanr(y,x))
print(json.dumps({"declared_methods_run": out}))
