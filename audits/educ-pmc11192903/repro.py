"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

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

group = {r["code"]:r["group"] for r in rows(4)}
ids = {r["code"] for r in sheet(1)}
sample = [r for r in rows(2) if r["code"] in ids]
assert len(sample) == len(ids)
assert all(group[r["code"]] == r["group"] for r in sample)
def pct(key, value):
    return 100*sum(r[key]==value for r in sample)/len(ids)
out = dict(total=len(ids),control=sum(group[i]=="7" for i in ids),
           reminders=sum(group[i] in ("2","3") for i in ids),
           female=pct("gender","weiblich"),school=pct("school_type","Gymnasium"),
           unknown=pct("cabuu_known","Nein"))
print(json.dumps({"declared_methods_run":out}))
