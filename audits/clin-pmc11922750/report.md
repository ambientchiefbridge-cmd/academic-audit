# Audit Report: Encorafenib, cetuximab and chemotherapy in BRAF-mutant colorectal cancer: a randomized phase 3 trial.

- Work ID: `clin-pmc11922750`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-024-03443-3`
- PMCID: `PMC11922750`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is the phase 3 BREAKWATER trial, which compared encorafenib plus cetuximab with mFOLFOX6 (EC+mFOLFOX6) against investigator's choice standard of care (SOC) in previously untreated BRAF V600E metastatic colorectal cancer. The audited numbers are the 236 patients randomized to EC+mFOLFOX6 and the 243 randomized to SOC in the phase 3 portion, the 110 patients per arm in the objective response rate subset, and the data cutoff of 22 December 2023.

Canonical sources:

- `pmc_pmc11922750` (`jats_xml`): PMC full-text XML. Tables 1, 2 and 3 were read from this source, and every table check uses its table-wrap locator.
- `ctgov_nct04607421` (`clinicaltrials_json`): ClinicalTrials.gov record. It was not used for any numeric check in this audit.

Not retrieved: the table bodies of Extended Data Tables 1 to 6 and the images of Figures 1 to 3 are not present in the JATS markup used here. Statements that rely only on those items are listed below as not tested.

## Audited Claims & Verbatim Quotes

Kernel checks cover every count row of Tables 1 to 3 and every printed percentage in them: 88 count rows and 268 printed percentages across 16 sealed checks.

Text-to-table comparisons (sealed as matched checks):

1. "60.9% (95% confidence interval (CI): 51.6-69.5) versus 40.0%" (Results, Efficacy) against the Table 2 objective response rate row, which prints 60.9 (51.6-69.5) and 40.0 (31.3-49.3).
2. "49.5% of patients were female" (Results, Patients) against the Table 1 female row, Total column, 237 (49.5).
3. "The median age was 61 years" (Results, Patients) against the Table 1 median age row, Total column, 61.0 (24-84).

Compared by hand, not sealed: the Results safety percentages (for example, "nausea (51.1% in the EC+mFOLFOX6 arm versus 48.2% in the SOC arm)") match the Table 3 printed percentages, and the Results response, duration-of-response and median time-to-response values match Table 2.

Death and severity figures in the Results text:

- "40 (16.9%) deaths in the EC+mFOLFOX6 arm; 72 (29.6%) deaths in the SOC arm" (Overall survival section).
- "Overall, there were 38 (16.5%) deaths in the EC+mFOLFOX6 arm and 69 (30.3%) deaths in the SOC arm" (Safety section).
- "35 [15.2%] deaths in the EC+mFOLFOX6 arm versus 60 (26.3%) deaths in the SOC arm" (Safety section).
- "Grade 3/4 adverse events occurred in 74.0% of patients in the EC+mFOLFOX6 arm versus 61.0% in the SOC arm" (Safety section; the source table is Extended Data Table 5, not retrieved).

## Deterministic Forensic Verification

Method. For each block of Tables 1 to 3, the count rows were summed against the printed arm totals (236, 243 and 479 in Table 1; 110 and 110 in Table 2 best overall response). Each printed percentage was recomputed as count divided by the printed denominator and rounded to the printed decimals. Half-up and half-even rounding gave the same result for every printed value.

Results.

- Table 1 (baseline): 12 blocks were sealed (chk-1 to chk-12), covering 37 count rows and 107 printed percentages. Every block sums to 236, 243 and 479 across the arm and Total columns, and every row of the Total column equals the sum of its arms. All printed percentages reproduce.
- Table 1, liver metastases row: 144 (61.0), 156 (64.2) and 300 (62.6) reproduce at 61.02, 64.20 and 62.63 percent. This single row has no partition total, so it was not sealed.
- Table 2, best overall response: the six rows sum to 110 in each arm, and all 12 printed percentages reproduce (chk-13).
- Table 2, objective response rate: 67 of 110 (EC+mFOLFOX6) gives 60.9 percent, and 44 of 110 (SOC) gives 40.0 percent. The 67 and 44 are the complete plus partial response sums of the best-response rows (3 + 64 and 2 + 42) and are the values printed in the n = 67 | n = 44 row (chk-14).
- Table 2, Wilson intervals (computed by hand, because no kernel mode tests a Wilson interval): 67/110 gives 51.57 to 69.51 percent, printed 51.6-69.5; 44/110 gives 31.33 to 49.34 percent, printed 31.3-49.3. Both agree at printed precision. Not sealed.
- Table 2, duration of response (chk-15): 46/67 = 68.66, printed 68.7; 15/67 = 22.39, printed 22.4; 15/44 = 34.09, printed 34.1; 5/44 = 11.36, printed 11.4. All four reproduce on the printed n = 67 and n = 44 row. The automated count and percentage flags for these four cells had used n = 110 and are closed by the printed row.
- Table 3 (adverse events): 42 rows and 143 printed percentages, with denominators 231 (EC+mFOLFOX6) and 228 (SOC), all reproduce (chk-16).
- Matched text-to-table comparisons (chk-17 to chk-20): the objective response rates (60.9 and 40.0), the female proportion (49.5) and the median age (61 against 61.0) agree within the two half-units of their printed decimals.

Odds ratio and one-sided P value (not sealed). The Methods state that the odds ratio and the one-sided P come from a stratified odds ratio and a stratified Cochran-Mantel-Haenszel test, stratified by the baseline factors (ECOG and region). The stratum counts are not printed, so the printed odds ratio 2.443 and P = 0.0008 were not recomputed. For reference only, the crude two-by-two table (67 and 43 against 44 and 66) gives an odds ratio of 2.337, a log-scale 95 percent interval of 1.361 to 4.013, and an uncorrected one-sided P of 0.00096 (Yates 0.0015; Fisher 0.0015). These crude values are not the stated test and are not compared with the printed values. The printed 95 percent and 99.8 percent limits are symmetric on the log scale about ln(2.443), with midpoints 0.8931 and 0.8931, and both imply a standard error of 0.283.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding bounds. A percentage printed to one decimal, p, corresponds to a count n over a denominator N when n/N lies between (p - 0.05) and (p + 0.05) percent. Equivalently, the count lies between (p - 0.05) times N over 100 and (p + 0.05) times N over 100.

Values that reproduce on the randomized arm sizes (236 and 243) and values that reproduce on the safety sizes printed in Table 3 (231 and 228) are given below. These are computed bounds, not printed values.

- 16.5 percent on 236 requires between 38.82 and 39.06 deaths, so only 39 fits; the printed 38 gives 16.10 percent. 16.5 percent on 231 requires between 38.00 and 38.23, so 38 fits; 38/231 is 16.4502 percent, which rounds to 16.5 only just.
- 15.2 percent on 236 requires between 35.75 and 35.99, which contains no whole number. On 231 it requires between 35.00 and 35.23, so 35 fits (35/231 = 15.1515 percent).
- 30.3 percent on 243 requires between 73.51 and 73.75, which contains no whole number. On 228 it requires between 68.97 and 69.20, so 69 fits (69/228 = 30.2632 percent).
- 26.3 percent on 243 requires between 63.79 and 64.03, so 64 would fit; on 228 it requires between 59.85 and 60.08, so 60 fits (60/228 = 26.3158 percent).
- 40 deaths on 236 gives 16.949 percent (printed 16.9), and 72 deaths on 243 gives 29.630 percent (printed 29.6). Both fit the randomized arm sizes.
- 74.0 percent on 231 requires between 170.82 and 171.06, so 171 is the only whole count. Table 3 prints 181 (78.4 percent), and 181/231 = 78.355 percent. 61.0 percent on 228 requires between 138.97 and 139.19, so 139 is the only whole count; Table 3 prints 149 (65.4 percent). The difference is 10 patients in each arm. The text also gives grade 5 events in 4.3% and 4.4% of patients, which is 10 of 231 and 10 of 228.

## Falsification Checks & Alternative Explanations

- Denominator for the death figures. Four printed figures (38 and 69 overall; 35 and 60 disease-specific) reproduce on the safety sizes 231 and 228 and fail on the randomized sizes 236 and 243. Two other printed figures (40 and 72) reproduce on the randomized sizes. The first four are in the Safety section, whose table uses 231 and 228. The other two are in the overall survival paragraph, which refers to "all randomized patients". The two sets describe different populations, so they do not conflict.
- Grade 3/4 against grade 3 or higher. The text percentages (74.0 and 61.0) cover grades 3 and 4, and Table 3 covers grade 3 or higher, which also includes grade 5. Adding the 10 grade 5 patients per arm to 171 and 139 gives 181 and 149, the exact Table 3 counts. The figures agree.
- Stratified odds ratio. The crude odds ratio differs from the printed value, as expected when the stated analysis is stratified. This is not treated as a discrepancy.
- Automated count flags. The count and percentage flags for Table 2 duration-of-response cells assumed n = 110. The printed n = 67 and n = 44 row reproduces all four cells (chk-15).
- Median duration of response. Table 2 labels 13.9 (8.5 to NE) and 11.1 (6.7 to 12.7) as "(range)", while the Results text gives the same values as 95% confidence intervals. This is a labeling difference with no numeric test.
- Sample size. The Methods state a sample size of 235 patients per arm, while 236 and 243 were randomized. The planning figure and the enrolled counts are different quantities and are not compared.

## Limitations & Scope of Verdict

The verdict covers the 16 sealed contingency checks on Tables 1 to 3 and the four matched text-to-table comparisons. It does not cover the unsealed items above, the Extended Data Tables, Figures 1 to 3 (patient disposition, subgroup forest plot and overall survival curves), the ClinicalTrials.gov record, progression-free survival (not yet reported), or the Extended Data safety tables that the Results text cites.

The odds ratio and one-sided P value depend on stratum counts that are not printed. The death and grade 3/4 figures in the text were reconciled by hand with the printed group sizes and Table 3, and they are not sealed checks.
