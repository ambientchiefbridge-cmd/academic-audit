# Audit: Attitudes of Palestinian Undergraduate Students towards Native and Non-Native English Language Teachers (2016)

![Mechanism of the university sample-count discrepancy](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The target is a 2016 article in the Journal of Education and Practice (Vol. 7, No. 26) by three authors from Al-Quds University. The only source used is the cached open-access PDF of the article, 16 pages and about 13,000 words, in the desk cache. Its first page carries the same title as the cached priority profile, so the PDF matches the work. The profile lists no DOI or PMCID, so no JATS full text was available to cross-check. Page numbers in the quotes refer to the PDF pages.

## Audited Claims & Verbatim Quotes

The audit covers the printed numbers in the study's two sample and results blocks. Table (3.1) gives the sample distribution by gender, age, mother tongue, specialty, university, teacher-type exposure and achievement. Table (3.2) gives the percentage of listening items understood by teacher type. Results Tables 2 to 8 give group means, t and F statistics with p-values for attitudes and listening ability. Table 9 gives two Pearson correlations between attitudes and listening ability. The sample-size claim appears in several places: the abstract says 120 students, and Section 3 says 121 questionnaires were distributed and "All copies were filled out and returned".

Other quoted cells are the university row of Table (3.1), "Bethlehem University 71 59.2 ... Al-Quds University 41 40.8", the text p-value for gender differences towards native teachers, "0.494", and the Table 7 rows with F = 414.073 (df 3, 116) and F = 398.734 (df 3, 109).

## Deterministic Forensic Verification

Rows run and sealed: 45. Eleven are one-way contingency blocks from Table (3.1) and Table (3.2), 32 are nhst rows that recompute a p-value from a printed t, F or r and its degrees of freedom, and two are claim-consistency checks. Six are findings and 39 reproduce. The gender block uses the derived base 56 + 63 = 119, and the two Table 9 correlations use the derived df N minus 2, where the 2 is a constant of the test.

The university block counts 71 and 41 with printed percentages 59.2 and 40.8 on a base of 120. The count 71 gives 59.2% on that base, but 41 gives 34.2%. The printed 40.8% matches a count of 49 on the same base (49/120 = 40.8%). The printed counts sum to 112, while the other blocks sum to 119 or 120, so the row is also short by eight. The kernel result is CONTINGENCY_MARGIN_IMPOSSIBILITY, sealed as a FINDING_CONFIRMED check at severity tier 2. The change that closes it is one digit, 41 to 49. This is stated here as a finding, not a conclusion about how the value arose.

Two findings come from Table 7, which tests listening ability across four achievement levels. The native block prints df 3 and 109 (total 112), which needs 113 students. The paper gives 66 native listeners in Table (3.1), Table 6 (27 + 39) and Table 8 (32 + 34), so the within-groups df would be 62. The non-native block prints df 3 and 116 (total 119), which needs 120 students, while Table (3.1) and Table 8 give 113 and the df would be 109. The printed df of the native block equals the value expected for the 113 non-native listeners. The kernel verdict for both is DF_SAMPLE_SIZE_MISMATCH. The printed F values still reproduce p < 0.001.

Two findings are text-to-table comparisons. The text gives p = 0.494 for gender differences towards native teachers and 0.517 for non-native teachers; Table 2 gives 0.517 for native and 0.494 for non-native. The native comparison is sealed as chk-claim-gender-p; the non-native one is the mirror image. Section 3 states 121 distributed and returned questionnaires, while the Table (3.1) age row sums to 116 + 4 = 120 with no missing case, sealed as chk-claim-sample-n.

The Table 4 first row (t = 0.870, df 114, printed p = 0.387) does not: the printed t gives p = 0.3861, with a rounding interval of 0.3859 to 0.3864. The kernel verdict is MINOR_NHST_DRIFT, sealed as a FINDING_CONFIRMED check at severity tier 3. Benign alternatives were rerun: df 113 gives 0.3861, df 115 gives 0.3861, and a one-tailed test gives 0.193, so none of these reproduces the printed value. A Welch test with about 79 to 80 df would give 0.387, but the paper prints df 114, so that reading is recorded and the row stays sealed. The significance decision is unchanged, so impact is does_not_affect_headline. The Table 2 rows, the Table 3 F tests, the Table 4 rows, the Table 6 and Table 8 t values, the Table 7 F values and the Table 9 correlations were recomputed from their printed statistics. Two rows sit close to a rounding boundary: the Table 3 total-degree F of 0.310 (recomputed interval 0.8145 to 0.8217 for p; printed 0.818) and the Table 9 native correlation of -0.039 (recomputed p 0.7615, printed 0.760). Both lie inside the rounding interval.

Printed values: all counts, percentages, t, F and p values above, and the two Table 9 correlations as printed. The Table 9 p-values recompute to 0.840 and 0.762, both within the rounding of r. Derived values: recomputed p-values, the 34.2% and 40.8% percentages on base 120, and the implied count 49. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

The finding was rerun under the benign alternatives the paper does not rule out. With base 112 (the row sum), 71 gives 63.4% and 41 gives 36.6%, which fails for both cells. With base 119 (the gender block base after the one missing case), 41 gives 34.5%, which fails. With base 121 (the sample size in Section 3.1), 41 gives 33.9%, which fails. With base 120, 41 gives 34.2%, which fails. Only the count 49 on base 120 reproduces the printed 40.8%. Counterfactual summary, computed: 41/120 = 34.17%; 49/120 = 40.83%; 71/120 = 59.17%.

For the headline, the university split is used only for a research question about demographic balance. The attitude and listening analyses in Tables 2 to 8 have their own group sizes, and none of their p-values depends on the Table (3.1) cell. The abstract's findings (moderate attitudes, higher listening scores with native teachers, a university difference in listening, and no correlation between attitudes and listening) do not rest on the six sealed cells. Impact is recorded as does_not_affect_headline.

One further conflict bears on research question 7 and is not sealed. The text says "there are no statistically significance differences" in listening ability by level of achievement. Table 7 prints F = 414.073 and F = 398.734 with p = 0.000**, a very strong difference. The sentence carries no number, so no kernel check can compare the two. Either the sentence or the table is wrong as printed, and the df findings above show that Table 7 does not match the stated listening groups.

## Falsification Checks & Alternative Explanations

Alternative explanation one is a different denominator. Gender in the same table uses base 119, which is consistent with the printed "missing 1". No integer base other than about 120 makes both 59.2% and 40.8% reproduce from 71 and 41. Alternative explanation two is a percentage typo rather than a count error. That reading does not fit: 59.2% from 71 is exact on base 120, so the count 71 is consistent and the second cell is the one that changes.

The paper states its methods only in general terms, naming independent t-tests, ANOVA and Tukey tests. The nhst rows assume those tests, and the recomputed p-values match the printed ones except for the one drift noted above, so the choice of test does not change the verdicts. The Pearson label in Table 9 supports the correlation rows.

For Table 7, exclusions cannot explain the mismatch, because they lower the df and the printed df is higher than the stated groups allow. A different analysis set, such as every sampled student listening to both speakers, would give 120 in both blocks and is not what Tables 6 and 8 use. For the sample size, one unreported exclusion would close the gap; none is stated.

One cross-table count was examined and left unsealed. The Table (3.1) university split gives Al-Quds 41, while the non-native attitude block in Table 4 gives Al-Quds 46 out of 116. If the attitude respondents are a subset of the sampled students, 46 cannot exceed 41, and a corrected count of 49 would remove the conflict. The non-native listening N is 112 in Table 6 and 113 in Table 8, which one missing gender value explains.

## Limitations & Scope of Verdict

The kernel cannot recompute a two-sample t from printed group means and standard deviations, so those statistics were not sealed. The printed t for the native total degree in Table 2 (0.653) does not match a pooled t from the printed means and SDs (about 0.729, with rounding bounds that do not reach 0.653). This is reported as unsealed. Table 4 rows are identified in the check list by printed order; the first row is "Teaching the language" for non-native teachers. No figure was used, and no reagent or code artifact was present. The verdict covers the printed numbers in this PDF only. It does not assess the study design, the validity of the questionnaire or listening test, or the choice of statistical models.
