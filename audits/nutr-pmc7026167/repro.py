#!/usr/bin/env python3
"""Standalone deterministic verification script for nutr-pmc7026167 (PMC7026167)."""
import math
from scipy import stats


def main():
    print("=== 1. Table 1 Counts and Weighted Percentage Sums ===")
    print(f"  Depressed + Not Depressed: 1696 + 17665 = {1696 + 17665} (reported N = 19361)")
    print(f"  Males + Females (PHQ-9):   9549 + 9812 = {9549 + 9812} (reported N = 19361)")
    t1_pcts = {
        "Education (Depressed)": [9.66, 19.70, 27.18, 31.98, 11.48],
        "Education (Not Depressed)": [5.44, 11.28, 23.08, 31.00, 29.21],
        "Sex (Depressed)": [64.07, 35.93],
        "Sex (Not Depressed)": [50.21, 49.79],
        "Age (Depressed)": [34.77, 54.90, 10.33],
        "Age (Not Depressed)": [36.92, 45.26, 17.83],
        "Race (Depressed)": [8.37, 7.95, 63.36, 15.07, 5.26],
        "Race (Not Depressed)": [7.96, 4.61, 70.72, 10.67, 6.04],
        "Creatine Q (Depressed)": [27.88, 27.86, 24.45, 19.81],
        "Creatine Q (Not Depressed)": [20.42, 26.09, 27.47, 26.01],
        "Smoking (Depressed)": [41.14, 20.40, 38.46],
        "Smoking (Not Depressed)": [20.14, 25.23, 54.63],
    }
    for name, vals in t1_pcts.items():
        print(f"  {name:28s}: {sum(vals):.2f}%")

    print("\n=== 2. Table 2, Quartile ORs, and S3 Log-Scale Rounding Boxes ===")
    def or_box(label, o, lo, hi, reported_p, dec=2):
        half = 0.5 * (10.0 ** (-dec))
        p_lo_z, p_hi_z = 1.0, 0.0
        p_lo_t, p_hi_t = 1.0, 0.0
        for oi in (o - half, o, o + half):
            for loi in (lo - half, lo, lo + half):
                for hii in (hi - half, hi, hi + half):
                    if loi <= 0 or hii <= loi or oi <= loi or oi >= hii:
                        continue
                    se = (math.log(hii) - math.log(loi)) / (2.0 * 1.959963984540054)
                    z = abs(math.log(oi)) / se
                    pz = float(2.0 * stats.norm.sf(z))
                    pt = float(2.0 * stats.t.sf(z, 64))
                    p_lo_z, p_hi_z = min(p_lo_z, pz), max(p_hi_z, pz)
                    p_lo_t, p_hi_t = min(p_lo_t, pt), max(p_hi_t, pt)
        se0 = (math.log(hi) - math.log(lo)) / (2.0 * 1.959963984540054)
        z0 = math.log(o) / se0
        pz0 = float(2.0 * stats.norm.sf(abs(z0)))
        print(
            f"  {label:18s}: {o:.2f} [{lo:.2f},{hi:.2f}] z={z0:+.2f} p_z={pz0:.5f} "
            f"box_z=[{p_lo_z:.5f},{p_hi_z:.5f}] box_t64=[{p_lo_t:.5f},{p_hi_t:.5f}] rep={reported_p}"
        )

    rows = [
        ("Entire crude",    0.54, 0.42, 0.69, "<0.0001"),
        ("Entire adj",      0.68, 0.52, 0.88, "0.004"),
        ("Males crude",     0.63, 0.45, 0.90, "0.01"),
        ("Males adj",       0.72, 0.49, 1.05, "0.08"),
        ("Females crude",   0.65, 0.40, 1.03, "0.07"),
        ("Females adj",     0.62, 0.40, 0.98, "0.04"),
        ("20-39 crude",     0.38, 0.24, 0.60, "<0.0001"),
        ("20-39 adj",       0.52, 0.34, 0.79, "0.002"),
        ("40-64 crude",     0.61, 0.43, 0.86, "0.005"),
        ("40-64 adj",       0.85, 0.57, 1.25, "0.40"),
        (">=65 crude",      0.34, 0.16, 0.71, "0.004"),
        (">=65 adj",        0.66, 0.35, 1.23, "0.19"),
        ("Med Yes crude",   0.74, 0.46, 1.19, "0.22"),
        ("Med Yes adj",     0.78, 0.47, 1.30, "0.35"),
        ("Med No crude",    0.63, 0.48, 0.83, "0.001"),
        ("Med No adj",      0.58, 0.43, 0.77, "0.0002 (text <0.0001)"),
        ("Entire Q3 vs Q1", 0.77, 0.60, 0.99, "0.04"),
        ("Entire Q4 vs Q1", 0.71, 0.56, 0.90, "0.005"),
        ("Female Q2 vs Q1", 0.73, 0.56, 0.96, "0.02"),
        ("Female Q3 vs Q1", 0.66, 0.49, 0.89, "0.003"),
        ("S3 Fish n-3",     0.70, 0.54, 0.92, "0.01"),
        ("S3 Total fish",   0.70, 0.52, 0.94, "0.02"),
    ]
    for args in rows:
        or_box(*args)

    print("\n=== 3. Table 1 Implied Quartile Prevalences & Creatine Check ===")
    p_diet = 0.0771
    q_weights = []
    for q_idx, p_d, p_nd in [(1, 0.2788, 0.2042), (2, 0.2786, 0.2609), (3, 0.2445, 0.2747), (4, 0.1981, 0.2601)]:
        p_q = p_diet * p_d + (1.0 - p_diet) * p_nd
        prev_q = 100.0 * p_diet * p_d / p_q
        q_weights.append(p_q)
        print(f"  Q{q_idx}: P(Q)={p_q:.4f}, implied P(D|Q)={prev_q:.2f}%")
    q_means = [0.15, 0.36, 0.57, 1.01]
    print(f"  Implied overall mean creatine: {sum(w * m for w, m in zip(q_weights, q_means)):.4f} g (reported 0.54 g)")

    print("\n=== 4. Fig. 1 Pairwise Tests from Digitized Bars & Full 95% CIs ===")
    # Pixel calibration from 4 y-axis ticks (15, 10, 5, 0) at px [27.5, 207.0, 386.5, 565.5]
    q_fig1 = {
        1: (10.24, 8.65, 11.84),
        2: (8.19, 6.86, 9.51),
        3: (6.92, 5.87, 7.96),
        4: (5.98, 4.98, 6.99),
    }
    q_se = {k: (hi - lo) / (2.0 * 1.959963984540054) for k, (_m, lo, hi) in q_fig1.items()}
    for (a, b), printed in [((1, 2), "0.03"), ((1, 3), "0.001"), ((1, 4), "<0.0001"), ((2, 4), "<0.0001"), ((3, 4), "<0.0001")]:
        diff = q_fig1[a][0] - q_fig1[b][0]
        se_d = math.hypot(q_se[a], q_se[b])
        z = diff / se_d
        p_z = float(2.0 * stats.norm.sf(abs(z)))
        print(f"  Q{a} vs Q{b}: diff={diff:.2f} pp, SE_d={se_d:.3f}, z={z:.2f}, p_z={p_z:.5g} (printed {printed})")
    se_d_q12_target = (10.24 - 8.19) / float(stats.norm.isf(0.015))
    rho_q12 = (q_se[1] ** 2 + q_se[2] ** 2 - se_d_q12_target ** 2) / (2.0 * q_se[1] * q_se[2])
    se_d_q34_target = (6.92 - 5.98) / float(stats.norm.isf(0.00005))
    rho_q34 = (q_se[3] ** 2 + q_se[4] ** 2 - se_d_q34_target ** 2) / (2.0 * q_se[3] * q_se[4])
    print(f"  Implied cross-quartile rho: Q1-Q2 (p=0.03) -> {rho_q12:.3f}, Q3-Q4 (p=0.0001) -> {rho_q34:.3f}")
    # Unweighted contingency check for Q3 vs Q4 (N=16816)
    n3, n4 = round(16816 * q_weights[2]), round(16816 * q_weights[3])
    x3, x4 = round(n3 * 0.0692), round(n4 * 0.0598)
    chi2_34, p_34, _, _ = stats.chi2_contingency([[x3, n3 - x3], [x4, n4 - x4]], correction=False)
    print(f"  Unweighted chi2 Q3 ({x3}/{n3}) vs Q4 ({x4}/{n4}): chi2={chi2_34:.2f}, p={p_34:.4f}")

    print("\n=== 5. Discussion Relative-Change & Reference-Frame Checks ===")
    print(f"  Q1 vs Q4 higher: (10.23 - 5.98) / 5.98 = {100.0 * (10.23 - 5.98) / 5.98:.1f}% higher")
    print(f"  Q4 vs Q1 lower:  (10.23 - 5.98) / 10.23 = {100.0 * (10.23 - 5.98) / 10.23:.1f}% lower (Discussion says '42% higher' in Q1 vs Q4)")
    rr_q4 = 0.71 / ((1.0 - 0.1023) + 0.1023 * 0.71)
    print(f"  Q4 vs Q1 OR=0.71 -> {(1.0 - 0.71) * 100:.1f}% lower odds; Zhang-Yu RR={rr_q4:.4f} ({(1.0 - rr_q4) * 100:.1f}% lower risk; Discussion says '31% lower')")
    print(f"  Women OR=0.62 vs Entire OR=0.68 -> {(1.0 - 0.62 / 0.68) * 100:.1f}% lower odds ratio; (0.38/0.32 - 1) = {(0.38 / 0.32 - 1.0) * 100:.2f}%")

    print("\n=== 6. Supplement MOESM1 Tables S1 & S2 Arithmetic ===")
    s1 = [
        ("Beef",        [4.50, 4.90, 5.30, 6.33], True,  4.85),
        ("Beef heart",  [2.98],                   True,  2.83),
        ("Bacon",       [3.00],                   False, 3.00),
        ("Chicken",     [4.82, 3.99],             True,  4.19),
        ("Cod",         [3.00],                   True,  2.85),
        ("Deli meats",  [2.07],                   False, 2.07),
        ("Fish",        [3.85, 4.48, 7.06],       True,  4.87),
        ("Frankfurter", [0.75, 1.23],             False, 0.99),
        ("Herring",     [8.25],                   True,  7.84),
        ("Lamb",        [4.35],                   True,  4.13),
        ("Pork",        [5.00, 4.99, 4.77],       True,  4.69),
        ("Salmon",      [4.50],                   True,  4.28),
        ("Sausage",     [2.40],                   True,  2.28),
        ("Tuna",        [4.00, 6.45],             True,  4.96),
        ("Turkey",      [2.84, 4.64],             True,  3.55),
        ("Veal",        [4.88],                   True,  4.64),
        ("Venison",     [4.40],                   True,  4.18),
    ]
    for name, vals, cook, pr in s1:
        raw = sum(vals) / len(vals)
        calc = raw * 0.95 if cook else raw
        if abs(calc - pr) > 0.005:
            print(f"  S1 {name:12s}: calc={calc:.4f} vs printed={pr:.2f} (diff={calc - pr:+.4f} g/kg)")
    meat_corr = (4.9946 + 4.1325 + 4.6740 + 4.6360 + 4.1800) / 5.0
    print(f"  S2 M_MEAT with S1 recomputed means: {meat_corr:.4f} g/kg ({meat_corr / 35.2739619:.4f} g/oz, printed 0.13)")


if __name__ == "__main__":
    main()
