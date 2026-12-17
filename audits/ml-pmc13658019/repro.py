#!/usr/bin/env python3
"""Sandboxed counterfactual re-execution for Fig. 3a, Extended Data Fig. 4c-d, and ML split overlap."""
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


def to_float(v):
    if v is None or str(v).strip() in ("", "NA", "NaN"):
        return np.nan
    return float(v)


def compute_spearman_matrix(rows, p_idxs, c_idxs):
    P = np.array([[to_float(r[c]) for c in p_idxs] for r in rows])
    C = np.array([[to_float(r[c]) for c in c_idxs] for r in rows])
    R = np.zeros((len(p_idxs), len(c_idxs)))
    Pval = np.zeros((len(p_idxs), len(c_idxs)))
    for a in range(len(p_idxs)):
        for b in range(len(c_idxs)):
            ok = ~np.isnan(P[:, a]) & ~np.isnan(C[:, b])
            res = stats.spearmanr(P[ok, a], C[ok, b])
            R[a, b] = float(res.statistic)
            Pval[a, b] = float(res.pvalue)
    return R, Pval


def auc_mann_whitney(y_true, y_score):
    ranks = stats.rankdata(y_score)
    n1 = int(np.sum(y_true == 1))
    n0 = int(np.sum(y_true == 0))
    if n1 == 0 or n0 == 0:
        return np.nan
    return float((np.sum(ranks[y_true == 1]) - n1 * (n1 + 1) / 2.0) / (n1 * n0))


def fit_ridge_lbfgs(X, y, c_reg=0.2):
    from scipy import optimize

    n, p = X.shape
    lam = 1.0 / (c_reg * n)

    def obj(w):
        b0, beta = w[0], w[1:]
        z = np.clip(b0 + X @ beta, -25.0, 25.0)
        prob = 1.0 / (1.0 + np.exp(-z))
        loss = -np.mean(y * np.log(prob + 1e-15) + (1.0 - y) * np.log(1.0 - prob + 1e-15)) + 0.5 * lam * np.sum(beta ** 2)
        diff = (prob - y) / n
        return loss, np.concatenate([[np.sum(diff)], X.T @ diff + lam * beta])

    res = optimize.minimize(obj, np.zeros(p + 1), jac=True, method="L-BFGS-B", options={"maxiter": 250})
    return res.x[0], res.x[1:]


