#!/usr/bin/env python3
"""Deterministic clean reproduction witness for primary Bifidobacterium NYHA improvement and in vitro IPA BH-FDR."""
import io
import json
import posixpath
import re
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
import numpy as np


def _local(tag):
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def _col_index(ref):
    col = 0
    for ch in ref:
        if "A" <= ch <= "Z":
            col = col * 26 + (ord(ch) - 64)
        elif "a" <= ch <= "z":
            col = col * 26 + (ord(ch) - 96)
        else:
            break
    return col - 1


def _extract_si_text(elem):
    parts = []
    for ch in elem:
        tname = _local(ch.tag)
        if tname == "t":
            parts.append(ch.text or "")
        elif tname == "r":
            for rch in ch:
                if _local(rch.tag) == "t":
                    parts.append(rch.text or "")
    return "".join(parts)


def load_xlsx_sheets(raw_bytes, wanted_sheets):
    """Pure-stdlib OOXML reader matching openpyxl values_only=True output."""
    with zipfile.ZipFile(io.BytesIO(raw_bytes)) as zf:
        names = set(zf.namelist())
        wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rid_to_target = {}
        for rel in rels_root:
            if _local(rel.tag) == "Relationship":
                rid = rel.attrib.get("Id")
                tgt = rel.attrib.get("Target", "")
                if rid and tgt:
                    norm = tgt.lstrip("/") if tgt.startswith("/") else posixpath.normpath("xl/" + tgt)
                    rid_to_target[rid] = norm

        sheet_paths = {}
        wanted = set(wanted_sheets)
        for elem in wb_root.iter():
            if _local(elem.tag) == "sheet":
                sname = elem.attrib.get("name")
                rid = elem.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                if not rid:
                    rid = next((v for k, v in elem.attrib.items() if k.endswith("}id") or k == "r:id"), None)
                if sname in wanted and rid in rid_to_target:
                    sheet_paths[sname] = rid_to_target[rid]

        shared_strings = []
        if "xl/sharedStrings.xml" in names:
            with zf.open("xl/sharedStrings.xml") as sf:
                for _, elem in ET.iterparse(sf, events=("end",)):
                    if _local(elem.tag) == "si":
                        shared_strings.append(_extract_si_text(elem))
                        elem.clear()

        result = {}
        for sname, spath in sheet_paths.items():
            row_dicts = []
            sheet_max_col = -1
            with zf.open(spath) as sf:
                for _, elem in ET.iterparse(sf, events=("end",)):
                    if _local(elem.tag) != "row":
                        continue
                    r_attr = elem.attrib.get("r")
                    if r_attr and r_attr.isdigit():
                        r_idx = int(r_attr) - 1
                        while len(row_dicts) < r_idx:
                            row_dicts.append({})
                    row_map = {}
                    col_cursor = 0
                    for c in elem:
                        if _local(c.tag) != "c":
                            continue
                        ref = c.attrib.get("r", "")
                        if ref and ("A" <= ref[0] <= "Z" or "a" <= ref[0] <= "z"):
                            c_idx = _col_index(ref)
                            col_cursor = c_idx + 1
                        else:
                            c_idx = col_cursor
                            col_cursor += 1
                        ctype = c.attrib.get("t", "")
                        v_text = None
                        is_elem = None
                        for child in c:
                            cname = _local(child.tag)
                            if cname == "v":
                                v_text = child.text
                            elif cname == "is":
                                is_elem = child
                        if ctype == "s":
                            val = shared_strings[int(v_text)] if v_text is not None else None
                        elif ctype == "inlineStr":
                            val = _extract_si_text(is_elem) if is_elem is not None else ""
                        elif ctype in ("str", "e"):
                            val = v_text if v_text is not None else ""
                        elif ctype == "b":
                            val = bool(int(v_text)) if v_text is not None else None
                        else:
                            if v_text is None:
                                val = None
                            elif re.fullmatch(r"-?\d+", v_text):
                                val = int(v_text)
                            else:
                                val = float(v_text)
                        row_map[c_idx] = val
                        if c_idx > sheet_max_col:
                            sheet_max_col = c_idx
                    row_dicts.append(row_map)
                    elem.clear()
            width = sheet_max_col + 1
            result[sname] = [tuple(rm.get(i) for i in range(width)) for rm in row_dicts]
        return result


def bh_adjust(pvals):
    arr = np.asarray(pvals, dtype=float)
    m = len(arr)
    order = np.argsort(arr)
    out = np.empty(m, dtype=float)
    prev = 1.0
    for rev in range(m - 1, -1, -1):
        idx = order[rev]
        val = min(prev, m * arr[idx] / (rev + 1))
        out[idx] = val
        prev = val
    return out


def main():
    s12 = load_xlsx_sheets(Path("blob_s3_moesm3.xlsx").read_bytes(), ["Table S12"])["Table S12"]
    species_rows = [(s12[r][0], float(s12[r][-2]), float(s12[r][-1])) for r in (136, 137, 138, 139)]
    adj_nyha = bh_adjust([x[1] for x in species_rows])
    by_sp = {name: float(adj) for (name, _, _), adj in zip(species_rows, adj_nyha)}

    wb8 = load_xlsx_sheets(Path("blob_s3_moesm8.xlsx").read_bytes(), ["Fig6c_stats", "Fig6a,b"])
    stat8 = wb8["Fig6c_stats"]
    ab8 = wb8["Fig6a,b"]

    raw_exomet = [float(r[2]) for r in stat8[1:]]
    bh_exomet = bh_adjust(raw_exomet)
    ipa_idx = [i - 1 for i, r in enumerate(stat8) if i > 0 and "propionic" in str(r[0]).lower()][0]

    pids_by_status = defaultdict(set)
    for r in ab8[1:]:
        pids_by_status[str(r[13])].add(str(r[1]))

    payload = {
        "declared_methods_run": {
            "bif_longum_nyha_padj": round(by_sp["bifidobacterium_longum"], 6),
            "bif_breve_nyha_padj": round(by_sp["bifidobacterium_breve"], 6),
            "bif_pseudocatenulatum_nyha_padj": round(by_sp["bifidobacterium_pseudocatenulatum"], 6),
            "ipa_invitro_padj_bh": round(float(bh_exomet[ipa_idx]), 6),
            "nyha_improved_subjects": len(pids_by_status.get("1", set())),
            "nyha_stable_subjects": len(pids_by_status.get("0", set())),
        }
    }
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
