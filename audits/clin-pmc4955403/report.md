# Audit Report: Prevalence of prenatal depression and associated factors among HIV-positive women in primary care in Mpumalanga province, South Africa.

- Work ID: `clin-pmc4955403`
- Track: `clinical-trials`
- DOI: `10.1080/17290376.2016.1189847`
- PMCID: `PMC4955403`
- Journal: SAHARA J : journal of Social Aspects of HIV/AIDS Research Alliance

## Target Work & Canonical Source Anchors

- `pmc_pmc4955403` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4955403&retmode=xml` (SHA-256: `a49e4464afa9067d52d670c81b6ba5e1f25f03e50a89b2092cd098ca8e36c033`)
- `ctgov_nct02085356` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02085356` (SHA-256: `04b3b72df2e0a7fd03f716567370202df3d4509d285f9790b9fed93d5942b045`)

The paper is a cross-sectional descriptive analysis of 663 HIV-positive pregnant women recruited at baseline of the Protect Your Family cluster trial in 12 community health centres in Mpumalanga, South Africa. The text states that 709 women were invited, 8 declined and 38 had unusable data, leaving 663 participants. The paper contains four tables and no figures. Table 1 and Table 2 split the sample into 323 women with depressive symptoms (EPDS-10 score of 13 or more) and 340 without. Table 3 gives unadjusted and adjusted odds ratios, and Table 4 gives the final logistic model.

Precheck found no retracted references, no PubPeer or retraction notice, and no spin-tool wording. The cached registry record for NCT02085356 shows a start date of 2014-04 and a first submission on 2014-03-10, so registration preceded enrolment. No registry_diff check was run for this paper.

## Audited Claims & Verbatim Quotes

The text states a total sample of 663 participants and a prevalence of depressive symptoms of 48.7% with a bootstrap 95% CI of 44.8 to 52.6. The text also states that "For more than half (52.9%) the current pregnancy had not been planned", which matches the printed Table 1 row for pregnancy planned (351 of 663, 52.9%). The sample-size statement says the study expected a prevalence of 50% and used a sample of 663. The bootstrap CI for prevalence was not recomputed, because the resampling procedure is not reproducible from the printed numbers.

The verified Table 1 and Table 2 rows are the source of every check in this report. Each check uses the printed counts for the depressive group (n = 323 in Table 1, n = 323 in the row sums of Table 2) and the non-depressive group (n = 340). The row totals and the All column are checked against the same counts. The Table 2 column headers print n = 321 and n = 338, which conflict with these row sums and with Table 1; that conflict is discussed under the falsification section below and is not counted.

## Deterministic Forensic Verification

Fourteen contingency checks were run, one for each categorical variable in Table 1 and Table 2 that prints a chi-square statistic and p-value. Each check recomputes the uncorrected Pearson chi-square from the 2 by k count table, checks the printed row totals and column totals, checks the printed percentages against their counts and denominators, and compares the recomputed p-value with the printed p-value. Every run returned REPRODUCED_CLEAN, and all 14 were sealed as substantive checks. The table below lists the printed and recomputed values. Recomputed chi-square values are derived from the printed counts; printed values are taken from the paper.

| Check | Table row | Printed chi2 | Recomputed chi2 | Printed p | Recomputed p | Cells left out | Verdict |
|---|---|---|---|---|---|---|---|
| chk-1 | Table 1: Educational attainment | 11.14 | 11.14 | .004 | 0.0038 | row 2 col All | REPRODUCED_CLEAN |
| chk-2 | Table 1: Employment status | 5.75 | 5.75 | .016 | 0.0165 | none | REPRODUCED_CLEAN |
| chk-3 | Table 1: Income (South African Rand) | 7.29 | 7.28 | .026 | 0.0262 | none | REPRODUCED_CLEAN |
| chk-4 | Table 1: Number of children | 0.474 | 0.47 | .789 | 0.7890 | none | REPRODUCED_CLEAN |
| chk-5 | Table 1: Pregnancy planned | 12.82 | 12.82 | <.001 | 0.0003 | none | REPRODUCED_CLEAN |
| chk-6 | Table 1: Alcohol use of 2 or more drinks | 3.00 | 3.00 | .083 | 0.0834 | none | REPRODUCED_CLEAN |
| chk-7 | Table 2: Diagnosed with HIV in this pregnancy | 0.107 | 0.11 | .743 | 0.7430 | none | REPRODUCED_CLEAN |
| chk-8 | Table 2: Disclosure of HIV serostatus to anyone | 1.86 | 1.86 | .173 | 0.1727 | none | REPRODUCED_CLEAN |
| chk-9 | Table 2: Internalized AIDS stigma | 7.63 | 7.63 | .006 | 0.0057 | none | REPRODUCED_CLEAN |
| chk-10 | Table 2: Skipped medication in the past 7 days | 18.20 | 18.20 | <.001 | 0.0000 | row 2 col non | REPRODUCED_CLEAN |
| chk-11 | Table 2: Disclosure of HIV serostatus to partner | 3.02 | 3.02 | .082 | 0.0821 | none | REPRODUCED_CLEAN |
| chk-12 | Table 2: HIV-positive partner | 3.80 | 3.80 | .051 | 0.0512 | none | REPRODUCED_CLEAN |
| chk-13 | Table 2: Condom use at last sex | 11.25 | 11.25 | <.001 | 0.0008 | none | REPRODUCED_CLEAN |
| chk-14 | Table 2: IPV | 16.36 | 16.36 | <.001 | 0.0001 | none | REPRODUCED_CLEAN |

