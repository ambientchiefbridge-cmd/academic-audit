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

from scipy.stats import ttest_1samp,ttest_rel
import numpy as np
out = {}
for c in ("2","1"):
    a = [float(r["EvaluationMean"]) for r in sheet(1) if r["Condition"]==c]
    stat = ttest_1samp(a,.5).statistic
    out["test"+c] = stat
    out["d"+c] = stat/len(a)**.5
for j in [2,3]:
    data = [r for r in sheet(j) if r.get("TooOld_exclude","0")=="0"
            and r.get("ManipulationCheckCorrect","1")=="1" and r.get("ManipulationCheckWrong","0")=="0"
            and r["Help"] in ("1","0")]
    out[f"n{j}"] = len({r["subject"] for r in data})
    out[f"pct{j}"] = 100*np.mean([int(r["Help"]) for r in data])
    for level in ("1","-1"):
        out[f"h{j}_{level}"] = sum(int(r["Help"]) for r in data if r.get("COMPETENCY",r.get("Competency"))==level)
pairs = {r["subject"]:(float(r["CompetentNice"]),float(r["IncompetentNice"])) for r in data}
a,b = np.array(list(pairs.values())).T
out["nice"] = ttest_rel(a,b).statistic
out["niceA"] = a.mean()
out["niceB"] = b.mean()
print(json.dumps({"declared_methods_run":out}))
