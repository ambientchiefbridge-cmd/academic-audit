# Audit Report: Measuring personal beliefs and perceived norms about intimate partner violence: Population-based survey experiment in rural Uganda.

- Work ID: `clin-pmc5441576`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1002303`
- PMCID: `PMC5441576`
- Journal: PLoS medicine (2017)

## Target Work & Canonical Source Anchors

The target is a population-based randomized survey experiment in one parish of rural Uganda. Of 1,551 eligible adults enumerated, 1,334 were interviewed: 454 under the DHS-style survey variant, 441 under the intentional-violation variant and 439 under the unintentional-violation variant (Results, participant flow; Table 1). The study is registered as NCT02202824.

The canonical source is the PubMed Central JATS XML for PMC5441576 (`pmc_pmc5441576`, SHA-256 `a7598862eaee5d7edf77e5a493c633ea17956ea052ea52efa52e507e02b24cc1`), with the full text, Tables 1 to 5 and the figure legend. The ClinicalTrials.gov record for NCT02202824 is cached but was not used for any numerical check. The supplement (S1 Appendix, including Tables A to E and the sex-stratified and sensitivity estimates) was not downloaded, so every statistic that appears only there is untested.

## Audited Claims & Verbatim Quotes

The audit covers five groups of printed numbers:

1. Table 1 covariate counts and percentages by survey condition, with the per-condition denominators stated in the Results text (454, 441 and 439).
2. Tables 2 and 3, unadjusted counts and percentages for the five personal-belief and five perceived-norm items by survey condition.
3. Tables 4 and 5, adjusted odds ratios (AOR) with 95% confidence intervals and p values from the partial proportional odds models.
4. The mean age and pooled standard deviation stated in the Results text, against the per-condition values in Table 1.
5. Three chi-square statistics for the proportional odds assumption tests stated in the Methods and Results text.

Every quotation used as evidence is stored in `proof.json` as a source locator produced by the verified quotation tool, with its XPath. Table cell values are cited by position in the bundle rather than re-quoted here.

## Deterministic Forensic Verification

Rows run and sealed:

- Percentage cells: 48 printed percentages in Tables 1 to 3 (6 rows by 3 conditions in Table 1, 5 rows by 3 in Table 2, 5 rows by 3 in Table 3). Each cell was recomputed as count divided by the condition denominator and compared with its printed value at its printed decimals. 45 reproduce. Three do not (see below).
- AOR intervals: 20 AOR rows in Tables 4 and 5 were run through the log-scale midpoint check. 19 pass. One fails.
- Chi-square p values stated in the text: 3 were recomputed and reproduce.
- Mean age and pooled standard deviation: 1 weighted-mean check, which reproduces.
- Sealed checks: 13 in total (9 passing and 4 failing). The count is taken from the checks list printed by `verify`.

Failing rows, each sealed as a separate check:

- Table 2, intentional condition, "Wife neglects children": 271 of 441 is 61.45%, printed as 62%.
- Table 3, intentional condition, "Wife argues in public": 262 of 441 is 59.41%, printed as 60%.
- Table 3, DHS-style condition, "Wife does not prepare food on time": 134 of 454 is 29.52%, printed as 29%. No base of 454 or fewer gives 29% for 134.
- Table 4, unintentional condition, all five vignettes: AOR 0.29 with interval 0.11 to 0.56. The geometric midpoint of the interval is 0.2482 (0.2414 to 0.2549 across rounding bounds), which is not 0.29. The printed AOR lies inside the interval, so this is an interval-to-estimate inconsistency and not a containment failure.

Rows that sit near a rounding threshold, and reproduce: Table 1 intentional women 254 (58%, exact 57.60); intentional completed primary 108 (24%, exact 24.49); intentional more-than-primary 108 (24%, exact 24.49); unintentional married 301 (69%, exact 68.57); Table 2 unintentional neglects 55 (13%, exact 12.53); unintentional food 46 (10%, exact 10.48); Table 3 DHS refuses 143 (31%, exact 31.50); intentional food 254 (58%, exact 57.60); unintentional food 68 (15%, exact 15.49).

Items computed and found consistent: the arm-level item means in Tables 2 and 3 equal the integer item totals divided by the condition n (for example 572/454 = 1.26 and 1,144/441 = 2.59). The text percentages 454/515 (88%), 441/518 (85%) and 439/517 (85%) reproduce. The pooled standard deviation of age across the three conditions is 16.93, which matches the printed 16.9. Sex and education covariate chi-square p values recomputed from the Table 1 counts are 0.89 and 0.74.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the three failing percentages, the count that would reproduce the printed value with the printed denominator is: 272 to 275 for 62% (Table 2 intentional, n = 441; the printed 271 is one unit below the range); 263 to 266 for 60% (Table 3 intentional, n = 441; the printed 262 is one unit below); and 130 to 133 for 29% (Table 3 DHS-style, n = 454; the printed 134 is one unit above). In each case a single-digit change to the count closes the gap. These are derived values, not printed ones.

For the interval, the printed AOR of 0.29 would sit at the geometric midpoint of 0.11 and 0.56 only if the lower limit were about 0.15 (sqrt(0.15 x 0.56) = 0.2898). Alternatively, with the printed lower limit of 0.11, the upper limit would need to be about 0.76 (0.29 squared divided by 0.11 is 0.764), far from the printed 0.56. The interval, not the point estimate, is the element that disagrees with the rest of the row.

The printed p of 0.001 for the same row is also not reproduced. A Wald p implied by the printed interval is about 0.0029 (rounding range 0.0018 to 0.0045). This p is not sealed, because the standard error is derived from the interval rather than printed.

## Falsification Checks & Alternative Explanations

Denominator explanation for the two intentional-condition percentages. The Results text states that refusals and indeterminate responses to the personal-belief questions were under 2% depending on the outcome. A smaller base of 439 or 440 would reproduce both failing cells. The same base was tested against Table 1 for the same intentional participants: the education block sums to 441 (89 + 136 + 108 + 108), and the printed 108 (24%) rounds to 24% only at a base of 441. A base of 439 or 440 would give 25%. The Methods also state that "disagree" responses were "grouped together with missing and indeterminate responses and all coded as 0" for the item totals, which keeps every interviewed participant in the base. The printed means confirm this: the intentional item counts sum to 1,208 in Table 2 and 1,144 in Table 3, and only a base of 441 gives the printed 2.74 and 2.59 (440 gives 2.75 and 2.60). The smaller base is therefore not used to explain the two cells. The Table 2 and Table 3 footnotes give no item-level denominator. The three percentage failures are reported as sealed findings with this reasoning stated.

Rounding convention. None of the three failing percentages is at an exact half-unit, so half-up and half-even rounding give the same result.

Model alternatives for the interval. The Methods name robust variance corrected for village clustering and no exact, profile or bootstrap interval. A Wald interval on the log scale would be symmetric about the log of the AOR. If the authors used a different interval method that is not described, the midpoint discrepancy could be explained, but that method is not stated, so no explanation is credited.

Items that were not sealed, with the reason for each:

- Printed p values in Tables 4 and 5. Of the 20 printed p values, 19 are consistent with their intervals within rounding. The exception is the unintentional all-five row in Table 4 (printed 0.001, implied 0.0018 to 0.0045), the same row whose interval is sealed above. No kernel check can test it, because neither a standard error nor a z value is printed.
- Table 4, unintentional 1 to 5: printed p 0.07. The rounding range of the interval-implied p is 0.067 to 0.091, so 0.07 is inside it.
- Text statement that covariate chi-square p values ranged from 0.58 to 1.00. Sex (0.89) and education (0.74) reproduce from the printed counts. A marital-status chi-square recomputed from the binary married row gives 0.45, but the Methods test marital status with categories that Table 1 does not print, so the binary collapse is not the same test. Age and village chi-square tests cannot be recomputed from the printed values. The claim is not sealed.
- Omnibus Wald test (chi-square 3.98, p = 1.00) and the Spearman correlation of 0.50: the degrees of freedom and inputs are not printed.
- Three further estimates printed in the Results text were recomputed by hand and are consistent with their intervals: the women-only AOR of 0.22 (0.10 to 0.47, midpoint 0.217) and the interviewer-concordance interactions 1.04 (0.74 to 1.47, midpoint 1.043) and 1.14 (0.63 to 2.05, midpoint 1.136). The remaining interaction and sensitivity estimates are in the supplement, which was not downloaded.
- Sample-size calculation (84% power for 515 per condition): not recomputed, because the variance assumption is taken from an external survey.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in the main text and Tables 1 to 5 of the JATS XML. The supplement was not downloaded, and no raw participant data are available, so the adjusted estimates in Tables 4 and 5 cannot be re-estimated. Tests on those estimates are limited to consistency among the printed interval, point estimate and p value.

The four sealed discrepancies are small in magnitude (about half a percentage point for each percentage and 0.04 for the interval midpoint). Each is reported as a finding of arithmetic consistency only. None changes the sign of the reported effects or the statistical significance of the unintentional and intentional comparisons against the DHS-style condition, and each is classed as not affecting the headline conclusion. The verdict makes no statement about the authors' intent.

Gaps that remain: the supplementary tables, the covariate tests for age and village, the omnibus test, and the p value of the unintentional all-five row beyond the sealed midpoint check.
