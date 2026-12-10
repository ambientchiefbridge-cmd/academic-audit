#!/usr/bin/env python3
"""Exact rational reproduction of Table 2 (IFR and Excess Deaths) in Korolev (2026)."""
from fractions import Fraction
import json

ay = Fraction(75, 100)
ao = Fraction(25, 100)

rows = [
    ("virus_a",          Fraction(0, 1000), Fraction(4, 1000), Fraction(10, 100), Fraction(50, 100),  0.250, 0.050),
    ("virus_b",          Fraction(2, 1000), Fraction(6, 1000), Fraction(50, 100), Fraction(10, 100),  0.225, 0.090),
    ("virus_b_vaccine",  Fraction(1, 1000), Fraction(5, 1000), Fraction(5, 100),  Fraction(75, 1000), 0.233, 0.013),
]

out = {}
max_err = 0.0
for name, py, po, qy, qo, rep_ifr, rep_exc in rows:
    exc = py * qy * ay + po * qo * ao
    den = qy * ay + qo * ao
    ifr_pct = float(exc / den) * 100.0
    exc_pct = float(exc) * 100.0
    max_err = max(max_err, abs(round(ifr_pct, 3) - rep_ifr), abs(round(exc_pct, 3) - rep_exc))
    out[f"{name}_ifr_pct"] = round(ifr_pct, 6)
    out[f"{name}_excess_pct"] = round(exc_pct, 6)

out["max_abs_error_pct"] = max_err
print(json.dumps({"declared_methods_run": out}))
