# Audit Report: Cognitive, functional, and social disparities in patients receiving dialysis: a multi-site survey.

- Work ID: `appl-pmc12864511`
- Track: `applied-econ`
- DOI: `10.3389/frhs.2025.1688966`
- PMCID: `PMC12864511`
- Journal: Frontiers in Health Services

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC12864511, retrieved from NCBI E-utilities and pinned in the source snapshot as `pmc_pmc12864511` (SHA-256 `8fc81be3421c833bd75eb0900ae8e263f69217c7c66e4c533e291d2d177eb7ab`). The study is a cross-sectional online survey of 962 completed responses from dialysis patients at a multi-site provider, fielded from April 1 to May 1, 2024, in English and Spanish. The paper reports descriptive statistics, Spearman correlations, chi-square tests, and logistic regressions on social needs, functional mobility, and cognitive items, with insurance type as the main grouping variable.

The XML lists seven tables and five figures. The audit used the three count-and-percentage tables (Table 1 demographics, Table 2 insurance frequencies, Table 3 unmet social needs by insurance type) and the printed statistics in the Results text. Tables 4 to 7 (logistic regression odds ratios) were screened for internal impossibilities only and were not recomputed. Figure images were not read, and no value in this report was taken from a figure image.

## Audited Claims & Verbatim Quotes

Table 1 prints race/ethnicity and education counts with percentages for N = 962. Table 2 prints insurance counts with percentages for n = 938, stated in the table header. Table 3 prints, for each insurance type, counts and row percentages across four bands of unmet social needs (0, 1-2, 3-4, 5+). The Table 3 row for Medicaid reads "Medicaid 29 (60%) 8 (17%) 10 (19%) 2 (4%)", the Medicare row reads "Medicare 220 (47%) 119 (27%) 90 (21%) 23 (5%)", and the private-insurance row reads "Private Insurance 186 (67%) 76 (21%) 36 (10%) 6 (2%)". The Table 3 footnote reads "test of association p < 0.05."

The Results text, in its stratification paragraph, states that "respondents with private insurance reported markedly fewer unmet needs, with 61.2% experiencing no unmet needs." The Discussion states that private-insurance patients "had the fewest unmet needs (67%)." These two statements about the same cell are not consistent with each other.

## Deterministic Forensic Verification

Four checks were run. Checks 1 to 3 are count-sum reconciliations of Tables 1 and 2. Check 1 (race/ethnicity, eight categories including "Did not answer") sums to 962, and the printed percentages reproduce from that denominator at the printed precision. Check 2 (education, six categories including "Did not answer") sums to 962, and its printed percentages reproduce. Check 3 (insurance type, five categories) sums to 938, the denominator printed in the Table 2 header, and all five printed percentages reproduce. These three checks are verified as clean.

Check 4 tests the Table 3 row percentages against the printed counts. The Dual Eligible row (32, 25, 22, 11 out of 90) and the None/Uninsured row (1, 1, 1, 1 out of 4) reproduce. The Medicaid, Medicare, and private-insurance rows do not. I recomputed the Medicaid row as 59.2%, 16.3%, 20.4%, and 4.1% of 49, against printed 60%, 17%, 19%, and 4%. I recomputed the Medicare row as 48.7%, 26.3%, 19.9%, and 5.1% of 452, against printed 47%, 27%, 21%, and 5%. I recomputed the private-insurance row as 61.2%, 25.0%, 11.8%, and 2.0% of 304, against printed 67%, 21%, 10%, and 2%. The Medicaid 60% and 19% cells, the Medicare 47% and 21% cells, and the private-insurance 67%, 21%, and 10% cells each miss their integer rounding bound by more than 0.2 percentage point. The kernel returned CONTINGENCY_MARGIN_IMPOSSIBILITY for this table. I excluded only the Medicaid 17% cell (exact 16.3%) and the Medicare 27% cell (exact 26.3%) from the check input, because each misses its bound by less than 0.2 point.

