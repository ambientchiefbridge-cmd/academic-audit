"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path({4: 'blob_file4.csv'}[index]).read_bytes()

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

world = {r["SeaLevel"]:r for r in rows(4) if r["Place"]=="World"}
base = world["Present day"]
out = {}
for scenario,row in world.items():
    if scenario=="Present day":
        continue
    for mode in ("Perm","RL1"):
        for model in ("CoastalDEM","SRTM"):
            fld = model+"_"+mode+"_"
            k = scenario+"_"+fld
            low,median,high = [int(row[fld+p]) for p in ("p5","p50","p95")]
            assert low<=median<=high
            out[k+"total"] = median
            out[k+"extra"] = median-int(base[fld+"p50"])
            if model=="CoastalDEM" and mode=="RL1" and scenario.startswith("K17_rcp85"):
                out[k+"upper"] = high
print(json.dumps({"declared_methods_run":out}))
