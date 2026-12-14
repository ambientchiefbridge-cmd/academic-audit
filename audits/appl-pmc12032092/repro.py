import csv
import json
from pathlib import Path


def main() -> None:
    csv_path = Path("cumulative_historical.csv")
    if not csv_path.is_file():
        csv_path = Path("data") / "cumulative_historical.csv"
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    by_iso = {row["ISO3"].strip(): float(row["value"]) / 1e9 for row in rows}
    eri_gt = by_iso["ERI"]
    usa_gt = by_iso["USA"]
    chn_gt = by_iso["CHN"]
    out = {
        "declared_methods_run": {
            "eri_cum_gtco2": round(eri_gt, 6),
            "usa_cum_gtco2": round(usa_gt, 6),
            "chn_cum_gtco2": round(chn_gt, 6),
            "n_rows": len(rows),
        },
        "mechanism_counterfactual_run": {
            "eri_cum_gtco2": round(eri_gt, 6),
            "mechanism_type": "clean_reproduction",
        },
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
