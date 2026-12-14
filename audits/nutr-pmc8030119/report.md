# Audit Report: Red meat intake and risk of coronary heart disease among US men: prospective cohort study.

- Work ID: `nutr-pmc8030119`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.m4141`
- PMCID: `PMC8030119`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

The target is a prospective cohort analysis of red meat intake and total coronary heart disease (CHD) among US men, published in BMJ in 2020. The printed analysis population is n=43 272 (printed in the Table 1 and Table 2 captions). The canonical source anchor is the JATS XML full text, `pmc_pmc8030119`, retrieved from the NCBI efetch endpoint and recorded in the bundle source snapshot (SHA-256 `02377c0ca276069bc7d2f2cc16e97027e76b93c1ca7bc1c7b6c19b581606e8e6`). The precheck reported four tables, one figure, and one supplement reference. The S3 figure portfolio sweep and lab sweep were not used for this audit.

The paper reports hazard ratios for fifths of total, unprocessed, and processed red meat intake (Table 2), dairy-substitution hazard ratios (Table 3), and fish-substitution hazard ratios stratified by follow-up period (Table 4). Each hazard ratio is printed with a 95% confidence interval. Table 1 reports baseline characteristics for three of the five fifths in each exposure group. Values in this report are labelled as printed (read directly from the XML table cells), derived (computed by the auditor from printed values), or figure-derived (none were used).

## Audited Claims & Verbatim Quotes

The text states that, for an increment of one serving per day, total red meat was associated with a higher risk of CHD. The verbatim sentence, produced by `desk.py quote`, reads: "For an increment of one serving per day, total red meat was associated with a 12% (95% confidence interval 6% to 18%) higher risk of CHD." The 12% and the 6% to 18% range are the printed per-serving hazard ratio of 1.12 (1.06 to 1.18) from the multivariable adjusted model 2 in Table 2, expressed as percentages above 1. The auditor derived the percentage form by subtracting 1 from each printed value.

The methods quote used for the four checks is: "Age adjusted and multivariate adjusted Cox proportional hazard models were used to estimate hazard ratios and 95% confidence intervals across the fifths." Each check's source locator is the verbatim table row containing the checked hazard ratio and confidence interval, produced by `desk.py quote`.

The four checked estimates are the per-serving multivariable adjusted model 2 hazard ratios for total red meat, 1.12 (1.06 to 1.18), unprocessed red meat, 1.11 (1.02 to 1.21), and processed red meat, 1.15 (1.06 to 1.25), each from Table 2, and the Table 4 entry for dark meat fish substitution in the follow-up period of 2000 or later, 0.56 (0.33 to 0.95), with printed P value 0.03.

## Deterministic Forensic Verification

The check type used is `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint`, with `decimals` set to 2 and `ci_level` set to 0.95. For a ratio estimate with a symmetric log-scale interval, the geometric mean of the lower and upper limits should equal the point estimate. The kernel compares the derived midpoint with the printed estimate and flags a row only when the two differ by more than twice the half-unit of the printed precision.

Check chk-1 (Table 2, total red meat, multivariable adjusted model 2, per serving). Printed: 1.12 (1.06 to 1.18). Derived midpoint: 1.1184 (derived). Derived range allowing for rounding of each printed limit and of the estimate: midpoints between 1.1134 and 1.1234 (derived). The printed 1.12 lies inside that range. Result: reproduces.

Check chk-2 (Table 2, unprocessed red meat, multivariable adjusted model 2, per serving). Printed: 1.11 (1.02 to 1.21). Derived midpoint: 1.1109 (derived), with rounding range from 1.1059 to 1.1160 (derived). Result: reproduces.

Check chk-3 (Table 2, processed red meat, multivariable adjusted model 2, per serving). Printed: 1.15 (1.06 to 1.25). Derived midpoint: 1.1511 (derived), with rounding range from 1.1461 to 1.1561 (derived). Result: reproduces.

Check chk-4 (Table 4, total red meat, dark meat fish, follow-up 2000 or later). Printed: 0.56 (0.33 to 0.95), P 0.03. Derived midpoint: 0.5599 (derived), with rounding range from 0.5542 to 0.5656 (derived). The Wald P implied by the printed interval is 0.0316 (derived), which is consistent with the printed 0.03 at two decimals. Result: reproduces.

Additional arithmetic was run on every hazard ratio with an interval in Tables 2, 3 and 4 (derived), outside the counted checks. Every printed estimate lay within two times the printed half-unit of its derived midpoint, and every printed P value in Tables 3 and 4 lay inside the range implied by the rounding of its printed estimate and limits (derived). Those extra rows are not counted as checks.

Table 1 count-sum reconciliation was not possible. Only the first, third and fifth fifth columns are printed for each exposure group, so the column denominators cannot be summed to n=43 272 from the printed cells. Table 1 percentage checks are recorded in the discrepancy list below and are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the three steps: the canonical XML source, the four midpoint checks, and the verdict. No counterfactual was required because no check flagged. For each checked estimate, the value that would have had to be printed to reproduce the midpoint exactly is the derived midpoint rounded to two decimals, which equals the printed value in all four checks (derived).

Discrepancies that were seen but not counted, following the audit rules for rounding and single-cell differences:

1. Table 1, third fifth of total red meat (n=8331), White ethnicity: printed 7393 (95). The count divided by the denominator is 88.74 percent (derived). The printed percentage would correspond to a count near 7914 (derived). The other eight White ethnicity cells in the row reproduce within rounding (derived). This is a single-cell discrepancy and is not counted.
2. Table 1, percentages that miss their rounding bound by less than 0.01 point (derived): current smoker, fifth of total red meat (1166 of 8640, printed 14), miss 0.0046 point; history of diabetes, fifth fifth of total red meat (302 of 8640, printed 4), miss 0.0046 point; family history of CVD, third fifth of total red meat (958 of 8331, printed 12), miss 0.0008 point; family history of CVD, first fifth of processed red meat (1494 of 11069, printed 14), miss 0.0028 point. These are below the 0.2 point threshold and are not counted.
3. Table 2, event counts: total red meat quintile events sum to 4455 (derived), while the unprocessed and processed quintile events each sum to 4456 (derived). The same cohort is printed for all three exposures. A one-event difference cannot be assigned to a specific cell from the printed values, so it is not counted.
4. Table 3, total red meat: the rows for total milk and skimmed milk print identical hazard ratios, confidence intervals and P values (0.90 (0.85 to 0.96), 0.002). The whole row, including the test statistic, is repeated. Under the audit rules this is not counted as a cloned-tuple finding.
5. Table 2, age-adjusted total red meat: the third and fourth fifths both print 1.15 (1.04 to 1.27). The repeated tuple is internally consistent (derived midpoint 1.1493) and is not counted.

## Falsification Checks & Alternative Explanations

Required falsification fields for REPRODUCED_CLEAN, `methods_quote`, are present for each check. No defect verdict was reached, so the defect falsification fields for `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` were not required.

The alternative explanations considered for the discrepancies above were: a typographical error in one printed cell, a different denominator for the Table 1 percentages (for example, a denominator that excludes missing ethnicity), and rounding of the printed percentages. The single-cell Table 1 mismatch in item 1 has no denominator that reproduces the printed 95 percent within the rounding bound (derived), but the other cells in the row reproduce, so a single typographical error in the count or the percentage is the simplest explanation. The auditor cannot determine which printed value was typed incorrectly. The one-event difference in item 3 could arise from a single cell error or from an unreported exclusion in one exposure analysis; the paper does not state whether the quintile analyses shared one complete case set.

The repeated tuples in items 4 and 5 are consistent with printed values that were correct as printed. The paper does not state that the Table 3 rows for total and skimmed milk are distinct analyses with identical results, and the auditor does not assert that they are not.

## Limitations & Scope of Verdict

The verdict covers the printed hazard ratios, confidence intervals and P values checked above and the discrepancies listed in this report. It does not assert that the analysis is correct or incorrect. The audit used only the JATS XML full text cached in the desk. The supplement file and the S3 figure were not analysed. The one figure in the paper was not read, so no value in this report is read off a figure image.

Table 1 cannot be reconciled to the full analysis population because only three of five fifth columns are printed for each exposure group. The count-sum and denominator reconciliation check was therefore not available. The four counted checks are midpoint symmetry checks on printed ratio estimates and are the only substantive checks used for the verdict, which meets the minimum of two substantive verified checks.

The auditor did not recompute the Cox models, did not have the cohort data, and did not verify the hazard ratios against the underlying person-time. The verdict is limited to the arithmetic consistency of the printed values.
