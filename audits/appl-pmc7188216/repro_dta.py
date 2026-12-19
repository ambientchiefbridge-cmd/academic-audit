"""Deterministic verification of Figshare exposure dataset UGR56-SQ_for_public_use.dta."""
import json
import struct
from collections import Counter, defaultdict
from pathlib import Path


def get_section(raw: bytes, tag: str) -> bytes:
    start_tag = f"<{tag}>".encode("ascii")
    end_tag = f"</{tag}>".encode("ascii")
    a = raw.find(start_tag)
    b = raw.find(end_tag)
    if a == -1 or b == -1:
        raise RuntimeError(f"Missing Stata 118 section <{tag}>")
    return raw[a + len(start_tag) : b]


def main() -> None:
    raw = Path("blob_figshare_exposure_dta.bin").read_bytes()
    k = struct.unpack_from("<H", get_section(raw, "K"), 0)[0]
    n = struct.unpack_from("<Q", get_section(raw, "N"), 0)[0]
    vtypes = list(struct.unpack(f"<{k}H", get_section(raw, "variable_types")))
    if k != 2 or n != 574 or vtypes != [65529, 65527]:
        raise RuntimeError(f"Unexpected DTA schema: k={k}, n={n}, vtypes={vtypes}")

    data = get_section(raw, "data")
    if len(data) != n * 6:
        raise RuntimeError(f"Unexpected data byte length: {len(data)}")

    ea_exp: dict[int, Counter[int]] = defaultdict(Counter)
    exposed_rows = 0
    unexposed_rows = 0
    for i in range(n):
        ea_id = struct.unpack_from("<h", data, i * 6)[0]
        exp_val = int(round(struct.unpack_from("<f", data, i * 6 + 2)[0]))
        ea_exp[ea_id][exp_val] += 1
        if exp_val == 1:
            exposed_rows += 1
        elif exp_val == 0:
            unexposed_rows += 1

    mixed_eas = sum(1 for c in ea_exp.values() if len(c) > 1)
    odd_eas = sum(1 for c in ea_exp.values() if sum(c.values()) % 2 != 0)
    out = {
        "declared_methods_run": {
            "total_rows": n,
            "total_sdps": n // 2,
            "exposed_rows": exposed_rows,
            "exposed_sdps": exposed_rows // 2,
            "unexposed_rows": unexposed_rows,
            "unexposed_sdps": unexposed_rows // 2,
            "unique_eas": len(ea_exp),
            "mixed_exposure_eas": mixed_eas,
            "odd_row_count_eas": odd_eas,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
