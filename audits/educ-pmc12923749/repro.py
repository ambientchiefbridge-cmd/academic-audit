"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

from zipfile import ZipFile
from xml.etree import ElementTree as ET
from statistics import mean, stdev
from math import sqrt
import re


def numeric_columns(number):
    with ZipFile(io.BytesIO(raw(number))) as z:
        root = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
    result = {}
    for row in root.findall(".//{*}row"):
        if int(row.get("r")) == 1:
            continue
        for cell in row.findall("{*}c"):
            v = cell.findtext("{*}v")
            if v and cell.get("t", "n") == "n":
                col = re.match("[A-Z]+", cell.get("r"))[0]
                result.setdefault(col, []).append(float(v))
    return result


columns = {index:numeric_columns(index) for index in (3,4,6)}
assert b"t.test(Raw3$Hevaluation" in raw(9) and b"t.test(Raw2$Psmart" in raw(8)
out = {}
for index, col in [(3, "G"), (3, "L"), (4, "D"), (4, "E"), (4, "J"),
                   (6, "J"), (6, "K"), (6, "Q"), (6, "R"), (6, "V"), (6, "W")]:
    x = columns[index][col]
    assert min(x) >= 0 and max(x) <= 1
    key = f"group{index}_{col}"
    out[key] = mean(x)
    out[key + "_n"] = len(x)
    out[key + "_t"] = (mean(x) - .5) * sqrt(len(x)) / stdev(x)
print(json.dumps({"declared_methods_run":out}))
