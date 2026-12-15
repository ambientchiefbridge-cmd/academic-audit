"""Bounded comparisons of explicitly matched claims and identified observations."""
from __future__ import annotations
import csv
import io
import math
from collections import Counter
from scipy.stats import norm


def compare(mode, inputs, sources=None):
    d = inputs
    errors, results = [], {}
    def test(key, actual, reported, tol=0):
        if tol < 0 or not math.isfinite(tol):
            raise ValueError("Invalid tolerance")
        results[key] = actual
        if isinstance(actual, float):
            if not all(math.isfinite(v) for v in (actual, reported)):
                raise ValueError("Non-finite comparison")
            differs = abs(actual-reported) > tol + 1e-12
        else:
            differs = actual != reported
        if differs:
            errors.append(key)

    if mode == "matched":
        # Context must agree before comparing values across sections or versions.
        left, right = d["left"], d["right"]
        for key in ("endpoint", "arm", "time", "population", "adjustment", "scale", "unit"):
            if not left.get(key) or left[key] != right[key]:
                raise ValueError("Unmatched " + key)
        if left["location"] == right["location"]:
            raise ValueError("Require two distinct locations")
        for key in ("value", "lower", "upper"):
            if key == "value" or key in left or key in right:
                test(key, float(left[key]), float(right[key]),
                     sum(.5*10**(-int(r["decimals"])) for r in (left, right)))
        for key in ("direction", "qualifier", "star"):
            if key in left or key in right:
                test(key, left[key], right[key])
    elif mode in ("holm", "bh"):
        p = d["raw_p"]
        n = d["family_size"]
        if n < 2 or len(p) != n or len(d["adjusted_p"]) != n or not d.get("complete_family"):
            raise ValueError("Incomplete family")
        if any(not 0 <= x <= 1 for x in p + d["adjusted_p"]):
            raise ValueError("Probability outside [0,1]")
        order = sorted(range(n), key=p.__getitem__)
        last = 0 if mode == "holm" else 1
        for i in (range(n) if mode == "holm" else reversed(range(n))):
            j = order[i]
            last = min(1., max(last, (n-i)*p[j])) if mode == "holm" else min(last, n*p[j]/(i+1))
            test(str(j), float(last), d["adjusted_p"][j], .5*10**-d["decimals"])
    elif mode == "margin":
        if d["bound_level"] != d["required_level"] or not 0 < d["bound_level"] < 1:
            raise ValueError("Confidence level does not match the declared design")
        if d["direction"] == "higher":
            decision = d["lower"] > d["margin"]
        elif d["direction"] == "lower":
            decision = d["upper"] < d["margin"]
        elif d["direction"] == "equivalence" and d["margin"] > 0 and d["lower"] <= d["upper"]:
            decision = -d["margin"] < d["lower"] and d["upper"] < d["margin"]
        else:
            raise ValueError("Unsupported margin or direction")
        test("meets_margin", decision, d["reported_success"])
    elif mode == "interaction":
        if d["independent_groups"] is not True or min(d["se1"], d["se2"]) <= 0:
            raise ValueError("Requires independent group estimates on a common scale")
        z = (d["estimate1"]-d["estimate2"])/math.hypot(d["se1"], d["se2"])
        test("two_sided_p", float(2*norm.sf(abs(z))), d["reported_p"], .5*10**-d["decimals"])
    elif mode == "flow":
        if d["unit"] not in ("people", "pairs", "observations", "person-time", "clusters", "events") or d["partition"] is not True:
            raise ValueError("Need disjoint, exhaustive stages in the stated unit")
        if len(d["parts"]) < 2 or min(d["parts"]) < 0:
            raise ValueError("Expected at least two nonnegative counts")
        test("total", float(sum(d["parts"])), d["reported_total"])
    elif mode == "design":
        for key in ("paired", "cluster", "weights", "repeated", "fixed_effects", "analysis_unit",
                    "preprocessing_fit_set", "tuning_set", "missing_policy", "event_direction"):
            if key in d["specified"]:
                test(key, d["specified"][key], d["implemented"][key])
    elif mode == "endpoints":
        def keys(rows):
            return Counter(tuple(str(row[k]).strip().casefold() for k in
                          ("endpoint", "time", "population", "arm", "role")) for row in rows)
        reference, paper = keys(d["specified"]), keys(d["published"])
        if not paper or not reference or any("" in key for key in reference | paper):
            raise ValueError("Incomplete endpoint mapping")
        for key in sorted(reference | paper):
            test(str(key), reference[key], paper[key])
    elif mode in ("split","join"):
        def rows(which):
            raw = (sources or {})[d[which]]
            data = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
            if not data:
                raise ValueError("Empty CSV")
            return data
        a, b = rows("left_source_id"), rows("right_source_id")
        for k in d["keys"]:
            if any(not r[k].strip() for r in a+b):
                raise ValueError("Missing identifier")
        if not d["keys"]:
            raise ValueError("No grouping key")
        def groups(data):
            return Counter(tuple(r[k].strip() for k in d["keys"]) for r in data)
        x, y = groups(a), groups(b)
        if mode == "split":
            test("overlapping_groups", len(x.keys() & y.keys()), 0)
            if d.get("iso_time"):
                k = d["iso_time"]
                from datetime import date
                test("chronological", max(date.fromisoformat(r[k]) for r in a) <
                     min(date.fromisoformat(r[k]) for r in b), True)
        else:
            test("inner_join_size", sum(n*y[k] for k,n in x.items()), d["reported_rows"])
            test("unique_left", max(x.values()) == 1, d["unique_left"])
            test("unique_right", max(y.values()) == 1, d["unique_right"])
            for k,n in d.get("missing_counts", {}).items():
                test("missing_left_"+k, sum(not r[k].strip() for r in a), n)
    else:
        raise ValueError("Unknown claim comparison")
    if not results:
        raise ValueError("No comparison performed")
    return {"check_type":"claim_consistency", "mode":mode, "computed":results, "differences":errors,
            "verdict_code":"CLAIM_CONSISTENCY_MISMATCH" if errors else "REPRODUCED_CLEAN"}
