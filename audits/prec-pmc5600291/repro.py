"""Deterministic audit of Supplementary Table 1 XLSX (PMC5600291)."""
import json
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path


def parse_xlsx_rows(path: Path) -> list[dict[str, str]]:
    ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(path) as zf:
        sr = ET.fromstring(zf.read("xl/sharedStrings.xml"))
        sst = ["".join(t.text or "" for t in si.iter() if t.tag.endswith("}t")) for si in sr.findall("s:si", ns)]
        sh = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))
    rows: list[dict[str, str]] = []
    for row in sh.findall(".//s:sheetData/s:row", ns):
        vals: dict[str, str] = {}
        for cell in row.findall("s:c", ns):
            ref = cell.attrib.get("r", "")
            col = "".join(ch for ch in ref if ch.isalpha())
            ctype = cell.attrib.get("t", "")
            v_el = cell.find("s:v", ns)
            if v_el is None:
                is_el = cell.find("s:is", ns)
                vals[col] = "".join(x.text or "" for x in is_el.iter() if x.tag.endswith("}t")) if is_el is not None else ""
            elif ctype == "s":
                vals[col] = sst[int(v_el.text or "0")]
            else:
                vals[col] = v_el.text or ""
        rows.append(vals)
    return rows


def main() -> None:
    rows = parse_xlsx_rows(Path("blob_supp_table_1.xlsx"))
    data = rows[1:]
    n_cohort = 10503

    genes = []
    flag_cols = {
        "mapping": "M",
        "genotyping": "N",
        "mnp_rescue": "O",
        "splice_rescue": "P",
        "minority_tx": "Q",
        "weak_conservation": "R",
    }
    flag_counts = {k: 0 for k in flag_cols}
    any_flag = 0
    conf_no = 0
    conf_yes = 0
    unflagged_conf_no = 0
    maf_ge_1pct = 0
    het_zero_rows = 0
    het1_impossible_full_n = 0
    het1_possible_if_zero = 0
    other_impossible_full_n = 0
    pla2g7_het = None
    cur_gene = ""

    for r in data:
        if r.get("B"):
            cur_gene = r["B"]
            genes.append(cur_gene)
        row_flagged = False
        for name, col in flag_cols.items():
            if str(r.get(col, "0")).strip() == "1":
                flag_counts[name] += 1
                row_flagged = True
        if row_flagged:
            any_flag += 1
        conf = str(r.get("S", "")).strip()
        if conf == "No":
            conf_no += 1
            if not row_flagged:
                unflagged_conf_no += 1
        elif conf == "Yes":
            conf_yes += 1

        maf = float(r.get("E", "0") or 0)
        hom = int(r.get("F", "0") or 0)
        het = int(r.get("G", "0") or 0)
        if maf >= 0.01:
            maf_ge_1pct += 1
        if het == 0:
            het_zero_rows += 1
        if maf > 0:
            imp_n_with_het = (2 * hom + het) / (2 * maf)
            imp_n_no_het = (2 * hom) / (2 * maf)
            if imp_n_with_het > n_cohort + 2:
                if het == 1:
                    het1_impossible_full_n += 1
                    if imp_n_no_het <= n_cohort + 2:
                        het1_possible_if_zero += 1
                else:
                    other_impossible_full_n += 1
        if cur_gene == "PLA2G7" and r.get("D", "").startswith("6:46679232"):
            pla2g7_het = het

    out = {
        "declared_methods_run": {
            "variant_rows": len(data),
            "unique_genes": len(set(genes)),
            "flag_counts": flag_counts,
            "any_flag_rows": any_flag,
            "confident_yes": conf_yes,
            "confident_no": conf_no,
            "unflagged_confident_no": unflagged_conf_no,
            "maf_ge_1pct": maf_ge_1pct,
            "het_zero_rows": het_zero_rows,
            "het1_impossible_full_n": het1_impossible_full_n,
            "het1_possible_if_zero": het1_possible_if_zero,
            "other_impossible_full_n": other_impossible_full_n,
            "pla2g7_c663_het_count": pla2g7_het,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
