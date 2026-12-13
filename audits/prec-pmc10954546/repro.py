#!/usr/bin/env python3
"""Independent reproduction witness for prec-pmc10954546 (Han et al., Nature 2024)."""
from __future__ import annotations

import base64
from collections import Counter
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import struct
import zipfile
from lxml import etree
from scipy import stats


def _decode_github_blob(path: Path) -> bytes:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if str(payload.get("encoding") or "") != "base64":
        raise ValueError(f"Unexpected blob encoding in {path.name}")
    return base64.b64decode(payload["content"])


def _parse_rds_xdr(raw: bytes):
    """Minimal self-contained R RDS XDR v2/v3 parser supporting data.frame, factor, and spec_tbl_df EXTPTRSXP."""
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    bio = io.BytesIO(raw)
    if bio.read(2) != b"X\n":
        raise ValueError("Not an XDR RDS file")
    fmt_ver, _wver, _mver = struct.unpack(">III", bio.read(12))
    enc = "utf-8"
    if fmt_ver >= 3:
        elen = struct.unpack(">I", bio.read(4))[0]
        enc = bio.read(elen).decode("ascii", errors="replace") or "utf-8"
    ref_table = []

    def u32() -> int:
        return struct.unpack(">I", bio.read(4))[0]

    def i32() -> int:
        return struct.unpack(">i", bio.read(4))[0]

    def read_length() -> int:
        n = i32()
        if n == -1:
            hi, lo = struct.unpack(">II", bio.read(8))
            return (hi << 32) | lo
        return n

    def read_char_vec():
        flags = u32()
        if (flags & 0xFF) != 9:
            raise ValueError(f"Expected CHARSXP (9), got {flags & 0xFF}")
        n = i32()
        return None if n == -1 else bio.read(n).decode(enc, errors="replace")

    def read_pairlist_attrs() -> dict:
        cur, _ = read_sexp()
        d = {}
        if isinstance(cur, list):
            for item in cur:
                if isinstance(item, tuple) and len(item) == 2:
                    d[item[0]] = item[1]
        return d

    def read_sexp():
        flags = u32()
        stype = flags & 0xFF
        has_attr = bool(flags & (1 << 9))
        has_tag = bool(flags & (1 << 10))

        if stype == 254:
            return None, {}
        if stype == 255:
            idx = flags >> 8
            if idx == 0:
                idx = u32()
            return ref_table[idx - 1], {}
        if stype in (253, 252, 251, 242, 241):
            return f"<SXP_{stype}>", {}
        if stype == 246:
            n = u32()
            items = [read_sexp()[0] for _ in range(n)]
            ref_table.append(items)
            return items, {}
        if stype == 1:
            name = read_char_vec()
            ref_table.append(name)
            return name, {}
        if stype == 22:
            slot = len(ref_table)
            ref_table.append(None)
            prot, _ = read_sexp()
            tag, _ = read_sexp()
            val = {"__extptr__": (prot, tag)}
            ref_table[slot] = val
            attrs = read_pairlist_attrs() if has_attr else {}
            return val, attrs
        if stype == 9:
            n = i32()
            return (None if n == -1 else bio.read(n).decode(enc, errors="replace")), {}
        if stype in (2, 6, 17):
            tag = read_sexp()[0] if has_tag else None
            car, _ = read_sexp()
            cdr, _ = read_sexp()
            pairs = [(tag, car)]
            if isinstance(cdr, list):
                pairs.extend(cdr)
            attrs = read_pairlist_attrs() if has_attr else {}
            return pairs, attrs

        attrs = {}
        if stype == 10:
            n = read_length()
            vals = [None if x == -2147483648 else bool(x) for x in struct.unpack(f">{n}i", bio.read(4 * n))]
            if has_attr:
                attrs = read_pairlist_attrs()
            return vals, attrs
        if stype == 13:
            n = read_length()
            vals = [None if x == -2147483648 else int(x) for x in struct.unpack(f">{n}i", bio.read(4 * n))]
            if has_attr:
                attrs = read_pairlist_attrs()
            if isinstance(attrs, dict) and isinstance(attrs.get("levels"), list):
                lv = attrs["levels"]
                vals = [lv[x - 1] if (x is not None and 1 <= x <= len(lv)) else None for x in vals]
            return vals, attrs
        if stype == 14:
            n = read_length()
            vals = list(struct.unpack(f">{n}d", bio.read(8 * n)))
            if has_attr:
                attrs = read_pairlist_attrs()
            return vals, attrs
        if stype == 16:
            n = read_length()
            vals = [read_sexp()[0] for _ in range(n)]
            if has_attr:
                attrs = read_pairlist_attrs()
            return vals, attrs
        if stype in (19, 20):
            n = read_length()
            vals = [read_sexp()[0] for _ in range(n)]
            if has_attr:
                attrs = read_pairlist_attrs()
            if isinstance(attrs, dict) and "names" in attrs:
                return dict(zip(attrs["names"], vals)), attrs
            return vals, attrs
        raise ValueError(f"Unhandled SEXP type: {stype}")

    return read_sexp()


