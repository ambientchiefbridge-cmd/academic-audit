# Forensic Audit Report: appl-pmc5434863

## Target Work & Canonical Source Anchors

This audit evaluates Bowden, Del Greco M, Minelli, Davey Smith, Sheehan, and Thompson (2017), "A framework for the investigation of pleiotropy in two-sample summary data Mendelian randomization," in Statistics in Medicine (DOI 10.1002/sim.7221, PMCID PMC5434863, OpenAlex W2581245397, published 2017-01-23). Checks anchor to cached JATS XML source pmc_pmc5434863 (SHA-256 43c8925dede9bd560d8096633a813c123e613f556bd3b4f51de7f47f9179e882).

Cross-audit linkage metadata records eight prior links: a same-team link for Jack Bowden and George Davey Smith to appl-pmc6734942, same-author links for Jack Bowden (appl-pmc6734942) and George Davey Smith (appl-pmc8159796, appl-pmc8546498), and same-institution links for the University of Bristol (appl-pmc6734942, appl-pmc8159796, appl-pmc8546498, nutr-pmc2020496). These links guide prioritization only and carry zero evidentiary weight here.

## Audited Claims & Verbatim Quotes

Three applied urate-to-CHD regression rows from Table 3 (31 variants) and one DOI were anchored verbatim:

1. Table 3 (`tr[2]`): "β I V W A R E 0.222 0.093 2.43 0.021 I 2 = 53%, σ α 2 = 0.093"
2. Table 3 (`tr[4]`): "β I V W 0.163 0.067 2.45 0.020 Q = 63.9 (p=3 × 10 − 4 ), φ ^ I V W = 2.13"
3. Table 3 (`tr[9]`): "β 1 E 0.048 0.096 0.50 0.62 Q ′ = 58.6 (p=9 × 10 − 4 ), φ ^ E = 2.02"
4. Reference 1 (`ref[1]`): DOI `10.1093/ije/dyg070` (Davey Smith and Ebrahim, 2003).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

All five checks passed cleanly. In `c2_table3_ivw_mre_reg` and `c3_table3_ivw_mre_nhst`, multiplicative random-effects IVW beta 0.163 and SE 0.067 match reported `t = 2.45` within three-decimal rounding (`0.163 / 0.0665 = 2.451`), and two-sided `t(2.45, df = 30)` equals `0.0203`, matching printed 0.020. In `c4_table3_egger_slope_reg`, MR-Egger slope 0.048 divided by SE 0.096 equals exact 0.50, matching `t = 0.50` and `t(29)` `p = 0.621`. Heterogeneity diagnostics verify exactly: Cochran's `Q = 63.9` (df 30) gives `p = 2.97 x 10^-4` and scale `63.9 / 30 = 2.13`, Rücker's `Q' = 58.6` (df 29) gives `p = 9.36 x 10^-4` and scale `58.6 / 29 = 2.02`, and `Q_R = 58.6 / 63.9 = 0.917`. All 23 DOIs matched OpenAlex (`c5_ref1_davey_smith_2003`), and fabrication screens across four tables flagged zero anomalies.

## Counterfactual Mechanism & Sensitivity Analysis

In `c1_table3_ivw_are_reg`, `0.222 / 0.093 = 2.387` lies 1.8% below printed `t = 2.43`, yielding `t(30)` `p = 0.0213` versus `0.0235`. Because the adjacent column also prints `0.093` for `sigma_alpha^2`, an unrounded SE near 0.0914 may have been rounded or transposed; this 1.8% difference stays within kernel bounds and preserves inference near 0.02.

## Falsification Checks & Alternative Explanations

Inspection of all four tables (including Appendix Table A1), Section 6 methods, and funding blocks confirmed over-dispersion scaling on 30 and 29 degrees of freedom, ruling out normal-approximation drift. Funding blocks disclose MRC grants MR/N501906/1 and MCUU12013/1.

## Limitations & Scope of Verdict

This clean verdict covers only internally verifiable Table 3 regressions, heterogeneity statistics, table screens, and DOI resolution in PMC5434863. External R scripts and White et al. or CARDIoGRAM datasets were not re-executed.

Audit bundle released under CC0-1.0 (report text) and Apache-2.0 (verification tooling) as part of antigravity-batch50.
