#!/usr/bin/env python3
"""Deterministic verification of differential expression tables, FPKM conservation, and synthetic DNA circle primers."""
from __future__ import annotations

import json
import math
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path


def parse_xlsx_minimal(raw_bytes: bytes) -> list[tuple[str, list[list[str]]]]:
    """Stdlib-only XLSX worksheet parser returning (sheet_name, rows)."""
    import io

    with zipfile.ZipFile(io.BytesIO(raw_bytes), "r") as zf:
        wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
        sheet_names = [el.attrib.get("name", "") for el in wb_root.iter() if el.tag.endswith("}sheet")]

        shared: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            ss_root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in ss_root.iter():
                if si.tag.endswith("}si"):
                    shared.append("".join(t.text or "" for t in si.iter() if t.tag.endswith("}t")))

        sheet_files = sorted(
            n for n in zf.namelist()
            if n.startswith("xl/worksheets/sheet") and n.endswith(".xml")
        )
        # Numeric natural sort sheet1, sheet2, ...
        sheet_files.sort(key=lambda s: int(re.search(r"sheet(\d+)\.xml", s).group(1)))

        out: list[tuple[str, list[list[str]]]] = []
        for idx, sf in enumerate(sheet_files):
            sroot = ET.fromstring(zf.read(sf))
            rows: list[list[str]] = []
            for row_el in sroot.iter():
                if not row_el.tag.endswith("}row"):
                    continue
                row_vals: dict[int, str] = {}
                max_col = -1
                for c_el in row_el:
                    if not c_el.tag.endswith("}c"):
                        continue
                    ref = c_el.attrib.get("r", "")
                    col_letters = "".join(ch for ch in ref if ch.isalpha())
                    c_idx = 0
                    for ch in col_letters:
                        c_idx = c_idx * 26 + (ord(ch.upper()) - ord("A") + 1)
                    c_idx = (c_idx - 1) if col_letters else (max_col + 1)
                    max_col = max(max_col, c_idx)

                    ctype = c_el.attrib.get("t", "")
                    val_str = ""
                    v_el = next((ch for ch in c_el if ch.tag.endswith("}v")), None)
                    is_el = next((ch for ch in c_el if ch.tag.endswith("}is")), None)
                    if ctype == "s" and v_el is not None and v_el.text is not None:
                        s_i = int(v_el.text)
                        val_str = shared[s_i] if 0 <= s_i < len(shared) else ""
                    elif ctype == "inlineStr" and is_el is not None:
                        val_str = "".join(t.text or "" for t in is_el.iter() if t.tag.endswith("}t"))
                    elif v_el is not None and v_el.text is not None:
                        val_str = v_el.text
                    row_vals[c_idx] = val_str
                if row_vals:
                    rows.append([row_vals.get(i, "") for i in range(max_col + 1)])
            sname = sheet_names[idx] if idx < len(sheet_names) else sf
            out.append((sname, rows))
        return out


def main() -> None:
    xml_root = ET.parse(Path("PMC9295135_fullText.xml")).getroot()
    xml_txt = " ".join(" ".join(xml_root.itertext()).split())

    m_bmdc = re.search(r"significantly increased the expression of\s*(\d+)\s*genes", xml_txt)
    m_bmdm = re.search(r"Scatter plot showing\s*(\d+)\s*genes", xml_txt)
    if not (m_bmdc and m_bmdm):
        raise RuntimeError("Missing DEG counts in JATS XML")

    t4 = parse_xlsx_minimal(Path("blob_supp_t4.xlsx").read_bytes())
    t5 = parse_xlsx_minimal(Path("blob_supp_t5.xlsx").read_bytes())
    t6 = parse_xlsx_minimal(Path("blob_supp_t6.xlsx").read_bytes())

    fc5_log2 = math.log2(5.0)
    counts: dict[str, int] = {}
    fc_violations = 0
    padj_violations = 0

    for label, sheets in (("t4", t4), ("t5", t5)):
        for sname, rows in sheets:
            hdr = rows[0]
            data = rows[2:]
            ip = hdr.index("adjusted_pvalue")
            il = hdr.index("log2FoldChange")
            counts[f"{label}:{sname}"] = len(data)
            for r in data:
                if float(r[ip]) >= 0.001:
                    padj_violations += 1
                if abs(float(r[il])) < fc5_log2 - 1e-9:
                    fc_violations += 1

    # Verify Table 4 mock/eccDNA FPKMs vs Table 6 shared WT columns (365 genes x 6 cols)
    t4_mock_up = {r[0]: r for r in t4[0][1][2:]}
    t6_wt_up = {r[0]: r for r in t6[0][1][2:]}
    fpkm_mismatches = 0
    for gid, r4 in t4_mock_up.items():
        r6 = t6_wt_up.get(gid)
        if not r6:
            fpkm_mismatches += 1
            continue
        for a, b in zip(r4[5:11], r6[3:9]):
            if abs(float(a) - float(b)) > 1e-9:
                fpkm_mismatches += 1

    # Verify synthetic 200 bp Circle2 template and 117 bp qPCR amplicon from Supplemental_Table_3.xls
    t3_raw = Path("blob_supp_t3.xls").read_bytes()
    seqs = [m.group(0).decode("ascii") for m in re.finditer(rb"[ACGT]{18,}", t3_raw)]
    seqs += [m.group(0).decode("utf-16le", errors="ignore") for m in re.finditer(rb"(?:[ACGT]\x00){18,}", t3_raw)]
    c2_candidates = sorted({s for s in seqs if len(s) == 200})
    if not c2_candidates:
        raise RuntimeError("Missing 200 bp Circle2 template in Supplemental_Table_3.xls")
    c2 = c2_candidates[0]
    fw = "CGTACGGGTCCCATATAAACCTGT"
    rv = "GTAGTTCATCGGGTCAGGCCT"
    rv_rc = rv.translate(str.maketrans("ACGT", "TGCA"))[::-1]
    amp_len = (c2.find(rv_rc) + len(rv_rc) - c2.find(fw)) if (fw in c2 and rv_rc in c2) else 0

    bmdc_lin_up = counts["t4:BMDC eccDNA vs linear - up"]
    bmdm_lin_up = counts["t5:BMDM eccDNA vs linear - up"]

    out = {
        "declared_methods_run": {
            "bmdc_linear_up_genes": bmdc_lin_up,
            "bmdc_linear_down_genes": counts["t4:BMDC eccDNA vs linear - down"],
            "bmdc_mock_up_genes": counts["t4:BMDC eccDNA vs mock - up"],
            "bmdc_mock_down_genes": counts["t4:BMDC eccDNA vs mock - down"],
            "bmdm_linear_up_genes": bmdm_lin_up,
            "bmdm_linear_down_genes": counts["t5:BMDM eccDNA vs linear - down"],
            "bmdm_mock_up_genes": counts["t5:BMDM eccDNA vs mock - up"],
            "bmdm_mock_down_genes": counts["t5:BMDM eccDNA vs mock - down"],
            "fc_threshold_violations": fc_violations,
            "padj_threshold_violations": padj_violations,
            "table4_table6_fpkm_mismatches": fpkm_mismatches,
            "circle2_len_bp": len(c2),
            "circle2_qpcr_amplicon_bp": amp_len,
            "xml_bmdc_claim": int(m_bmdc.group(1)),
            "xml_bmdm_claim": int(m_bmdm.group(1)),
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
