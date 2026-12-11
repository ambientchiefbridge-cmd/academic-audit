#!/usr/bin/env python3
"""Deterministic reproduction script for clin-pmc13497253 (Grummon et al. 2026)."""
from __future__ import annotations

import json
import math
from pathlib import Path
import struct


def read_stata_dta(path: Path) -> tuple[int, dict[str, list]]:
    raw = path.read_bytes()

    def get_tag(tag: str) -> bytes:
        open_t = f"<{tag}>".encode("ascii")
        close_t = f"</{tag}>".encode("ascii")
        i = raw.index(open_t) + len(open_t)
        j = raw.index(close_t, i)
        return raw[i:j]

    hdr = get_tag("header")
    bo_open = b"<byteorder>"
    bo_close = b"</byteorder>"
    bo = hdr[hdr.index(bo_open) + len(bo_open) : hdr.index(bo_close)]
    endian = "<" if bo == b"LSF" else ">"

    k_raw = hdr[hdr.index(b"<K>") + 3 : hdr.index(b"</K>")]
    n_raw = hdr[hdr.index(b"<N>") + 3 : hdr.index(b"</N>")]
    k_vars = struct.unpack(endian + ("H" if len(k_raw) == 2 else "I"), k_raw)[0]
    n_rows = struct.unpack(endian + ("I" if len(n_raw) == 4 else "Q"), n_raw)[0]

    vtypes = struct.unpack(endian + f"{k_vars}H", get_tag("variable_types"))
    vn_raw = get_tag("varnames")
    vn_size = len(vn_raw) // k_vars
    vnames = [
        vn_raw[i * vn_size : (i + 1) * vn_size].split(b"\x00", 1)[0].decode("utf-8", "replace")
        for i in range(k_vars)
    ]

    data_raw = get_tag("data")
    fmt_parts: list[str] = []
    str_cols: set[int] = set()
    for idx, t in enumerate(vtypes):
        if t == 65530:
            fmt_parts.append("b")
        elif t == 65529:
            fmt_parts.append("h")
        elif t == 65528:
            fmt_parts.append("i")
        elif t == 65527:
            fmt_parts.append("f")
        elif t == 65526:
            fmt_parts.append("d")
        elif 1 <= t <= 2045:
            fmt_parts.append(f"{t}s")
            str_cols.add(idx)
        elif t == 32768:
            fmt_parts.append("Q")
            str_cols.add(idx)
        else:
            raise ValueError(f"Unsupported Stata type {t} for {vnames[idx]}")

    row_fmt = endian + "".join(fmt_parts)
    row_size = struct.calcsize(row_fmt)
    if len(data_raw) != n_rows * row_size:
        raise ValueError(f"Unexpected data byte size {len(data_raw)} != {n_rows * row_size}")

    cols: dict[str, list] = {name: [] for name in vnames}
    for r in range(n_rows):
        vals = struct.unpack_from(row_fmt, data_raw, r * row_size)
        for idx, (name, t, val) in enumerate(zip(vnames, vtypes, vals)):
            if t == 65530 and val > 100:
                val = None
            elif t == 65529 and val > 32740:
                val = None
            elif t == 65528 and val > 2147483620:
                val = None
            elif t in (65527, 65526) and (
                math.isnan(val)
                or val >= 8.988465674311579e307
                or (t == 65527 and val >= 1.7014117331926443e38)
            ):
                val = None
            elif idx in str_cols and isinstance(val, bytes):
                val = val.split(b"\x00", 1)[0].decode("utf-8", "replace")
            cols[name].append(val)
    return n_rows, cols


def mean_sd(values: list[float]) -> tuple[int, float, float, float]:
    n = len(values)
    total = sum(values)
    mu = total / n
    var = sum((x - mu) ** 2 for x in values) / (n - 1)
    return n, total, mu, math.sqrt(var)


def main() -> None:
    data_path = Path("data/dataset_A_nutri_and_carbon.dta")
    if not data_path.is_file():
        data_path = Path("dataset_A_nutri_and_carbon.dta")
    n_rows, cols = read_stata_dta(data_path)

    arms = {3: "climate", 2: "health", 4: "combined"}
    declared: dict[str, float | int] = {"n_total_rows": n_rows}
    counterfactual: dict[str, float | int | str] = {"mechanism_type": "undeclared_subset"}

    for code, label in arms.items():
        v23_vals = [
            float(cols["ttl_swapoffer"][i])
            for i in range(n_rows)
            if cols["treatment_svy"][i] == code
            and cols["visit_store"][i] in (2, 3)
            and cols["ttl_swapoffer"][i] is not None
        ]
        n23, sum23, mu23, sd23 = mean_sd(v23_vals)
        declared[f"{label}_swaps_offered_n"] = n23
        declared[f"{label}_swaps_offered_sum"] = int(round(sum23))
        declared[f"{label}_swaps_offered_mean"] = round(mu23, 6)
        declared[f"{label}_swaps_offered_sd"] = round(sd23, 6)

        v123_vals = [
            float(cols["ttl_swapoffer"][i])
            for i in range(n_rows)
            if cols["treatment_svy"][i] == code
            and cols["visit_store"][i] in (1, 2, 3)
            and cols["ttl_swapoffer"][i] is not None
        ]
        n123, sum123, mu123, sd123 = mean_sd(v123_vals)
        counterfactual[f"{label}_swaps_offered_n"] = n123
        counterfactual[f"{label}_swaps_offered_sum"] = int(round(sum123))
        counterfactual[f"{label}_swaps_offered_mean"] = round(mu123, 6)
        counterfactual[f"{label}_swaps_offered_sd"] = round(sd123, 6)

    baseline_ofcom = [
        float(cols["npm_avg"][i])
        for i in range(n_rows)
        if cols["visit_store"][i] == 1 and cols["npm_avg"][i] is not None
    ]
    baseline_carbon = [
        float(cols["carbonfootprint_avg"][i])
        for i in range(n_rows)
        if cols["visit_store"][i] == 1 and cols["carbonfootprint_avg"][i] is not None
    ]
    _, _, bo_mu, bo_sd = mean_sd(baseline_ofcom)
    _, _, bc_mu, bc_sd = mean_sd(baseline_carbon)
    declared["baseline_ofcom_mean"] = round(bo_mu, 6)
    declared["baseline_ofcom_sd"] = round(bo_sd, 6)
    declared["baseline_carbon_mean"] = round(bc_mu, 6)
    declared["baseline_carbon_sd"] = round(bc_sd, 6)

    print(
        json.dumps(
            {
                "declared_methods_run": declared,
                "mechanism_counterfactual_run": counterfactual,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
