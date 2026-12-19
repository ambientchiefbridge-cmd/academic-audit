# Audit Report: Association of diabetes risk with changes in memory, working memory, and processing speed among older adults.

- Work ID: `nutr-pmc11588497`
- Track: `nutrition-epi`
- DOI: `10.3389/fpsyg.2024.1427139`
- PMCID: `PMC11588497`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc11588497` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11588497&retmode=xml`

The paper analyses Health and Retirement Study core data from 2012 to 2020. The analytic sample is 5,748 respondents aged 50 to 109. Diabetes is coded from the self-report item "Has a doctor told you that you have diabetes?" Cognition is measured by three domains: memory (recall), working memory (serial sevens), and processing speed (backward counting). The statistical analysis is a block-wise test of model coefficients (Table 3) followed by covariate-adjusted coefficients for age and sex (Table 4). The precheck run found four tables, five figures, and zero supplementary items. Figure images were not read as numeric sources. The audit therefore covers the four printed tables and the Results and Methods text that restates their values.

## Audited Claims & Verbatim Quotes

The Methods state the analytic sample as follows: "Thus, the total study sample for this research was 5,748." Table 1 prints the sex split as "Male 2,316 40.3" and "Female 3,432 59.7" and the education split as "Less than bachelors 1,563 27.2", "Bachelors 2,523 43.9", "Masters 643 11.2", "Others 178 3.1", and "Unknown 841 14.6".

The Results and Table 3 state the model-level tests. The Results sentence reads "the memory model (chi-square = 2.03, df = 2, p < 0.05)". The Table 3 footnote reads "* p < 0.05." and the Memory row prints "2.03 2 0.00*" for the overall test. The Results conclude that "the OR of diabetes declined with increasing cognitive functions" across all four models.

Four substantive checks were sealed. Two check the Table 1 partitions against the stated sample of 5,748 (chk-1 for sex, chk-2 for education). Two recompute the working-memory and processing-speed overall chi-square p values (chk-3, chk-4). The memory overall chi-square was recomputed and is reported below as an uncounted single-cell discrepancy.

## Deterministic Forensic Verification

Rows run: Table 1 (sex and education partitions, and the marital-status and sex percentages), Table 2 (binary diabetes mean and SD, and the non-diabetes percentage), Table 3 (eight chi-square p values), and Table 4 (eight Wald p values and the Universal cognition Sex row). Sealed: four checks. Pass: four (chk-1 to chk-4).

chk-1 (supplement_conservation, sex partition). Printed values: 2,316 male and 3,432 female; stated total 5,748. Derived: the two counts sum to 5,748 exactly. The printed percentages 40.3 and 59.7 reproduce (40.29 and 59.71). Verdict: REPRODUCED_CLEAN.

chk-2 (supplement_conservation, education partition). Printed values: 1,563, 2,523, 643, 178 and 841; stated total 5,748. Derived: the five categories sum to 5,748. The printed percentages 27.2, 43.9, 11.2, 3.1 and 14.6 reproduce at one decimal. Verdict: REPRODUCED_CLEAN. The text labels for two of these categories are reversed relative to the table (see below); the counts themselves conserve.

chk-3 (nhst, chi2, df 2). Printed statistic: chi-square 8.07 with 2 df for the working-memory overall test, Sig. 0.02. Derived: p = 0.0177, which rounds to the printed 0.02. Verdict: REPRODUCED_CLEAN.

chk-4 (nhst, chi2, df 2). Printed statistic: chi-square 7.56 with 2 df for the processing-speed overall test, Sig. 0.02. Derived: p = 0.0228, which rounds to the printed 0.02. Verdict: REPRODUCED_CLEAN.

Memory overall test (run, not sealed). Printed statistic: chi-square 2.03 with 2 df, marked significant (Sig. 0.00 with asterisk; the Results repeat p < 0.05). Derived: p = 0.362. The same row prints a block-change chi-square of 19.56 (p = 0.00006). In SPSS block-wise output the overall model chi-square cannot be smaller than the block change, and in the other three rows the overall value exceeds the block change by 0.05 to 0.21. The printed 2.03 is therefore contradicted by its sibling cells, and its Sig. 0.00 matches a statistic near 20 (20.3 gives p = 0.00004). This is read as a decimal slip in one cell, copied into the Results sentence, and is not counted.