def main():
    f_rows = load_xlsx_sheets(Path("blob_figshare_dataset.bin").read_bytes(), ["Sheet1"])["Sheet1"]
    hdr = list(f_rows[0])
    data = f_rows[1:]
    hmap = {str(h): idx for idx, h in enumerate(hdr) if h is not None}

    sh_hf = load_xlsx_sheets(Path("blob_s3_moesm5_fig3.xlsx").read_bytes(), ["Path_cyto_cor_HF"])["Path_cyto_cor_HF"]
    cyto_names = list(sh_hf[0][2:])
    path_names = [r[0] for r in sh_hf[1:]]
    M_hf = np.array([[float(r[2 + j]) for j in range(len(cyto_names))] for r in sh_hf[1:]])

    p_idxs = [hmap[p] for p in path_names]
    c_idxs = [hmap[c] for c in cyto_names]
    hf_all = [r for r in data if int(r[hmap["hf"]]) == 1]
    hf_base = [r for r in hf_all if str(r[hmap["visit_number"]]) == "baseline"]

    R_all, P_all = compute_spearman_matrix(hf_all, p_idxs, c_idxs)
    R_base, P_base = compute_spearman_matrix(hf_base, p_idxs, c_idxs)

    row_i = path_names.index("pwy_7184")
    col_j = cyto_names.index("sdf1a_b_cxcl12")
    max_diff_all = float(np.max(np.abs(R_all - M_hf)))
    max_diff_base = float(np.max(np.abs(R_base - M_hf)))
    shifted_005 = int(np.sum(np.abs(R_base - M_hf) >= 0.05))
    lost_sig = int(np.sum((P_all < 0.05) & (P_base >= 0.05)))

    wb13 = load_xlsx_sheets(Path("blob_s3_moesm13.xlsx").read_bytes(), ["ExtDataFig4c", "ExtDataFig4d"])
    m13_c = wb13["ExtDataFig4c"]
    m13_d = wb13["ExtDataFig4d"]

    c_hf_all = [r for r in m13_c[1:] if str(r[2]) == "1" and r[10] not in (None, "NA")]
    c_hf_base = [r for r in c_hf_all if str(r[0]).endswith("_1")]
    sp_c_all = stats.spearmanr([float(r[8]) for r in c_hf_all], [float(r[10]) for r in c_hf_all])
    sp_c_base = stats.spearmanr([float(r[8]) for r in c_hf_base], [float(r[10]) for r in c_hf_base])

    d_all = [r for r in m13_d[1:] if r[4] not in (None, "NA")]
    d_base = [r for r in d_all if str(r[0]).endswith("_1")]
    tp_all = float(stats.ttest_ind([float(r[4]) for r in d_all if str(r[3]) == "0"], [float(r[4]) for r in d_all if str(r[3]) == "1"], equal_var=True).pvalue)
    tp_base = float(stats.ttest_ind([float(r[4]) for r in d_base if str(r[3]) == "0"], [float(r[4]) for r in d_base if str(r[3]) == "1"], equal_var=True).pvalue)
    mw_base = float(stats.mannwhitneyu([float(r[4]) for r in d_base if str(r[3]) == "0"], [float(r[4]) for r in d_base if str(r[3]) == "1"]).pvalue)

    y_vec = np.array([int(r[hmap["hf"]]) for r in data])
    pid_vec = np.array([str(r[hmap["participant_id"]]) for r in data])
    path_cols = list(range(810, 1116))
    lab_cols = list(range(91, 116)) + list(range(117, 133)) + list(range(134, 138))
    cyto_cols = list(range(185, 261))
    taxa_cols = list(range(261, 810))
    all_cols = lab_cols + cyto_cols + taxa_cols + path_cols

    X_path = np.array([[to_float(r[c]) for c in path_cols] for r in data])
    X_all = np.array([[to_float(r[c]) for c in all_cols] for r in data])
    valid_all = ~np.isnan(X_all).any(axis=1)
    idx_all = np.where(valid_all)[0]
    hf_i = np.array([i for i in idx_all if y_vec[i] == 1])
    hc_i = np.array([i for i in idx_all if y_vec[i] == 0])

    rng = np.random.default_rng(7)
    leak_fracs = []
    for _ in range(200):
        tr_hf = set(rng.choice(hf_i, size=int(round(0.8 * len(hf_i))), replace=False))
        tr_pids = {pid_vec[i] for i in tr_hf}
        te_hf = [i for i in hf_i if i not in tr_hf]
        leak_fracs.append(sum(1 for i in te_hf if pid_vec[i] in tr_pids) / len(te_hf))

    uniq_hf_pids = np.array(sorted(set(pid_vec[hf_i])))
    uniq_hc_pids = np.array(sorted(set(pid_vec[hc_i])))
    rng_g = np.random.default_rng(7)
    aucs_path_grp = []
    Xp_sub = X_path[valid_all]
    y_sub = y_vec[valid_all]
    p_sub = pid_vec[valid_all]
    for _ in range(25):
        tr_p = set(rng_g.choice(uniq_hf_pids, int(round(0.8 * len(uniq_hf_pids))), False)) | set(rng_g.choice(uniq_hc_pids, int(round(0.8 * len(uniq_hc_pids))), False))
        tr_m = np.array([p in tr_p for p in p_sub])
        mu = Xp_sub[tr_m].mean(axis=0)
        sd = Xp_sub[tr_m].std(axis=0, ddof=1)
        keep = sd > 1e-12
        Xtr = (Xp_sub[tr_m][:, keep] - mu[keep]) / sd[keep]
        Xte = (Xp_sub[~tr_m][:, keep] - mu[keep]) / sd[keep]
        b0, beta = fit_ridge_lbfgs(Xtr, y_sub[tr_m])
        scores = 1.0 / (1.0 + np.exp(-np.clip(b0 + Xte @ beta, -25.0, 25.0)))
        aucs_path_grp.append(auc_mann_whitney(y_sub[~tr_m], scores))

    payload = {
        "declared_methods_run": {
            "n_hf_rows": len(hf_base),
            "spearman_pwy7184_sdf1a_b_cxcl12": round(float(R_base[row_i, col_j]), 6),
            "max_abs_diff_vs_moesm5": round(max_diff_base, 6),
            "pairs_shifted_ge_005": shifted_005,
            "nominal_p_lost": lost_sig,
            "ed4c_comb_arg_tnfa_r": round(float(sp_c_base.statistic), 6),
            "ed4c_comb_arg_tnfa_p": round(float(sp_c_base.pvalue), 6),
            "ed4d_crp_student_t_p": round(tp_base, 6),
            "ed4d_crp_mw_p": round(mw_base, 6),
            "ml_grouped_pathway_auc_mean": round(float(np.mean(aucs_path_grp)), 4),
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset",
            "n_hf_rows": len(hf_all),
            "spearman_pwy7184_sdf1a_b_cxcl12": round(float(R_all[row_i, col_j]), 6),
            "moesm5_published_target": round(float(M_hf[row_i, col_j]), 6),
            "max_abs_diff_vs_moesm5": float(f"{max_diff_all:.3e}"),
            "ed4c_comb_arg_tnfa_r": round(float(sp_c_all.statistic), 6),
            "ed4c_comb_arg_tnfa_p": round(float(sp_c_all.pvalue), 6),
            "ed4d_crp_student_t_p": round(tp_all, 6),
            "ml_random_split_leaked_hf_frac": round(float(np.mean(leak_fracs)), 4),
        },
    }
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
