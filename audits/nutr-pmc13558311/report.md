# Audit Report: Anthracycline-containing versus anthracycline-free carboplatin-based regimens in early-stage triple-negative breast cancer: real-world outcomes.

- Work ID: `nutr-pmc13558311`
- Track: `nutrition-epi`
- DOI: `10.1007/s10549-026-08071-8`
- PMCID: `PMC13558311`
- Journal: Breast cancer research and treatment

## Target Work & Canonical Source Anchors

- `pmc_pmc13558311` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13558311&retmode=xml` (SHA-256 recorded in `source_snapshot.json`)
- `ctgov_nct05929768` (`clinicaltrials_json`): registry record listed in the paper's trial metadata (NCT05929768)

The target is a 2026 retrospective cohort from the Greater Plains Collaborative (GROUSE data, 10 sites) of 878 adult women with stage I to III triple-negative breast cancer who received carboplatin plus taxane (CbT, n = 362) or carboplatin plus taxane followed by anthracycline and cyclophosphamide (AC-CbT, n = 516). The outcome is pathologic complete response (pCR), dichotomized from registry response fields. All numbers in this report are printed in the paper's text or tables, or were computed by the auditor from those printed values. No value was read off a figure image; Figures 1 to 3 were not used for any number. The supplement (Supplemental Tables 1 to 4) was not retrieved, so no check depends on supplementary material.

## Audited Claims & Verbatim Quotes

Claim A (Table 1, printed): the age row reads "Mean (SD) age at diagnosis 51.2 (13.1) 54.7 (13.4) 47.7 (12.3)" for the full sample, the CbT group and the AC-CbT group, with sample sizes 878, 362 and 516.

Claim B (Table 1, printed): the pembrolizumab row gives no pembrolizumab 474 (300 CbT, 174 AC-CbT) and yes 404 (62 CbT, 342 AC-CbT), with p < 0.001. The stage row gives stage I 140, II 412 and III 326, with stage III "326 (37.1%)" and p < 0.001.

Claim C (Results text, printed): the univariate association is "odds ratio [OR] = 1.21, 95% confidence interval [CI] 0.92-1.58", and the adjusted association of pembrolizumab is "aOR = 1.97, 95%CI 1.19-3.26". The Methods state that descriptive statistics were used to summarize baseline characteristics across treatment groups.

## Deterministic Forensic Verification

Check 1 (`table_ratio_and_subgroup`, subgroup weighted mean, Table 1 age). The group Ns sum to 878 (derived), matching the printed total. The sample-size-weighted mean of the printed group means is (362 times 54.7 plus 516 times 47.7) divided by 878, which equals 50.586 (derived). Allowing each group mean its half-unit rounding interval of plus or minus 0.05 gives a weighted mean between 50.536 and 50.636 (derived). The printed total mean is 51.2, whose rounding interval is 51.15 to 51.25. The two intervals do not overlap, so the printed total mean cannot be the sample-size-weighted mean of the printed group means. The unweighted average of the two group means is exactly 51.2 (derived), which suggests the total was computed without weighting. The printed total SD of 13.1 (the text gives 13.06) also does not reconcile: the within-plus-between decomposition gives 13.22 to 13.23 (derived). The verdict recorded is RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY. This result is provisional.

Check 2 (`table_ratio_and_subgroup`, BMI subgroup row). The same mode applied to the printed BMI rows (30.53 with SD 7.18 for CbT, 29.94 with SD 7.50 for AC-CbT, total 30.19 with SD 7.37) reconciles. The weighted mean is 30.1833 (derived), and the rounding intervals overlap between 30.185 and 30.188 (derived). Result: REPRODUCED_CLEAN. This row is a control showing that the pooling arithmetic works for another variable in the same table.

Check 3 (`contingency`, pembrolizumab by regimen). The 2 by 2 table 300, 174, 62, 342 has row sums 362 and 516 and column sums 474 and 404, all matching printed values (derived). The printed p < 0.001 is consistent with the chi-square on this table (derived as a check). Result: REPRODUCED_CLEAN.

Check 4 (`contingency`, stage by regimen). The table 81, 186, 95 and 59, 226, 231 has row sums 362 and 516, column sums 140, 412 and 326, and total 878, all matching printed values (derived). Result: REPRODUCED_CLEAN.

Check 5 (`table_ratio_and_subgroup`, univariate OR). The geometric midpoint of 0.92 and 1.58 is 1.2057 (derived), which rounds to the printed 1.21. The implied log-scale SE is 0.1380 and z is 1.38 (derived). Result: REPRODUCED_CLEAN.

Check 6 (`table_ratio_and_subgroup`, adjusted OR for pembrolizumab). The geometric midpoint of 1.19 and 3.26 is 1.9696 (derived), which rounds to the printed 1.97. The implied SE is 0.2571 and z is 2.64 (derived), consistent with the printed p = 0.008. Result: REPRODUCED_CLEAN.

Discrepancies observed but not counted. Table 2 suppresses some cells (marked with asterisks) while the row and column totals still determine them, for example the no-response count for age under 40 is 12 (derived from the printed column total of 52 minus 9, 12 and 19). Several cell counts are therefore derivable despite suppression. The Results state that 41.2% received CbT and 58.8% received AC-CbT; 362 divided by 878 is 41.2% and 516 divided by 878 is 58.8% (derived), so those figures reconcile. The Discussion attributes lower absolute pCR in this cohort to differences from KEYNOTE-522 but does not report a comparison test; no finding is recorded.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The counterfactual for the age row asks what total mean would reproduce the printed group values. The sample-size-weighted mean is 50.586 (derived), and it would need to be 51.2 to match the printed total. A total of 51.2 is obtained exactly by the unweighted mean of the two group means (derived). The sensitivity to rounding is the half-unit interval for each group mean (plus or minus 0.05), which moves the weighted mean by at most 0.05 (derived). Even at the extreme of that interval, the weighted mean remains below 50.64 (derived), so rounding cannot account for a gap of 0.61 (derived).

The pooled SD is sensitive to the total mean because the between-group sum of squares depends on the distance of each group mean from the total. Using the printed total of 51.2 gives 13.23 (derived); using the weighted mean gives 13.22 (derived). Neither equals the printed 13.1, and the text's 13.06 is also not matched. The mechanism diagram shows the path from the group rows to the implied total mean and SD.

For the other checks, sensitivity to rounding was tested by the kernel's own rounding intervals. The odds-ratio and adjusted odds-ratio midpoints lie within their rounding intervals. The contingency margins are integers, so they need no tolerance.

## Falsification Checks & Alternative Explanations

For the age-row finding the falsification fields were run: the subgroup Ns and the age categories both sum to 878 (derived), and the Methods state no missing-data exclusion for age beyond the stated exclusions, so no missingness explains the gap. The rounding check uses the printed precision, one decimal for age, and the gap of 0.61 years is about twelve times the rounding interval (derived). The table and methods quote is the Table 1 age row together with the Methods sentence on descriptive statistics.

Alternative explanations: the total row could have been computed on a different denominator, for example from patients without a recorded age. The Table 1 age categories sum to 878 (derived), so a different denominator is not evident from the printed data. A second alternative is that the total row was computed from patient-level data and the group rows were rounded from a different sample. The printed BMI row reconciles arithmetically, which makes a single global sample mismatch less likely, though it cannot be excluded from printed values alone. A third possibility is a transcription or typesetting error in the total row. The text's 51.2 (13.06) matches the table's 51.2 (13.1), so the error, if present, appears in both places.

For the contingency and ratio checks, alternative explanations (different test or different adjustment) do not change the arithmetic: the printed counts and intervals are internally consistent.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 rows, the printed univariate and adjusted odds-ratio intervals, and the printed Table 1 stage and pembrolizumab counts. The age-row finding is provisional: it rests on the printed total mean and SD and on the printed group means and SDs, and the auditor did not have the patient-level data or the supplementary tables. The supplemental tables and the Fig. 1 to 3 values were not used. The Table 2 response analysis, the age-stratified pCR result, and the multivariable model's other coefficients were not reproduced, because the suppressed cells prevent a full table and the regression output is not reproduced in the printed text. The verdict is limited to arithmetic consistency of printed values, and it does not evaluate the study design or the clinical interpretation of the pCR results.