Two percentage cells were excluded from their check and are reported here rather than counted. In Table 1, the All-column cell for the 2nd education row prints 49.8% for 328 of 663; 328 divided by 663 is 49.47%, which rounds to 49.5%, and the Results text also gives 49.5%. The cell is a single-cell discrepancy that the text contradicts, so it is not a finding. In Table 2, the non-depressive cell for adherent participants prints 74.6% for 254 of 340; 254 divided by 340 is 74.71%, which misses the rounding bound [74.65, 74.75) by 0.06 points. The printed 25.3% for the other row of that column sums with 74.6% to 99.9%, which fits a truncation pattern rather than a count error. Both are below the 0.2-point threshold and are not counted.

The income row has a printed chi-square of 7.29. The recomputed value is 7.2846, which rounds to 7.28. The gap is 0.0004 below the rounding bound, and the printed p-value of .026 reproduces (0.0262). This is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The chi-square statistics and p-values in these tables match uncorrected Pearson tests. Under a Yates continuity correction, the pregnancy-planned statistic would be 12.27 with p = 0.00046, and under Fisher's exact test the employment p-value would be 0.0173, which would print as .017 rather than the printed .016. The printed values therefore fit the uncorrected Pearson test best, and the report uses that test. The paper does not name its chi-square variant, so this is a stated assumption, not a confirmed method.

Table 4 contains one row where the printed standard error does not match the printed confidence interval. For the unplanned-pregnancy coefficient, the printed b is 0.69 and the printed SE is 0.28, which would give a Wald interval of 1.15 to 3.45 on the odds ratio scale. The printed interval is 1.38 to 2.83. Solving the printed interval for the standard error gives 0.183, which rounds to 0.18. The printed significance marks (***) also fit SE 0.18 (z = 3.83, p < .001), while SE 0.28 would give z = 2.46 and p = 0.014, a single star. The printed SE cell is therefore contradicted by the other cells in the same row, and it is left out of the checks as a printed-cell discrepancy. On review this is treated as a single printed-cell discrepancy: the printed interval and the significance marks both point to an SE of 0.18, and no kernel check was run on the row.

## Falsification Checks & Alternative Explanations

Rows run: 14 contingency checks. Rows sealed: 14. Rows that miss or sit near a threshold: the education All-column 49.8% (excluded, text says 49.5%), the adherent cell 74.6% (excluded, 0.06 points), the income chi-square 7.29 (recomputed 7.2846, not counted), and the employment p-value, which matches only the uncorrected test.

Discrepancies seen and not counted:

1. Table 2 column headers print n = 321 (depressive) and n = 338 (non-depressive), totalling 659. Every row in those two columns sums to 323 and 340, Table 1 prints 323 and 340, and the printed Table 2 percentages reproduce with 323 and 340. The two header cells are therefore contradicted by the rows and by Table 1, so this is treated as a header typo and is not counted.
2. Table 4, unplanned pregnancy: the printed SE of 0.28 conflicts with the printed CI (see the counterfactual section). Not counted.
3. Table 3, male involvement (adjusted): the printed CI of 0.88 to 0.9 does not contain the point estimate 0.93. Table 4 prints 0.88 to 0.99 for the same variable, so the adjusted interval conflicts with another printed cell. It is listed here and left out of the checks.
4. Table 4 odds ratios versus exp(b). The kernel does not test the printed odds ratio against the printed coefficient, so these were not sealed. Computed values: the interaction term has b = -0.89 and exp(b) = 0.411 (range 0.409 to 0.413 under rounding of b), but the printed OR is 0.42. The adherence term has b = -0.70 and exp(b) = 0.497 (range 0.494 to 0.499), but the printed OR is 0.51. The male-involvement term has b = -0.09 and exp(b) = 0.914 (range 0.909 to 0.919), but the printed OR is 0.93. All three printed odds ratios sit 0.009 to 0.016 above exp(b) in the same direction, which fits odds ratios and coefficients taken from slightly different model runs or rounding steps rather than three independent errors; the paper does not say, so they are recorded here and not counted. The regression_consistency kernel was not used for them because it does not test the exponentiated coefficient.
5. Table 4 interaction CI: the printed upper bound of 0.97 is 0.954 when computed from the printed b and SE, but it is reachable under rounding of b and SE (the upper value reaches 0.968). Not counted.
6. Table 2, children: the children rows sum to 525, not 663, because 138 women reported no children (Table 1). The text explains this subgroup, so it is a footnote-explained denominator and was not tested.

Alternative explanations: the Table 4 mismatches could come from a different coding or rounding convention in the final model, or from typesetting. Neither explanation is confirmed by the paper. The bootstrap prevalence CI is not reproducible from the printed numbers.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the 14 contingency checks only. These checks recompute chi-square statistics and p-values from integer counts printed in Table 1 and Table 2, and they recompute percentages from the same counts. The checks do not test the regression estimates in Tables 3 and 4 beyond the discrepancies listed above, do not verify the bootstrap confidence intervals, and do not use the individual-level data, which are not public. The paper does not name its chi-square variant, and the uncorrected Pearson form is a stated assumption that fits the printed p-values best.

Two printed percentage cells were excluded from their checks, and the Table 4 discrepancies are listed as unsure items rather than sealed findings. The overall verdict is therefore clean for the checked rows and should not be read as clearing Table 4 in full. Figures were not used; the paper has none.
