#!/usr/bin/env python3
"""Standalone deterministic verification script for appl-pmc13198505 (PMC13198505)."""
import math
import numpy as np
from scipy import integrate, stats


def main():
    n_total = 5311

    print("=== 1. Table 1 Unweighted Count Sums (N = 5311) ===")
    t1_groups = {
        "Age category": ([1189, 853, 269], [30.2, 28.2, 41.6]),
        "Birth sex": ([3282, 1908, 17, 104], [49.6, 47.9, 0.3, 2.3]),
        "Gender identity": ([3174, 1870, 166, 101], [47.4, 47.1, 3.6, 1.9]),
        "Race": ([2803, 946, 535, 63, 20, 281, 523, 140], [62.9, 14.2, 7.1, 0.8, 0.4, 4.1, 7.5, 3.0]),
        "Hispanic/Latino": ([1104, 4149], [22.4, 77.6]),
        "Household income": ([1273, 1373, 1260, 1365, 40], [22.8, 24.2, 24.2, 28.0, 0.9]),
        "Community type": ([2260, 2311, 740], [36.9, 48.8, 14.3]),
    }
    for name, (counts, pcts) in t1_groups.items():
        s_n = sum(counts)
        s_p = sum(pcts)
        print(f"  {name:18s}: sum_n={s_n:4d} (diff={s_n - n_total:+5d}), sum_pct={s_p:5.1f}%")

    print("\n=== 2. Age-Group ANOVA and Mean-Age Bounds ===")
    def one_way_anova(ns, means, sds):
        ns = np.array(ns, dtype=float)
        means = np.array(means, dtype=float)
        sds = np.array(sds, dtype=float)
        n_sum = ns.sum()
        gm = (ns * means).sum() / n_sum
        ss_between = (ns * (means - gm) ** 2).sum()
        ss_within = ((ns - 1.0) * sds ** 2).sum()
        df1 = len(ns) - 1
        df2 = int(n_sum - len(ns))
        f_stat = (ss_between / df1) / (ss_within / df2)
        eta2 = ss_between / (ss_between + ss_within)
        p_val = float(stats.f.sf(f_stat, df1, df2))
        return f_stat, df1, df2, eta2, p_val, gm

    means = [1.43, 2.77, 2.63]
    sds = [1.97, 2.45, 2.41]
    for label, ns in [("Printed n3=269", [1189, 853, 269]), ("Candidate n3=3269", [1189, 853, 3269])]:
        f_val, df1, df2, eta2, p_val, gm = one_way_anova(ns, means, sds)
        age_lo = (ns[0] * 10 + ns[1] * 18 + ns[2] * 25) / sum(ns)
        age_hi = (ns[0] * 17 + ns[1] * 24 + ns[2] * 34) / sum(ns)
        print(
            f"  {label:18s}: F({df1}, {df2}) = {f_val:.3f}, eta2 = {eta2:.4f}, "
            f"p = {p_val:.3e}, grand_mean = {gm:.4f}, age_bounds = [{age_lo:.2f}, {age_hi:.2f}]"
        )

    p_f_reported = float(stats.f.sf(129.2, 2, 5308))
    r_val = 0.177
    t_r = r_val * math.sqrt(5309.0 / (1.0 - r_val ** 2))
    p_r = float(2.0 * stats.t.sf(abs(t_r), 5309))
    print(f"  Reported F(2, 5308) = 129.2 -> exact p = {p_f_reported:.3e}")
    print(f"  Reported r = 0.177 (df = 5309) -> t = {t_r:.2f}, exact p = {p_r:.3e}")

    print("\n=== 3. Table 2 Percentages, 2PL IRT Marginal P(Y=1), Communality ===")
    table2 = [
        ("Heard talk about getting a gun", 1514, 28.5, 2.837, 0.674, 0.807, 0.570),
        ("Known someone with illegal gun", 1816, 34.2, 2.624, 0.497, 0.792, 0.562),
        ("Gun brought to school/work", 1212, 22.8, 1.124, 1.343, 0.548, 0.367),
        ("Surprised/worried carrying", 1027, 19.3, 1.274, 1.445, 0.588, 0.387),
        ("Talk/post hurting others", 705, 13.3, 2.173, 1.427, 0.761, 0.473),
        ("Witnessed gun threat", 1181, 22.2, 2.023, 1.008, 0.760, 0.515),
        ("Talk/post self-harm", 548, 10.3, 1.654, 1.835, 0.664, 0.389),
        ("Known gun suicide/attempt", 1298, 24.4, 1.104, 1.262, 0.546, 0.362),
        ("Saw public shooting", 771, 14.5, 1.490, 1.617, 0.643, 0.401),
        ("Heard gunshots in public", 2575, 48.5, 1.446, 0.064, 0.670, 0.445),
    ]
    max_pct_diff = 0.0
    max_irt_diff = 0.0
    for desc, n_yes, rep_pct, a, b, lam, _r_it in table2:
        calc_pct = 100.0 * n_yes / n_total
        p_irt, _ = integrate.quad(
            lambda th: stats.norm.pdf(th) / (1.0 + math.exp(-a * (th - b))),
            -10.0,
            10.0,
        )
        d_pct = calc_pct - rep_pct
        d_irt = 100.0 * p_irt - calc_pct
        max_pct_diff = max(max_pct_diff, abs(d_pct))
        max_irt_diff = max(max_irt_diff, abs(d_irt))
        print(
            f"  {desc[:26]:26s}: calc={calc_pct:5.2f}% (rep {rep_pct:4.1f}%, d={d_pct:+.2f}) "
            f"| 2PL={100.0 * p_irt:5.2f}% (d={d_irt:+.2f})"
        )
    sum_n_yes = sum(row[1] for row in table2)
    mean_h2 = float(np.mean([row[5] ** 2 for row in table2]))
    print(f"  Max |calc% - rep%|: {max_pct_diff:.3f} pp")
    print(f"  Max |2PL% - calc%|: {max_irt_diff:.3f} pp")
    print(f"  Sum n(Yes) = {sum_n_yes}, mean Gun-X = {sum_n_yes / n_total:.4f}, mean h2 = {mean_h2:.4f}")

    print("\n=== 4. CFA Train/Test Split, RMSEA, 90% CI, Delta RMSEA ===")
    def rmsea_and_ci(chi2, df, n_obs, alpha=0.10):
        rmsea = math.sqrt(max(0.0, (chi2 - df) / (df * (n_obs - 1))))

        def find_ncp(quantile):
            if stats.chi2.cdf(chi2, df) <= quantile:
                return 0.0
            lo, hi = 0.0, max(10.0, chi2 * 2.0)
            while stats.ncx2.cdf(chi2, df, hi) > quantile:
                hi *= 2.0
            for _ in range(100):
                mid = 0.5 * (lo + hi)
                if stats.ncx2.cdf(chi2, df, mid) > quantile:
                    lo = mid
                else:
                    hi = mid
            return 0.5 * (lo + hi)

        lam_lo = find_ncp(1.0 - alpha / 2.0)
        lam_hi = find_ncp(alpha / 2.0)
        return rmsea, math.sqrt(lam_lo / (df * (n_obs - 1))), math.sqrt(lam_hi / (df * (n_obs - 1)))

    tr = rmsea_and_ci(243.779, 35, 1593)
    te = rmsea_and_ci(578.802, 35, 3718)
    print(f"  Train + Test = {1593 + 3718} (30.0% = {0.3 * n_total:.2f}, 70.0% = {0.7 * n_total:.2f})")
    print(f"  Train RMSEA = {tr[0]:.5f} (90% CI [{tr[1]:.4f}, {tr[2]:.4f}]) vs reported 0.061 [0.054, 0.069]")
    print(f"  Test  RMSEA = {te[0]:.5f} (90% CI [{te[1]:.4f}, {te[2]:.4f}]) vs reported 0.065 [0.060, 0.069]")
    print(f"  Delta RMSEA exact = {te[0] - tr[0]:+.5f}, rounded difference = {0.065 - 0.061:+.3f}")

    print("\n=== 5. EGA, Omega, and MTMM Ratios ===")
    print(f"  EGA density: 34 / 45 = {34 / 45:.5f} (reported 0.756)")
    print(f"  Omega diff: 0.810 - 0.650 = {0.810 - 0.650:.3f} (reported 0.160)")
    print(f"  Convergent/Discriminant mean ratio: 0.247 / 0.061 = {0.247 / 0.061:.2f}x")


if __name__ == "__main__":
    main()
