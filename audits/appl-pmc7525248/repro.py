"""Table 2 control and sample diagnostics. Uses only Python's standard library.

Run from the desk cache or pass --inputs DIR with the three author CSVs.
The optional, much larger paired rerun lives in paired.py.
"""

import argparse
import csv
import hashlib
import json
import math
import statistics
from bisect import bisect_left
from collections import defaultdict
from itertools import accumulate
from pathlib import Path

FILES = {
    "blob_saved.csv": (
        "bootstrap_output.csv",
        "514c3039d34f5fb458ba61d2bd429e25146a226a9a7780ef9fcbd37f2fb45771",
    ),
    "blob_wages.csv": (
        "wages_with_replacement_rates.csv",
        "5fafa952d1fae6cb8862e33b4ee7cd0e29873c9a665c186c8f8b97d0a6bacbce",
    ),
    "blob_filtered.csv": (
        "wages_logit_weights_filtered.csv",
        "2f2c0eadadb85cfc57812ad03be5320493255b6dd357dcecf35a05dd752b1021",
    ),
}
METRICS = ("p25", "median", "p75", "share_over_1")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rows(folder, key):
    name, digest = FILES[key]
    file = folder / key if (folder / key).is_file() else folder / name
    require(hashlib.sha256(file.read_bytes()).hexdigest() == digest, f"Version mismatch in {name}")
    with file.open(newline="", encoding="utf-8") as handle:
        yield from csv.DictReader(handle)


def points(folder):
    filtered = rows(folder, "blob_filtered.csv")
    sample = []
    ids = set()
    for r in rows(folder, "blob_wages.csv"):
        key = tuple(r[k] for k in ("year", "serial", "pernum"))
        require(key[0] == "2019" and key not in ids, "Unexpected ASEC key")
        ids.add(key)
        b = float(r["benefits_amount"])
        earnings = float(r["weekly_earnings"])
        require(
            math.isclose(earnings, float(r["wage"]) / float(r["weeks_worked"]), rel_tol=1e-12),
            "Weekly earnings mismatch",
        )
        if b == 0:
            continue
        require(b > 0, "Invalid benefit")
        f = next(filtered)
        require(key == tuple(f[k] for k in ("year", "serial", "pernum")), "Wrong filtered row")
        weight = float(f["weight"])
        require(
            weight > 0
            and math.isclose(
                weight, float(r["weight"]) * float(f[".fitted"]), rel_tol=1e-11, abs_tol=1e-14
            ),
            "Weight mismatch",
        )
        ratio = (b + 600.0) / earnings
        require(
            ratio == float(r["replacement_rate_FPUC"]) == float(f["replacement_rate_FPUC"]),
            "PUA and regular rates differ on a retained row",
        )
        sample.append((ratio, weight))
    require(
        next(filtered, None) is None and (len(ids), len(sample)) == (66960, 64901),
        "Sample size mismatch",
    )
    # Hmisc frequency weights. Interpolate the two adjacent integer ranks.
    x, w = zip(*sorted(sample))
    mass = list(accumulate(w))
    values = []
    for p in (0.25, 0.5, 0.75):
        h = 1 + (mass[-1] - 1) * p
        i = math.floor(h)
        lo, hi = (x[bisect_left(mass, rank)] for rank in (i, i + 1))
        values.append(100 * (lo + (h - i) * (hi - lo)))
    values.append(100 * math.fsum(wt for rate, wt in sample if rate > 1) / math.fsum(w))
    require([round(v) for v in values] == [103, 145, 195, 76], "Main point estimates")
    return {
        "total": len(ids),
        "kept": len(sample),
        "excluded": len(ids) - len(sample),
        "identical_retained_rates": len(sample),
        "main_pct": dict(zip(METRICS, values)),
        "median_pct": values[1],
    }


def archived(folder):
    groups = defaultdict(list)
    for r in rows(folder, "blob_saved.csv"):
        if r["state"] == r["occupation"] == "NA" and r["type"] in ("main", "PUA_recipiency"):
            groups[r["type"], r["quantile"]].append((r["var"], r["mean"]))
    errors, pairs = {}, {}
    for key, q in zip(METRICS, ("0.25", "0.5", "0.75", "NA")):
        main, pua = groups["main", q], groups["PUA_recipiency", q]
        # No draw IDs. Compare strings in file order within each statistic.
        require(len(main) == len(pua) == 300 and main == pua, f"Archived pairs differ for {q}")
        pairs[key] = len(pua)
        within = statistics.mean(float(v) for v, m in pua)
        between = statistics.variance(float(m) for v, m in pua)
        errors[key] = 100 * math.sqrt(within + between)
    require([round(v, 1) for v in errors.values()] == [1.7, 1.6, 3.1, 0.7], "Archived row")
    return {
        "equal_pairs_by_statistic": pairs,
        "equal_pairs": sum(pairs.values()),
        "archived_se_pp": errors,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=Path.cwd())
    data = parser.parse_args().inputs
    print(json.dumps({"declared_methods_run": {**points(data), **archived(data)}}, allow_nan=False))
