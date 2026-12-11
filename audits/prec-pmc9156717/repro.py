#!/usr/bin/env python3
"""Offline forensic re-execution script for prec-pmc9156717 (Wang et al., Nat Commun 2022).

Recomputes declared One-way ANOVA + Tukey HSD p-values against counterfactual Uncorrected
Fisher's LSD specifications on official Source Data CSVs, and verifies GSE201017 count data.
"""
from __future__ import annotations

import csv
import gzip
import json
import math
from pathlib import Path
import statistics
import xml.etree.ElementTree as ET
import zipfile

from scipy import stats


def _data_path(name: str) -> Path:
    """Resolve dataset file inside sandbox work/data/ or working directory."""
    p = Path("data") / name
    return p if p.is_file() else Path(name)


def _load_grouped_csv(path: Path, group_col: str, val_col: str, filters: dict[str, str] | None = None) -> dict[str, list[float]]:
    """Read grouped numerical observations from a UTF-8 CSV file."""
    groups: dict[str, list[float]] = {}
    with path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            if filters and any(row.get(k) != v for k, v in filters.items()):
                continue
            key = str(row[group_col])
            groups.setdefault(key, []).append(float(row[val_col]))
    return groups


def _fisher_lsd_p(groups: list[list[float]], idx_a: int, idx_b: int) -> float:
    """Compute unadjusted One-way ANOVA Fisher's LSD pairwise two-sided p-value."""
    total_n = sum(len(g) for g in groups)
    k = len(groups)
    ss_within = sum(sum((x - statistics.mean(g)) ** 2 for x in g) for g in groups)
    df_within = total_n - k
    ms_within = ss_within / df_within
    se = math.sqrt(ms_within * (1.0 / len(groups[idx_a]) + 1.0 / len(groups[idx_b])))
    t_stat = abs(statistics.mean(groups[idx_a]) - statistics.mean(groups[idx_b])) / se
    return float(2.0 * stats.t.sf(t_stat, df_within))


def _tukey_p(groups: list[list[float]], idx_a: int, idx_b: int) -> float:
    """Compute One-way ANOVA Tukey's HSD multiplicity-adjusted two-sided p-value."""
    return float(stats.tukey_hsd(*groups).pvalue[idx_a, idx_b])


def _read_xlsx_sheet1_stdlib(xlsx_path: Path) -> list[list]:
    """Parse first worksheet of an .xlsx archive using Python stdlib only."""
    ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    with zipfile.ZipFile(xlsx_path) as zf:
        shared: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            shared = ["".join(si.itertext()) for si in sroot.findall(f"{ns}si")]
        wroot = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))
        rows: list[list] = []
        for row in wroot.findall(f".//{ns}sheetData/{ns}row"):
            vals: list = []
            for cell in row.findall(f"{ns}c"):
                ctype = cell.get("t")
                if ctype == "inlineStr":
                    isel = cell.find(f"{ns}is")
                    vals.append("".join(isel.itertext()) if isel is not None else "")
                    continue
                vel = cell.find(f"{ns}v")
                raw = vel.text if vel is not None else None
                if ctype == "s" and raw is not None:
                    vals.append(shared[int(raw)])
                elif raw is not None:
                    vals.append(int(raw) if raw.isdigit() else float(raw))
                else:
                    vals.append(None)
            rows.append(vals)
        return rows


def analyze_fig3b() -> tuple[dict, dict]:
    """Compare Tukey HSD vs Uncorrected Fisher's LSD on Figure 3b cytosolic dsDNA."""
    order = [
        "Control (olaparib 0mM)",
        "Control (olaparib 5mM)",
        "Control M\u03c6 (olaparib 0mM)",
        "Control M\u03c6 (olaparib 5mM)",
        "TEMs (olaparib 0mM)",
        "TEMs (olaparib 5mM)",
    ]
    gmap = _load_grouped_csv(_data_path("fig3b_dsdna_source_data.csv"), "group", "integrated_density")
    grps = [gmap[k] for k in order]
    pairs = {
        "ctrl_0_vs_5": (0, 1),
        "ctrlm_0_vs_5": (2, 3),
        "ctrl_5_vs_tems_5": (1, 5),
        "ctrlm_ol_vs_tems_ol": (3, 5),
        "tems_0_vs_5": (4, 5),
    }
    tuk = {k: round(_tukey_p(grps, i, j), 6) for k, (i, j) in pairs.items()}
    lsd = {k: round(_fisher_lsd_p(grps, i, j), 6) for k, (i, j) in pairs.items()}
    return tuk, lsd


