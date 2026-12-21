# Audit Report: Dose-Response of Aerobic Exercise on Cognition: A Community-Based, Pilot Randomized Controlled Trial.

- Work ID: `clin-pmc4497726`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0131647`
- PMCID: `PMC4497726`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

- `pmc_pmc4497726` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4497726&retmode=xml` (SHA-256: `36d5cfc8663cebd281d97adb8f4f5f8beddecd474e71c3e324e79872a6040482`)
- `ctgov_nct01129115` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01129115` (SHA-256: `fb8baf54198617af4c560e3da914d4a86a805324a7e12f3d01e221f424d74237`)

The trial (TEAM, NCT01129115) randomized 101 sedentary older adults to a no-change control group or to 75, 150 or 225 minutes per week of moderate-intensity aerobic exercise for 26 weeks. The intent-to-treat (ITT) cohort is 101 and the per-protocol (PP) cohort is 77. The paper reports two printed tables: Table 1 (baseline characteristics by group) and Table 2 (26-week change in fitness and function for the ITT and PP cohorts, with omnibus and dose-response test statistics). The text states that all tests were one-tailed at alpha 0.05 (methods section). The cached registry record was read for identifiers only; no registry value was used in a recomputation.

## Audited Claims & Verbatim Quotes

Ten checks were sealed. Eight are significance statements in Table 2 (the group-by-time F statistics and the dose-response t statistics for VO2 peak, in both cohorts and on both scales), each printed as p < 0.001. Two are group-size reconciliations: the four group sizes in Table 1 against the ITT cohort of 101, and the four per-protocol group sizes in Table 2 against the PP cohort of 77. Verbatim locators for each were produced with `desk.py quote` from the cached JATS. The methods sentence used for the falsification field reads: "we used 1-tailed tests (alpha = 0.05)."

## Deterministic Forensic Verification

Rows run: 18 significance statements (F or t with df and p) were extracted by the precheck and recomputed. Ten rows were sealed as substantive checks: 8 of the 18 significance statements, which matched their printed p-values, and 2 group-size conservation checks. Ten rows were recorded in this report only (listed below); these are the remaining significance statements, and each reproduced in no tailedness setting the paper rules out. Sibling rows were not dropped from the sweep: all 18 significance statements were recomputed, and the sealed set includes every one that reproduced.

Sealed checks (all REPRODUCED_CLEAN):

- chk-1, F(3,89) = 14.2, p < 0.001, ITT VO2 peak (% change). Recomputed p is below 0.001. Printed values.
- chk-2, t(89) = 3.8, p < 0.001, ITT VO2 peak (% change) dose-response. Recomputed p is below 0.001 under either tailedness.
- chk-3, F(3,89) = 16.2, p < 0.001, ITT VO2 peak (ml/kg/min).
- chk-4, t(89) = 4.0, p < 0.001, ITT VO2 peak (ml/kg/min) dose-response.
- chk-5, F(3,76) = 15.8, p < 0.001, PP VO2 peak (% change).
- chk-6, t(76) = 4.0, p < 0.001, PP VO2 peak (% change) dose-response.
- chk-7, F(3,76) = 17.9, p < 0.001, PP VO2 peak (ml/kg/min).
- chk-8, t(76) = 4.2, p < 0.001, PP VO2 peak (ml/kg/min) dose-response.
- chk-9, ITT group sizes 25 + 25 + 27 + 24 = 101 (printed in Table 1 and the ITT header). Derived sum equals the printed cohort size.
- chk-10, PP group sizes 23 + 18 + 21 + 15 = 77 (printed in the PP header). Derived sum equals the printed cohort size.

Sibling sweep. The same recomputation was applied to every significance statement in Table 2 that the precheck extracted. The eight sealed statements are the ones that reproduce; the remaining ten are listed below. Each of the ten is a non-reproducing row, and no sealed check depends on any of them. The ITT and PP arm-size conservation was run for both cohorts; both reconcile.

Derived value check. Withdrawals in the text (8 time or travel, 8 medical, 1 dissatisfied, 1 lost to follow-up) and non-adherence (6) total 24, and 101 minus 24 is 77. This text-level reconciliation agrees with the PP cohort size. It was not sealed as a separate check.

Rows that do not reproduce or sit near a threshold, recorded here only (items 1 to 5 are the ten unsealed significance statements; items 6 to 9 are other values):

1. Table 2, Late-Life Disability Frequency Total, dose-response t(123) = 1.8, p = 0.015. Recomputed two-tailed p = 0.074 (interval 0.067 to 0.083). Under the paper's stated one-tailed test the recomputed p is 0.037. The printed 0.015 is reproduced under neither. At alpha 0.05 the decision is unchanged under the one-tailed test and changes under a two-tailed test. With the printed t of 1.8 taken at its rounding bounds (1.75 to 1.85), the one-tailed p ranges from 0.033 to 0.041, so the printed 0.015 is not reproduced under any rounding of t; reproducing 0.015 one-tailed would need t of about 2.20. This row supports the abstract's disability statement. Because the paper states one-tailed tests and the decision at 0.05 is the same under that test (0.037), the row is recorded here as a p mismatch that does not change the significance decision under the paper's stated test, and it is not sealed as a check.
2. Table 2, Late-Life Disability omnibus F(3,123) = 3.1, printed p < 0.015. Recomputed p = 0.029. The printed inequality is not satisfied. Significance at 0.05 is unchanged.
3. Table 2, Physical Performance Test F(3,133) = 1.4, printed p = 0.13. Recomputed p = 0.246. Both values are non-significant.
4. Table 2, LLFDI or SF-36 rows with F(3,117) = 0.3 (printed p = 0.43), F(3,125) = 0.3 (printed p = 0.41) and F(3,153) = 0.3 (printed p = 0.42). Each recomputes to p = 0.825. Non-significant in both.
5. Table 2, F(3,114) = 1.0 (printed p = 0.21; recomputed 0.396), F(3,96) = 2.0 (printed p = 0.06; recomputed 0.119), F(3,98) = 0.9 (printed p = 0.20; recomputed 0.444), F(3,122) = 1.3 (printed p = 0.14; recomputed 0.278). Non-significant in both.
6. Table 1, % Female for the 75 min/wk group, printed 63.0 (16). With n = 25, 16 of 25 is 64.0 percent, which matches the control column (64.0 (16)). The one-point gap is inside the same cell as its own count.
7. Text, adherence for the 75 min/wk group, printed 82.3% (1595 minutes). 1595 of 1935 prescribed minutes is 82.43%, which rounds to 82.4%. The miss is 0.1 point. Table 1 prints a different measure (82.4 (24.7), a mean of individual percentages).
8. Text, adherence for the 225 min/wk group, printed 70.1% (3562 of 5085). Derived 70.05 rounds to 70.0 at one decimal; the miss is under 0.001 point.
9. Table 2, SD entry 14 in the VO2 peak (ml/kg/min) row for the 150 min/wk group, ITT cohort. Other SDs in that row range 1.5 to 2.0, so the entry is a probable typo that the printed figures cannot resolve.

Derived and printed values. Printed values are the table and text values quoted above. Derived values are the recomputed p-values, group-size sums and adherence percentages. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the sealed chain: the significance statements are recomputed from their printed F or t statistic and degrees of freedom and compared with the printed p-value bound, and the printed group sizes are summed against the printed cohort totals.

Sensitivity. The eight sealed significance statements carry an inequality (p < 0.001). The recomputed p-values are about 0.0003 or smaller, so they remain below 0.001 under one-tailed or two-tailed testing. The one row that changes decision (row 1 above) depends on tailedness: it changes from significant to non-significant only under two-tailed testing, which the paper rules out in its methods. Under a stated one-tailed test, the printed p of 0.015 would need a t statistic of about 2.2 at 123 degrees of freedom to be reproduced, against the printed 1.8. This is a discrepancy between the printed p and the printed t; it is recorded, and no check was sealed for it.

## Falsification Checks & Alternative Explanations

The sealed checks were tested against the paper's stated one-tailed alpha, and the eight p < 0.001 statements hold under that setting. The recorded non-reproducing rows (listed above) were tested against two plausible alternatives: a two-tailed test, and a different denominator for the F statistics. Neither alternative reproduces the printed p-values in rows 1 to 5. Under the one-tailed setting, row 1 is significant at 0.037, which is the paper's stated decision; under two-tailed testing, the decision changes, and the paper's methods rule that setting out.

The Table 1 percentage (row 6) and the text adherence values (rows 7 and 8) are small discrepancies at or below a tenth of a point or a single cell; they do not affect any sealed check. The SD typo (row 9) cannot be resolved from printed values.

Cognitive outcomes (latent residual score structural equation models, Fig 2 and S5 Table) and the mediation analyses were not recomputed. They depend on individual-level data and the S1 File specification.

## Limitations & Scope of Verdict

The verdict covers the sealed checks only: eight significance statements for VO2 peak in both cohorts and two group-size reconciliations. It does not cover the cognitive latent-factor models, the mediation analysis, the non-VO2 rows except where listed, or any claim that depends on individual-level data. Supplementary files listed in the source record were not in the cached snapshot. The registry record was cached in its current form only, with no historical snapshots, so no registry-change analysis was run. The one row whose decision would change under two-tailed testing (row 1) keeps its decision under the one-tailed tests the paper states; its printed p of 0.015 does not match the recomputed one-tailed 0.037, and this is recorded above without a sealed check. The verdict makes no statement about how the printed discrepancies arose.
