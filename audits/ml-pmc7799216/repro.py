# SPDX-License-Identifier: Apache-2.0
"""Network-free sandbox reproduction for Gerkin et al. (2021), PMC7799216 (ml-pmc7799216)."""

import base64
import csv
import hashlib
import io
import json
import math
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
from scipy.stats import chi2_contingency, fisher_exact, mannwhitneyu, ttest_ind


def _decode_github_blob(path: Path) -> bytes:
    obj = json.loads(path.read_text(encoding="utf-8"))
    return base64.b64decode(obj["content"])


def _fval(raw: str | None) -> float:
    if raw in ("", "NA", "nan", "NaN", "None", None):
        return float("nan")
    return float(raw)


def _group_stats_table_s3(lab_rows: list[dict], clin_rows: list[dict]) -> dict[str, dict[str, float]]:
    out: dict[str, dict[str, float]] = {}
    specs = [
        ("Smell_change_illness", "smell"),
        ("Taste_change_illness", "taste"),
        ("Chemesthesis_change_illness", "chemesthesis"),
        ("Blocked_nose_change_illness", "blocked_nose"),
    ]
    for col, key in specs:
        a = np.array([_fval(r[col]) for r in lab_rows], dtype=float)
        b = np.array([_fval(r[col]) for r in clin_rows], dtype=float)
        a = a[~np.isnan(a)]
        b = b[~np.isnan(b)]
        delta = float(a.mean() - b.mean())
        sd_pool = float(
            np.sqrt(((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1)) / (len(a) + len(b) - 2))
        )
        d = delta / sd_pool
        # Mirrors gccr002.py:782 where sigma = 0 if not d > 0 else delta / d
        sigma_code = 0.0 if not (d > 0.0) else delta / d
        se_delta_code = delta / math.sqrt(len(a) + len(b))
        _, p_less = mannwhitneyu(a, b, alternative="less")
        _, p_greater = mannwhitneyu(a, b, alternative="greater")
        _, p_two = mannwhitneyu(a, b, alternative="two-sided")
        p_one = float(min(p_less, p_greater))
        out[key] = {
            "n_lab": int(len(a)),
            "n_clin": int(len(b)),
            "delta": round(delta, 6),
            "sd_pool": round(sd_pool, 6),
            "cohen_d": round(d, 6),
            "sigma_code": round(sigma_code, 6),
            "se_delta_code": round(se_delta_code, 6),
            "p_one_sided": float(p_one),
            "p_two_sided": float(p_two),
            "neglog10_p1": round(-math.log10(p_one), 6),
        }
    return out


def _read_docx_tables(docx_path: Path) -> list[list[list[str]]]:
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    with zipfile.ZipFile(docx_path, "r") as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
    tables: list[list[list[str]]] = []
    for tbl in root.findall(".//w:tbl", ns):
        trows: list[list[str]] = []
        for tr in tbl.findall(".//w:tr", ns):
            cells = [
                " ".join("".join(t.text or "" for t in tc.findall(".//w:t", ns)).split())
                for tc in tr.findall(".//w:tc", ns)
            ]
            trows.append(cells)
        tables.append(trows)
    return tables


