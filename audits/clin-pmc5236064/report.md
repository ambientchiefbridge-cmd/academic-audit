# Audit Report: The Healthy Activity Program (HAP), a lay counsellor-delivered brief psychological treatment for severe depression, in primary care in India

- Work ID: `clin-pmc5236064`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)31589-6`
- PMCID: `PMC5236064`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Healthy Activity Program (HAP) randomised controlled trial in Goa, India, published in The Lancet in 2017 (DOI `10.1016/s0140-6736(16)31589-6`, PMCID `PMC5236064`), registered as `ISRCTN95149997`. The canonical source anchor is the JATS XML full text (`pmc_pmc5236064`), hashed in `source_snapshot.json`. In total, 495 participants were enrolled and randomised (247 to enhanced usual care [EUC] plus HAP; 248 to EUC alone); two participants were excluded post-randomisation from EUC plus HAP, leaving 245 and 248 analysed at baseline.

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to exact JATS XML locations: (1) Table 1 `Female sex 188 (76%) 191 (77%)` under `EUC plus HAP (n=245)` and `EUC alone(n=248)`; (2) Table 1 `Marital status` (`Married 166 (68%)`, `Single 28 (11%)`, `Separated or divorced 3 (1%)`, `Widowed 48 (19%)`); (3) Table 2 primary remission outcome `Depression remission at 3 months 147/230 (64%) 91/236 (39%) 1·61 (1·34 to 1·93) <0·0001`; and (4) Table 1 continuous and categorical baseline variables (`Age`, `PHQ-9 score`, sex, marital status, education, occupation) for Carlisle baseline testing.

## Deterministic Forensic Verification

Two Table 1 checks returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`, while the primary efficacy ratio check and baseline Carlisle check returned `REPRODUCED_CLEAN`.

1. `chk-t1-female-pct` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`): In the `EUC plus HAP (n=245)` column, 188 divided by 245 equals 76.73%, which rounds to 77% rather than the printed 76%.
2. `chk-t1-widowed-pct` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`): Marital status counts in EUC plus HAP (166+28+3+48) sum exactly to 245, confirming zero missing values, yet 48 divided by 245 equals 19.59%, which rounds to 20% rather than the printed 19% (making the category percentages sum to 99%). Similarly, primary education (`114 [46%]`) equals 114/245 = 46.53%, which rounds to 47%.
3. `chk-t2-remission-apr` (`REPRODUCED_CLEAN`): The primary remission adjusted prevalence ratio 1.61 (95% CI 1.34 to 1.93) yields a geometric midpoint of 1.6082, matching 1.61.
4. `chk-t1-carlisle` (`REPRODUCED_CLEAN`): Across six baseline variables, the correlation-adjusted Stouffer Z is -1.7133 (p=0.0866), consistent with valid block randomization.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Testing the counterfactual denominator `n=247` (the pre-exclusion randomised sample size in EUC plus HAP) explains all three mismatched percentages: 188/247 = 76.11% (rounds to 76%), 48/247 = 19.43% (rounds to 19%), and 114/247 = 46.15% (rounds to 46%). By contrast, other rows in the same column (`166/245 = 67.76% -> 68%`, `75/245 = 30.61% -> 31%`, `38/245 = 15.51% -> 16%`, `185/245 = 75.51% -> 76%`) were calculated against `n=245`. Additionally, Table 3 prints the Medicines mean difference as `-$3 (7 to 1)` with a missing minus sign on the lower bound (`-7 to 1`), and the Abstract reports 3-month completion as `466 (95%)` (`466/493 = 94.52%`) while Results report `466 (94%)` (`466/495 = 94.14%`).

## Falsification Checks & Alternative Explanations

Truncation rather than rounding does not explain the three Table 1 mismatches because multiple rows in the same `n=245` column (`166/245 = 67.76% -> 68%`, `75/245 = 30.61% -> 31%`, `38/245 = 15.51% -> 16%`) rounded up. Missing data also do not explain them: the Table 1 footnote discloses no missing-data denominator adjustment, category counts sum to 245, and the Results text reports 379 women among 495 enrolled (`188 + 191 = 379`).

## Limitations & Scope of Verdict

This finding is limited to three baseline Table 1 percentages in the EUC plus HAP column and minor presentation typos (Table 3 lower CI bound sign and Abstract vs Results 3-month follow-up denominator). Table 2 means and SDs were derived under multiple imputation and therefore were not subjected to discrete-score GRIM/GRIMMER testing. All primary and secondary efficacy estimates in Table 2 reproduce cleanly and remain unaffected.
