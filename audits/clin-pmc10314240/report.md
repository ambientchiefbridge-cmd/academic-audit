# Audit Report: Safety and immunogenicity of a single-shot live-attenuated chikungunya vaccine (VLA1553)

- Work ID: `clin-pmc10314240`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(23)00641-4`
- PMCID: `PMC10314240`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper reports the phase 3 randomised, double-blind, placebo-controlled trial of Valneva's single-shot live-attenuated chikungunya vaccine VLA1553 across 43 study sites in the USA. Canonical sources anchored in `source_snapshot.json` are the PubMed Central JATS XML (`pmc_pmc10314240`) and the ClinicalTrials.gov API v2 record NCT04546724 (`ctgov_nct04546724`).

Between Sept 17, 2020, and April 10, 2021, 6100 volunteers were screened and 4128 were randomly assigned 3:1 to VLA1553 (n=3093) or placebo (n=1035). The safety analysis population comprised 4115 participants (3082 VLA1553 and 1033 placebo), and the per-protocol immunogenicity population comprised 362 baseline-seronegative participants at 12 preselected sites (266 VLA1553 and 96 placebo). Three tables appear in the JATS XML (Tables 1 through 3). Figure plots were not digitized.

## Audited Claims & Verbatim Quotes

Five deterministic checks verify Table 1 sex and age-stratum counts, Table 2 primary day-29 seroprotection counts and Fisher exact comparison, baseline covariate balance across the 3:1 allocation, and ClinicalTrials.gov registration alignment. Verbatim locators in `proof.json` anchor Table 1 sex ("Female 1682 (54·6%) 569 (55·1%) 2251 (54·7%) Male 1400 (45·4%) 464 (44·9%) 1864 (45·3%)"), Table 1 age strata ("2736 (88·8) 916 (88·7) 3652 (88·7) ≥65 years (stratum B) 346 (11·2) 117 (11·3) 463 (11·3)"), Table 1 height ("169·8 (9·9) 169·9 (9·9)"), Table 2 seroprotection ("204 (98·6%) 0 59 (100%) 0 263 (98·9%) 0"), and registration ("NCT04546724").

## Deterministic Forensic Verification

1. `chk-t1-sex-by-arm` (contingency). Sex counts sum to 3082 (VLA1553) and 1033 (placebo), and row sums equal 2251 female and 1864 male participants (total 4115). All six one-decimal percentages (54.6, 55.1, 54.7, 45.4, 44.9, 45.3) reproduce exactly. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-age-by-arm` (contingency). Age-stratum counts (18-64 years vs >=65 years) sum to 3082 and 1033, with row totals 3652 and 463 (total 4115), and all six percentages (88.8, 88.7, 88.7, 11.2, 11.3, 11.3) reproduce cleanly. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-seroprotection-d29` (contingency). At day 29 in the per-protocol immunogenicity cohort (n=362), 263 of 266 VLA1553 recipients (98.87%, printed as 98.9%) and 0 of 96 placebo recipients reached a seroprotective neutralizing titre (>=150). Age-stratum rates (204/207 = 98.6% and 59/59 = 100%) and the Fisher exact test (p < 0.0001) reproduce cleanly. Verdict: REPRODUCED_CLEAN.
4. `chk-carlisle-t1` (baseline_carlisle). A correlation-adjusted Carlisle-Stouffer baseline check across Sex, Race (White vs other), Age stratum, and Height (3079 vs 1030, mean 169.8 vs 169.9, SD 9.9 vs 9.9) detects no baseline imbalance or hyper-uniformity anomaly. Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct04546724` (registry_diff). NCT04546724 was first submitted on 2020-09-04, 13 days before the 2020-09-17 study start date. The registered primary outcome (day-29 seroprotective CHIKV antibody level in baseline-negative participants) matches the paper (token Jaccard 0.80), and the analyzed safety N of 4115 aligns with registered enrollment of 4128 (ratio 0.9969). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Independent recomputation of Table 2 exact binomial tests against the regulatory 70% non-acceptance threshold yields one-sided p = 1.57e-36 overall (263/266), p = 1.02e-27 in stratum A (204/207), and p = 7.26e-10 in stratum B (59/59), matching the printed p < 0.0001 entries. Exact Clopper-Pearson 95% confidence intervals (96.7-99.8% overall, 95.8-99.7% for stratum A, 93.9-100.0% for stratum B, and 0.0-3.8% for placebo) match all printed bounds. Reconciling the randomization-to-safety flow requires accounting for one participant who was assigned and vaccinated twice (occupying two of the 3093 VLA1553 slots) and excluded, leaving 3093 - 10 (unvaccinated) - 2 (excluded double-assigned) + 1 (placebo crossover) = 3082 VLA1553 and 1035 - 1 (unvaccinated) - 1 (crossover) = 1033 placebo (total 4115).

## Falsification Checks & Alternative Explanations

Before concluding clean consistency on the primary and safety counts, Table 3 adverse-event percentages and Clopper-Pearson intervals were scanned for rounding or margin errors across all 19 rows (3082 VLA1553, 1033 placebo, 4115 total), with zero discrepancies exceeding 0.1%. The discrepancy between 4128 randomized and 4115 safety participants is fully accounted for by the 11 unvaccinated participants and the double-assigned participant exclusion described in the Results.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the five deterministic checks on Table 1 demographics, Table 2 day-29 seroprotection, baseline randomization balance, and NCT04546724 registration. Appendix tables, longitudinal GMT trajectories beyond day 29, and individual safety laboratory values were not independently re-analyzed.
