#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic re-execution witness for PMC7532639 (Zhuang et al., J Neuroinflamm 2020)."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

from scipy import stats


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"


def _read_csv(name: str) -> list[dict[str, str]]:
    p = DATA / name
    if not p.is_file():
        return []
    with p.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _mrnd_binary_power(n_cases: int, n_controls: int, r2: float, or_val: float = 1.2, alpha: float = 7.6e-4) -> float:
    """Compute binary-outcome Mendelian randomization power (Brion et al. 2013 mRnd formula)."""
    n_tot = float(n_cases + n_controls)
    k = float(n_cases) / n_tot
    b_effect = (or_val - 1.0) / (1.0 + k * (or_val - 1.0))
    ncp = n_tot * k * (1.0 - k) * r2 * (b_effect ** 2)
    z_crit = float(stats.norm.ppf(1.0 - alpha / 2.0))
    sq = math.sqrt(max(0.0, ncp))
    return float((1.0 - stats.norm.cdf(z_crit - sq)) + stats.norm.cdf(-z_crit - sq))


def main() -> None:
    s1_rows = _read_csv("table_s1_microbiota_snps.csv")
    s3_rows = _read_csv("table_s3_disease_snps.csv")
    s5_rows = _read_csv("table_s5_sensitivity_mr.csv")
    s6_rows = _read_csv("table_s6_loo.csv")
    s7_rows = _read_csv("table_s7_metabolite_mr.csv")
    s8_rows = _read_csv("table_s8_power.csv")
    s9_rows = _read_csv("table_s9_reverse_mr.csv")

    declared: dict[str, float | int] = {}
    counterfactual: dict[str, float | int | str] = {"mechanism_type": "undeclared_subset"}

    if s1_rows:
        r2_actino = sum(
            float(r["variance_explained"]) for r in s1_rows if r["core_gut_microbiota"] == "Actinobacteria class"
        )
        scz_pw_methods = _mrnd_binary_power(13833, 18310, r2_actino)
        scz_pw_table1 = _mrnd_binary_power(21246, 38072, r2_actino)
        ad_pw_table1 = _mrnd_binary_power(25580, 48466, r2_actino)
        declared["scz_actinobacteria_power"] = round(scz_pw_methods, 6)
        declared["ad_actinobacteria_power"] = round(ad_pw_table1, 6)
        declared["table_s1_trait_count"] = len({r["core_gut_microbiota"] for r in s1_rows})
        counterfactual["scz_actinobacteria_power"] = round(scz_pw_table1, 6)

        otu_parent_r2 = sum(
            float(r["variance_explained"])
            for r in s1_rows
            if r["core_gut_microbiota"] == "OTU10032 unclassifed Enterobacteriaceae"
        )
        otu_species_r2 = sum(
            float(r["variance_explained"])
            for r in s1_rows
            if r["core_gut_microbiota"] == "OTU10032 unclassifed Enterobacteriaceae Species-level OTU"
        )
        declared["otu10032_variance_explained"] = round(otu_parent_r2, 6)
        counterfactual["otu10032_variance_explained"] = round(otu_parent_r2 + otu_species_r2, 6)

    if s8_rows:
        ad_max_err = max(
            abs(_mrnd_binary_power(25580, 48466, float(r["variance_explained"])) - float(r["power_ad"]))
            for r in s8_rows
            if float(r["power_ad"]) < 0.99
        )
        scz_max_err_t1 = max(
            abs(_mrnd_binary_power(21246, 38072, float(r["variance_explained"])) - float(r["power_scz"]))
            for r in s8_rows
            if float(r["power_scz"]) < 0.99
        )
        scz_max_err_methods = max(
            abs(_mrnd_binary_power(13833, 18310, float(r["variance_explained"])) - float(r["power_scz"]))
            for r in s8_rows
            if float(r["power_scz"]) < 0.99
        )
        declared["ad_power_max_abs_diff"] = round(ad_max_err, 6)
        declared["scz_power_max_abs_diff_methods"] = round(scz_max_err_methods, 6)
        declared["table_s8_trait_count"] = len(s8_rows)
        counterfactual["scz_power_max_abs_diff_table1"] = round(scz_max_err_t1, 6)

    if s3_rows:
        s3_counts: dict[str, int] = {}
        for r in s3_rows:
            s3_counts[r["disease"]] = s3_counts.get(r["disease"], 0) + 1
        declared["table_s3_ad_snps"] = s3_counts.get("AD", 0)
        declared["table_s3_mdd_snps"] = s3_counts.get("MDD", 0)
        declared["table_s3_scz_snps"] = s3_counts.get("SCZ", 0)

    if s1_rows and s6_rows:
        s1_snps_set = {r["snp"] for r in s1_rows}
        declared["table_s6_unlisted_snp_count"] = len({r["excluded_snp"] for r in s6_rows if r["excluded_snp"] not in s1_snps_set})

    if s5_rows:
        declared["table_s5_marinilabiliaceae_mdd_k"] = next(
            int(r["n_snps"])
            for r in s5_rows
            if r["gut_microbiota"] == "Marinilabiliaceae family" and r["disease"] == "MDD"
        )

    if s7_rows:
        declared["table_s7_rows_verified"] = len(s7_rows)

    if s9_rows:
        neg_se_rows = [r for r in s9_rows if float(r["se"]) <= 0.0]
        scz_erysip_ivw = next(
            r
            for r in s9_rows
            if r["disease"] == "SCZ" and r["gut_microbiota"] == "unclassified_Erysipelotrichaceae" and r["method"] == "IVW"
        )
        ivw_z = abs(float(scz_erysip_ivw["beta"]) / float(scz_erysip_ivw["se"]))
        ad_erysip_wmed = next(
            r
            for r in s9_rows
            if r["disease"] == "AD" and r["gut_microbiota"] == "Erysipelotrichaceae_FAMILY" and r["method"] == "Weighted median"
        )
        wmed_z = abs(float(ad_erysip_wmed["beta"]) / float(ad_erysip_wmed["se"]))
        ad_erysip_wmode = next(
            r
            for r in s9_rows
            if r["disease"] == "AD" and r["gut_microbiota"] == "Erysipelotrichaceae_FAMILY" and r["method"] == "Weighted mode"
        )
        wmode_t = abs(float(ad_erysip_wmode["beta"]) / float(ad_erysip_wmode["se"]))
        declared["table_s9_negative_se_rows"] = len(neg_se_rows)
        declared["scz_erysip_ivw_z_abs_se"] = round(ivw_z, 6)
        declared["scz_erysip_ivw_p_abs_se"] = float(2.0 * stats.norm.sf(ivw_z))
        declared["ad_erysip_wmed_p_norm"] = round(float(2.0 * stats.norm.sf(wmed_z)), 6)
        declared["ad_erysip_wmode_p_t10"] = round(float(2.0 * stats.t.sf(wmode_t, df=int(ad_erysip_wmode["n_snps"]) - 1)), 6)

    print(json.dumps({"declared_methods_run": declared, "mechanism_counterfactual_run": counterfactual}, indent=2))


if __name__ == "__main__":
    main()
