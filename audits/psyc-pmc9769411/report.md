# Audit Report: Generalisable long COVID subtypes: findings from the NIH N3C and RECOVER programmes

- Work ID: `psyc-pmc9769411`
- Track: `psych-behavior`
- DOI: `10.1016/j.ebiom.2022.104413`
- PMCID: `PMC9769411`
- Journal: EBioMedicine (2023)

## Target Work & Canonical Source Anchors

The target is a clustering study of post-acute sequelae of SARS-CoV-2 infection (long COVID) using electronic health records from the National COVID Cohort Collaborative (N3C). Patients were drawn from the data partner with the most U09.9 diagnoses, which the paper calls data partner 1, and the clustering used Human Phenotype Ontology terms and a Phenomizer-based semantic similarity. The canonical source is the PMC JATS XML record `pmc_pmc9769411`, cached locally. The text states that data partner 1 contributed 2256 patients with at least one long COVID phenotypic feature, and Table 1 gives that count as its total. The precheck found five tables, five figures, and two supplements.

Table 1 reports age, sex, and race or ethnicity by cluster for the 2256 patients. Table 2 reports pre-existing clinical features by cluster as percentages, Table 3 reports features during acute infection as percentages, Table 4 reports the generalisability test in data partners 2 to 6, and Table 5 reports recorded deaths by cluster. In the cached XML, Table 5 is held as a graphic element with only a caption in the text, so its values were not read and are not part of this audit.

The cluster sizes in Table 1 (262, 491, 334, 250, 500, and 419) sum to 2256, which matches the total. The Inpatient row total of 440 equals the sum of the six cluster counts (89, 103, 55, 38, 89, and 66). The Female row total of 1403 equals the sum of the six cluster counts (141, 268, 211, 165, 306, and 312). These sums are derived in this audit and were checked against the printed values.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 total age of 53.0 plus or minus 16.7 years, the female count of 1403 (62.2 percent) and its cluster-level distribution, the inpatient count of 440 (19.5 percent) in the total column, and the inpatient count of 89 (34.0 percent) in Cluster 1.

The Table 1 age row is quoted as "Age - mean ± SD 53.0 ± 16.7" with its cluster values of 57.7 ± 15.0, 55.1 ± 17.1, 51.9 ± 16.9, 51.7 ± 16.1, 52.1 ± 17.8, and 50.2 ± 15.2. The Table 1 total column is quoted as "1403 (62.2%)" for female and "440 (19.5%)" for inpatient. The Cluster 1 inpatient cell is quoted as "89 (34.0%)". The footnote is quoted as "by one-way ANOVA (age) or chi squared test (all others)", and the methods sentence is quoted as "Categorical variables were assessed with a chi-squared test".

The count and percentage values in Table 1 are printed. Cluster complements (for example 853 male, 173 non-inpatient in Cluster 1), weighted means, pooled standard deviations, chi-squared statistics, ANOVA statistics, and p values are derived in this audit. No value in this report was read from a figure or graphic image.

## Deterministic Forensic Verification

Four checks were run and each returned consistent results at the printed precision.

Check chk-1 (table_ratio_and_subgroup, subgroup_weighted_mean_conservation) combined the six cluster means and standard deviations for age. The derived weighted mean is 52.98, which rounds to the printed 53.0. The derived pooled sample standard deviation is 16.70, which matches the printed 16.7. A one-way ANOVA computed from the same summary statistics gives F of about 9.1 on 5 and 2250 degrees of freedom, with p of about 1.4 times 10 to the minus 8, which is consistent with the printed p below 0.001.

Check chk-2 (contingency) tested the female row across the six clusters. The derived male counts are 121, 223, 123, 85, 194, and 107, which sum to 853. The row totals 1403 and 853 sum to 2256. The derived Pearson chi-squared statistic is 48.6 with 5 degrees of freedom, giving p of about 2.6 times 10 to the minus 9, consistent with the printed p below 0.001.

Check chk-3 (contingency) tested the inpatient percentage in the total column. The count 440 over 2256 is 19.504 percent, which rounds to the printed 19.5.

Check chk-4 (contingency) tested the Cluster 1 inpatient percentage. The count 89 over 262 is 33.97 percent, which rounds to the printed 34.0.

Beyond the recorded checks, the derived chi-squared p value for inpatient status across the six clusters is far below 0.001, consistent with the printed double asterisk. The derived p value for white non-Hispanic race across clusters is about 0.021, consistent with the single asterisk, which the footnote defines as p below 0.05. The Table 4 Z-scores were also recomputed from the printed observed means and permuted means and standard deviations. For each of the five test data partners, the recomputed Z-score lies inside the range implied by the printed rounding, for example 28.44 for partner 2 against a printed 28.6 with a rounding range of 27.7 to 29.2. These consistency results are recorded here and are not separate checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows how the printed Table 1 counts and percentages feed the recorded checks, and how the Table 4 summary statistics feed the Z-score consistency test. The sensitivity question is whether any printed value, read within its rounding interval, would change a verdict.

The one Table 1 cell that does not reconcile is the Other/Unknown count for Cluster 5. The printed cell reads 35 (12.8 percent). Thirty-five over 500 is 7.0 percent, and 12.8 percent of 500 is 64, so the printed count and percentage disagree with each other. The row total of 360 and the Cluster 5 row arithmetic (377 White, 22 Black, and the remainder) both imply 101 for that cell, which is 20.2 percent. Recomputing the Other/Unknown row with 101 instead of 35 gives a chi-squared p of about 0.008, whereas the printed cell gives p of about 0.00003. Both values are below 0.05, so the significance decision does not change under either reading. Because the text and the other cells contradict the single printed cell, it is recorded as a single-cell typo and not counted.

Several Table 2 and Table 3 percentages cannot be recomputed because the paper does not print the counts behind them, and the denominators would be cluster sizes that the paper gives only in Table 1. Those percentages are recorded as not recomputable and not counted. The suppressed cells in Table 1, marked as fewer than 20, were not reconstructed.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the Table 1 Other/Unknown discrepancy is a transcription error in one cell, which the row total and the cluster row arithmetic support. A second explanation is that the Other/Unknown denominator differs from the cluster size, but the cluster sizes sum correctly to 2256 and match the other race rows, so this explanation is not supported.

A third explanation for any p mismatch is a different test, such as Dunn's test or a Fisher exact test by Monte Carlo, which the paper uses for some comparisons. The Table 1 footnote states the omnibus tests as ANOVA for age and chi-squared for the categorical rows. The recomputed p values agree with those omnibus tests, so no alternative test was needed to explain a printed value.

The Table 4 Z-scores agree with the printed rounding, so no alternative explanation is needed for them. The Table 5 deaths analysis uses a Fisher exact test by Monte Carlo, but Table 5 is an image in the cached source and was not read, so that analysis was not checked.

## Limitations & Scope of Verdict

The verdict covers the recomputable parts of Table 1 and the arithmetic consistency of the Table 4 Z-scores. The patient-level N3C data, the Phenomizer similarity matrix, the k-means output, the post hoc Dunn and pairwise chi-squared results, and the Table 5 death counts were not available or not readable from the cached source, so they were not recomputed. The supplementary tables S12 to S14 were not examined. The Table 2 and Table 3 percentages could not be checked against counts because no counts are printed.

The REPRODUCED_CLEAN verdict rests on four substantive checks: one weighted-mean and SD check on age and three percentage or chi-squared checks on Table 1 rows. One Table 1 cell is inconsistent and was recorded but not counted, as the single-cell rule requires. No discrepancy in the recomputable values changes the significance decision, so the verdict is unchanged by the uncounted items.
