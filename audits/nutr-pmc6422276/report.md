# Audit Report: Age and cognitive decline in the UK Biobank.

- Work ID: `nutr-pmc6422276`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0213948`
- PMCID: `PMC6422276`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6422276` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6422276&retmode=xml` (SHA-256: `5a31a62868e766856d8ffc48bbcfe020aad8731665322c35c2b32781f58bedc1`)

The target is a 2019 PLOS ONE report on cognitive test scores against age in the UK Biobank, with cross-sectional regressions on baseline scores (Table 2) and mixed-model longitudinal regressions on follow-up change (Table 3). The canonical source is the PMC JATS full text listed above, cached locally. The Results state an analytic sample of 473,623 participants aged 38 to 73 years, reached by excluding 22,419 people with self-reported neurological disease from 496,042 participants who completed at least one cognitive test. Those two numbers are printed values. The subtraction (496,042 minus 22,419) gives 473,623, which is a derived value and matches the printed figure. The JATS prints three tables and one figure. Figure 1 was not used for any count; its percentage values were read from the Results text rather than from the figure image. Supplementary Tables S1 to S14 and S1 File are listed in the JATS as PDFs and were not used.

## Audited Claims & Verbatim Quotes

The baseline table header prints the six age-column sizes. The verbatim quote used as the source anchor for the denominator checks reads: "1 Baseline characteristics of study population a . Characteristic Age categories <45 (n = 49,586) 45-49 (n = 63, 062) 50-54 (n = 72,472) 55-59 (n = 85,636) 60-64 (n = 114,183) 65+ (n = 88,684)". The income and employment rows of the same table are anchored to the table-wrap for Table 1, which the JATS prints with the footnote "Values are numbers (percentages) unless stated otherwise." The analytic sample sentence reads: "The remaining 473,623 for the current analysis were of 38 to 73 years of age".

The APOE row of Table 1 is printed as "Apoe ε4 carriers 11631 (28.5) 15158 (29.1) 16989 (28.5) 19624 (28.2) 26217 (28.2) 20109 (28.2)". The Methods define the genotype variable with the sentence "APOE carriers(ε4+) and non-carriers(ε4-) were defined using genotyped or imputed genotypes for SNPs rs429358 and rs7412". No genotyped sample size is printed in the main text. The method sentence used as the falsification methods anchor for all checks reads: "Descriptive statistics across age categories for participants completing at least one of the cognitive function tests at baseline are presented in Table 1."

## Deterministic Forensic Verification

Precheck ran on the cached source and reported three tables and one figure. Its statistical-test scan covered zero tests, and its reference lookup returned HTTP 429 and checked zero references, so no reference-integrity result is claimed. Precheck recorded no retracted references, no correlation matrices, and no figure clones. Rows run: 13. Rows sealed: 13. Each row is a denominator-conservation check of the kind the kernel defines as a partition test, with the printed column size as the main-text total and the printed subgroup counts as the partition. Missing and "other/not reported" rows are printed inside the partition, so the declared missing or excluded count is zero in every row.

The 12 Table 1 rows are the income block (six bands plus "will not answer, missing") and the employment block (employed, retired, other/not reported) for each of the six age columns. The 13th row checks that the six column sizes sum to 473,623. All 13 rows returned REPRODUCED_CLEAN from the kernel. In derived terms, every income block and every employment block sums exactly to its printed column size, so the difference is 0 in all twelve blocks, and the six column sizes sum to 473,623.

Printed percentages were checked against derived percentages (printed count divided by printed column size). Derived values are labelled as derived. Income and employment percentages reproduce within 0.05 points in all but two cells. The two cells that exceed 0.05 are income 31,000 to 51,999 in the under-45 column (derived 28.145, printed 28.2, deviation 0.055) and income 52,000 to 100,000 in the 45-49 column (derived 27.046, printed 27.1, deviation 0.054). Two binary Table 1 rows also sit just past the 0.05 line: education level 4+ in the 45-49 column (derived 67.348, printed 67.4, deviation 0.052) and in the 60-64 column (derived 55.249, printed 55.3, deviation 0.051). Single-step half-up rounding to one decimal does not reproduce these four cells (it gives 28.1, 27.0, 67.3 and 55.2), and a contingency percentage check would flag them under that rule. Two-step rounding does reproduce them: each derived value rounds half-up to two decimals first (28.15, 27.05, 67.35, 55.25) and then to one decimal (28.2, 27.1, 67.4, 55.3). I applied the same two-step rule to all 78 non-APOE percentage cells in Table 1 (female, white, current smoking, six income bands, education and three employment rows, six columns each), and all 78 reproduce, so the rule is not contradicted by any other cell. These four cells are explained by that rounding scheme and are not sealed as findings.

Sibling variables were handled as follows. The female, white, current smoking, education and APOE rows are not mutually exclusive partitions in the table, so no conservation check was run on them. The income and employment blocks were run on all six age columns; none failed. The age columns are the only other split in the table.

Printed regression values in Table 2 and Table 3 were not sealed as checks. The regression kernel returns only confidence-interval containment when no standard error or t statistic is printed, and containment alone is not counted as substantive. Printed p-values were therefore not recomputed.

Discrepancies observed and not sealed as checks:

1. APOE row of Table 1. Derived percentages from the printed counts are 23.46, 24.04, 23.44, 22.92, 22.96 and 22.67 for the six columns, against printed values of 28.5, 29.1, 28.5, 28.2, 28.2 and 28.2. The gaps are 5.04, 5.06, 5.06, 5.28, 5.24 and 5.53 points. The denominator that would reproduce the printed percentages is not printed. Derived implied denominators, from the printed percentage plus or minus 0.05, are 40,739 to 40,882 (under 45), 52,000 to 52,179 (45-49), 59,506 to 59,715 (50-54), 69,465 to 69,712 (55-59), 92,804 to 93,133 (60-64) and 71,182 to 71,435 (65+). Read against the printed column sizes, the count the printed percentage implies for the under-45 column is 14,132 (derived as 0.285 times 49,586), which is 2,501 above the printed 11,631. The Methods' genotyped-or-imputed sentence makes a genotyped denominator plausible, but no genotyped count is printed to test it. No kernel in the forensic set takes a printed percentage with an undisclosed denominator, so this row is reported here and was not sealed as a check.

2. Table 3 trend row for reaction time. Model 1 is printed as 1.52 (1.43, 1.72). Its interval midpoint is 1.575, derived, so the printed estimate sits 0.055 below the midpoint. Model 2 is printed as 1.58 (1.34, 1.70). Its midpoint is 1.52, derived, so the printed estimate sits 0.06 above it. Other reaction-time and Pairs rows have estimates equal to their interval midpoints within 0.01. Printed decimals limit rounding to about 0.01, so these offsets exceed rounding. The interval method is not stated; asymmetric intervals can arise from profile-likelihood methods. Without a standard error the kernel tests containment only, and the containment check is not counted.

3. Wording. The Results text states that fluid intelligence was higher "between ages 55 and 64", while Table 2 Model 1 and Model 2 show a positive and significant estimate for the 50-54 column (0.08 and 0.05). The Abstract says 50 to 64. The Abstract range of 2.5 to 7.8 percent starts below the smallest cross-sectional value printed in the Results text for the reaction-time test (2.6 percent). These differences are in prose, not in the tables, and were not run as kernel checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual in this bundle is limited to the denominator arithmetic. For each Table 1 block, the printed subgroup counts sum to the printed column size, so changing any one subgroup count by one unit would break that block's conservation check. Under single-step rounding the two income cells at 0.055 and 0.054 points and the two education cells at 0.052 and 0.051 points would miss their printed values; under the two-step rounding described above all four reproduce. The APOE row would flag at every column if the printed denominator were the printed column size, by 5.04 to 5.53 points, which no rounding scheme explains. For the under-45 APOE column, the count that would reproduce the printed 28.5 percent at the printed column size is 14,132 (derived). The printed count is 11,631 (printed). The two values differ by 2,501 (derived).

## Falsification Checks & Alternative Explanations

Benign alternative for the APOE row: an undisclosed genotyped subset. This was checked only in outline. The implied denominators are consistent with a genotyped subset of roughly 40,700 to 93,100 people across the columns. As a share of each printed column size, the central implied denominators are 82.3% (under 45), 82.6% (45-49), 82.3% (50-54), 81.3% (55-59), 81.4% (60-64) and 80.4% (65+), derived. A near-constant fraction of about 80 to 83% in every column is what a genotyped or quality-controlled subset would produce, and it is not what a scattered transcription error would produce. No genotyped count is printed, so the alternative is supported but not confirmed, and the row stays an open discrepancy rather than a sealed finding.

Benign alternative for the income, employment and education percentages: two-step rounding (two decimals, then one). It reproduces all 78 non-APOE cells at the printed column sizes, including the four cells that single-step rounding misses, so no alternative denominator is needed.

Benign alternative for the partition sums: missing or excluded rows left out of percentages. Because the printed "will not answer, missing" and "other/not reported" rows are included in the sums and the sums equal the column sizes exactly, the conservation test does not depend on whether those rows enter percentages.

Benign alternative for the Table 3 reaction-time trend offsets: asymmetric profile-likelihood intervals. Not tested, because no standard error or likelihood profile is printed.

Benign alternative for the analytic sample: a different exclusion set. The derived subtraction and the sum of the six column sizes both give 473,623, so the printed exclusion count and the printed column sizes agree with each other. No alternative is needed to pass that row.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on the basis of 13 substantive denominator-conservation checks. It covers the descriptive count reconciliation of Table 1 and the analytic sample total. It does not cover the regression results in Table 2 or Table 3. Those coefficients were not recomputed because the underlying UK Biobank microdata are restricted, and the printed standard errors are not available for the p-value tests. Supplementary tables S1 to S14 and S1 File were not read, so supplementary denominators, the genotyped subset size for APOE, and the stratified analyses were not checked. Figure 1 values were taken from the Results text, not from the figure image. The APOE row in Table 1 remains an open discrepancy and is the main reason the verdict is scoped to the count checks. This report makes no statement about the intent of the authors or the reasons for any printed value.
