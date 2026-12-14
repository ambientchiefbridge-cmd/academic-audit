# Audit Report: Adding Authenticity to Inquiry in a First-Year, Research-Based, Biology Laboratory Course

- Work ID: `educ-pmc6755323`
- Track: `education-policy`
- DOI: `10.1187/cbe.18-07-0126`
- PMCID: `PMC6755323`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The audited article reports a quasi-experimental comparison of students in a research-based first-year biology laboratory course (UMARL) with students in traditional introductory biology labs at the University of Miami. Students were matched by propensity score on SAT score and STEM major at matriculation, with exact matching on gender, race/ethnicity, and graduation status. After matching, the analysis groups contained 532 traditional-lab students and 541 UMARL students. The unmatched sample was 3,297 students (2,756 traditional and 541 UMARL), matriculating from 2004 to 2010. The outcomes are enrollment in individual research course credits, graduation with a STEM major, graduation in four years or fewer, and graduation with honors, each analyzed with hierarchical logistic regression.

The canonical source anchor is the JATS XML record `pmc_pmc6755323` (kind `jats_xml`), retrieved from the NCBI efetch endpoint with SHA-256 `95238c1e6da28322b51914f471eb429ffebc71caa25f8804a776b7afa3ebf700`. The XML contains four tables and three figures. The figures were not read as images, and no value in this report was taken from a figure. The supplemental tables (S1 to S6) and Supplemental Figure S1 were not part of the retrieved source and were not audited.

The audited quantities are the printed sample sizes in the methods text, the Wald chi-square statistics and p values printed in the results text, and the odds ratios with 95% confidence intervals printed in Table 4.

## Audited Claims & Verbatim Quotes

The results text states that participation in UMARL was significantly associated with subsequent research enrollment, with the Wald statistic and p value printed together: "Wald χ 2 = 8.164; p = 0.004". The same pattern is printed for the STEM major outcome (Wald χ 2 = 7.493; p = 0.006), time to graduation (Wald χ 2 = 10.924; p = 0.001), and graduation with honors (Wald χ 2 = 12.011; p = 0.001). These four statements were extracted with `desk.py quote` and anchored to the body of the XML.

The methods text states the sample size as: "our final sample included 3297 nontransfer, undergraduate degree-seeking students (2756 from traditional labs and 541 from UMARL)". Table 4 is titled "Significant predictors of outcomes (p < 0.01) and their respective odds ratios and 95% odds ratio confidence intervals", anchored to `.//table-wrap[@id='T4']`.

The methods sentence used as the falsification field for the regression-based checks is: "We compared the propensity score matched groups using hierarchical logistic regressions".

## Deterministic Forensic Verification

Eleven checks were recorded as REPRODUCED_CLEAN. One is a `supplement_conservation` denominator check. The printed unmatched sample of 3,297 equals the printed subgroup counts 2,756 plus 541, with no declared missing students, so the subgroup counts conserve the total exactly. The printed values are 3,297, 2,756, and 541. The derived value is the sum, which equals 3,297.

Four are `nhst` checks in the chi-square mode with one degree of freedom, since each Wald statistic tests a single coefficient. The p value for each statistic was derived with the chi-square survival function on one degree of freedom and compared with the printed p at three decimals. The derived values are 0.00427 for 8.164 (printed 0.004), 0.00619 for 7.493 (printed 0.006), 0.00095 for 10.924 (printed 0.001), and 0.00053 for 12.011 (printed 0.001). All four round to the printed value.

Six are `table_ratio_and_subgroup` checks in the log-scale midpoint mode on Table 4 odds ratios: female (1.657, CI 1.268 to 2.166), research course credit (1.487, CI 1.282 to 1.723), participation with graduation in four years (1.564, CI 1.200 to 2.040), participation with honors (1.707, CI 1.262 to 2.311), STEM major at matriculation (8.424, CI 2.995 to 23.692), and Asian or Pacific Islander ethnicity (2.947, CI 1.402 to 6.196). The derived geometric midpoints are 1.6573, 1.4862, 1.5646, 1.7078, 8.4236, and 2.9473. Moving each printed interval limit across its rounding interval of plus or minus 0.0005 gives midpoint ranges of 1.6567 to 1.6578, 1.4857 to 1.4867, 1.5641 to 1.5651, 1.7072 to 1.7083, 8.4228 to 8.4244, and 2.9467 to 2.9480. Each printed odds ratio lies inside its range.

