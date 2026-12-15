# Audit Report: Robot assisted training for the upper limb after stroke (RATULS): a multicentre randomised controlled trial

- Work ID: `clin-pmc6620612`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)31055-4`
- PMCID: `PMC6620612`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the RATULS three-arm randomised controlled trial published in The Lancet (DOI 10.1016/s0140-6736(19)31055-4), evaluated under the clinical-trials track. The canonical source anchor is the JATS full-text XML (`pmc_pmc6620612`, PMCID PMC6620612), whose SHA-256 hash is recorded in `source_snapshot.json`.

All numerical figures cited here are printed values from the JATS XML unless marked as derived. Between April 14, 2014, and April 30, 2018, 770 participants across four UK NHS centres were randomly assigned 1:1:1 to robot-assisted training (n=257), enhanced upper limb therapy (EULT, n=259), or usual care (n=254). The trial was registered on ISRCTN (ISRCTN69371850), so no ClinicalTrials.gov NCT record applies. The JATS file contains four tables and two figures; no values were extracted from figures.

## Audited Claims & Verbatim Quotes

Four claims were verified with verbatim quotes in `pmc_pmc6620612`: (1) Table 2 primary 3-month ARAT success counts ("Primary outcome † (3 months) ITT 103/232 (44%) 118/234 (50%) 85/203 (42%)"), (2) Table 2 adjusted odds ratio for robot-assisted training vs usual care ("1·17 (0·70-1·96)"), (3) Table 2 adjusted odds ratio for EULT vs usual care ("1·51 (0·90-2·51)"), and (4) Table 1 continuous baseline characteristics across the seven scales with mean (SD) values.

## Deterministic Forensic Verification

1. `chk-t2-arat-success` (contingency): The 3x2 table (`[[103, 129], [118, 116], [85, 118]]`) sums to the printed group denominators 232, 234, and 203 (total 669 analysed), and reproduces 44% (44.40%), 50% (50.43%), and 42% (41.87%). Verdict: REPRODUCED_CLEAN.
2. `chk-t2-aor-rt-uc` (table_ratio_and_subgroup): Under log-scale symmetry with 98.3% CIs (corresponding to the 1.7% significance level), the geometric midpoint of 0.70 and 1.96 is 1.171, matching printed 1.17. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-aor-eult-uc` (table_ratio_and_subgroup): The geometric midpoint of 0.90 and 2.51 is 1.503, overlapping the printed rounding interval [1.505, 1.515] once bound-rounding tolerances are applied. Verdict: REPRODUCED_CLEAN.
4. `chk-t1-carlisle-rt-eult` (baseline_carlisle): Across seven continuous baseline variables comparing robot-assisted training and EULT, the correlation-adjusted Stouffer Z is -0.927 (two-sided p=0.354) and Fisher combined p is 0.988, showing no baseline uniformity or randomisation anomaly. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All 16 unadjusted and adjusted odds ratios in Table 2 pass log-scale midpoint verification cleanly. Table 3 reports continuous secondary outcomes with 98.3% bias-corrected and accelerated (BCa) bootstrap intervals (100 000 replications), which are intentionally asymmetric mean differences rather than log-ratios and therefore were not subjected to log-ratio midpoint testing.

## Falsification Checks & Alternative Explanations

In Table 1, footnotes `*`, `†`, `‡`, and `§` disclose reduced sample sizes in the robot-assisted training group (255, 256, 254, and 253 out of 257) for individual clinical scales; those exact arm denominators were used in the Carlisle-Stouffer baseline check. For Table 2, the difference between 770 randomised and 669 analysed at 3 months is accounted for in Results by 2 post-randomisation stroke-diagnosis exclusions and missed 3-month assessments (676 attended, 7 did not complete ARAT, yielding 669).

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies to the four verified checks on Tables 1 and 2 and supplemental screening of Table 2 ratios. It does not audit the BCa bootstrap mean differences in Table 3, the seemingly unrelated regression cost-utility outputs in Table 4, or raw trial datasets.