No single denominator reproduces the printed percentages for the Medicaid, Medicare, or private-insurance rows. Using the Table 2 private total of 343 in place of 304 does not remove the private-row mismatch: 186 of 343 is 54.2%, not 67%, and 76 of 343 is 22.2%, not 21%. The finding is therefore recorded as FINDING_CONFIRMED on the table level. The check was run with the printed counts as given.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram sets the printed Table 3 percentages beside the values I recomputed from the printed counts. The mismatch is largest in the private-insurance row. If the printed counts were the wrong values, the printed percentages would reproduce from some other counts; I did not attempt to infer alternative counts, because that would require assumptions the paper does not state. If the printed percentages were the wrong values, the counts would stand. The paper's text agrees with the counts in one place: the 61.2% figure in the stratification paragraph equals 186 of 304. That agreement is the reason I treat the 67% in the table and the Discussion as the value that does not reproduce, but the audit does not establish which value is in error.

The sensitivity of the finding to rounding is small for the cells that are counted. The private 67% cell would need its underlying ratio to fall between 66.5% and 67.5%, which corresponds to a denominator between 276 and 279, far from 304. The Medicaid 19% cell would need a denominator between 51.3 and 54.1 to round to 19%, well away from the printed 49. Neither is a sub-0.2-point miss.

## Falsification Checks & Alternative Explanations

Several alternative explanations were considered. The first is a denominator that excludes respondents who did not answer the social-needs items. For the Medicaid, Medicare, and private rows, no integer denominator from one to 3,000 reproduces all printed cells, so this explanation does not account for the mismatch. The second is the 39-person gap between the Table 2 private total (343) and the Table 3 private row sum (304). That gap is not disclosed, and it is recorded below as a discrepancy, not as a counted check. The third is a row-transcription error in one cell. The mismatch spans three rows and multiple cells, so a single-cell typo does not account for it. The fourth is a whole-row duplication. The Table 3 rows are distinct, so none is a copy of another.

The chi-square test printed in the Table 3 footnote is consistent with the counts. Recomputed from the Table 3 counts as a 5 by 4 table, the uncorrected chi-square p-value is about 3 times 10 to the minus 5, which satisfies the printed inequality p < 0.05. The expected counts in the None row are below 5, so this test is only a rough guide.

Discrepancies not counted, because they fall under the exclusion rules or are not reproducible with confidence: (a) the Medicaid 17% and Medicare 27% cells, each under 0.2 point from their bounds; (b) the sentence "51.0% experienced two or more mobility limitations (n = 485)", where 485 of 962 is 50.4% and 51.0% reproduces with a denominator of 951; (c) the sentence "12.2% ... overlapping" which reproduces as 71 of 582 respondents with any difficulty, not of the full sample; (d) the abstract figure "33.0% of Dual-eligible participants reporting three or more unmet needs", where Table 3 gives 33 of 90, or 36.7%; (e) the Results and Figure 5 caption "15.9% (n = 100)", which does not reproduce from 100 of 962 (10.4%) or 100 of 582 (17.2%); (f) the Results "326 (33.6%)", where 326 of 962 is 33.9%; (g) Table 4 Medicare social-interaction odds ratio 1.214 printed with a confidence interval of (1.432, 1.439), which does not contain its point estimate; (h) Table 6 difficulty-planning odds ratio 11.371 printed with an interval of (0.742, 2.895); (i) Table 7 toilet-chair odds ratio 0.373 printed with an interval of (1.57, 0.883); (j) the stratification paragraph's Medicare-only figures (17.7% with two or more unmet needs and 9.7% with five or more, where Table 3 gives 5.1% for five or more) and its Dual-eligible figures (25.0% with two or more and 12.0% with five or more, where Table 3 gives 12.2% for five or more), none of which reproduce from the Table 3 bands.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED. It rests on one table-level check, the Table 3 row percentages, and on three count-sum checks that reproduce. The finding concerns the arithmetic of the printed table, not the study's conclusions or the quality of the survey. The authors' underlying data were not available, and the dataset is stated to be held by the dialysis provider. The verdict does not extend to the logistic-regression odds ratios in Tables 4 to 7, which were screened for impossible intervals only, nor to the chi-square tests in the text, nor to the figures. The discrepancies listed above were not counted and remain open. The paper's own limitations section states that the survey instrument was not validated for these domains, and that bears on how far the reported counts can be interpreted, though it does not explain the arithmetic mismatch in Table 3.