Sibling run. The same overall-test recomputation was run on the other three Table 3 overall and change statistics. Universal cognition overall (10.88, p = 0.0043) and change (10.67, p = 0.0048), memory change (19.56, p = 0.00006) and processing-speed change (7.51, p = 0.0234) reproduce at two decimals. The working-memory change statistic (7.99) gives p = 0.0184, which rounds to 0.02, while the table prints 0.01; the decision is unchanged, so it is not counted. Each of the eight Table 4 Wald p values reproduces at two decimals. The Universal cognition Sex row does not reproduce as a set: Wald 0.03, B 0.01, SE 0.07 and Exp(B) 1.02 have no joint solution under the printed rounding (minimum consistent Wald about 0.039). This single cell is not counted.

Results-text checks. The Table 1 percentage for females is printed as 59.6 in the text against 59.71 computed from 3,432 of 5,748; the computed 59.71 misses the upper rounding bound by 0.06 point, under the 0.2-point threshold. Table 2 gives a binary diabetes mean of 0.13 and SD of 0.34, which reproduce from 769 of 5,748.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the memory overall test at df = 2, a p below 0.05 requires a chi-square of at least 5.99. The printed value is 2.03, which is 3.96 below that threshold. The row's own block-change statistic (19.56) and printed Sig. (0.00) both require a value well above that threshold, so the sibling cells, not the 2.03, carry the significance decision. Rounding does not account for the gap: a value anywhere in 2.025 to 2.035 gives p between 0.361 and 0.363. The same conclusion holds under every df from 1 to 3 (p of 0.154, 0.362 and 0.567 respectively), so a df correction cannot reconcile the printed mark.

The reading of the row is robust to column assignment. The Memory row prints two statistics, 2.03 (overall) and 19.56 (change), each followed by the mark 0.00*. If the columns were swapped, the 2.03 value would sit in the change column and still carry the significance mark. In either reading the 2.03 value is the only one in the row that the printed chi-square cannot support.

Printed precision. Chi-square values are printed to two decimals and Sig. values to two decimals. The rounding half-unit for the statistic is 0.005, and for p it is 0.005, so the bounds are narrow. The memory-row gap between 2.03 and the 5.99 threshold is far outside those bounds. For the 59.6 percent female figure, the computed 59.71 misses the upper rounding bound of 59.65 by 0.06 point. That is under the 0.2-point threshold for percentages, so it is reported without a count.

## Falsification Checks & Alternative Explanations

The memory overall test was first sealed as a decision mismatch and was then withdrawn on review. No df between 1 and 3 reconciles 2.03 with p < 0.05, but a transcription error does: the overall statistic must be at least the block change of 19.56 in the same row, the printed Sig. of 0.00 matches a statistic near 20, and the Results sentence restates the table rather than giving an independent value. A single-cell typo contradicted by its sibling cells is not a finding under the audit rules, so it is recorded here and not counted.

Not counted, reported for review. (a) The working-memory change row prints Sig. 0.01 where p = 0.018 rounds to 0.02; the decision is unchanged. (b) The Universal cognition Sex row in Table 4 (see above) is a single printed cell whose statistics cannot all hold under rounding. (c) The Results label the education groups in reverse: 43.9% is given with n = 1,563 for bachelor's degrees, whereas Table 1 pairs 1,563 with 27.2% (less than a bachelor's). (d) The Results and Table 2 give different SDs for working memory (0.72 in the text, 6.73 in Table 2) and processing speed (4.01 in the text, 0.72 in Table 2). (e) The Results score ranges (out of 100, 25, 10 and 135) equal five times the Methods score ranges (0 to 20, 0 to 5, 0 to 2 and 0 to 27). With that rescaling the means are consistent with the Methods, but the rescaling is not stated. (f) The Methods name Cox proportional hazards regression, while the same paragraph gives an odds-ratio equation and the Results report odds ratios.

Items (c) through (f) concern how the paper describes its own tables and models, and they would need the authors' data or model output to resolve.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 partitions, the Table 3 overall and change chi-square tests, the Table 4 Wald p values, and the Results and Methods statements that restate them. It does not cover re-estimation of any regression, the cognition-score coefficient rows (which are absent from the extracted Table 4 text), the abstract's numerical summaries, or the HRS microdata, none of which were available or recomputed. No supplement was present in the record.

Verdict: REPRODUCED_CLEAN on four substantive checks (two Table 1 partitions and two Table 3 chi-square p values). The memory overall chi-square of 2.03 does not support its printed significance mark, but it is contradicted by the block-change statistic and Sig. value in its own row and is treated as a decimal slip. The clean verdict is narrow: the uncounted items listed above, including the Cox versus odds-ratio wording and the text-table SD and label mismatches, are unresolved and are not endorsed by this verdict.

Limits: the decimal-slip reading of the memory row is inferred from the sibling cells; the paper does not print the corrected value, and this audit cannot confirm it from the printed material.
