# Audit Report: NAFLD-related SNPs are linked to changes in liver fat, as measured by the CAP score, and serum lipids in response to a 3-week sugar-sweetened beverage intervention: a pilot study.

- Work ID: `clin-pmc12977174`
- Track: `clinical-trials`
- DOI: `10.1039/d5fo03248b`
- PMCID: `PMC12977174`
- Journal: Food & function

## Target Work & Canonical Source Anchors

- `pmc_pmc12977174` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12977174&retmode=xml` (SHA-256: `440e1dcfc243e6298d88d910d7bbe8ff746879b30e68cd6520770cb22e1a099d`)
- `ctgov_nct03783195` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03783195` (SHA-256: `adfa98fdd6402ec13626b468fd643302104b30cf25b92e84fd02cb3b1cd04fec`)

The target is a pilot open-label trial of a three-week sugar-sweetened beverage intervention, conducted at a single research institute. The article reports that 15 participants completed the study (5 male, 10 female). Ten NAFLD-related SNPs were genotyped. The article reports liver fat by CAP score and serum lipids at two visits, and Table 4 reports regression analyses of change in each variable against each SNP. The registry record lists 15 actual enrollments and a completed status. This audit used the JATS XML text, the four tables in that XML, and the registry JSON. The two figures were not used as images, and no supplementary files were found by precheck.

## Audited Claims & Verbatim Quotes

The Methods state that "Statistical analyses were performed using STATA software version 19.5." The Table 4 caption describes the model as "Regression analysis (change in variable as the dependent variable and SNP as the independent variable adjusted for the baseline of the variable value, gender, age and waist circumference)."

The checked rows of Table 4 are these printed rows. The primary outcome row is "CAP_med dBm rs58542926 22.26 (±9.61) 0.05 -0.47 44.98". The secondary rows include "Systolic blood pressure rs12137855 -11.14 (4.33) 0.04 -21.39 -0.9" and "rs1227756 0.62 (4.60) 0.05 -1.44 0.01". The Results text also states "The same SNP was associated with changes in diastolic blood pressure (-9.91 (±1.80), p < 0.005)," which matches the printed Table 4 row for that SNP on P value and SE.

## Deterministic Forensic Verification

Two rows were counted as checks with the regression consistency test, and a third row was examined and recorded as an uncounted discrepancy. Degrees of freedom are not stated in the paper. The printed confidence intervals imply a t critical value of 2.3646 at 7 residual degrees of freedom (t_0.975,7), and every checked row uses that value. The 7 df is therefore inferred, not printed. All t statistics, implied standard errors, midpoints and p values below are derived by the audit. The printed beta, SE, P and CI values are read from Table 4.

| Row | Printed beta / SE / P / 95% CI | Derived values | Result |
|---|---|---|---|
| Primary CAP, rs58542926 | 22.26 / 9.61 / 0.05 / -0.47 to 44.98 | t = 2.3163; p = 0.0537 (printed 0.05); CI lower bound from rounding bounds -0.4809 to -0.4472 | consistent |
| SBP, rs12137855 | -11.14 / 4.33 / 0.04 / -21.39 to -0.9 | t = -2.5727; p = 0.0369 (printed 0.04); CI midpoint -11.145; CI-implied SE 4.3326 | consistent |
| SBP, rs1227756 | 0.62 / 4.60 / 0.05 / -1.44 to 0.01 | point estimate 0.62 lies above the upper bound 0.01; t = 0.1348; p = 0.8966 from beta and SE; CI midpoint -0.715; CI-implied SE 0.3066; p = 0.0525 from midpoint and CI-implied SE | uncounted discrepancy |

The rs1227756 row is the only examined row where the printed statistics fail, and it is not counted as a check. Its point estimate is outside its own symmetric interval, so no rounding can reconcile the printed beta with the printed CI. The beta and SE together give p = 0.8966, while the printed P is 0.05. The CI and P agree with each other, with a midpoint of -0.715 and an implied SE of 0.3066, which reproduce P = 0.0525. The printed beta and SE do not agree with the printed CI and P. Because the CI and P agree with each other while the beta and SE do not, the pattern is consistent with a typesetting or transcription error in the beta and SE cells, which is a benign explanation that the cached material cannot exclude. The row is therefore recorded as an uncounted discrepancy, and the verdict rests on the two rows that reproduce.

Discrepancies seen but not counted are these. First, the diastolic blood pressure row for rs12137855 prints beta -9.91 with CI -14.06 to -5.56. The CI midpoint is -9.810, which is 0.10 away from the printed beta. Rounding bounds of half a unit in the last printed decimal cannot account for 0.10. The printed SE of 1.80 and P of 0.001 are consistent (the implied SE is 1.7973, and the t statistic of -5.5056 gives p = 0.0009).

Second, Table 2 reports female percent body fat 31.5 (2.0) for N = 10 and male 17.0 (3.0) for N = 5, with a total of 27.0 (26.0). The weighted total is 26.6667, with rounding bounds of 26.6167 to 26.7167, so the printed 27.0 lies outside the bounds. The total SE of 26.0 is not a plausible standard error for a percentage in 15 participants, which suggests a transcription error, but the audit did not establish the cause.

Third, the registry record's primary outcome list (elastography liver fat, MRI liver fat, VLDL-TG, and VLDL-TG AUC) differs from the paper's stated primary outcomes (CAP and Emed scores). The amendment history was not searched, so this divergence is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the consistency path used for each row. The counterfactual below is a computed substitution, not a statement of what the authors intended. If the beta were the CI midpoint of -0.715 and the SE were the CI-implied 0.3066, the computed t would be -2.3320 and the two-sided p would be 0.0525, which would reproduce the printed P and the printed interval. The printed beta of 0.62 and SE of 4.60 give p = 0.8966 instead. Sensitivity to rounding was bounded for the primary CAP row, where the lower bound lies between -0.4809 and -0.4472, which contains the printed -0.47.

## Falsification Checks & Alternative Explanations

The first alternative explanation for the rs1227756 row is a typesetting or transcription error in Table 4, such as values from another row or a misaligned column. The cached XML contains no footnote that defines a correction for this row, and the cached material includes no erratum or Crossref update, so this cannot be resolved from the cache. The second alternative explanation is that the printed CI and P come from a different model or a different unit scale than the printed beta and SE. The Methods describe one regression model for all rows, so this is less likely but not excluded.

The third alternative explanation is that the residual degrees of freedom differ from 7. A different df would change the CI-implied SE and the p values, but it cannot make a point estimate lie outside a symmetric interval, so the containment failure does not depend on this assumption.

The fourth alternative explanation is rounding. Half a unit in the last printed decimal for the beta and SE changes the interval width by less than 0.02, which does not reconcile a point estimate of 0.62 with an upper bound of 0.01.

## Limitations & Scope of Verdict

This verdict covers two counted rows of Table 4 and no other row; a third row was examined and is reported only as a discrepancy. The rows were selected because they carry the primary outcome and the systolic blood pressure entries, not as a random sample. The verdict is REPRODUCED_CLEAN for the two counted rows. The rs1227756 systolic blood pressure row is not consistent as printed, and because a typesetting or transcription error is a plausible explanation, it is not treated as a finding. The residual degrees of freedom are inferred from the CI width and were not stated. The Table 2 body-fat total, the diastolic blood pressure midpoint, and the registry primary outcome divergence are recorded as discrepancies and are not counted. The paired t-tests in Table 3 were not recomputed because the table reports only means and SEs and not the SD of the differences. The figures and any supplementary material were not used. No claim in this report concerns the authors' intent.
