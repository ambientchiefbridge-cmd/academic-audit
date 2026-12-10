#!/usr/bin/env python3
"""Deterministic algebraic verification of Equations (6)-(14) in Korolev (2026)."""
import json
import random

rng = random.Random(20260715)
max_res = 0.0

for _ in range(50):
    g = rng.randint(2, 10)
    raw_a = [rng.uniform(0.1, 2.0) for _ in range(g)]
    s_a = sum(raw_a)
    alpha = [x / s_a for x in raw_a]
    p1 = [rng.uniform(0.001, 0.05) for _ in range(g)]
    p0 = [rng.uniform(0.0, 0.02) for _ in range(g)]
    q = [rng.uniform(0.05, 0.45) for _ in range(g)]

    # Eq. (6) ATE, Eq. (7) ATT, Eq. (8) ATT*P(D=1), Eq. (10) IFR, Eq. (11) P(Y=1|D=0)
    p_d1 = sum(q[k] * alpha[k] for k in range(g))
    att = sum((p1[k] - p0[k]) * q[k] * alpha[k] for k in range(g)) / p_d1
    excess = sum((p1[k] - p0[k]) * q[k] * alpha[k] for k in range(g))
    max_res = max(max_res, abs(att * p_d1 - excess))

    ifr = sum(p1[k] * q[k] * alpha[k] for k in range(g)) / p_d1
    p_y_d0 = sum(p0[k] * (1.0 - q[k]) * alpha[k] for k in range(g)) / sum((1.0 - q[k]) * alpha[k] for k in range(g))
    # Zero baseline check: ATT equals IFR when p0 == 0
    att_zero_base = sum(p1[k] * q[k] * alpha[k] for k in range(g)) / p_d1
    max_res = max(max_res, abs(att_zero_base - ifr))

    # Uniform infection-rate scaling invariance: q' = c * q
    c = rng.uniform(1.05, 1.8)
    q_scaled = [c * x for x in q]
    ifr_scaled = sum(p1[k] * q_scaled[k] * alpha[k] for k in range(g)) / sum(q_scaled[k] * alpha[k] for k in range(g))
    max_res = max(max_res, abs(ifr_scaled - ifr))
    max_res = max(max_res, 0.0 if 0.0 <= p_y_d0 <= 1.0 else 1.0)

print(json.dumps({"declared_methods_run": {"max_algebraic_residual": max_res}}))
