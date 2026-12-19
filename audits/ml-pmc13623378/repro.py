#!/usr/bin/env python3
"""Standalone deterministic checks for ml-pmc13623378 (PMC13623378, 10.7554/eLife.109268)."""
from __future__ import annotations

import math
import numpy as np
from scipy import stats


def calc_l_score(a: np.ndarray, b: np.ndarray, mode: str, min_counts: int = 2) -> tuple[float | None, int]:
    """Replicate l_metric_calculator.py compute_l_metric with OR ('|', code) vs AND ('&', Methods s4-16)."""
    if mode == "or":
        mask = (a >= min_counts) | (b >= min_counts)
    elif mode == "and":
        mask = (a >= min_counts) & (b >= min_counts)
    else:
        raise ValueError(mode)
    a, b = a[mask], b[mask]
    if len(a) < 2:
        return None, int(len(a))
    order = np.argsort(-a, kind="mergesort")
    sa, sb = a[order], b[order]
    eq = np.full_like(sb, sb.mean())
    neg = np.sort(sb)
    pos = np.sort(sb)[::-1]
    ca = np.cumsum(sa)

    def norm_area(v: np.ndarray) -> float:
        cv = np.cumsum(v)
        dx = np.diff(ca)
        nf = ca[-1] * cv[-1]
        if nf == 0:
            return float("nan")
        return float(np.sum(dx * (cv[:-1] + cv[1:]) / 2.0) / nf)

    ma, ea, na, pa = norm_area(sb), norm_area(eq), norm_area(neg), norm_area(pos)
    if ma > ea:
        return (ma - ea) / (pa - ea), int(len(a))
    if ma < ea:
        return -(ma - ea) / (na - ea), int(len(a))
    return 0.0, int(len(a))


def main() -> None:
    # 1. Core clean arithmetic checks
    plates = [88, 86, 93, 84, 88, 90]
    assert sum(plates) == 529
    kept_runs = (6 - 5) + (8 - 1) + 18
    assert kept_runs == 26
    assert 200 + 20 == 220
    assert round(131112 / 26) == 5043
    assert round(79607 / 26) == 3062
    assert round(24 / 54 * 100, 1) == 44.4
    print(f"[CLEAN] plates={sum(plates)}, kept={kept_runs}, probes=220, mean_nuclei={131112/26:.2f}, mean_typed={79607/26:.2f}, 24/54={24/54:.4%}")

    # 2. scL-score OR (code lines 39-40) vs AND (Methods s4-16)
    g1_excl = np.array([5] * 10 + [0] * 10, dtype=float)
    g2_excl = np.array([0] * 10 + [5] * 10, dtype=float)
    print("[OR vs AND, strict excl 10/10] code_OR=", calc_l_score(g1_excl, g2_excl, "or"), "methods_AND=", calc_l_score(g1_excl, g2_excl, "and"))
    g1_ov = np.array([5] * 8 + [0] * 8 + [5, 4, 3, 2], dtype=float)
    g2_ov = np.array([0] * 8 + [5] * 8 + [5, 4, 3, 2], dtype=float)
    print("[OR vs AND, 8+8 excl + 4 corr] code_OR=", calc_l_score(g1_ov, g2_ov, "or"), "methods_AND=", calc_l_score(g1_ov, g2_ov, "and"))

    # 3. Appendix 1 Table 2 vs Figure 3b/3f and Figure 6d (Apoe)
    sc = {"Hoxb6", "Elavl3", "Fgfbp3", "Gbx2", "Sox2", "Rfx4", "Cdh6", "Pax6", "Sox21", "Sox1", "Nrcam", "Hoxb9", "Hoxc8", "Hoxc6", "Irx3", "Scube2", "Nkx1-2"}
    psm = {"Ngfr", "Nrp2", "Rspo3", "Rnf213", "Mesp2", "T", "Hes7", "Mesp1", "Msgn1", "Hoxb9", "Hoxc8", "Dll1", "Fgf9", "Eogt", "Hoxaas3", "Hoxb1", "Fgf17", "Tbx6"}
    nmp = {"Hoxb6", "Gbx2", "Sox2", "Rspo3", "T", "Hes7", "Msgn1", "Hoxb9", "Hoxc8", "Hoxc6", "Hoxaas3", "Fgf17", "Nkx1-2"}
    endo = {"Cldn5", "Nrp2", "Kdr", "Icam2", "Cdh5", "Igf1", "Esam", "Sox18", "Emcn", "Pecam1", "Tek"}
    print(f"[APP1T2] SC-NMP={len(sc-nmp)}, PSM-NMP={len(psm-nmp)}, pairs={len(sc-nmp)*len(psm-nmp)} (Fig3f=54), NMP_excl={len(nmp-(sc|psm))} (Fig3b=10), Apoe_in_endo={'Apoe' in endo}")

    # 4. Fig 1e / Fig 1-fig supp 4e Pearson r -> two-sided p (n=26 vs n=24)
    pairs = [
        ("Cardiac mesoderm", 0.53, 8.2e-3),
        ("Differentiation front", 0.09, 6.7e-1),
        ("Endoderm", 0.30, 1.6e-1),
        ("Endothelium", 0.64, 7.0e-4),
        ("NMP", -0.28, 1.8e-1),
        ("None", -0.36, 8.7e-2),
        ("Paraxial mesoderm", 0.42, 3.9e-2),
        ("Presomitic mesoderm", 0.08, 7.1e-1),
        ("Somite", 0.34, 1.1e-1),
        ("Spinal cord", -0.37, 7.3e-2),
    ]
    for name, r_val, p_rep in pairs:
        p26 = float(2 * stats.t.sf(abs(r_val) * math.sqrt(24 / (1 - r_val**2)), 24))
        p24 = float(2 * stats.t.sf(abs(r_val) * math.sqrt(22 / (1 - r_val**2)), 22))
        print(f"[FIG1S4E] {name:22s}: r={r_val:+.2f} rep_p={p_rep:.4g} | p(n=26)={p26:.4g} | p(n=24)={p24:.4g}")

    # 5. Fig 6d Welch t-test check from deposited notebook output (n_P=168, n_A=257)
    def welch(m1: float, s1: float, n1: int, m2: float, s2: float, n2: int) -> tuple[float, float, float]:
        v1, v2 = s1**2 / n1, s2**2 / n2
        t = (m1 - m2) / math.sqrt(v1 + v2)
        df = (v1 + v2) ** 2 / (v1**2 / (n1 - 1) + v2**2 / (n2 - 1))
        return t, df, float(2 * stats.t.sf(abs(t), df))

    t_p, df_p, p_p = welch(0.166575, 0.162657, 168, 0.018658, 0.064454, 257)
    print(f"[FIG6D] Pecam1: t={t_p:.4f}, df={df_p:.2f}, raw_p={p_p:.4e}, BH_m17={p_p*17:.4e}, log2FC={math.log2(0.018658/0.166575):.4f}")


if __name__ == "__main__":
    main()
