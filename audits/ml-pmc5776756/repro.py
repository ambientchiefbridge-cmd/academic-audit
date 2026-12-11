#!/usr/bin/env python3
"""Deterministic reproduction witness over Supplementary Table S4 (S4.xlsx) for ml-pmc5776756."""
from __future__ import annotations

from collections import defaultdict
import json
import re
import xml.etree.ElementTree as ET
import zipfile

from scipy import stats

CELL_REF_RE = re.compile(r"^([A-Z]+)(\d+)$")

TISSUE_DF = {
    "Adipose \u2014 Subcutaneous": 256,
    "Adipose \u2014 Visceral (Omentum)": 148,
    "Adrenal Gland": 104,
    "Artery \u2014 Aorta": 160,
    "Brain \u2014 Caudate (basal ganglia)": 78,
    "Brain \u2014 Cerebellar Hemisphere": 67,
    "Brain \u2014 Cerebellum": 81,
    "Brain \u2014 Cortex": 74,
    "Brain \u2014 Nucleus accumbens (basal ganglia)": 71,
    "Brain \u2014 Putamen (basal ganglia)": 60,
    "Breast \u2014 Mammary Tissue": 146,
    "Cells \u2014 Transformed fibroblasts": 230,
    "Colon \u2014 Sigmoid": 102,
    "Colon \u2014 Transverse": 132,
    "Esophagus \u2014 Mucosa": 204,
    "Esophagus \u2014 Muscularis": 181,
    "Heart \u2014 Atrial Appendage": 122,
    "Heart \u2014 Left Ventricle": 153,
    "Liver": 75,
    "Lung": 236,
    "Muscle \u2014 Skeletal": 319,
    "Nerve \u2014 Tibial": 214,
    "Pancreas": 112,
    "Pituitary": 65,
    "Skin \u2014 Not Sun Exposed (Suprapubic)": 159,
    "Skin \u2014 Sun Exposed (Lower leg)": 260,
    "Small Intestine \u2014 Terminal Ileum": 55,
    "Testis": 121,
    "Thyroid": 236,
    "Uterus": 49,
    "Vagina": 58,
    "Whole Blood": 296,
}


def _col_idx(letters: str) -> int:
    idx = 0
    for ch in letters:
        idx = idx * 26 + (ord(ch.upper()) - ord("A") + 1)
    return idx - 1


def _strip_ns(tag: str) -> str:
    return tag.split("}", 1)[-1] if "}" in tag else tag


def load_xlsx_named_sheets(path: str) -> dict[str, list[list[str]]]:
    with zipfile.ZipFile(path, "r") as zf:
        names = set(zf.namelist())
        shared: list[str] = []
        if "xl/sharedStrings.xml" in names:
            sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sroot:
                if _strip_ns(si.tag) == "si":
                    shared.append("".join(si.itertext()))

        wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rid_to_target = {
            rel.attrib["Id"]: "xl/" + rel.attrib["Target"].lstrip("/")
            for rel in rels_root
        }

        out: dict[str, list[list[str]]] = {}
        for sh in wb_root.iter():
            if _strip_ns(sh.tag) != "sheet":
                continue
            sname = sh.attrib["name"]
            rid = next(v for k, v in sh.attrib.items() if k.endswith("id"))
            target = rid_to_target[rid]
            sroot = ET.fromstring(zf.read(target))
            rows_map: dict[int, dict[int, str]] = defaultdict(dict)
            max_c = 0
            for c_el in sroot.iter():
                if _strip_ns(c_el.tag) != "c":
                    continue
                m = CELL_REF_RE.match(c_el.attrib.get("r", ""))
                if not m:
                    continue
                ci = _col_idx(m.group(1))
                ri = int(m.group(2))
                max_c = max(max_c, ci)
                t_attr = c_el.attrib.get("t", "")
                val = ""
                for child in c_el:
                    ct = _strip_ns(child.tag)
                    if ct == "v" and child.text is not None:
                        val = child.text.strip()
                    elif ct == "is":
                        val = "".join(child.itertext()).strip()
                if t_attr == "s" and val.isdigit():
                    val = shared[int(val)]
                rows_map[ri][ci] = val
            matrix: list[list[str]] = []
            for ri in sorted(rows_map):
                row_vals = [rows_map[ri].get(ci, "") for ci in range(max_c + 1)]
                if any(x.strip() for x in row_vals):
                    matrix.append(row_vals)
            out[sname] = matrix
        return out


def main() -> None:
    sheets = load_xlsx_named_sheets("data/S4.xlsx")

    gw_rows = sheets["genome-wide"][1:]
    gw_tissues = {r[12] for r in gw_rows}
    gw_genes = {r[1] for r in gw_rows}
    gw_snps = {r[0] for r in gw_rows}
    gw_pairs = {(r[12], r[1]) for r in gw_rows}
    gw_max_fdr = max(float(r[4]) for r in gw_rows)

    gwas_rows = sheets["Complex trait-associated"][1:]
    gwas_snps = {r[0] for r in gwas_rows}
    gwas_genes = {r[1] for r in gwas_rows}

    gene_fdr_rows = sheets["gene-level FDR"][1:]

    max_rel_err_full = 0.0
    max_rel_err_gw = 0.0
    tstat_rows_checked = 0
    for sname in ("genome-wide", "LD-pruned", "cis-eQTL", "Complex trait-associated"):
        for r in sheets[sname][1:]:
            t_val = float(r[2])
            p_rep = float(r[3])
            tissue = r[12]
            df = TISSUE_DF[tissue]
            p_calc = float(2.0 * stats.t.sf(abs(t_val), df))
            rel_err = abs(p_calc - p_rep) / p_rep
            if sname == "genome-wide":
                max_rel_err_gw = max(max_rel_err_gw, rel_err)
            else:
                max_rel_err_full = max(max_rel_err_full, rel_err)
            tstat_rows_checked += 1

    result = {
        "declared_methods_run": {
            "genome_wide_count": len(gw_rows),
            "genome_wide_unique_tissues": len(gw_tissues),
            "genome_wide_unique_genes": len(gw_genes),
            "genome_wide_tissue_gene_pairs": len(gw_pairs),
            "genome_wide_unique_variants": len(gw_snps),
            "genome_wide_max_fdr": round(gw_max_fdr, 6),
            "gene_level_fdr_count": len(gene_fdr_rows),
            "complex_trait_count": len(gwas_rows),
            "complex_trait_unique_variants": len(gwas_snps),
            "complex_trait_unique_genes": len(gwas_genes),
            "tstat_rows_verified": tstat_rows_checked,
            "max_rel_p_err_3sigfig": round(max_rel_err_gw, 6),
            "max_rel_p_err_fullprec": max_rel_err_full,
        }
    }
    print(json.dumps(result))


if __name__ == "__main__":
    main()
