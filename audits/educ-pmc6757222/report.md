# Audit Report: GenBio-MAPS: A Programmatic Assessment to Measure Student Understanding of Vision and Change Core Concepts across General Biology Programs

- Work ID: `educ-pmc6757222`
- Track: `education-policy`
- DOI: `10.1187/cbe.18-07-0117`
- PMCID: `PMC6757222`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC6757222 (`pmc_pmc6757222`, SHA-256 `1e210c235e56bfe40802e203f18e07dc773d873d5e19f513996b6b18dc0a1ad2`). The article reports a multi-institution assessment of undergraduate biology students. The abstract states data from more than 5000 students at 20 institutions. The methods state that the final data set consisted of 5175 responses. The JATS body contains five printed tables: Table 1 (institution and course demographics), Table 2 (student self-reported demographics), Table 3 (a linear mixed-effects model on overall percent correct), Table 4 (items with the highest normalized differences) and Table 5 (items with the lowest normalized differences). Tables 4 and 5 contain item-level percentages without counts, so they were not used for conservation or regression arithmetic.

The precheck found one supplement file and seven figure blobs. The supplement and figures were not analyzed in this bundle. The precheck surfaced no retraction, expression of concern or public-scrutiny notice for the target DOI. The reference-level retraction scan returned HTTP 429 and checked zero references, so the reference scan is incomplete.

## Audited Claims & Verbatim Quotes

Sample size, from the methods: "In total, the final data set consisted of 5175 responses, which we estimate represents 65% of the eligible students enrolled in the courses."

Institution count, from the abstract: "Data from more than 5000 students at 20 institutions".

Table 1, control and region rows, printed as counts and percentages: Public 15 (75%), Private 5 (25%), Mid-Atlantic 2 (10%), Midwest 10 (50%), Northwest 3 (15%), Southwest 5 (25%).

Table 2, course time point and class standing, printed as counts and percentages: Beginning of introductory series 2425 (47%), End of introductory series 1832 (35%), Advanced 918 (18%); First year 2049 (40%), Sophomore 1319 (25%), Junior 1011 (20%), Senior 796 (15%).

Table 3, coefficient rows: Male 3.04 (SE 0.29, df 4764.9, t 10.4); Took AP Biology 2.71 (SE 0.30, df 4787.1, t 9.2). The methods sentence describing the model reads: "We generated a linear mixed-effects model to control for sampling variance and estimate the contributions that various factors make to overall scores (Table 3)."

## Deterministic Forensic Verification

Printed values are the counts, percentages, estimates, standard errors, t values and degrees of freedom in the JATS tables and text. Derived values were computed from them in Python. The 5175 denominator and the 20-institution denominator are printed in the text, not derived.

Denominator conservation (mode `denominator_conservation`), six substantive checks sealed:

- chk-1, Table 2 course time point. Subgroup counts 2425 + 1832 + 918 = 5175, equal to the printed 5175. Percentages recomputed: 46.86, 35.40, 17.74, which round to the printed 47, 35 and 18. Reproduced.
- chk-2, Table 2 class standing. Subgroup counts 2049 + 1319 + 1011 + 796 = 5175. Percentages recomputed: 39.59, 25.49, 19.54, 15.38, which round to the printed 40, 25, 20 and 15. Reproduced.
- chk-3, Table 1 control. Counts 15 + 5 = 20, matching the printed 20 institutions. Percentages 75.0 and 25.0 reproduce.
- chk-4, Table 1 region. Counts 2 + 10 + 3 + 5 = 20. Percentages 10, 50, 15 and 25 reproduce.

Regression consistency (point estimate, standard error and t statistic), two substantive checks sealed:

- chk-5, Table 3 Male. Point t = 3.04 / 0.29 = 10.483. Rounding-bound range from the half-unit grid on beta and SE is [10.288, 10.684]. The printed 10.4 has a window of [10.350, 10.450], which overlaps the bound range. Reproduced.
- chk-6, Table 3 Took AP Biology. Point t = 2.71 / 0.30 = 9.033. Rounding-bound range is [8.869, 9.203]. The printed 9.2 has a window of [9.150, 9.250]. The overlap is narrow, between 9.150 and 9.203. Reproduced, but near the edge of the bound range.

Rows run and sealed. Denominator conservation: 9 Table 2 splits and 3 Table 1 splits were run by hand, and the four splits whose subgroups sum exactly to the printed denominator (Table 2 time point and class standing, Table 1 control and region) are sealed as chk-1 to chk-4. The Table 1 Carnegie classification row (2 + 3 + 7 + 3 + 5 = 20, percentages 10, 15, 35, 15, 25 summing to 100) was also run and passes; it is not sealed as a separate check because its verbatim locator contains encoded category labels. Regression consistency: all 10 Table 3 coefficient rows were run by hand, and 2 are sealed as chk-5 and chk-6. Total rows run: 22. Total rows sealed: 6.

