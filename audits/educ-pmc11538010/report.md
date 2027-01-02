# Audit Report: Behavioral trace data in an online learning environment as indicators of learning engagement in university students

- Work ID: `educ-pmc11538010`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2024.1396881`
- PMCID: `PMC11538010`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The audited article is a 2024 study in Frontiers in Psychology (DOI 10.3389/fpsyg.2024.1396881, PMCID PMC11538010) on whether behavioral trace data from an online course (page visits, resource use and similar logs) indicates learning engagement in university students. The sample is 764 teacher students at two German universities. The JATS full text is pinned in `source_snapshot.json` with its SHA-256 digest. The tables, the Methods, Results and Limitations text, and the footnotes were read from the cached JATS XML. The supplementary material was not downloaded, and no figures were printed in the article, so none were compared.

The analysis uses three subsets. The course dataset of 764 (Table 2, N/n column) is used for the confirmatory factor analysis. The L2 subset, printed as 607 in Table 2 and as 608 in the Methods, is used for the modelling; the one-participant difference is reported as unsealed. The L5 subset, printed as 406 in Table 2 and as 408 in the Methods, is used to examine the models. The Methods state that 372 people are in both the L2 and L5 subsets, which creates dependencies between the two samples. Table 2 gives counts and percentages by gender, age and semester for each subset, and Table 6 gives point-biserial and Pearson correlations of dichotomous indicators with three learning-engagement dimensions (effort, attention and content interest), marked with one or two stars for significance (p at most 0.05 and p at most 0.01, per its footnote).

## Audited Claims & Verbatim Quotes

The checks use four kinds of printed claim. The first is the count and percentage blocks of Table 2: the course, L2 and L5 rows of the semester categories, each checked against its N/n and its printed percentages. The second is the sample sizes stated in the Methods and the Limitations against the N/n values printed in Table 2. The third is the significance stars in Table 6, checked against the Pearson test at the printed correlation and the sample size that the paper reports for each column. The fourth is the fit of the factor analysis in the Methods, checked against its chi-square, degrees of freedom and sample size.

Each binding literal appears inside the quotation that it cites. The source quotations are the Table 2 course row, the L2 and L5 rows, the Methods sentence "L2: n = 608, L5: n = 408, Table 2", the sentence "372 people are included in both datasets", the Limitations sentence "92% of L2 students are part of the L5 dataset", and the Table 6 rows for indicator 10591 and the caption. The table footnote defines one star as p at most 0.05 and two stars as p at most 0.01.

The five sealed findings are the following. The course semester categories sum to 774 against a printed N/n of 764 (`chk-f1-course-semester-sum`). The L5 size is 408 in the Methods and 406 in Table 2 (`chk-f2-l5-n-text-vs-table`). The Limitations give 92% for the L2 overlap, which is 61% of L2 and 92% of L5 (`chk-f3-l2-overlap-92pct`). One Table 6 correlation does not match its star level (`chk-f4-r009-unstarred-n607`). The RMSEA of the factor analysis does not follow from its chi-square and sample size (`chk-f5-cfa-rmsea`). Two checks that reproduced cleanly are sealed as the passing evidence for the semester blocks of L2 and L5.

## Deterministic Forensic Verification

The contingency checks used the printed N/n values as column totals and the printed counts as the cells. Each printed percentage was tested as count divided by the printed N/n, and a cell passed only when the result was within half a unit of the printed last digit. The course row fails on its own margin: 668 + 74 + 32 = 774, which is 10 more than the printed N/n of 764. The L2 block (466 + 62 + 79 = 607) and the L5 block (334 + 47 + 25 = 406) both reproduce their N/n and all six printed percentages (76.8, 10.2 and 13.0 for L2; 82.3, 11.6 and 6.2 for L5, derived), which round to the printed 77, 10, 13, 82, 12 and 6.

The matched-claim checks compared the Methods sentences with the Table 2 N/n cells. The L5 pair differs by two (408 against 406). The L2 pair differs by one (608 against 607), which the matched-claim test treats as consistent at integer precision, so it is reported as unsealed. The sub-table sums give 406 and 607 for the L5 and L2 subsets (sex and semester rows in both cases), so the Table 2 values are internally consistent and the Methods values are the ones that differ.

The Limitations percentage was tested with the contingency check against two bases. On the L2 base of 607 the printed 92% gives 61.3% (372 divided by 607, derived). On the L5 base of 406 the share is 91.6% (derived), which rounds to 92. The paper's sentence therefore reproduces only if the base is the L5 subset, so the sentence names the wrong subset.

For the Table 6 stars, the Pearson two-tailed p-value was computed for every printed r across its rounding interval (for example r = 0.09 plus or minus 0.005), using n = 607 for the L2 columns and n = 406 for the L5 columns. For r = 0.09 and n = 607 the p-value lies between 0.0192 and 0.0363 (derived), so the one-star level is the only feasible level and the unstarred cell is inconsistent. Every other printed star level in Tables 5, 6 and 7 is feasible for its r and n. The stars in Tables 5 and 6 add to 26 (19 and 7, derived), which matches the 26 significant correlations stated in the Results. The one-tailed reading is not stated by the paper and was reported only as a sensitivity bound.

For the factor analysis, the RMSEA was recomputed from chi-square 105.94, 11 degrees of freedom and the course dataset of 764. The result is 0.106 (derived) against the printed 0.051.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram sets out the three steps. The printed counts and sample sizes feed the arithmetic checks. The stars are tested against the rounding interval of each printed correlation. The verdict is set by whether the printed number could be produced by the stated sample.

For the course row, the printed percentages reproduce on a base of 774 (668/774 = 86.3, 74/774 = 9.6 and 32/774 = 4.1, derived), which is the sum of the printed semester counts. One count changed by a single digit would close the gap: 658 in place of 668 gives a total of 764, and 658/764 = 86.1 (derived), which rounds to the printed 86. The paper does not say which count is wrong, so the sensitivity is reported, not a corrected value.

For the sample sizes, a change of one or two participants is the size of the discrepancy. The Methods figures of 608 and 408 would each need one or two more participants with complete data than Table 2 reports, and the footnote on complete-case selection could account for that difference if the Methods counts were taken before selection. The paper does not say so, so the mismatch is reported as printed.

For the 92% overlap, the printed figure is reproduced on the L5 base of 406 (372/406 = 91.6, derived). The gap between 61% and 92% is large enough that rounding cannot close it, so the sentence is inconsistent with the L2 base that the sentence names.

For the Table 6 star, the rounding interval of r is plus or minus 0.005. For r = 0.09 and n = 607 the p-value stays below 0.05 across that interval, so the unstarred cell is inconsistent under any rounding of the printed value.

For the RMSEA, adding the L2 and L5 subsets (1,013 reports, derived) gives 0.092 (derived). About 3,320 observations would be needed to reach 0.051 (derived).

## Falsification Checks & Alternative Explanations

The main alternative explanation for every sample-size and count discrepancy is complete-case selection and semester drop-out, which footnote b of Table 2 names. That footnote explains why the subsets are smaller than the course total, but it does not explain a difference between two printed values for the same subset, or a category sum larger than its total. The footnote is quoted in each check and is treated as the only disclosed source of subset differences.

For the course row, the falsification test asked whether a different course total would make the semester counts fit. The gender categories do fit the printed total of 764 (478 + 122 + 2 + 162 = 764, derived), so the total itself is consistent with one set of categories, and the semester categories are the ones that disagree. The L2 and L5 semester and gender blocks reproduce their own totals, which shows that the pattern of differences is specific to the course row.

For the Table 6 star, the falsification test asked whether a different sample size would make the cell consistent. A smaller n would be needed, and 607 is the size the paper reports for that subset. The paper states that complete cases were used in all procedures, and the same r = 0.09 in the row for indicator 10012 carries a star.

For the RMSEA, students answered the questionnaire after each of five lessons, so an analysis that pooled several reports per student could hold about 3,320 observations. That would explain the printed value. The paper does not say that reports were pooled, and the Table 2 note names the course dataset of 764 for this analysis.

Two comparisons were tested and not sealed. Table 2 lists 79 students without semester information in L2 but 32 in the whole course, although L2 is a subset of the course; no kernel check tests a subset bound. In Table 8, indicator 1071 for Effort prints 0.092 (0.03) without a star, while 0.095 (0.03) and 0.074 (0.03) in the same row are starred. If the parentheses hold standard errors, p is at most 0.009 (derived), but the table does not define them and prints no test statistic, so no kernel check can test the cell.

The Limitations percentage was tested against the L5 base, which reproduces it. The alternative explanation that the sentence intends L5 as the base of the 92% figure is the most plausible reading. It is still a mismatch, because the sentence names L2 as the base of the overlap.

## Limitations & Scope of Verdict

The verdict covers the printed tables, Methods, Limitations and Table 6 as they appear in the cached JATS XML. It does not cover the supplementary material, which was not downloaded, or figures, of which the article has none. The bootstrap intervals for R-squared and the descriptive and reliability tables (Tables 3 and 4) were not recomputed in this bundle. The regression coefficients in Table 8 were only screened for star levels.

The sealed findings are arithmetic facts about printed values. They do not say which printed value is correct, and they do not assess whether the mismatches change the paper's conclusions about behavioral trace data and engagement, which the audit does not evaluate. The headline impact is recorded as unclear. The counts, the one correlation star and the overlap percentage are not the basis of a main result. The RMSEA supports the three-factor structure that the first research question examines, and the sample behind it may have been larger than the paper states. The printed CFI and SRMR were not recomputed, and the main regression results do not use the RMSEA.
