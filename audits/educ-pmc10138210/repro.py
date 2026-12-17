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

from math import comb, sqrt, prod
from itertools import product
from statistics import mean, variance

data = [r for r in sheet(2) if r['Time']]
out = {}
for i in range(2,6):
    subset = [r for r in data if int(r['Time'])==i]
    for key, positive in (("Feedback","Feedback"),("Hypothesize","Hypothesize")):
        for col in ("REC","NONREC","PROPREC"):
            x,y = [[float(r[col]) for r in subset if (r[key]==positive)==truth] for truth in (True,False)]
            scale = sqrt(((len(x)-1)*variance(x)+(len(y)-1)*variance(y))/(len(x)+len(y)-2))
            out[col+key+str(i)] = (mean(x)-mean(y))/scale
course, interview = "training course in child interviewing","experience interviewing child"
for key, fields in (("course",[course]),("interview",[interview]),("any",[course,interview])):
    groups = [[any(r[f]=='1' for f in fields) for r in data
               if r["CONDITION"]==g and all(r[f] in ("0","1") for f in fields)]
              for g in sorted({r["CONDITION"] for r in data})]
    sizes = list(map(len,groups))
    yes = list(map(sum,groups))
    total, n = sum(yes),sum(sizes)
    p = total/n
    out[key] = sum((a-b*p)**2/(b*p*(1-p)) for a,b in zip(yes,sizes))
    def weight(x):
        return prod(comb(b,a) for b,a in zip(sizes,x))
    observed = weight(yes)
    out[key+'P'] = sum(weight(x) for x in product(*(range(min(total,b)+1) for b in sizes))
                      if sum(x)==total and weight(x)<=observed)/comb(n,total)
print(json.dumps({"declared_methods_run":out}))
