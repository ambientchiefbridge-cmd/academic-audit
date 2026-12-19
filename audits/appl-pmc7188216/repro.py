"""Deterministic audit of Offers FP and HIV services in S2 Table vs. Table 1 (PMC7188216)."""
import json
import math
import re
import struct
import zipfile
from pathlib import Path


def parse_emf_text_records(emf_bytes: bytes) -> list[tuple[int, int, str]]:
    records = []
    pos = 0
    n = len(emf_bytes)
    while pos + 8 <= n:
        rtype, rsize = struct.unpack_from("<II", emf_bytes, pos)
        if rsize < 8 or pos + rsize > n:
            break
        if rtype == 84 and rsize >= 76:  # EMR_EXTTEXTOUTW
            nchars, off_str = struct.unpack_from("<II", emf_bytes, pos + 44)
            bx, by = struct.unpack_from("<ii", emf_bytes, pos + 36)
            if nchars > 0 and off_str + 2 * nchars <= rsize:
                text = emf_bytes[pos + off_str : pos + off_str + 2 * nchars].decode("utf-16le", errors="replace").strip()
                if text:
                    records.append((by, bx, text))
        pos += rsize
    return sorted(records)


def main() -> None:
    s2_path = Path("blob_supp_s002.docx")
    with zipfile.ZipFile(s2_path) as zf:
        emf_bytes = zf.read("word/media/image1.emf")

    records = parse_emf_text_records(emf_bytes)
    # Group EMF text cells by y-row coordinate
    rows: dict[int, list[str]] = {}
    for by, _bx, text in records:
        rows.setdefault(by, []).append(text)

    fp_hiv_row = None
    for by in sorted(rows):
        joined = " | ".join(rows[by])
        if "Offers FP and HIV" in joined:
            fp_hiv_row = rows[by]
            break
    if not fp_hiv_row or len(fp_hiv_row) < 5:
        raise RuntimeError(f"Could not parse FP and HIV row from S2 EMF: {fp_hiv_row!r}")

    s2_pre = float(fp_hiv_row[1])
    s2_post = float(fp_hiv_row[2])
    s2_diff = float(fp_hiv_row[3])
    m = re.match(r"\[(-?\d+(?:\.\d+)?),\s*(-?\d+(?:\.\d+)?)\]", fp_hiv_row[4])
    if not m:
        raise RuntimeError(f"Unexpected CI format: {fp_hiv_row[4]!r}")
    ci_lo, ci_hi = float(m.group(1)), float(m.group(2))
    s2_p = float(fp_hiv_row[5]) if len(fp_hiv_row) >= 6 else None

    z_975 = 1.959963984540054
    obs_se2 = (ci_hi - ci_lo) / (2.0 * z_975)

    # Table 1 counts (pone.0231960.t001)
    n_total = 287
    hiv_yes = 236
    p_table1 = hiv_yes / n_total

    # Absolute mathematical SE ceiling for paired binary pre-post proportion difference
    # when marginal baseline p = 236/287 and N = 287: max P(Y_post != Y_pre) = 2 * (1 - p).
    se2_abs_ceiling = math.sqrt(2.0 * (1.0 - p_table1) / n_total)
    # Implied within-SDP correlation under N = 287, p = 236/287
    implied_rho_full = 1.0 - (n_total * obs_se2 * obs_se2) / (2.0 * p_table1 * (1.0 - p_table1))

    # Perfect-separation arithmetic counterfactual:
    # Hospital (43) + Health Center IV (54) + Health Center III (76) = 173 facilities
    n_dropped_upper_tiers = 43 + 54 + 76
    n_rem = n_total - n_dropped_upper_tiers
    yes_rem = hiv_yes - n_dropped_upper_tiers
    p_rem = yes_rem / n_rem
    implied_rho_rem = 1.0 - (n_rem * obs_se2 * obs_se2) / (2.0 * p_rem * (1.0 - p_rem))

    # Arm-level counterfactual under same 173-facility drop
    exp_rem_n = 145 - (23 + 24 + 40)
    exp_rem_yes = 119 - (23 + 24 + 40)
    unx_rem_n = 142 - (20 + 30 + 36)
    unx_rem_yes = 117 - (20 + 30 + 36)

    out = {
        "declared_methods_run": {
            "baseline_prob": round(p_table1, 6),
            "sample_n": n_total,
            "s2_pre_prob": s2_pre,
            "s2_post_prob": s2_post,
            "s2_diff": s2_diff,
            "s2_ci_low": ci_lo,
            "s2_ci_high": ci_hi,
            "s2_p": s2_p,
            "observed_s2_se": round(obs_se2, 6),
            "se2_abs_ceiling_full_n": round(se2_abs_ceiling, 6),
            "exceeds_abs_ceiling": obs_se2 > se2_abs_ceiling,
            "implied_rho_full_n": round(implied_rho_full, 4),
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset",
            "dropped_facilities_count": n_dropped_upper_tiers,
            "remaining_sample_n": n_rem,
            "remaining_yes_count": yes_rem,
            "baseline_prob": round(p_rem, 6),
            "exposed_remaining_prob": round(exp_rem_yes / exp_rem_n, 6),
            "unexposed_remaining_prob": round(unx_rem_yes / unx_rem_n, 6),
            "implied_rho_subset": round(implied_rho_rem, 4),
            "note": "Exact arithmetic counterfactual assuming 100% FP+HIV in Hospitals, HC IV, and HC III; raw PMA2020 microdata are registration-gated.",
        },
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