Several other printed relations were checked and are consistent but not recorded as checks. In Table 3, the change in the chi-square statistic between step 1 and step 2 equals the change in minus twice the log likelihood for all four outcomes, within 0.001. Two text percentages with printed denominators reproduce at one decimal: 38 percent of 447 UMARL students is 170 (38.03 percent), and 29 percent of 441 traditional students is 128 (29.02 percent). The text figures of 75.6 percent (409 of 541) and 69.2 percent (368 of 532) for STEM graduation reproduce at the matched group sizes, as do 81 percent (438 of 541) and 70.3 percent (374 of 532) for graduation in four years or fewer. These derived counts are not printed in the source and were not tested as counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram links the printed sample denominators, the text p values, and the Table 4 odds ratios. The sensitivity threshold for a ratio row follows the kernel tolerance. A row would be flagged only when the derived midpoint and the printed odds ratio differ by more than two half-units, which is more than 0.001 at three decimals. The largest observed difference among the six recorded odds ratios is 0.0008 (research course credit, derived 1.4862 against printed 1.487; and honors, derived 1.7078 against printed 1.707), so none would be flagged. For the Wald p values, a row would be flagged only if the derived p and the printed p differed by more than the rounding bound at three decimals. All four are within it.

The one odds ratio not recorded as a check is the participation coefficient in the research-credit model (printed 1.534, CI 1.141 to 2.034). Its geometric midpoint is 1.5234, with a range of 1.5229 to 1.5239 from the rounding bounds of the limits. The difference from the printed odds ratio is 0.0106, which is well outside the rounding bounds. The printed interval and the text coefficient both contradict this single cell (see the next sentence), so it is treated as a single-cell transcription discrepancy, reported here, and not counted. Re-expressing the text coefficient beta = 0.421 gives exp(0.421) = 1.5235, which matches the interval midpoint, and not the printed odds ratio.

## Falsification Checks & Alternative Explanations

The first alternative explanation for the sample count is that a subgroup is missing from the denominator. The three printed values reconcile exactly, and the methods text states that the 3,297 students are the sum of the two groups, which rules out an unreported third group under the stated sample definition.

The second alternative is that the Wald p values were computed with a different test or degrees of freedom. A single-coefficient Wald statistic on one degree of freedom reproduces all four printed p values at three decimals, so the printed p values are consistent with that test. The third alternative is an asymmetric confidence interval, which would break the log-scale midpoint relation. Among the seven printed participation and predictor intervals examined here, six show no asymmetry beyond rounding. The seventh, the research-credit participation coefficient, is asymmetric by about 0.015 on the log scale, which points to a method other than a symmetric Wald interval or to a transcription difference. The paper does not disclose which interval method was used, so the cause cannot be determined from the printed text.

Several printed percentages in the ethnicity and graduation paragraphs do not reproduce exactly at N = 1,073, the matched total. The printed 16.25 percent Hispanic does not match any integer count (the nearest count, 174, gives 16.22 percent). The printed 1.65 percent for two or more races does not match any integer count (the nearest, 18, gives 1.68 percent). The printed 92.25 percent with a STEM major at matriculation is 0.015 points from the nearest integer count (990, which gives 92.26 percent), and the printed 82.75 percent graduated matches the truncation of 888 of 1,073 (82.7586 percent truncated to 82.75). These misses are each below 0.2 points, so they are not counted as findings. The printed ethnicity categories also sum to 100.05 percent, which is within the combined rounding of the mixed-precision entries.

The published reduction in the propensity score difference, from 0.039 to 0.002, is described as 96 percent. The ratio of these two printed values is 94.9 percent, and the rounding bounds of the inputs give a range of 93.5 to 96.2 percent, which contains 96. This is consistent within rounding, so it is not recorded as a check.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the sample denominator, the four printed text p values, and the six printed Table 4 odds ratios listed above. It does not assert that the regression models or the propensity score matching were correct, and no model was re-run, because patient-level records are not available. Odds ratios outside Table 4, the Table 3 pseudo R-squared values (the sample size per model is not printed), the figure percentages with confidence intervals, and the learning-gain survey means were not tested. The supplemental tables were not retrieved. The one odds ratio whose printed value does not match its printed interval is disclosed above and is not counted, so the verdict should be read as reproduction of the checked values only and not as clean reproduction of every printed coefficient in Table 4. The language used here is limited to observable counts, printed statistics, and deterministic arithmetic on printed values.