def analyze_fig5c() -> tuple[dict, dict]:
    """Compare Tukey HSD vs Uncorrected Fisher's LSD across Figure 5c T-cell cytokines."""
    path = _data_path("fig5c_cytokines_source_data.csv")
    order = ["Control", "Olaparib", "DMXAA (IT)", "Olaparib + DMXAA (IT)"]
    specs = [
        ("CD8", "IFNg", "ctrl_vs_dmxaa", (0, 2)),
        ("CD8", "IFNg", "ctrl_vs_combo", (0, 3)),
        ("CD8", "GranzymeB", "ctrl_vs_dmxaa", (0, 2)),
        ("CD8", "GranzymeB", "dmxaa_vs_combo", (2, 3)),
        ("CD8", "TNFa", "ctrl_vs_dmxaa", (0, 2)),
        ("CD8", "TNFa", "dmxaa_vs_combo", (2, 3)),
        ("CD4", "IFNg", "ctrl_vs_dmxaa", (0, 2)),
        ("CD4", "IFNg", "dmxaa_vs_combo", (2, 3)),
        ("CD4", "GranzymeB", "dmxaa_vs_combo", (2, 3)),
        ("CD4", "TNFa", "ctrl_vs_dmxaa", (0, 2)),
    ]
    tuk: dict[str, float] = {}
    lsd: dict[str, float] = {}
    for ctype, cyto, cname, (i, j) in specs:
        gmap = _load_grouped_csv(path, "group", "pct_positive", {"cell_type": ctype, "cytokine": cyto})
        grps = [gmap[k] for k in order]
        key = f"{ctype.lower()}_{cyto.lower()}_{cname}"
        tuk[key] = round(_tukey_p(grps, i, j), 6)
        lsd[key] = round(_fisher_lsd_p(grps, i, j), 6)
    return tuk, lsd