Rows that miss or sit near a threshold: Table 3 AP Biology (t bound overlap 9.150 to 9.203, narrow). Table 3 Class standing (point t 3.348, bound range [3.255, 3.444], printed 3.4, passes but near the lower edge). Table 3 URM (point t -4.558, bound range [-4.624, -4.494], printed -4.5, passes near the edge). Table 2 sibling splits that sum below 5175 are listed under the discrepancy section below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that the checks test is a single shared denominator. Table 2 is printed as a set of mutually exclusive partitions of the 5175 responses, and the course time point and class standing partitions sum exactly to that total. If a subgroup count were misplaced, the partition would fail to sum to 5175. Both partitions sum to 5175, so no misplacement is indicated for those two rows.

The printed GPA row in Table 2 is the one cell pair that does not reproduce. The count 1748 corresponds to 33.78% of 5175 (and 34.73% of the 5033 nonblank responses). The printed percentage is 43. For 1748 to equal 43% under rounding, the denominator would need to lie between 4018 and 4113. No denominator in the paper lies in that range. The other GPA cells reproduce: 2896 is 55.96% of 5175, printed 56, and 362 is 6.99%, printed 7. The GPA percentages as printed (43, 56, 7 and less than 1) sum to 106, which cannot be a partition of any denominator. Read against the printed total of 5175, the single cell 1748 is the outlier, and the text does not supply a different count. No count is asserted here as the correct value. The blank responses (5175 minus 5033, which is 142) are consistent with the footnote's statement about blank items, but the blank count is not printed.

Sensitivity to the denominator choice: using 5033 (the sum of GPA counts) gives 34.73% for 1748, still not 43. Using 5175 gives 33.78%. Neither choice reproduces the printed 43. No denominator the paper prints reproduces it.

The Table 3 coefficient rows are unaffected by the GPA cell because the regression rows are recomputed only from their own estimate, standard error and t value.

## Falsification Checks & Alternative Explanations

Each sealed denominator check was tested against the paper's own footnotes. The Table 2 footnote states that numbers do not add to the full sample size because some students left items blank. That footnote explains sibling splits that sum below 5175: gender (3376 + 1755 + 27 = 5158), ethnicity (4360 + 735 = 5095), English at home (4437 + 722 = 5159), parental education (3204 + 1886 = 5090), AP Biology (3209 + 1916 = 5125), transfer status (4384 + 779 = 5163) and GPA (5033). These six splits and the GPA split sum below 5175 by 17, 80, 16, 85, 50, 12 and 142 responses respectively. Because the blank counts are not printed, these sibling splits are not counted as passing or failing conservation checks, and they are not sealed. They are not treated as findings.

The denominator checks sealed here used a declared missing count of zero. For the course time point and class standing rows this is a substantive assumption, because those two partitions sum exactly to the printed 5175 without any blank count. The same assumption was not used for the sibling splits listed above.

The Table 1 course time point row (58 + 45 + 49 = 152, percentages 38, 30 and 32) has no printed denominator, so it was not tested as a conservation check. Its printed percentages reproduce against the derived total 152 (38.2, 29.6 and 32.2), but 152 is derived, not printed.

For the regression rows, the alternative explanation is a rounding difference in the printed estimate or standard error. Both sealed rows reproduce under the half-unit bounds, so no alternative explanation is needed for them. The regression check tests only the t statistic against the estimate and standard error. No confidence interval is printed for these rows, so confidence-interval containment was not tested.

Discrepancies reported but not counted: the Table 2 GPA cell 1748 against printed 43%, described above; and the GPA percentage column summing to 106. These are reported under the single-cell rule for this bundle and are not sealed as findings.

## Limitations & Scope of Verdict

The verdict covers the printed main-text tables and the text quotations listed above. The supplement was not analyzed, and the figure images were not used for any number. The reference-level retraction scan failed with HTTP 429 and checked zero references. The mixed-effects model is described only by its printed coefficients; the model specification, random-effects structure and covariate coding are not printed beyond the table footnote, so model-level degrees of freedom were taken as printed. The verdict of REPRODUCED_CLEAN means that the six sealed checks reproduce under rounding and that the discrepancy above was reported without being counted. It does not assess the validity of the instrument, the sampling design or the inferential conclusions.
