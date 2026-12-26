# Audit Report: Respiratory Microbial Co-infection With SARS-CoV-2.

- Work ID: `appl-pmc7477285`
- Track: `applied-econ`
- DOI: `10.3389/fmicb.2020.02079`
- PMCID: `PMC7477285`
- Journal: Frontiers in microbiology

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS full text of the article (`pmc_pmc7477285`, `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7477285&retmode=xml`, SHA-256 `72f25fbcbe8c5953f17501484da619f1f46e438718cc332c1657289d24e26714`). The study is a cross-sectional PCR panel analysis of 12,075 symptomatic United States subjects with nasopharyngeal swabs collected between March 25 and April 22, 2020, tested for SARS-CoV-2 and 38 other respiratory pathogens. The printed SARS-CoV-2 positive count is 1,690 (the Results text states N = 1690), so the SARS-CoV-2 negative denominator is 10,385 (12,075 minus 1,690). That negative denominator is not printed as one number; it equals the sum of the printed Testing rows in Table 2 (3,748 + 6,637).

The article prints five tables. Table 1 lists the pathogen panel and carries no numbers to test. Table 2 gives gender, race, age and residence counts by SARS-CoV-2 status with row percentages. Table 3 gives pathogen counts and percentages by status. Table 4 gives counts and percentages by number of co-infections. Table 5 gives a logistic regression. The supplementary material linked from the article was not retrieved, so no claim that depends on it is tested here.

## Audited Claims & Verbatim Quotes

The audit extracted every count and percentage in Tables 2 to 4, the Results statements that repeat them, and the racial and age denominators stated in the text. Verbatim sources include the Table 2 block ("Gender Male 470 13.4 3036 86.6 3506"), the Table 4 block ("1.6 40 0.4 ≥5 70 5.7 91 1.3 ≥4 152 14.7 313 4.3 ≥3 300 32.5 1188 15.7 ≥2 448 59.0 2498 39.8 ≥1 461 86.3 3735 75.7"), and the Results sentences "with 21.1% of residential subjects being SARS-CoV-2 + compared to 10% of the outpatient subjects", "with 15.5% of Caucasian subjects and 12.6% of the African American subjects found to be SARS-CoV-2+", and "the elderly group (age ≥62 years) had a SARS-CoV-2 infection rate of 18% compared to 8.4%".

Eleven checks are sealed as findings and six as clean. The findings are: the Caucasian row of Table 2 (15.2%); the racial share sentence (12.4%); five Table 4 rows (≥1 to ≥5, both groups); three text-to-table comparisons (15.5% against 15.2%, 21.1% against 20.3%, 18% against 18.8%); and the stated age difference (11.4 years against printed means of 72.4 and 60.6). The clean checks cover the gender, African American, age and residence rows of Table 2, the ≥6 row of Table 4, and all fourteen cells of Table 3. The age rows sum to 12,030 of 12,075 subjects and 1,677 of 1,690 SARS-CoV-2 + subjects; this is described below and is not a finding.

## Deterministic Forensic Verification

Every percentage was recomputed as count divided by the row or column denominator, then rounded to the printed decimals. Printed values are the counts and percentages as set in the article. Derived values are the recomputed percentages, cumulative sums and the 10,385 negative denominator. The text values were read directly from the Results and Discussion. No value was read off a figure image; the article has no figures.

Table 2 row percentages reproduce for gender (13.4, 86.6, 13.5, 86.5), African American (12.6, 87.4), age (8.4, 91.6, 18.8, 81.2) and residence (20.3, 79.7, 10.0, 90.0). The Caucasian row does not: 652 / 4,304 = 15.1487%, printed 15.2. The one-way racial share sentence also misses: 619 / 5,015 = 12.3430%, printed 12.4. Chi-square p-values recomputed from the printed 2 x 2 counts are 0.91 for gender and 0.095 for race (both consistent with the printed NS), and below 1e-56 for age and residence (consistent with p < 0.0001). These p-values are not sealed as checks.

Table 3 reproduces for all fourteen SARS-CoV-2 - and SARS-CoV-2 + percentages, using 10,385 and 1,690 as column denominators. The all-subjects column reproduces on 12,075 (for example 4,387 + 937 = 5,324 = 44.1%). The "Difference" column is a relative change; computed from the unrounded counts it gives 91.8 (printed 90) for K. pneumoniae, -45.6 (printed -45) for hMPV and -49.3 (printed -50) for AdV, while computed from the printed one-decimal percentages it gives 90.0, -44.8 and -50.0. The printed values lie inside the rounding bounds of the printed percentages (82.9 to 97.4 for K. pneumoniae, -47.5 to -42.1 for hMPV, and -57.1 to -42.1 for AdV), so those differences are not counted. The AdV p-value (printed 0.04) reproduces under Fisher's exact test (0.04499); Pearson chi-square gives 0.0451 and the Pearson value would print as 0.05. The hMPV p-value (printed 0.0017) does not reproduce: Pearson gives 0.00179, Yates 0.00235 and Fisher 0.00126. Neither row could be sealed, because the count of negative subjects without the pathogen needs a three-term derivation that the source-binding format cannot express.

