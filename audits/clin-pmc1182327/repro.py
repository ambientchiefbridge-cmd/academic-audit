#!/usr/bin/env python3
"""Deterministic reproduction witness for PMC1182327 (Ioannidis 2005, PLoS Medicine)."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET


def ppv_no_bias(power: float, r_odds: float, alpha: float = 0.05) -> float:
    beta = 1.0 - power
    return ((1.0 - beta) * r_odds) / (r_odds - beta * r_odds + alpha)


def ppv_with_bias(power: float, r_odds: float, u_bias: float, alpha: float = 0.05) -> float:
    beta = 1.0 - power
    num = (1.0 - beta) * r_odds + u_bias * beta * r_odds
    den = r_odds + alpha - beta * r_odds + u_bias - u_bias * alpha + u_bias * beta * r_odds
    return num / den


def ppv_multiple_teams(power: float, r_odds: float, n_teams: int, alpha: float = 0.05) -> float:
    beta = 1.0 - power
    num = r_odds * (1.0 - (beta ** n_teams))
    den = r_odds + 1.0 - ((1.0 - alpha) ** n_teams) - r_odds * (beta ** n_teams)
    return num / den


def main() -> None:
    xml_path = Path("PMC1182327_fullText.xml")
    xml_bytes = xml_path.read_bytes()
    xml_sha256 = hashlib.sha256(xml_bytes).hexdigest()
    root = ET.fromstring(xml_bytes)
    full_text = " ".join(root.itertext())

    # 1. Verify all 9 rows of Table 4 (alpha = 0.05)
    table4_rows = [
        {"power": 0.80, "R": 1.0, "u": 0.10, "reported": 0.85, "decimals": 2},
        {"power": 0.95, "R": 2.0, "u": 0.30, "reported": 0.85, "decimals": 2},
        {"power": 0.80, "R": 1.0 / 3.0, "u": 0.40, "reported": 0.41, "decimals": 2},
        {"power": 0.20, "R": 1.0 / 5.0, "u": 0.20, "reported": 0.23, "decimals": 2},
        {"power": 0.20, "R": 1.0 / 5.0, "u": 0.80, "reported": 0.17, "decimals": 2},
        {"power": 0.80, "R": 1.0 / 10.0, "u": 0.30, "reported": 0.20, "decimals": 2},
        {"power": 0.20, "R": 1.0 / 10.0, "u": 0.30, "reported": 0.12, "decimals": 2},
        {"power": 0.20, "R": 1.0 / 1000.0, "u": 0.80, "reported": 0.0010, "decimals": 4},
        {"power": 0.20, "R": 1.0 / 1000.0, "u": 0.20, "reported": 0.0015, "decimals": 4},
    ]
    table4_results = []
    max_abs_diff = 0.0
    for row in table4_rows:
        calc = ppv_with_bias(row["power"], row["R"], row["u"], 0.05)
        diff = abs(calc - row["reported"])
        max_abs_diff = max(max_abs_diff, diff)
        table4_results.append({
            "power": row["power"],
            "R": round(row["R"], 6),
            "u": row["u"],
            "reported": row["reported"],
            "computed": round(calc, 6),
            "abs_diff": round(diff, 6),
            "within_rounding": round(calc, row["decimals"]) == round(row["reported"], row["decimals"]),
        })

    # 2. Verify Box 1 (R = 1e-4, power = 0.60, alpha = 0.05)
    r_box1 = 1e-4
    box1_single = ppv_no_bias(0.60, r_box1, 0.05)
    box1_bias = ppv_with_bias(0.60, r_box1, 0.10, 0.05)
    box1_n10_exact = ppv_multiple_teams(0.60, r_box1, 10, 0.05)
    box1_n10_omitted_exp = (r_box1 * 0.60) / (r_box1 + 1.0 - (0.95 ** 10) - r_box1 * (0.40 ** 10))

    # 3. Verify Figure 1 theoretical values at R = 0.4 and R = 1.0 (power = 0.80)
    fig1_power80 = {
        f"R={r_val}_u={u_val}": round(100.0 * ppv_with_bias(0.80, r_val, u_val, 0.05), 2)
        for r_val in (0.4, 1.0)
        for u_val in (0.00, 0.05, 0.20, 0.50, 0.80)
    }

    payload = {
        "xml_sha256": xml_sha256,
        "box1_text_present": "1.5" in full_text and "100,000" in full_text,
        "declared_methods_run": {
            "table4_max_abs_diff": round(max_abs_diff, 6),
            "table4_all_within_rounding": all(r["within_rounding"] for r in table4_results),
            "table4_rows": table4_results,
            "box1_single_ppv": round(box1_single, 8),
            "box1_bias_u010_ppv": round(box1_bias, 8),
            "box1_n10_exact_ppv": round(box1_n10_exact, 8),
            "box1_n10_reported_ppv": 0.00015,
            "box1_n10_omitted_exponent_ppv": round(box1_n10_omitted_exp, 8),
            "fig1_power80_theoretical_pct": fig1_power80,
        },
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
