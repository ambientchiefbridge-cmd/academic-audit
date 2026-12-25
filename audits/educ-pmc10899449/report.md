# Audit report: educ-pmc10899449

- Work ID: `educ-pmc10899449`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2024.1302402`
- PMCID: `PMC10899449`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

The target is a 2024 cross-sectional study of 412 typically developing preschool children aged 3 to 6 years, which uses agglomerative hierarchical clustering to group children into four profiles of physical-motor development (PMD) and compares the profiles on sex, prematurity, body measures and participation in extracurricular physical activity. The canonical source is the PMC JATS full text cached for this audit (`pmc_pmc10899449`, SHA-256 `2bfb7b0116e894fd5caccd2a6397243751fb2f817dc71d066648c23dde65e275`). The article lists no supplementary file. Figure image files were not downloaded. The source record lists one handling editor and a 2024 publication date in Frontiers in Psychology. No retraction, expression of concern or newer version was found by the prior-scrutiny lookup.

## Audited Claims & Verbatim Quotes

Each claim below was tested against the printed numbers that support it. Quotations were taken from the cached full text with the quote tool.

1. Table 8, sex, prematurity and extracurricular rows: the printed counts by cluster reproduce the printed chi-square P values (sex P = 0.145; prematurity P = 0.066; extracurricular P below 0.001), and the cluster counts sum to the printed cluster sizes of 121, 129, 107 and 55.
2. Table 6, sex, weight and extracurricular rows: the printed counts and percentages reproduce over the printed cluster sizes.
3. Table 6, prematurity rows: the printed percentages 3.39, 5.26, 7.61 and 15.00 do not reproduce over the cluster sizes of 121, 129, 107 and 55. They do reproduce over the non-missing totals of 118, 95, 92 and 40. Table 8 footnote a states: "The valid percentage is used, excluding missing values." The Methods section states: "There were 67 missing values."
4. Table 1, present-study Cronbach's alpha values: four central estimates (0.83 for Original LAT, 0.88 for Right LAT, 0.86 for Balance and 0.86 for Motor Execution) are printed with intervals that do not contain them. The Right LAT interval is printed with its lower bound above its upper bound (0.89 to 0.80).
5. Table 4, Table 5, Table 6, Table 7 and Table 10: cluster means against the overall means, post-hoc differences against their standard errors and t values, intervals against their means, and degrees of freedom against the number of children measured.
6. Results, pairwise prematurity tests: "clusters 2 and 4 (Chi-Square = 3.57, p < 0.05)".
7. Results, Cluster comparisons: "No statistically significant differences were found concerning sex (p = 0.145) nor concerning prematurity (p = 0.066)." This sentence agrees with Table 8.

## Deterministic Forensic Verification

Thirty checks were run and sealed. Eleven reproduce: the three Table 8 chi-square results, three sets of Table 6 percentages, and the Table 4 cluster means for five of the six motor measures, which combine to the overall means in Table 2. Nineteen do not reproduce.

- Table 1, four checks: the alpha estimates for Original LAT, Right LAT, Balance and Motor Execution fall outside their own 95% intervals.
- Table 4, Balance: the four cluster means combine to 3.603, against 3.86 in Table 2. The Cluster 3 mean is printed as 2.46. A value of 3.46 gives 3.863 and also fits the three Table 5 differences that involve Cluster 3 (1.2, 0.66 and 1.18; the printed 2.46 implies 2.20, 1.66 and 0.17).
- Table 6, three checks: the Cluster 2 age mean (50.60) lies outside 41.66 to 46.99, the Cluster 3 age mean (48.18) is below its printed lower limit of 52.35, and the Cluster 1 height mean (105.78) lies outside 97.07 to 102.65. The Cluster 1 height interval is the same as the Cluster 4 height interval.
- Table 6 and Table 7, two checks: Cluster 2 weight is 17.44 in one table and 17.69 in the other, and Cluster 2 height is 104.86 and 105.26. The Table 6 values combine to the overall means given in the text (17.10 and 103.72).
- Table 8, one check: 103 and 26 of 129 are printed as 79.85% and 20.15%, against 79.84% and 20.16%.
- Prematurity, Cluster 2 against Cluster 4: the chi-square of 3.57 reproduces, but its p value is 0.059, not below 0.05.
- Table 5, motor execution, Cluster 1 against Cluster 2: a t value of 1.0 is marked p < 0.001. The p value is 0.32.
- Table 5, three checks of difference, standard error and t: 1.84 with standard error 1 and t = 18.8 (balance), 0.96 with 0.09 and t = 11.6, and 0.84 with 0.11 and t = 8.1 (right laterality).
- Table 10, three checks: the F tests for weight, height and BMI are printed with 408 error degrees of freedom, while Table 6 shows 334 children with body measures, which gives 330. The printed effect sizes (0.04, 0.10 and 0.04) fit 330 and not 408.

The prematurity percentages in Table 6 were not sealed as a kernel discrepancy. Their denominators are not printed, so the kernel cannot bind them, and the valid-percentage basis is documented by Table 8 footnote a. The hand check is as follows: 4/118 = 3.39, 5/95 = 5.26, 7/92 = 7.61 and 6/40 = 15.00. The four totals sum to 345, which equals 412 minus the 67 missing values.

The chi-square P values were recomputed from the Table 8 counts with the kernel's uncorrected chi-square. The recomputed values are 0.145 for sex, 0.066 for prematurity and 0.00037 for extracurricular participation, and each agrees with the printed value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The four Table 1 discrepancies share one form: an estimate outside its own interval. The diagram lists all four. A correction that replaced each printed interval with an interval containing its estimate would not change any cluster count, percentage or chi-square value in the paper, because the Table 1 values are not used in the cluster analysis. The headline finding, that cluster membership is associated with extracurricular participation, rests on Table 8 and Table 6, both of which reproduce. The Table 1 discrepancies do not affect the headline finding, although they do affect the reliability evidence the paper reports for the instrument.

The Cluster 3 balance mean has a consequence in the text. The Results state that in Profile 3 "Balance stood out most negatively, followed by left laterality". That order holds with the printed 2.46. With 3.46, left laterality (2.77) would be the lowest score in that profile. The analysis of variance for balance (F = 217.27) also fits 3.46: recomputing F from the printed means and SDs gives about 437 with 2.46, while the other five measures reproduce within about 1%.

The two pairwise results marked significant would become non-significant. The paper already describes the prematurity comparison as unreliable, and the Discussion limits the prematurity difference to Clusters 1 and 4, which reproduces (chi-square 6.79, p = 0.009). For the Table 10 tests, the three results stay significant with 330 degrees of freedom.

If the prematurity percentages in Table 6 were instead computed over the cluster sizes, the printed values would be 3.31, 3.88, 6.54 and 10.91. The text repeats the value 3.39% for the high-PMD cluster, which supports the valid-percentage reading. The percentages are therefore treated as a presentation issue. Table 6 does not carry the footnote that Table 8 carries, and a reader of Table 6 alone could not reproduce these values.

## Falsification Checks & Alternative Explanations

Several benign explanations were tested before any item was scored. For the Table 1 intervals, a printed interval for a different statistic or a different sample could explain the mismatch. No footnote, caption or Methods sentence gives such a basis, so the containment test was applied as printed. The same holds for the Table 6 intervals, which were also rebuilt from the printed SDs and counts. The rebuilt intervals are 48.83 to 52.37 for Cluster 2 age, 46.23 to 50.13 for Cluster 3 age and 104.78 to 106.78 for Cluster 1 height.

For the pairwise tests, a multiple-comparison adjustment or a continuity correction would raise the p values, so neither explains the printed significance marks. For Table 10, missing body measures are shown in Table 6 and no imputation is described. For the Table 5 ratios, the full rounding range of each difference and standard error was used, so rounding does not explain the three gaps. Two of them are small and could reflect one unit in the last digit of the standard error.

Two statements in the text were compared by hand and have no sealed check. Participation in Profile 3 is described as higher than one-fifth, while Table 8 prints 17.76%. Table 9 is described as showing differences between all clusters except 2 and 3, while the Cluster 3 against Cluster 4 comparison is not in the table and gives chi-square 3.28, p = 0.07, from the Table 8 counts. For the Table 6 prematurity percentages, the rounding explanation was rejected because the printed values differ from the exact values by 0.08 to 4 percentage points, far beyond rounding. The valid-percentage explanation fits all four cells exactly, and it is documented in Table 8.

The Table 8 chi-square P values were tested against two versions of the statistic. The uncorrected statistic reproduces each printed P value. No continuity correction was printed or needed, so no alternative was scored. For the Table 6 sex, weight and extracurricular rows, the cluster sizes were the only denominators tested, and each reproduces, so no alternative denominator was needed.

The Results sentence on Cronbach's alpha values describes them as acceptable and excellent. That description is a verbal judgment and was not tested by the kernel. It is reported as inconclusive and is not counted in the verdict.

## Limitations & Scope of Verdict

The verdict covers the thirty sealed checks on the cached full text: Tables 1, 2, 4, 5, 6, 7, 8 and 10 and the pairwise prematurity result in the text. It does not cover the figures, which were not downloaded, and the article lists no supplementary file. The Table 1 values that lie inside their intervals were recorded as untested, because containment alone is not a substantive test. The raw data were not available, so the cluster analysis was not re-run, and the cluster fit indices in Table 3 were not recomputed. The checks show which printed numbers disagree. They do not establish how any of them were produced, and where a replacement value is given above it is the value that fits the other printed numbers, not a confirmed correction. The impact on the headline finding is recorded as none, because the four profiles, their sizes and the association with extracurricular activity reproduce from the printed counts.