Table 4 is the main defect. The printed percentages equal cumulative sums of the printed count column read as exact counts: 461 + 448 + 300 + 152 + 70 + 27 = 1,458 = 86.3% of 1,690, and 3,735 + 2,498 + 1,188 + 313 + 91 + 40 = 7,865 = 75.7% of 10,385. Read as cumulative counts, the same column fails every row from ≥1 to ≥5: for example 461 is 27.3% of 1,690, not 86.3%. The ≥6 row reproduces in both groups (27 / 1,690 = 1.6%; 40 / 10,385 = 0.4%). The Results text confirms the exact-count reading: it gives the share with a single co-pathogen as 27.3% and 36.0%, which are 461 / 1,690 and 3,735 / 10,385. The row label ≥1 therefore describes the percentage but not the count printed beside it.

The Results sentence on age prints means of 72.4 and 60.6 years and a difference of 11.4 years. The printed means differ by 11.8 years, and rounding allows only 11.7 to 11.9.

Table 5 is a logistic regression with odds ratios and confidence intervals but no printed standard errors or t statistics. Its statistics are therefore not substantive for regression_consistency. The K. pneumoniae p (chi-square 8.68, p = 0.0032, printed 0.003) and the others (all p below 0.0001) are consistent with the printed statistics, but no check was sealed for them.

Counts checked: Table 2 (eight rows and two totals), Table 3 (seven rows, fourteen cells), Table 4 (six rows, twelve cells), the three text comparisons and the age difference. Checks run: 17 in proof.json. Sealed as clean: 6. Sealed as findings: 11. Each finding lists its tier and headline impact in proof.json.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each Table 4 row, the printed percentage would be reproduced by the count in the same row if the count column held cumulative totals. Under that reading the printed percentages imply cumulative counts of 1,457.6 to 1,459.3 for SARS-CoV-2 + at ≥1 and 7,856.3 to 7,866.6 for SARS-CoV-2 - at ≥1. The exact-count column sums to 1,458 and 7,865, which lie inside those ranges, so the percentages reproduce once the N column is read as exact counts. The alternative reading (exact counts under cumulative labels) reproduces every printed percentage within rounding, so the percentages are consistent with the count column and the defect is in the labels and the count column's correspondence to them.

For the race rows, the printed 15.2% for Caucasian subjects needs a count of at least 652.06 on 4,304, so a count of 653 (653 / 4,304 = 15.1719%) would print 15.2%. The printed 12.4% for African American subjects needs at least 619.35 on 5,015, so a count of 620 (620 / 5,015 = 12.3629%) would print 12.4%. Each shortfall is a one-subject change, which is consistent with a single-cell rounding or transcription slip rather than a different denominator.

For the three text comparisons, the Table 2 values would have to read 15.5, 21.1 and 18.0 to match the text. The table counts give 652 / 4,304 = 15.15%, 953 / 4,701 = 20.27% and 1,206 / 6,414 = 18.80%. None of the text values reproduces from any printed count, so the text values are the ones that differ.

The age rows are 45 subjects short of the full sample (12,030 against 12,075) and 13 short of the SARS-CoV-2 + total (1,677 against 1,690). Subjects without a recorded age would account for both gaps.

## Falsification Checks & Alternative Explanations

Table 4 could be read as containing cumulative counts with a printed error in its N column. That reading fails the printed percentages, so the defect would still be present. Table 4 could also be a case of an undisclosed denominator: the 1,690 SARS-CoV-2 + and 10,385 SARS-CoV-2 - denominators are the only ones that reproduce Table 3, and the Methods state that the panel was run on the samples. The percentages are therefore not explained by a different denominator.

The three text-to-table differences were tested under matched population, endpoint and adjustment. The Results paragraphs describe the same subjects as Table 2, with unadjusted row shares, so the text values are not a different quantity. The age comparison uses a whole-number text value (18%), and the comparison allows the full 0.5-point half-unit for it; the 0.8-point gap still exceeds that tolerance.

The age-block shortfall is consistent with missing data and is not a finding. Age, gender and race came from the test requisition forms, and the paper reports that gender (10,816 subjects) and race (N = 5,015) were incomplete. It does not state how many subjects had a recorded age, so the 45-subject gap cannot be tested against a printed number.

Not sealed, with reasons. (1) The Table 3 p-values for hMPV and AdV, for the binding reason given above. (2) The Results statement that "the lower confidence intervals for all variables were above 1" conflicts with the Table 5 gender interval (0.93 to 1.18). This is a qualitative statement, not a printed number, so it is listed here. (3) The HHV4-plus-HHV6 percentages in the text (25.4% and 12.8%) have no printed counts and cannot be recomputed. (4) The Methods define age groups as over 62, 19 to 61 and under 19, while Table 2 prints under 62 and 62 or over; the groups do not match and the text cannot be reconciled to the table. (5) The Table 3 Difference column differences are inside the rounding bounds of the printed percentages, as stated above.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in Tables 2 to 4, the Results sentences that repeat them, and the stated age difference. It does not cover Table 5 beyond the statements above, the supplementary material (not retrieved), the Discussion's clinical interpretation, or any figure, since the article has none. Chi-square p-values were recomputed from the printed 2 x 2 counts. The regression statistics were not recomputed because their standard errors are not printed. The denominator for the SARS-CoV-2 negative group (10,385) is derived from printed Table 2 rows, not printed as a single number.

The findings are sealed as recomputation discrepancies in the printed values. None of the sealed defects changes the direction of the headline comparison (co-infection is more frequent in SARS-CoV-2 + subjects, with percentages of 86.3% and 75.7%). The sealed defects are labelling, rounding and text-to-table differences, and the verdict does not characterise the cause of any difference.
