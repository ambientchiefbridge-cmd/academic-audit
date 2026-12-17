"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

from zipfile import ZipFile
from xml.etree import ElementTree as ET
import re


def sheet(index, page=1):
    with ZipFile(io.BytesIO(raw(index))) as z:
        strings = ["".join(t.itertext()) for t in ET.fromstring(z.read("xl/sharedStrings.xml"))] if "xl/sharedStrings.xml" in z.namelist() else []
        table = []
        for _, row in ET.iterparse(z.open(f"xl/worksheets/sheet{page}.xml")):
            if not row.tag.endswith("}row"):
                continue
            fields = {}
            for cell in row.findall("{*}c"):
                v = cell.findtext("{*}v")
                if cell.get("t") == "inlineStr":
                    v = "".join(cell.itertext())
                if v is not None:
                    fields[re.match("[A-Z]+", cell.get("r"))[0]] = strings[int(v)] if cell.get("t")=="s" else v
            if fields:
                table.append(fields)
            row.clear()
    return [{name:r.get(col, "") for col,name in table[0].items()} for r in table[1:]]

from statistics import mean, stdev
from math import sqrt

data = sheet(0)
out = {}
evidence = {}
for condition in ('nm','ni','mi'):
    smart, effort = [], []
    for r in data:
        direction = r['vignette_1_condition'][0]
        for i in range(1,4):
            key = f'vignette_{i}_'
            if r[key+'condition'][1:3] == condition:
                smart.append(int(r[key+'smart'] != direction))
                effort.append(int(r[key+'effort'] == direction))
    for part, vals in [('ability',smart),('effort',effort)]:
        assert len(vals)==len(data)
        out[condition+part] = mean(vals)
        out[condition+part+'z'] = (mean(vals)-.5)*sqrt(len(vals))/stdev(vals)
    if condition=='mi':
        assert b'sigma.x = sd(ifelse(data$mi_smart != data$praise_direction' in raw(2)
        evidence['mieffortz'] = (mean(effort)-.5)*sqrt(len(effort))/stdev(smart)
print(json.dumps({"declared_methods_run":out,"mechanism_counterfactual_run":evidence}))
