# Audit Report: Urinary phthalate exposures and risk of breast cancer: the Multiethnic Cohort study.

- Work ID: `nutr-pmc8025373`
- Track: `nutrition-epi`
- DOI: `10.1186/s13058-021-01419-6`
- PMCID: `PMC8025373`
- Journal: Breast cancer research : BCR

## Target Work & Canonical Source Anchors

The audited paper reports a nested case-control study within the Multiethnic Cohort (MEC) of urinary phthalate metabolites and breast cancer risk. The canonical source is the PMC JATS full text, retrieved as `pmc_pmc8025373` (SHA-256 recorded in the bundle's source snapshot). The JATS metadata gives a publication date of 2021-04-06, with receipt on 2020-11-30 and acceptance on 2021-03-15.

The design section describes 1032 breast cancer cases and 1030 matched controls. Table 1 prints column N values of 1032 for cases and 1030 for controls, and the Table 2 headings repeat the same totals. The bundle lists no ClinicalTrials.gov identifiers (the registry identifier list is empty).

The parsed JATS full text contains five tables (Tables 1 to 5) and one figure, the DEHP metabolism scheme. The figure was not used for any value in this audit.

## Audited Claims & Verbatim Quotes

Claim 1, Table 1 race/ethnicity. The printed rows for cases and controls are "Japanese American 478 46.3 478 46.4 White 274 26.6 273 26.5 African American (AA) 48 4.7 49 4.8 Latino 77 7.5 76 7.4 Native Hawaiian (NH) 155 15.0 154 15.0" (table `Tab1`).

Claim 2, Table 1 age at urine collection. The printed rows are "≤ 64 487 47.2 470 45.6 65-74 376 36.4 387 37.6 75+ 169 16.4 173 16.8" (table `Tab1`).

Claim 3, Table 1 smoking status. The printed rows are "Smoking status Never 578 56.0 618 60.0 Former 315 30.5 300 29.1 Current 133 12.9 104 10.1 Missing 6 0.6 8 0.8" (table `Tab1`).

Claim 4, Results text on the Hawaii share. The Results state: "The majority of participants (86%) were from Hawaii, who donated overnight (875 cases, 873 controls) or first morning urines (8 cases, 8 controls)." The Table 1 counts for Hawaii are 883 cases and 881 controls, which equal the sums in this sentence (875 + 8 and 873 + 8). This claim re-expresses Table 1 values and was not tested as a separate check.

Claim 5, Results text on the BMI means. The Results state that cases had "higher BMI at urine collection (27.0 ± 5.6 vs 26.0 ± 5.6 kg/m 2)". Table 1 prints "27.1 ± 5.6" for cases. This is a discrepancy that is not counted (see Deterministic Forensic Verification).

## Deterministic Forensic Verification

Three contingency checks were run with the desk contingency kernel. Each used a category-by-group matrix (cases and controls), the printed column N values (1032 and 1030) as reported column totals, and every printed percentage at one decimal.

Check `chk-1-table1-race-ethnicity-count-sum` used five race/ethnicity categories. Case counts sum to 1032 and control counts sum to 1030. All ten printed percentages reproduce at one decimal. Verdict: REPRODUCED_CLEAN.

Check `chk-2-table1-age-count-sum` used three age categories. Case counts sum to 1032 and control counts sum to 1030. All six printed percentages reproduce at one decimal. Verdict: REPRODUCED_CLEAN.

Check `chk-3-table1-smoking-count-sum` used four smoking categories, including Missing. Case counts sum to 1032 and control counts sum to 1030. All eight printed percentages reproduce at one decimal. Verdict: REPRODUCED_CLEAN.

Printed values are the cell counts, column N values and percentages in Table 1, and the Results sentence quoted under Claim 4. Derived values are the category sums and the recomputed percentages. No value was read from a figure image.

Discrepancies seen but not counted:

1. Mean BMI, cases. Table 1 prints 27.1 ± 5.6 kg/m2 for cases. The Results text prints 27.0 ± 5.6. The two printed values cannot both be roundings of one underlying mean, because 27.1 requires a mean of at least 27.05 and 27.0 requires a mean below 27.05. The difference is 0.1 unit, which is below the 0.2-point tolerance, so it was not counted.

2. Waist-hip ratio case counts in Table 1 and Table 5. Table 1 prints 384 cases with WHR below 0.854 and 457 cases with WHR at or above 0.854, with 191 missing. Table 5 prints 116 cases in the low-WHR stratum and 117 cases in the high-WHR stratum. The Table 5 sums are internally consistent: 35 + 41 + 40 = 116 and 23 + 47 + 47 = 117. Control counts match between the two tables (475 and 471). The Table 1 and Table 5 footnotes both state that the WHR subset includes subjects with WHR information before diagnosis, so the same definition is attached to both tables. The case count difference is 841 minus 233, which equals 608. The paper does not reconcile this difference. Because the two tables describe the same definition, the mismatch could not be assigned to an exclusion the paper discloses, and it was not counted as a finding. It is reported here so the scope of the WHR subgroup can be checked against the authors' data.

3. Phthalic acid CI upper bound. Table 4 prints OR 1.59 (95% CI 1.01 to 2.48) for HR-negative cases above the median. The Results text prints 1.59 (95% CI 1.01 to 2.46). This is a single-digit difference in one CI bound, consistent with a typographical error, and it was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the arithmetic chain from printed counts to category sums to printed percentages. A percentage printed to one decimal is reproduced when the exact count divided by the column N lies within 0.05 point of the printed value. Under the kernel tolerance, a row flags only when the derived and printed values differ by more than 2 times that half unit, which is more than 0.1 percentage point.

All three checks reproduce every printed value, so no row flags. The closest margins are in the smoking-status control percentages. For example, 104/1030 is 10.097 percent, which prints as 10.1 with a margin of 0.003 point, and 8/1030 is 0.777 percent, which prints as 0.8 with a margin of 0.023 point. These margins are small, but the printed values sit inside the half-unit bound.

For Discrepancy 1, the two printed BMI means cannot both round from one underlying mean, so the gap is a text-to-table inconsistency of 0.1 unit. No sensitivity threshold was derived for it because it is not counted.

For Discrepancy 2, the Table 1 WHR case counts exceed the Table 5 case counts by 268 in the low-WHR stratum (384 minus 116) and by 340 in the high-WHR stratum (457 minus 117), 608 in total. The Table 5 odds ratios depend on exposure and covariate models that the bundle does not contain, so the effect of this difference on those odds ratios was not computed.

## Falsification Checks & Alternative Explanations

The required falsification field for each REPRODUCED_CLEAN contingency check is the methods quote. The quote used is: "The majority of participants (86%) were from Hawaii, who donated overnight (875 cases, 873 controls) or first morning urines (8 cases, 8 controls)". The quote describes the Table 1 composition and is consistent with the printed column sizes.

Alternative explanation for the three clean checks: the control group size could differ from 1030 in the rows and the printed percentages could be computed on a different base. The printed category counts sum exactly to 1032 and 1030 in each row set, and every printed percentage reproduces on those bases. A different base would be required for all printed percentages in a row set at once, which the data do not show.

Alternative explanation for the BMI difference: the text could have been taken from an earlier version of the table or from a different analysis subset. The paper does not state the subset used for the text value, so the cause cannot be established from the bundle.

Alternative explanation for the WHR counts: the Table 1 WHR case count could include cases with WHR measured after diagnosis, while Table 5 applies the stated restriction. The Table 1 footnote states the same restriction, so this explanation conflicts with the printed footnote. Under either reading, the paper does not state which set of cases the Table 1 WHR rows describe. This is why the discrepancy is reported without a verdict.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers three checks: the Table 1 race/ethnicity, age-at-urine-collection and smoking-status count sums. These are the only substantive checks in this bundle. The verdict does not cover the odds ratios, confidence intervals, P trend values or heterogeneity tests in Tables 2 through 5. Those values depend on conditional logistic regression and unconditional logistic regression with covariate adjustment, and the analysis data were not available, so they were not recomputed.

The Table 4 P values were not recomputed from the printed confidence intervals in this audit. The discrepancies listed above were not counted as findings. The supplementary tables were not reviewed. The reference-level check was not run, because the precheck reports no external registry or reference lookups for this paper.

No funding or conflict-of-interest claim was tested. The precheck reports one funding group, and the funding statement was not compared against the author disclosures.
