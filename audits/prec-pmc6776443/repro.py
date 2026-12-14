# SPDX-License-Identifier: Apache-2.0
"""Network-free sandbox verification of eLife 48847 supplements and Ensembl targets for PMC6776443."""

import hashlib
import json
import math
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path


def _revcomp(seq: str) -> str:
    return seq.upper().translate(str.maketrans("ACGT", "TGCA"))[::-1]


def _read_xlsx_rows(path: Path) -> list[dict[str, str | None]]:
    ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(path, "r") as zf:
        ss: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sroot.findall("s:si", ns):
                ss.append("".join(t.text or "" for t in si.findall(".//s:t", ns)))
        shroot = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))
        rows: list[dict[str, str | None]] = []
        for row in shroot.findall(".//s:sheetData/s:row", ns):
            vals: dict[str, str | None] = {}
            for c in row.findall("s:c", ns):
                ref = c.attrib.get("r", "")
                col = "".join(ch for ch in ref if ch.isalpha())
                t = c.attrib.get("t", "")
                v_el = c.find("s:v", ns)
                is_el = c.find("s:is", ns)
                if t == "s" and v_el is not None and v_el.text is not None:
                    val: str | None = ss[int(v_el.text)]
                elif t == "inlineStr" and is_el is not None:
                    val = "".join(x.text or "" for x in is_el.findall(".//s:t", ns))
                elif v_el is not None:
                    val = v_el.text
                else:
                    val = None
                vals[col] = val
            rows.append(vals)
    return rows


def main() -> None:
    here = Path(__file__).resolve().parent

    # 1. Verify Fig 1-source data 1: BH FDR < 0.1 across 86 H/ACA snoRNAs
    f1_rows = _read_xlsx_rows(here / "blob_s3_fig1_data1_xlsx.xlsx")
    f1_items = [(str(r["A"]), float(str(r["B"])), float(str(r["C"]))) for r in f1_rows[2:] if r.get("A") and r.get("C")]
    m = len(f1_items)
    indexed = sorted(enumerate(f1_items), key=lambda x: x[1][2])
    qvals = [0.0] * m
    prev = 1.0
    for rank_desc in range(m, 0, -1):
        orig_i, (_, _, p_val) = indexed[rank_desc - 1]
        q_val = min(prev, p_val * m / rank_desc)
        prev = q_val
        qvals[orig_i] = q_val
    sig = [(f1_items[i][0], f1_items[i][1], f1_items[i][2], qvals[i]) for i in range(m) if qvals[i] < 0.1]
    sig_up = [x[0] for x in sig if x[1] > 0]
    sig_down = sorted(x[0] for x in sig if x[1] < 0)

    # 2. Verify Fig 1-figsupp2-source data 1: Log2(AvgT/AvgNT) across 278 rows + <1e-12 precision count
    s2_rows = _read_xlsx_rows(here / "blob_s3_fig1s2_data1_xlsx.xlsx")
    s2_data = [r for r in s2_rows[2:] if r.get("A") and r.get("E")]
    fc_mismatches = 0
    sub_1e12_count = 0
    snora24_hcc = {}
    for r in s2_data:
        name = str(r["A"])
        p_val = float(str(r["B"]))
        avg_t = float(str(r["C"]))
        avg_nt = float(str(r["D"]))
        log2_fc = float(str(r["E"]))
        if abs(math.log2(avg_t / avg_nt) - log2_fc) > 1e-4:
            fc_mismatches += 1
        if p_val < 1e-12:
            sub_1e12_count += 1
        if name == "SNORA24 (HCC)":
            snora24_hcc = {"p": p_val, "avg_t": avg_t, "avg_nt": avg_nt, "log2_fc": log2_fc}

    # 3. Verify Supplementary file 1: 62 HCC cases
    sp1_rows = _read_xlsx_rows(here / "blob_s3_supp1_xlsx.xlsx")
    patient_rows = [r for r in sp1_rows[2:] if r.get("A") is not None]

    # 4. Verify Supplementary file 2 primer pairs against pinned Ensembl sequences
    sp2_rows = _read_xlsx_rows(here / "blob_s3_supp2_xlsx.xlsx")
    primer_map: dict[str, str] = {}
    for r in sp2_rows[2:]:
        lbl = (r.get("A") or "").strip()
        seq = (r.get("B") or "").strip().upper()
        if lbl and seq:
            primer_map[lbl] = seq

    targets = [
        ("Human RN7SK For", "Human RN7SK Rev", "blob_ens_hs_RN7SK.bin", "RN7SK_hs"),
        ("Mouse Gapdh For", "Mouse Gapdh Rev", "blob_ens_mm_Gapdh.bin", "Gapdh_mm"),
        ("Human SNHG8 For", "Human SNHG8 Rev", "blob_ens_hs_SNHG8.bin", "SNHG8_hs"),
        ("Mouse Snhg8 For", "Mouse Snhg8 Rev", "blob_ens_mm_Snhg8.bin", "Snhg8_mm"),
        ("SNORA24 For", "SNORA24 Rev", "blob_ens_hs_SNORA24.bin", "SNORA24_hs"),
        ("SNORA24 For", "SNORA24 Rev", "blob_ens_mm_Snora24.bin", "Snora24_mm"),
        ("SNORA26 For", "SNORA26 Rev", "blob_ens_hs_SNORA26.bin", "SNORA26_hs"),
    ]
    amplicons: dict[str, int] = {}
    for fwd_k, rev_k, bin_name, tag in targets:
        seq = (here / bin_name).read_text(encoding="utf-8").strip().upper()
        f_seq = primer_map[fwd_k]
        r_seq = primer_map[rev_k]
        f_pos = seq.find(f_seq)
        r_rc = _revcomp(r_seq)
        r_pos = seq.find(r_rc)
        amp = (r_pos + len(r_seq) - f_pos) if (f_pos >= 0 and r_pos >= f_pos) else -1
        if 40 <= amp <= 1000:
            amplicons[tag] = amp

    out = {
        "declared_methods_run": {
            "bh_significant_snorna_count": len(sig),
            "bh_total_snornas": m,
            "bh_up_count": len(sig_up),
            "bh_down_genes": sig_down,
            "fig1s2_rows": len(s2_data),
            "fig1s2_fc_mismatches": fc_mismatches,
            "fig1s2_p_lt_1e12_count": sub_1e12_count,
            "snora24_hcc": snora24_hcc,
            "supp1_patient_count": len(patient_rows),
            "supp2_checked_amplicon_count": len(amplicons),
            "amplicons_bp": amplicons,
            "fig1_data1_sha256": hashlib.sha256((here / "blob_s3_fig1_data1_xlsx.xlsx").read_bytes()).hexdigest(),
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
