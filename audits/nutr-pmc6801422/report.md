# Audit Report: Impact of Wildfire Smoke on Adverse Pregnancy Outcomes in Colorado, 2007-2015.

- Work ID: `nutr-pmc6801422`
- Track: `nutrition-epi`
- DOI: `10.3390/ijerph16193720`
- PMCID: `PMC6801422`
- Journal: International journal of environmental research and public health

## Target Work & Canonical Source Anchors

- `pmc_pmc6801422` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6801422&retmode=xml` (SHA-256: `320c84a2fed95164d6f9af2007e058182254763d181740952e158acfce87ab64`)

The target is a retrospective birth-cohort study of singleton births in Colorado from 2007 to 2015. Birth certificate records were linked to ZIP-code-level wildfire-smoke PM2.5 and non-smoke PM2.5 exposure, averaged by trimester, and analysed with logistic models (preterm birth, small for gestational age, low birth weight, NICU admission, assisted ventilation, gestational diabetes, gestational hypertension) and a linear mixed model for birth weight. The canonical source is the PMC JATS XML record listed above. Its text reports 589,992 birth records, of which 535,895 met the inclusion criteria. Table 1 (descriptive statistics) prints a cohort total of 446,961 births. Table 2 (exposure and covariate descriptives) prints an N of 534,798 for gestational age. Tables 3 to 7 print odds ratios or estimates with 95% confidence intervals and p-values. No supplement was used.

Values in this report are labelled as printed (copied from the source XML), derived (recomputed by the audit code from printed values), or figure-read (none in this audit; no figure was digitised).

## Audited Claims & Verbatim Quotes

Two groups of claims were audited. The first is that the Table 1 group counts reconcile to the printed cohort total. The second is that the odds-ratio rows for second-trimester exposure and preterm birth (Table 3, adjusted: 1.132, 95% CI 1.088 to 1.178, p < 0.0001) and first-trimester exposure and gestational diabetes (Table 5, adjusted: 1.144, 95% CI 1.064 to 1.230, p = 0.0003) agree with their printed confidence intervals and p-values.

The verbatim quote for the Table 1 total row is "Total 446,961 384,525 (86.03%) 62,436 (13.97%)". The Birth Year rows include "2007 47,648 40,627 (85.27%) 7021 (14.73%)" and "2015 50,008 42,997 (85.98%) 7011 (14.02%)". The Results text states "Table 1 presents descriptive statistics for our study population." The methods text states "Logistic analyses were performed using PROC Logistic while birth weight was analyzed using PROC hpmixed." The abstract also gives the 2nd-trimester preterm result as "OR = 1.132 (μg/m 3 ) -1 [95% CI = 1.088, 1.178]; p < 0.0001". Two text percentages were recomputed from Table 1 counts and reproduce: 62.06% (238,622 of 384,525 non-preterm births with 10 or more prenatal visits) and 51.32% (32,042 of 62,436 preterm births with fewer than 10 visits).

## Deterministic Forensic Verification

Rows run: twelve Table 1 partitions were summed (Month of Birth, 12 groups; Number of Prenatal Visits, 2; Birth Year, 9; Race and Ethnicity, 3; Smoked, 2; Income, 6; Alcohol, 2; Education, 4; Asthma, 2; Age, 3; Low Birth Weight, 2; GINDEX, 6). Every partition sums to exactly 446,961 (derived). Five odds-ratio rows were recomputed on the log scale from the printed CI (derived). Two Table 4 and Table 6 rows were checked for point-in-interval containment. Four checks were sealed as substantive: chk-1 (Birth Year partition, flow), chk-2 (Mother Smoked partition, flow), chk-3 (Table 3 second-trimester adjusted OR), and chk-4 (Table 5 first-trimester gestational diabetes OR).

Sibling conservation for birth weight: each partition's printed group means and SDs were combined into an implied grand mean and pooled SD (derived, within plus between ANOVA identity). The implied grand mean ranged from 3252.70 to 3252.78 g and the implied pooled SD from 488.42 to 488.50 g across all twelve partitions. No sibling split failed. Table 1 prints no overall mean or SD, so this comparison is between partitions rather than against a printed total, and it was not sealed as a substantive check.

Percentage reproduction: every printed percentage reproduces to within 0.01 percentage point. Two cells sit at the edge of rounding. Birth Year 2007 prints 85.27% against a recomputed 85.26%, and High School prints 85.00% against a recomputed 84.99%. Both are far inside the 0.2-point tolerance and are not counted.

Odds-ratio rows (all derived from printed CIs on the log scale, Wald basis): Table 3 second-trimester adjusted gives implied midpoint 1.1321 and p about 1e-9, consistent with the printed p < 0.0001 (sealed as chk-3). Table 5 first-trimester gestational diabetes gives midpoint 1.1440 and p 0.00028, consistent with the printed 0.0003 (sealed as chk-4). Table 3 mean-over-trimesters adjusted (1.055, 1.033 to 1.078) gives midpoint 1.0553 and p about 8.6e-7, consistent with p < 0.0001 (run, not sealed).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two sealed substantive chains (Table 1 partitions to the printed total, and printed OR and CI to the printed p) and the rows left unsealed.

Rows that miss or sit near a threshold are listed here and were not counted as findings:

1. Table 4, second-trimester crude birth-weight association: printed "11.7 (-15.7, -7.8)". The printed estimate is positive while its interval is negative and lies entirely below zero. A sign of -11.7 would sit at the interval midpoint of -11.75, which is the value this audit infers. This single-cell sign discrepancy is contradicted by its own interval and is recorded only.
2. Table 6, crude assisted-ventilation row (the "Mean" row under Assisted Ventilation, Distributed Lag Model): printed "0.863 (0.841, 0.85)". The point estimate lies above the printed upper bound by 0.013, which is far outside the 0.0005 rounding tolerance. Under the audit's containment test this row fails. It is a single-cell discrepancy contradicted by its own interval and was not counted. The adjusted row in the same table reads 0.875 (0.837, 0.915) and is internally consistent.
3. Table 3, first-trimester crude: printed "0.972 (0.950, 0.995)" with p = 0.019. The recomputed Wald p is 0.016. The significance decision is unchanged because both values are below 0.05. Not counted.
4. Table 3, full-gestation adjusted: printed "1.076 (1.016, 1.139)" with p = 0.013. The recomputed p is 0.0118 to 0.0121 across the printed rounding bounds. The significance decision is unchanged. Not counted.

Table 1 also prints the income group label "$50,000-$44,999" (a range that is not ordered), which is a label discrepancy and was not counted.

Sensitivity note: the flow checks are insensitive to the rounding of the printed group means, because they test counts only. The odds-ratio checks are sensitive to the rounding of the CI endpoints at the third decimal; the tolerance used was half a unit in the third decimal for the estimate and each bound.

## Falsification Checks & Alternative Explanations

Denominator alternatives were tested for the Table 1 partitions. Each partition sums to 446,961 without any excluded or missing category being needed, because the Table 1 "Missing" rows are already included in the printed totals. The count-sum result therefore does not depend on an undisclosed exclusion.

Denominator inconsistency across tables remains open. The text reports 535,895 inclusion-criteria births. Table 2 reports 534,798 for gestational age. Table 1 reports 446,961. The gap between the text and Table 1 is 88,934 births and the gap between Table 2 and Table 1 is 87,837 births. The printed missing-covariate rows in Table 1 do not account for these gaps, and the methods text does not state a second exclusion step. This is recorded as an unresolved discrepancy rather than sealed as a finding, because the audit cannot determine which population Table 1 describes from the printed material.

For the odds-ratio rows, the benign alternative is that the p-values come from a different test than the Wald interval, such as a likelihood-ratio test or profile-likelihood CI. The methods state PROC Logistic, which reports Wald intervals by default, so the Wald recomputation is the appropriate comparison. Under this alternative the Table 3 full-gestation and first-trimester p differences could be due to a different test. Those rows are recorded but not counted, and the significance decisions are unchanged under either test.

The single-cell sign and containment discrepancies in Table 4 and Table 6 have a plausible benign explanation: a transcription or typesetting error when the table was prepared. The audit has no source data to confirm which cell is correct, so it does not decide the matter. The text does not quote either row.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text in the source JATS XML only. No supplement, raw data, or model code was available, and no model was refitted. The REPRODUCED_CLEAN verdict applies only to the four sealed substantive checks: two count-sum reconciliations of Table 1 and two odds-ratio CI and p-value checks. It does not assess the birth-weight rows, which print an estimate and CI with no se or t statistic and therefore give only containment tests, which are not substantive here. The overall run covered twelve Table 1 partitions, five recomputed odds-ratio rows, and two containment rows; four checks were sealed. Every discrepancy above is listed and none was counted as a finding. The unresolved denominator difference between the text and Tables 1 and 2 should be reviewed by a person before this audit is treated as complete. No figure was digitised and no figure-read values are used.
