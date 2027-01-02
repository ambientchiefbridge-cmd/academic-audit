"""Table 1 aggregation test. Standard library only, no network or Stata."""
from collections import Counter
import json
from pathlib import Path
from xml.etree import ElementTree as ET

BASE = Path(__file__).resolve().parent
SE = "tot_tot_effect_stderr"
POINT = "tot_tot_effect_est"
WEEK = "stderr_earnweek"


def require(v, msg):
    if not v:
        raise ValueError(msg)


def published(path):
    doc = ET.parse(path)
    require(doc.findtext('.//article-id[@pub-id-type="doi"]') == "10.1016/j.jpubeco.2023.104889", "Article")
    body = doc.find('.//table-wrap[@id="t0005"]//tbody')
    rows = [["".join(x.itertext()).strip() for x in row] for row in body.findall("tr") if len(row) == 7]
    require(len(rows) == 9 and rows[0][3] == "Absence" and rows[0][6] == "Total", "Table format")
    data = {}
    for i, label in enumerate(["Employment", "Hours", "Job Earnings", "Total"]):
        j = 1 + 2*i
        require(rows[j][0] == label, "Unexpected row label")
        data[label] = [int(x.strip("()").replace(",", "")) for x in rows[j][3:] + rows[j+1][3:]]
    return data


def crosscheck(values, table):
    for label, code in zip(["Employment", "Hours", "Job Earnings", "Total"], ["emp", "hours", "wage", "tot"]):
        row = []
        for measure, initial in (("est", "avg_earnweek"), ("stderr", WEEK)):
            row.append(values[initial] if code in ("emp", "tot") else 0)
            row.extend(values[f"{code}_{term}_effect_{measure}"] for term in ("sr", "lr", "tot"))
        require(row == table[label], "JATS and OSF disagree on " + label)


def expand(k, graph, trail=()):
    require(k not in trail, "Cycle in formula dependencies")
    if k not in graph:
        return Counter({k: 1})
    leaves = Counter()
    for part in graph[k]["keys"]:
        leaves.update(expand(part, graph, trail + (k,)))
    return leaves


def calculate(v, graph):
    # The published grand total and its SE are deliberately absent from v.
    require(POINT not in v and SE not in v, "Grand totals must be held out")
    components = ["emp_tot_effect_stderr", "hours_tot_effect_stderr", "wage_tot_effect_stderr"]
    periods = [WEEK, "tot_sr_effect_stderr", "tot_lr_effect_stderr"]
    once = sum((expand(k, graph) for k in components), Counter())
    by_time = sum((expand(k, graph) for k in periods), Counter())
    week_point = expand(POINT, graph)
    point_as_se = Counter({k.replace("avg_earnweek", WEEK).replace("_effect_est", "_effect_stderr"): n
                           for k, n in week_point.items()})
    require(once == by_time == point_as_se and len(once) == 7 and set(once.values()) == {1},
            "Period, margin and point partitions must have seven common single-count terms")
    for k in components + periods[1:]:
        require(sum(v[s] for s in graph[k]["keys"]) == v[k], "Lower-level rounding check: " + k)

    # Rebuild the single-count linear convention. This is a conservative SE
    # ceiling at displayed precision, not an estimated joint sampling SE.
    upper = sum(v[k] for k in components)
    upper_time = sum(v[k] for k in periods)
    require(upper == upper_time == sum(v[k] for k in once), "Independent subtotal paths differ")
    # Replay the deposited final assignment on its inputs without choosing an
    # extra term by looking at the difference from the reported value.
    actual = expand(SE, graph)
    replay = sum(v[k] for k in graph[SE]["keys"])
    require(replay == sum(v[k]*n for k, n in actual.items()), "Expansion and subtotal replay disagree")
    return {
        "declared_methods_run": {
            "linear_aggregation_usd": upper,
            "period_check_usd": upper_time,
            "point_usd": v["avg_earnweek"] + v["tot_sr_effect_est"] + v["tot_lr_effect_est"],
            "single_count_week": once[WEEK],
            "worst_case_rounded_ceiling_usd": upper + 1.5
        },
        "mechanism_counterfactual_run": {
            "linear_aggregation_usd": replay,
            "mechanism_type": "repeated_weekly_se_in_final_aggregation",
            "week_multiplicity": actual[WEEK],
            "extra_terms": dict(actual - once),
            "missing_terms": dict(once - actual)
        }
    }


def main():
    deposit = json.loads((BASE / "data" / "osf_table1.json").read_text(encoding="utf-8"))
    data = deposit["printed_dollars"]
    jats = published(BASE / "PMC10113603_fullText.xml")
    crosscheck(data, jats)
    inputs = {k: v for k, v in data.items() if k not in (POINT, SE)}
    out = calculate(inputs, deposit["totals"])
    out["diagnostics"] = {
        "cells_agree": 32,
        "rounding_separation_usd": jats["Total"][7] - 0.5 -
                                    out["declared_methods_run"]["worst_case_rounded_ceiling_usd"],
        "new_joint_se_estimated": False
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
