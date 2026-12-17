#!/usr/bin/env python3
"""Sandboxed Source Data verification for Fig. 4c electric-field FEM and Supplementary Fig. S9b."""
import io
import json
import posixpath
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np
from scipy import stats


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


def main():
    raw = Path("blob_s3_moesm3_xlsx.xlsx").read_bytes()
    wb = load_xlsx_sheets(raw, ["Figure 4c", "Supplementary Figure S9b"])
    f4 = wb["Figure 4c"]
    s9 = wb["Supplementary Figure S9b"]

    efield = {}
    for ci, key in ((1, "lp"), (2, "ppc"), (3, "vc")):
        vals = np.array([float(r[ci]) for r in f4[1:] if len(r) > ci and r[ci] is not None])
        efield[key] = {
            "n": int(len(vals)),
            "median": round(float(np.median(vals)), 6),
            "q25": round(float(np.percentile(vals, 25)), 6),
            "q75": round(float(np.percentile(vals, 75)), 6),
            "max": round(float(np.max(vals)), 6),
        }

    s9_pvals = {}
    for roi, cpre, cpost in (("lp", 1, 2), ("ppc", 3, 4), ("vc", 5, 6)):
        pre = np.array([float(r[cpre]) for r in s9[1:] if r[cpre] is not None])
        post = np.array([float(r[cpost]) for r in s9[1:] if r[cpost] is not None])
        res = stats.ttest_rel(pre, post)
        s9_pvals[roi] = {"n": int(len(pre)), "paired_t_p": round(float(res.pvalue), 6)}

    payload = {
        "declared_methods_run": {
            "lp_elements_n": efield["lp"]["n"],
            "ppc_elements_n": efield["ppc"]["n"],
            "vc_elements_n": efield["vc"]["n"],
            "lp_median_mv_mm": efield["lp"]["median"],
            "ppc_median_mv_mm": efield["ppc"]["median"],
            "vc_median_mv_mm": efield["vc"]["median"],
            "vc_max_mv_mm": efield["vc"]["max"],
            "s9b_n": s9_pvals["lp"]["n"],
            "lp_paired_t_p": s9_pvals["lp"]["paired_t_p"],
            "ppc_paired_t_p": s9_pvals["ppc"]["paired_t_p"],
            "vc_paired_t_p": s9_pvals["vc"]["paired_t_p"],
        }
    }
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
