#!/usr/bin/env python3
"""Exact rational reproduction of Table 1 in Korolev (2026), Observational Studies 12(3):363-372."""
from fractions import Fraction
import json

py1 = Fraction(2, 1000)
po1 = Fraction(6, 1000)

scenarios = [
    ("younger_young_skew", Fraction(75, 100), Fraction(25, 100), Fraction(40, 100), Fraction(10, 100), 0.231),
    ("younger_old_skew",   Fraction(75, 100), Fraction(25, 100), Fraction(10, 100), Fraction(40, 100), 0.429),
    ("older_young_skew",   Fraction(50, 100), Fraction(50, 100), Fraction(40, 100), Fraction(10, 100), 0.280),
    ("older_old_skew",     Fraction(50, 100), Fraction(50, 100), Fraction(10, 100), Fraction(40, 100), 0.520),
]

out = {}
max_err = 0.0
for name, ay, ao, qy, qo, reported_pct in scenarios:
    ifr_pct = float((py1 * qy * ay + po1 * qo * ao) / (qy * ay + qo * ao)) * 100.0
    err = abs(round(ifr_pct, 3) - reported_pct)
    max_err = max(max_err, err)
    out[f"{name}_pct"] = round(ifr_pct, 6)

out["max_abs_error_pct"] = max_err
print(json.dumps({"declared_methods_run": out}))