def analyze_fig6ef() -> tuple[dict, dict]:
    """Compare 6-group and 3-group Tukey HSD vs Uncorrected Fisher's LSD for Ccl5 and Cxcl10."""
    path = _data_path("fig6ef_rtqpcr_source_data.csv")
    tuk: dict[str, float] = {}
    lsd: dict[str, float] = {}
    for gene in ("Ccl5", "Cxcl10"):
        rows_g: dict[tuple[str, str], list[float]] = {}
        with path.open("r", encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                if row["gene"] == gene:
                    rows_g.setdefault((row["genotype"], row["olaparib_uM"]), []).append(float(row["fold_change"]))
        grps6 = [
            rows_g[("BP-sgControl", "0")],
            rows_g[("BP-sgControl", "5")],
            rows_g[("BP-sgControl", "10")],
            rows_g[("BP-sgSTING", "0")],
            rows_g[("BP-sgSTING", "5")],
            rows_g[("BP-sgSTING", "10")],
        ]
        grps3 = grps6[:3]
        gl = gene.lower()
        tuk[f"{gl}_sgctrl_0_vs_5_6grp"] = round(_tukey_p(grps6, 0, 1), 6)
        tuk[f"{gl}_sgctrl_0_vs_10_6grp"] = round(_tukey_p(grps6, 0, 2), 6)
        tuk[f"{gl}_sgctrl_0_vs_5_3grp"] = round(_tukey_p(grps3, 0, 1), 6)
        tuk[f"{gl}_sgctrl_0_vs_10_3grp"] = round(_tukey_p(grps3, 0, 2), 6)
        lsd[f"{gl}_sgctrl_0_vs_5_6grp"] = round(_fisher_lsd_p(grps6, 0, 1), 6)
        lsd[f"{gl}_sgctrl_0_vs_10_6grp"] = round(_fisher_lsd_p(grps6, 0, 2), 6)
        lsd[f"{gl}_sgctrl_0_vs_5_3grp"] = round(_fisher_lsd_p(grps3, 0, 1), 6)
    return tuk, lsd


def verify_gse201017() -> dict:
    """Verify GSE201017 4,604-gene panel, 14 GSM samples, BED alignment, and marker directions."""
    with gzip.open(_data_path("GSE201017_series_matrix.txt.gz"), "rt", encoding="utf-8", errors="replace") as fh:
        gsms: list[str] = []
        for line in fh:
            if line.startswith("!Sample_geo_accession\t"):
                gsms = [x.strip('"') for x in line.rstrip("\r\n").split("\t")[1:]]
                break
    with gzip.open(_data_path("GSE201017_WG00278_Designed2.bed.gz"), "rt", encoding="utf-8", errors="replace") as fh:
        bed_targets = {
            cols[3]
            for cols in (ln.strip().split("\t") for ln in fh if ln.strip() and not ln.startswith("#") and not ln.startswith("track"))
            if len(cols) >= 4
        }
    rows = _read_xlsx_sheet1_stdlib(_data_path("GSE201017_QW_Transcriptome_042022.xlsx"))
    data_rows = rows[1:]
    xl_targets = {str(r[1]) for r in data_rows}
    lib_sizes = [sum(int(r[idx + 2]) for r in data_rows) for idx in range(14)]
    markers: dict[str, float] = {}
    target_set = {"Arg1", "Mrc1", "Csf1r", "Il1b", "Ccl5", "Cxcl10", "Nos2", "Irf7"}
    for r in data_rows:
        g = str(r[0])
        if g in target_set:
            rpms = [(int(r[idx + 2]) / lib_sizes[idx]) * 1e6 for idx in range(14)]
            bp = (rpms[6] + rpms[7]) / 2.0
            bpdmx = (rpms[8] + rpms[9]) / 2.0
            markers[g] = round(math.log2((bpdmx + 0.1) / (bp + 0.1)), 3)
    return {
        "gse201017_sample_count": len(gsms),
        "gse201017_panel_gene_count": len(data_rows),
        "gse201017_bed_overlap": len(bed_targets & xl_targets),
        "gse201017_bpdmx_vs_bp_log2fc": markers,
    }


def main() -> int:
    tuk3, lsd3 = analyze_fig3b()
    tuk5, lsd5 = analyze_fig5c()
    tuk6, lsd6 = analyze_fig6ef()
    geo = verify_gse201017()

    out = {
        "declared_methods_run": {
            "method": "One-way ANOVA with Tukey multiple comparisons test",
            "fig3b_ctrlm_ol_vs_tems_ol_p": tuk3["ctrlm_ol_vs_tems_ol"],
            "fig5c_cd4_ifng_dmxaa_vs_combo_p": tuk5["cd4_ifng_dmxaa_vs_combo"],
            "fig6e_ccl5_sgctrl_0_vs_5_p": tuk6["ccl5_sgctrl_0_vs_5_6grp"],
            "fig3b_all_tukey": tuk3,
            "fig5c_all_tukey": tuk5,
            "fig6ef_all_tukey": tuk6,
            **geo,
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset",
            "method": "One-way ANOVA with Uncorrected Fisher LSD (and 6-group KO variance pooling in Fig 6e-f)",
            "fig3b_ctrlm_ol_vs_tems_ol_p": lsd3["ctrlm_ol_vs_tems_ol"],
            "fig5c_cd4_ifng_dmxaa_vs_combo_p": lsd5["cd4_ifng_dmxaa_vs_combo"],
            "fig6e_ccl5_sgctrl_0_vs_5_p": lsd6["ccl5_sgctrl_0_vs_5_6grp"],
            "fig3b_all_lsd": lsd3,
            "fig5c_all_lsd": lsd5,
            "fig6ef_all_lsd": lsd6,
        },
    }
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
