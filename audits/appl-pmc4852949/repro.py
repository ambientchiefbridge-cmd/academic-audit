"""Deterministic re-execution of S2, S3, and S4 supplementary datasets for appl-pmc4852949."""
import json
import math
import statistics
from collections import Counter
from pathlib import Path


def load_plos_tsv(filename):
    raw = Path(filename).read_text(encoding="cp1252").splitlines()
    di = next(i for i, ln in enumerate(raw) if ln.strip().startswith("Data"))
    hdr = [h.strip() for h in raw[di + 1].split("\t")]
    rows = []
    for ln in raw[di + 2:]:
        if not ln.strip():
            continue
        vals = [v.strip() for v in ln.split("\t")]
        while len(vals) < len(hdr):
            vals.append("")
        rows.append(dict(zip(hdr, vals)))
    return rows


def dl_meta_reduction_pct(sub):
    yi, vi = [], []
    for r in sub:
        hi = float(r["Hs.i"])
        ei = float(r["Hs.iErr"])
        ht = float(r["Hs.t"])
        et = float(r["Hs.tErr"])
        n = float(r["n"])
        yi.append(math.log(ht / hi))
        vi.append((et * et) / (n * ht * ht) + (ei * ei) / (n * hi * hi))
    wi = [1.0 / v for v in vi]
    sw = sum(wi)
    mu_fe = sum(w * y for w, y in zip(wi, yi)) / sw
    q_stat = sum(w * (y - mu_fe) ** 2 for w, y in zip(wi, yi))
    df = len(yi) - 1
    c_val = sw - sum(w * w for w in wi) / sw
    tau2 = max(0.0, (q_stat - df) / c_val)
    w_re = [1.0 / (v + tau2) for v in vi]
    sw_re = sum(w_re)
    mu_re = sum(w * y for w, y in zip(w_re, yi)) / sw_re
    se_re = math.sqrt(1.0 / sw_re)
    return {
        "k": len(yi),
        "pct": round((1.0 - math.exp(mu_re)) * 100.0, 4),
        "ci_low": round((1.0 - math.exp(mu_re + 1.96 * se_re)) * 100.0, 4),
        "ci_high": round((1.0 - math.exp(mu_re - 1.96 * se_re)) * 100.0, 4),
    }


def hab_cost_stats(rows, hab):
    vals = []
    for r in rows:
        if r["Habitat"] != hab or r["Cost.Unit"] == "NA" or not r["Reported.Cost.V1"] or r["Reported.Cost.V1"] == "NA":
            continue
        v1 = float(r["Reported.Cost.V1"])
        v2 = float(r["Reported.Cost.V2"]) if r["Reported.Cost.V2"] not in ("", "NA", "0") else 0.0
        vm = (v1 + v2) / 2.0 if v2 > 0 else v1
        usd = vm * float(r["CPI.2014"]) * float(r["USD.2014"])
        cu = r["Cost.Unit"]
        area = float(r["Area"]) if r["Area"] not in ("", "NA") else 1.0
        width = float(r["Width"]) if r["Width"] not in ("", "NA") else 1.0
        if cu == "SqM":
            vals.append(usd)
        elif cu == "Ha":
            vals.append(usd / 10000.0)
        elif cu == "Total":
            vals.append(usd / area)
        elif cu == "M":
            vals.append(usd / width)
        elif cu == "KM":
            vals.append(usd / (1000.0 * width))
    return {
        "n_costed": len(vals),
        "median": round(statistics.median(vals), 4),
        "min": round(min(vals), 4),
        "max": round(max(vals), 4),
    }