def _parse_moesm8_ed9f(xlsx_bytes: bytes) -> dict:
    with zipfile.ZipFile(io.BytesIO(xlsx_bytes)) as zf:
        wb = etree.fromstring(zf.read("xl/workbook.xml"))
        ns = {
            "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
        rels = etree.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rel_map = {r.attrib["Id"]: r.attrib["Target"] for r in rels}
        sst = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sr = etree.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sr.findall("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}si"):
                sst.append("".join(si.itertext()))
        sh = wb.findall(".//m:sheet", ns)[0]
        rid = sh.attrib["{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"]
        target = "xl/" + rel_map[rid].lstrip("/")
        sroot = etree.fromstring(zf.read(target))

        cols = {k: [] for k in ("A", "B", "D", "E", "F")}
        for row in sroot.findall(".//m:sheetData/m:row", ns):
            r_idx = int(row.attrib["r"])
            if r_idx < 3:
                continue
            for c in row.findall("m:c", ns):
                ref = c.attrib.get("r", "")
                m = re.match(r"([A-Z]+)", ref)
                if not m:
                    continue
                col = m.group(1)
                if col not in cols:
                    continue
                t = c.attrib.get("t", "")
                v = c.find("m:v", ns)
                if v is None or v.text is None:
                    continue
                raw_txt = sst[int(v.text)] if t == "s" else v.text
                cols[col].append(float(raw_txt))

    mw_tcga = stats.mannwhitneyu(cols["A"], cols["B"], alternative="two-sided")
    w_na = stats.wilcoxon(cols["D"], cols["E"], alternative="two-sided", method="exact")
    w_nl = stats.wilcoxon(cols["D"], cols["F"], alternative="two-sided", method="exact")
    return {
        "ed9f_tcga_n_normal": len(cols["A"]),
        "ed9f_tcga_n_luad": len(cols["B"]),
        "ed9f_tcga_mw_p": float(mw_tcga.pvalue),
        "ed9f_premalig_n": len(cols["D"]),
        "ed9f_premalig_wilcox_na_p": float(w_na.pvalue),
        "ed9f_premalig_wilcox_nl_p": float(w_nl.pvalue),
    }


def main() -> None:
    fig2r_text = _decode_github_blob(Path("blob_gh_blob_fig2r.bin")).decode("utf-8")
    stat_cor_pearson_calls = len(re.findall(r'stat_cor\(\s*method\s*=\s*["\']pearson["\']', fig2r_text))
    stat_cor_spearman_calls = len(re.findall(r'stat_cor\(\s*method\s*=\s*["\']spearman["\']', fig2r_text))

    scatter_bytes = _decode_github_blob(Path("blob_gh_blob_fig2k_scatter.bin"))
    scatter_df, _ = _parse_rds_xdr(scatter_bytes)
    n_scatter_total = len(scatter_df["ct1"])
    scatter_fields = sorted(set(scatter_df["Field.x"]))
    idx_kac = [i for i, ct in enumerate(scatter_df["ct1"]) if ct == "KRT8_AVP"]

    krt8 = [scatter_df["krt8_tp100"][i] for i in idx_kac]
    kras = [scatter_df["ownKRAS"][i] for i in idx_kac]
    alv = [scatter_df["AT2_altlas"][i] for i in idx_kac]

    pr_kras = stats.pearsonr(krt8, kras)
    sr_kras = stats.spearmanr(krt8, kras)
    pr_alv = stats.pearsonr(krt8, alv)
    sr_alv = stats.spearmanr(krt8, alv)

    # All 5,934 tumor alveolar cells counterfactual check
    pr_all_kras = stats.pearsonr(scatter_df["krt8_tp100"], scatter_df["ownKRAS"])
    sr_all_kras = stats.spearmanr(scatter_df["krt8_tp100"], scatter_df["ownKRAS"])

    # Full 182,370-cell alveolar cohort (Fig2k_VlnPlotData-v1.rds)
    vln_bytes = _decode_github_blob(Path("blob_gh_blob_fig2k_vln.bin"))
    vln_df, _ = _parse_rds_xdr(vln_bytes)
    ct_field = Counter(zip(vln_df["celltype"], vln_df["Field.x"]))
    kac_tumor = ct_field[("KAC", "tumor")]
    kac_adjacent = ct_field[("KAC", "adjacent")]
    kac_intermediate = ct_field[("KAC", "intermediate")]
    kac_distant = ct_field[("KAC", "distant")]
    kac_normal_omitted = kac_adjacent + kac_intermediate + kac_distant
    kac_total = kac_tumor + kac_normal_omitted
    vln_has_ownkras = int("ownKRAS" in vln_df)

    # Clean reproduction 1: Fig. 2d Kruskal-Wallis across 4 tissue regions (n=16, 15, 16, 16)
    kacfrac_bytes = _decode_github_blob(Path("blob_gh_blob_fig2g_kacfrac.bin"))
    kacfrac_df, _ = _parse_rds_xdr(kacfrac_bytes)
    groups = {}
    for fld, frac in zip(kacfrac_df["Field"], kacfrac_df["Frac"]):
        groups.setdefault(fld, []).append(frac)
    kw = stats.kruskal(groups["distant"], groups["intermediate"], groups["adjacent"], groups["tumor"])

    # Clean reproduction 2: Fig. 2e 2x2 Fisher exact test
    _odds, fisher_p = stats.fisher_exact([[606, 834], [1068, 7525]], alternative="two-sided")

    # Clean reproduction 3: ED Fig. 9f from MOESM8
    ed9f = _parse_moesm8_ed9f(Path("blob_pmc_moesm8_xlsx.xlsx").read_bytes())

    shared = {
        "scatter_raw_sha256": hashlib.sha256(scatter_bytes).hexdigest(),
        "scatter_n_total": n_scatter_total,
        "scatter_fields": scatter_fields,
        "scatter_n_kac": len(idx_kac),
        "vln_n_total": len(vln_df["ID"]),
        "vln_has_ownkras": vln_has_ownkras,
        "vln_n_kac_total": kac_total,
        "vln_n_kac_tumor": kac_tumor,
        "vln_n_kac_normal_omitted": kac_normal_omitted,
        "vln_n_kac_adjacent": kac_adjacent,
        "vln_n_kac_intermediate": kac_intermediate,
        "vln_n_kac_distant": kac_distant,
        "fig2r_stat_cor_pearson_calls": stat_cor_pearson_calls,
        "fig2r_stat_cor_spearman_calls": stat_cor_spearman_calls,
        "fig2d_kruskal_H": round(float(kw.statistic), 6),
        "fig2d_kruskal_p": round(float(kw.pvalue), 8),
        "fig2e_fisher_p": float(fisher_p),
        "all_5934_pearson_r_kras": round(float(pr_all_kras.statistic), 6),
        "all_5934_spearman_rho_kras": round(float(sr_all_kras.statistic), 6),
        **ed9f,
    }

    out = {
        "declared_methods_run": {
            "kac_kras_r": round(float(sr_kras.statistic), 6),
            "kac_kras_p": float(sr_kras.pvalue),
            "kac_alv_r": round(float(sr_alv.statistic), 6),
            "kac_alv_p": float(sr_alv.pvalue),
            "method": "spearman_on_plotted_606_tumor_kacs_since_834_normal_kacs_lack_ownKRAS_in_VlnPlotData",
            **shared,
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset_and_metric_substitution",
            "kac_kras_r": round(float(pr_kras.statistic), 6),
            "kac_kras_p": float(pr_kras.pvalue),
            "kac_alv_r": round(float(pr_alv.statistic), 6),
            "kac_alv_p": float(pr_alv.pvalue),
            "method": "pearson_on_tumor_only_606_kacs_matching_Figure2.r_lines_203_to_231",
            **shared,
        },
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
