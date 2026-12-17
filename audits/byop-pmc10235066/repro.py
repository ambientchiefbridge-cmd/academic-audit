import csv
import json
from pathlib import Path


def _to_float(val: str | None) -> float | None:
    if val is None:
        return None
    s = val.strip()
    if not s or s.upper() == "NA":
        return None
    return float(s)


def main() -> None:
    csv_path = Path("all_PAs_forest_loss_VS_agbd_diff_2022APR07.csv")
    if not csv_path.is_file():
        csv_path = Path("data") / "all_PAs_forest_loss_VS_agbd_diff_2022APR07.csv"

    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    n_total = len(rows)
    valid = []
    for r in rows:
        ad = _to_float(r.get("absolute_diff_AGBD"))
        loss_pa = _to_float(r.get("mean_area_loss_pa"))
        loss_ctrl = _to_float(r.get("mean_area_loss_ctrl"))
        if ad is None or loss_pa is None or loss_ctrl is None:
            continue
        loss_diff = 100.0 * (loss_ctrl - loss_pa)
        valid.append((ad, loss_diff, loss_pa, loss_ctrl))

    n_valid = len(valid)
    n_na = n_total - n_valid

    # Literal Methods over non-NA matched PAs (n = 24,560):
    # Higher forest loss in counterfactuals => loss_diff > 0
    # Same or higher forest loss in PAs => loss_diff <= 0
    q2_literal = sum(1 for ad, ld, _, _ in valid if ld > 0.0 and ad > 5.0)
    q1_literal = sum(1 for ad, ld, _, _ in valid if ld <= 0.0 and ad > 5.0)
    n_zero_eq_gt5 = sum(1 for ad, ld, _, _ in valid if ld == 0.0 and ad > 5.0)
    no_add_5 = sum(1 for ad, _, _, _ in valid if abs(ad) < 5.0)
    q3_lt0 = sum(1 for ad, ld, _, _ in valid if ld < 0.0 and ad < -5.0)
    q4_ge0 = sum(1 for ad, ld, _, _ in valid if ld >= 0.0 and ad < -5.0)

    # Literal PA_Attribution.R over all rows (n = 28,506) with < -5.0 and > 5.0 thresholds:
    r_q1 = sum(1 for ad, ld, _, _ in valid if ld < 0.0 and ad > 5.0)
    r_q2 = sum(1 for ad, ld, _, _ in valid if ld > 0.0 and ad > 5.0)
    r_q3 = sum(1 for ad, ld, _, _ in valid if ld < -5.0 and ad < -5.0)
    r_q4 = sum(1 for ad, ld, _, _ in valid if ld > 5.0 and ad < -5.0)

    # Counterfactual: classify zero-loss-difference PAs (ld == 0) into Q2 (ld >= 0)
    # and apply 2.5 Mg/ha AGCD threshold (ad * 0.49 > 2.5):
    agcd_thresh = 2.5 / 0.49
    cf_q2 = sum(1 for ad, ld, _, _ in valid if ld >= 0.0 and ad > agcd_thresh)
    cf_q1 = sum(1 for ad, ld, _, _ in valid if ld < 0.0 and ad > agcd_thresh)

    out = {
        "declared_methods_run": {
            "q2_avoided_loss_pct": round(100.0 * q2_literal / n_valid, 4),
            "q1_enhanced_stocks_pct": round(100.0 * q1_literal / n_valid, 4),
            "no_additionality_pct": round(100.0 * no_add_5 / n_valid, 4),
            "q3_encroachment_pct": round(100.0 * q3_lt0 / n_valid, 4),
            "q4_degradation_pct": round(100.0 * q4_ge0 / n_valid, 4),
            "n_total_csv_rows": n_total,
            "n_valid_non_na": n_valid,
            "n_na_excluded": n_na,
            "n_zero_loss_diff_gt5": n_zero_eq_gt5,
            "pa_attribution_r_n28506_pct": {
                "q1": round(100.0 * r_q1 / n_total, 2),
                "q2": round(100.0 * r_q2 / n_total, 2),
                "no_add": round(100.0 * no_add_5 / n_total, 2),
                "q3": round(100.0 * r_q3 / n_total, 2),
                "q4": round(100.0 * r_q4 / n_total, 2),
            },
        },
        "mechanism_counterfactual_run": {
            "q2_avoided_loss_pct": round(100.0 * cf_q2 / n_valid, 4),
            "q1_enhanced_stocks_pct": round(100.0 * cf_q1 / n_valid, 4),
            "mechanism_type": "undeclared_subset",
        },
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
