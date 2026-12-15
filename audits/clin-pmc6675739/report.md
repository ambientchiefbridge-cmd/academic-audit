# Audit Report: HIV incidence among women using intramuscular depot medroxyprogesterone acetate, a copper intrauterine device, or a levonorgestrel implant for contraception: a randomised, multicentre, open-label trial

- Work ID: `clin-pmc6675739`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)31288-7`
- PMCID: `PMC6675739`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the ECHO multicentre, open-label, three-arm randomised controlled trial comparing intramuscular depot medroxyprogesterone acetate (DMPA-IM), copper intrauterine device (IUD), and levonorgestrel (LNG) implant across 12 research sites in eSwatini, Kenya, South Africa, and Zambia, published in The Lancet (DOI 10.1016/s0140-6736(19)31288-7). Canonical sources are the JATS XML full text (`pmc_pmc6675739`) and ClinicalTrials.gov record NCT02550067 (`ctgov_nct02550067`), SHA-256 verified in `source_snapshot.json`.

A total of 7830 women were enrolled and 7829 were randomly assigned (2609 to DMPA-IM, 2607 to copper IUD, and 2613 to LNG implant), with 7715 included in the primary modified intention-to-treat HIV incidence analysis. To control family-wise type I error across three pairwise comparisons at 0.10, each primary comparison used a two-sided alpha of 0.04 and 96% confidence intervals.

## Audited Claims & Verbatim Quotes

Audited items cover Table 1 marital status counts across all three arms (`n=7829`), two primary modified intention-to-treat Cox hazard ratios with 96% CIs in Table 2 (`1·04 (0·82–1·33), p=0·72` and `1·23 (0·95–1·59), p=0·097`), two Table 3 adverse-event Fisher exact tests (`49 (2%)` vs `92 (4%)`, `p=0·00023`; and `109 (4%)` vs `226 (9%)`, `p<0·0001`), and prospective registration with NCT02550067.

## Deterministic Forensic Verification

Six deterministic checks were executed:

1. `chk-t1-marital-status` (contingency). Marital status counts sum exactly to 2609, 2607, and 2613 (total 7829), and printed integer percentages (80%, 19%, 1%) reproduce at zero decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-primary-dmpa-vs-iud-hr` (table_ratio_and_subgroup). Primary mITT DMPA-IM vs copper IUD HR 1.04 (96% CI 0.82 to 1.33, p = 0.72) yields geometric midpoint 1.0443, matching 1.04 at two decimals. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-primary-dmpa-vs-lng-hr` (table_ratio_and_subgroup). Primary mITT DMPA-IM vs LNG implant HR 1.23 (96% CI 0.95 to 1.59, p = 0.097) yields geometric midpoint 1.2290, matching 1.23 at two decimals. Verdict: REPRODUCED_CLEAN.
4. `chk-t3-sae-dmpa-vs-iud` (contingency). Serious adverse events (49/2609 vs 92/2607) yield two-sided Fisher exact p = 0.0002284, matching printed p = 0.00023 at five decimals. Verdict: REPRODUCED_CLEAN.
5. `chk-t3-discont-dmpa-vs-lng` (contingency). Adverse-event discontinuations (109/2609 vs 226/2613) yield two-sided Fisher exact p < 0.0001, matching printed p < 0.0001. Verdict: REPRODUCED_CLEAN.
6. `chk-registry-nct02550067` (registry_diff). NCT02550067 was submitted on 2015-09-12 prior to the 2015-12-14 study start, registers HIV acquisition comparisons across the three methods, and lists ACTUAL enrollment 7830 versus 7715 mITT analysed (ratio 0.9853). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All six checks operate solely on printed baseline counts, hazard ratio CI bounds (respecting the 96% CI level specified in the Statistical Analysis), 2x2 adverse-event counts under two-sided Fisher exact tests, and registry metadata. Screening all 18 Table 2 HRs (96% CIs for main/continuous-use and 95% CIs for subgroups) and ten Table 3 Fisher exact tests confirmed exact reproducibility throughout.

## Falsification Checks & Alternative Explanations

In Table 2, the use of 96% confidence intervals for the main comparisons versus 95% confidence intervals for age and HSV-2 subgroup analyses is explicitly documented in the Statistical Analysis and Table 2 footnote (`Subgroup-specific HRs are provided with 95% CIs`). The difference between 7830 enrolled in NCT02550067, 7829 randomised, and 7715 mITT analysed reflects one early exit without consent and 114 participants without post-randomisation HIV follow-up tests, as detailed in Figure 1.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies strictly to the six verified checks and does not re-estimate Cox models or inverse-probability-weighted causal continuous-use models from individual participant data. No discrepancies were identified.