def main():
    s3 = load_plos_tsv("blob_s009_s3_table.txt")
    s2 = load_plos_tsv("blob_s010_s2_table.txt")
    s4 = load_plos_tsv("blob_s011_s4_table.txt")

    cr_m = dl_meta_reduction_pct([r for r in s2 if r["Habitat"] in ("CRC", "CRF", "CRW")])
    sm_m = dl_meta_reduction_pct([r for r in s2 if r["Habitat"] == "SM"])
    mg_m = dl_meta_reduction_pct([r for r in s2 if r["Habitat"] == "MG"])
    sg_m = dl_meta_reduction_pct([r for r in s2 if r["Habitat"] == "SG"])

    inverted_r_ids = []
    for r in s2:
        hi, ht, rep_r = float(r["Hs.i"]), float(r["Hs.t"]), float(r["R"])
        if abs(rep_r - (1.0 - ht / hi)) > 0.05 and abs(rep_r - (ht / hi)) < 0.005:
            inverted_r_ids.append(int(r["ID"]))

    def hab_counts(hab):
        sub = [r for r in s3 if r["Habitat"] == hab]
        n = len(sub)
        return {
            "n": n,
            "cp_pct": round(100.0 * sum(1 for r in sub if r["Objective"] in ("E", "F")) / n, 4),
            "high_exp_pct": round(100.0 * sum(1 for r in sub if r["Exposure"] == "H") / n, 4),
            "er_pct": round(100.0 * sum(1 for r in sub if r["Reported.Benefit.Type"] == "ER") / n, 4),
            "fl_pct": round(100.0 * sum(1 for r in sub if r["Reported.Benefit.Type"] == "FL") / n, 4),
            "str_pct": round(100.0 * sum(1 for r in sub if r["Reported.Benefit.Type"] == "STR") / n, 4),
            "bc_pct": round(100.0 * sum(1 for r in sub if r["BC.Ratio.Reported"] == "Yes") / n, 4),
        }

    cr_c, or_c, sm_c, mg_c = hab_counts("CR"), hab_counts("OR"), hab_counts("SM"), hab_counts("MG")
    cr_cost = hab_cost_stats(s3, "CR")
    or_cost = hab_cost_stats(s3, "OR")
    sm_cost = hab_cost_stats(s3, "SM")
    mg_cost = hab_cost_stats(s3, "MG")

    s3_by_id = {r["ID"]: r for r in s3}
    s4_ratios = {}
    for row in s4:
        p = s3_by_id[row["Proj_ID"]]
        usd = float(p["Reported.Cost.V1"]) * float(p["CPI.2014"]) * float(p["USD.2014"])
        c_aw = usd / float(p["Area"]) * float(p["Width"])
        c_len = usd / float(p["Length"])
        key = f"P{row['Proj_ID']}-E{row['Exp_ID']}"
        s4_ratios[key] = {
            "reported_per_m": round(float(row["Proj_cost_per_m"]), 2),
            "formula_aw_per_m": round(c_aw, 2),
            "formula_len_per_m": round(c_len, 2),
            "ratio_rep_over_len": round(float(row["Proj_cost_per_m"]) / c_len, 4),
        }

    out = {
        "declared_methods_run": {
            "coral_reef_wave_reduction_pct": cr_m["pct"],
            "salt_marsh_wave_reduction_pct": sm_m["pct"],
            "mangrove_wave_reduction_pct": mg_m["pct"],
            "seagrass_kelp_wave_reduction_pct": sg_m["pct"],
            "sm_fl_benefit_pct": sm_c["fl_pct"],
            "sm_er_benefit_pct": sm_c["er_pct"],
            "sm_cp_objective_pct": sm_c["cp_pct"],
            "sm_high_exposure_pct": sm_c["high_exp_pct"],
            "mg_cp_objective_pct": mg_c["cp_pct"],
            "mg_high_exposure_pct": mg_c["high_exp_pct"],
            "mg_bc_ratio_pct": mg_c["bc_pct"],
            "cr_high_exposure_pct": cr_c["high_exp_pct"],
            "or_cp_objective_pct": or_c["cp_pct"],
            "sm_median_cost_usd_m2": sm_cost["median"],
            "cr_median_cost_usd_m2": cr_cost["median"],
            "mg_median_cost_usd_m2": mg_cost["median"],
            "or_median_cost_usd_m2": or_cost["median"],
            "s2_inverted_r_count": len(inverted_r_ids),
            "p50_omreg_ratio_aw_over_len": s4_ratios["P50-E51"]["ratio_rep_over_len"],
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset",
            "description": "Substituting the 17 Salt-Marsh rows (Habitat == SM) in place of the 12 Mangrove rows (Habitat == MG) reproduces Table 1's printed Mangroves coastal protection objective (76.47% vs 76%) and high exposure share (35.29% vs 35%).",
            "mg_cp_objective_pct": sm_c["cp_pct"],
            "mg_high_exposure_pct": sm_c["high_exp_pct"],
        },
        "diagnostics": {
            "wave_meta": {"CR": cr_m, "SM": sm_m, "MG": mg_m, "SG": sg_m},
            "inverted_r_ids": sorted(inverted_r_ids),
            "s3_counts": {"CR": cr_c, "OR": or_c, "SM": sm_c, "MG": mg_c},
            "s3_cost_stats": {"CR": cr_cost, "OR": or_cost, "SM": sm_cost, "MG": mg_cost},
            "s3_cost_units": dict(Counter(r["Cost.Unit"] for r in s3)),
            "s4_cost_per_m": s4_ratios,
        },
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