def main() -> None:
    here = Path(__file__).resolve().parent
    dc_bytes = _decode_github_blob(here / "blob_gh_data_clean_csv.bin")
    targets = json.loads(_decode_github_blob(here / "blob_gh_targets_json.bin").decode("utf-8"))
    docx_tables = _read_docx_tables(here / "blob_s3_supp_docx.docx")

    rows = list(csv.DictReader(io.StringIO(dc_bytes.decode("utf-8"))))
    id_col = list(rows[0].keys())[0]

    lab_ids = set(targets["lab-covid"])
    clin_ids = set(targets["clinical-covid"])
    non_ids = set(targets["non-covid"])
    rec_data_ids = set(targets["recovery-data"])
    resp_rec_ids = set(targets["resp-recovery"])

    # 1. Table S3: Preregistered subset (Completion_day > 109) vs Unfiltered full tranche
    lab_prereg = [r for r in rows if r[id_col] in lab_ids and _fval(r["Completion_day"]) > 109]
    clin_prereg = [r for r in rows if r[id_col] in clin_ids and _fval(r["Completion_day"]) > 109]
    decl_s3 = _group_stats_table_s3(lab_prereg, clin_prereg)

    lab_full = [r for r in rows if r[id_col] in lab_ids]
    clin_full = [r for r in rows if r[id_col] in clin_ids]
    cf_s3 = _group_stats_table_s3(lab_full, clin_full)

    # Extract printed Table S3 from supplementary DOCX (table index 2)
    t3 = docx_tables[2]
    published_t3 = {
        "headers": t3[0],
        "rows": {r[0]: r[1:] for r in t3[1:] if r},
    }

    # 2. Figure 4 & Results contingency check + cluster breakdown
    p_rec = [r for r in rows if r[id_col] in (lab_ids & rec_data_ids)]
    m_rec = [r for r in rows if r[id_col] in (non_ids & rec_data_ids)]
    clusters = {
        "Intact Smell": (
            [r for r in p_rec if _fval(r["Smell_change_illness"]) > -33.3],
            [r for r in m_rec if _fval(r["Smell_change_illness"]) > -33.3],
        ),
        "Persistent Smell Loss": (
            [r for r in p_rec if _fval(r["Smell_change_illness"]) < -33.3 and _fval(r["Smell_recovery_illness"]) <= 33.3],
            [r for r in m_rec if _fval(r["Smell_change_illness"]) < -33.3 and _fval(r["Smell_recovery_illness"]) <= 33.3],
        ),
        "Recovered Smell": (
            [r for r in p_rec if _fval(r["Smell_change_illness"]) < -33.3 and _fval(r["Smell_recovery_illness"]) > 33.3],
            [r for r in m_rec if _fval(r["Smell_change_illness"]) < -33.3 and _fval(r["Smell_recovery_illness"]) > 33.3],
        ),
    }

    rec_p_n = len(clusters["Recovered Smell"][0])
    rec_m_n = len(clusters["Recovered Smell"][1])
    tbl_rec = [[rec_p_n, len(p_rec) - rec_p_n], [rec_m_n, len(m_rec) - rec_m_n]]
    _, p_chi_u, _, _ = chi2_contingency(tbl_rec, correction=False)
    _, p_chi_y, _, _ = chi2_contingency(tbl_rec, correction=True)
    _, p_fisher = fisher_exact(tbl_rec, alternative="two-sided")
    _, p_gtest, _, _ = chi2_contingency(tbl_rec, lambda_="log-likelihood", correction=False)

    # 3. Table S4 exhaustive 54-test verification of scipy 1.5.0 one-sided default
    t4 = docx_tables[3]
    col_map = {
        "Taste Change": "Taste_change_illness",
        "Chemesthesis Change": "Chemesthesis_change_illness",
        "Changes In Sweet": "Changes_in_basic_tastes_sweet",
        "Changes In Sour": "Changes_in_basic_tastes_sour",
        "Smell Change": "Smell_change_illness",
        "Phantosmia": "Changes_in_smell_i_can_smell_things_that_aren't_there_(for_example_i_smell_burning_when_nothing_is_on_fire)",
        "Days Since Onset": "Days_since_onset",
        "Parosmia": "Changes_in_smell_smells_smell_different_than_they_did_before_(the_quality_of_smell_has_changed)",
        "Changes In Savory": "Changes_in_basic_tastes_savory/umami",
        "Onset Day": "Onset_day",
        "Taste Recovery": "Taste_recovery_illness",
        "Changes In Bitter": "Changes_in_basic_tastes_bitter",
        "Changes In Salty": "Changes_in_basic_tastes_salty",
        "Fraction Women": "Gender",
        "Anosmia/Hyposmia": "Changes_in_smell_i_cannot_smell_at_all_/_smells_smell_less_strong_than_they_did_before",
        "Chemesthesis Recovery": "Chemesthesis_recovery_illness",
        "Smell Recovery": "Smell_recovery_illness",
        "Age": "Age",
    }
    t4_matches = 0
    t4_flips = []
    for row in t4[2:]:
        feat = row[0]
        col = col_map[feat]
        for ci, cname in enumerate(["Intact Smell", "Persistent Smell Loss", "Recovered Smell"]):
            rep_p = float(row[1 + ci * 3 + 2])
            rp, rm = clusters[cname]
            if feat == "Fraction Women":
                ap = np.array([1.0 if r[col] == "F" else 0.0 for r in rp], dtype=float)
                am = np.array([1.0 if r[col] == "F" else 0.0 for r in rm], dtype=float)
            else:
                ap = np.array([_fval(r[col]) for r in rp], dtype=float)
                ap = ap[~np.isnan(ap)]
                am = np.array([_fval(r[col]) for r in rm], dtype=float)
                am = am[~np.isnan(am)]
            _, pl = mannwhitneyu(ap, am, alternative="less")
            _, pg = mannwhitneyu(ap, am, alternative="greater")
            _, p2 = mannwhitneyu(ap, am, alternative="two-sided")
            p1 = float(min(pl, pg))
            if f"{p1:.2g}" == f"{rep_p:.2g}" or abs(p1 - rep_p) / max(rep_p, 1e-12) < 0.06:
                t4_matches += 1
            if (rep_p < 0.05) != (p2 < 0.05):
                _, tw = ttest_ind(ap, am, equal_var=False)
                t4_flips.append(
                    {
                        "feature": feat,
                        "cluster": cname,
                        "n_c19_pos": int(len(ap)),
                        "n_c19_neg": int(len(am)),
                        "c19_pos_mean": round(float(ap.mean()), 4),
                        "c19_pos_sd": round(float(ap.std(ddof=1)), 4),
                        "c19_neg_mean": round(float(am.mean()), 4),
                        "c19_neg_sd": round(float(am.std(ddof=1)), 4),
                        "printed_p": rep_p,
                        "recomputed_one_sided_p": round(p1, 6),
                        "recomputed_two_sided_p": round(float(p2), 6),
                        "welch_t_two_sided_p": round(float(tw), 6),
                    }
                )

    # 4. Sec 3.1 during_illness vs change_illness MWU mismatch check
    sec31_checks = {}
    c19p_all = [r for r in rows if r[id_col] in lab_ids]
    c19m_all = [r for r in rows if r[id_col] in non_ids]
    for mod in ["Smell", "Taste", "Chemesthesis"]:
        for suf in ["during_illness", "change_illness"]:
            col = f"{mod}_{suf}"
            ap = np.array([_fval(r[col]) for r in c19p_all], dtype=float)
            ap = ap[~np.isnan(ap)]
            am = np.array([_fval(r[col]) for r in c19m_all], dtype=float)
            am = am[~np.isnan(am)]
            _, pl = mannwhitneyu(ap, am, alternative="less")
            _, pg = mannwhitneyu(ap, am, alternative="greater")
            _, p2 = mannwhitneyu(ap, am, alternative="two-sided")
            sec31_checks[col] = {
                "c19_pos_mean": round(float(ap.mean()), 2),
                "c19_pos_sd": round(float(ap.std(ddof=1)), 2),
                "c19_neg_mean": round(float(am.mean()), 2),
                "c19_neg_sd": round(float(am.std(ddof=1)), 2),
                "p_one_sided": float(f"{min(pl, pg):.4e}"),
                "p_two_sided": float(f"{p2:.4e}"),
            }

    # 5. Table S1 clean proportion check
    s1_check = {}
    for col, label in [
        ("Changes_in_smell_i_cannot_smell_at_all_/_smells_smell_less_strong_than_they_did_before", "Anosmia/Hyposmia"),
        ("Symptoms_changes_in_smell", "Changes In Smell"),
        ("Symptoms_dry_cough", "Dry Cough"),
    ]:
        ap = np.array([_fval(r[col]) for r in c19p_all], dtype=float)
        am = np.array([_fval(r[col]) for r in c19m_all], dtype=float)
        s1_check[label] = {
            "c19_pos_prop": round(float(np.nanmean(ap)), 4),
            "c19_neg_prop": round(float(np.nanmean(am)), 4),
        }

    payload = {
        "dataset_sha256_verified": hashlib.sha256(dc_bytes).hexdigest(),
        "declared_methods_run": {
            "cohort": "Completion_day > 109 (Apr 19 to Jul 3, 2020; preregistered replication)",
            "n_lab_pos": decl_s3["smell"]["n_lab"],
            "n_clin_pos": decl_s3["smell"]["n_clin"],
            "n_total": decl_s3["smell"]["n_lab"] + decl_s3["smell"]["n_clin"],
            "smell_delta": decl_s3["smell"]["delta"],
            "smell_cohen_d": decl_s3["smell"]["cohen_d"],
            "smell_p_one_sided": decl_s3["smell"]["p_one_sided"],
            "smell_p_two_sided": decl_s3["smell"]["p_two_sided"],
            "smell_neglog10_p1": decl_s3["smell"]["neglog10_p1"],
            "taste_delta": decl_s3["taste"]["delta"],
            "blocked_nose_delta": decl_s3["blocked_nose"]["delta"],
            "chemesthesis_delta": decl_s3["chemesthesis"]["delta"],
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset_full_cohort",
            "cohort": "All dates (Apr 7 to Jul 3, 2020; unfiltered cohort matching published Table S3)",
            "n_lab_pos": cf_s3["smell"]["n_lab"],
            "n_clin_pos": cf_s3["smell"]["n_clin"],
            "n_total": cf_s3["smell"]["n_lab"] + cf_s3["smell"]["n_clin"],
            "smell_delta": cf_s3["smell"]["delta"],
            "smell_cohen_d": cf_s3["smell"]["cohen_d"],
            "smell_sigma_code": cf_s3["smell"]["sigma_code"],
            "smell_se_delta_code": cf_s3["smell"]["se_delta_code"],
            "smell_p_one_sided": cf_s3["smell"]["p_one_sided"],
            "smell_p_two_sided": cf_s3["smell"]["p_two_sided"],
            "smell_neglog10_p1": cf_s3["smell"]["neglog10_p1"],
            "taste_delta": cf_s3["taste"]["delta"],
            "blocked_nose_delta": cf_s3["blocked_nose"]["delta"],
            "chemesthesis_delta": cf_s3["chemesthesis"]["delta"],
            "published_table_s3": published_t3,
        },
        "secondary_verifications": {
            "fig4_recovered_smell": {
                "table_2x2": tbl_rec,
                "chi2_uncorrected_p": round(float(p_chi_u), 8),
                "chi2_yates_p": round(float(p_chi_y), 8),
                "fisher_exact_2sided_p": round(float(p_fisher), 8),
                "g_test_p": round(float(p_gtest), 8),
                "reported_p": 4.9e-10,
                "fold_inflation_yates": round(float(p_chi_y / 4.9e-10), 2),
            },
            "table_s4_one_sided_audit": {
                "matched_one_sided_count": t4_matches,
                "total_tests": 54,
                "flips_at_alpha_0_05": t4_flips,
            },
            "sec31_during_vs_change_p": sec31_checks,
            "table_s1_proportions": s1_check,
        },
    }
    print(json.dumps(payload, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    main()
