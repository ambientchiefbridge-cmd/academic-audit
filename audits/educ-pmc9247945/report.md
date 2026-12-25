# Audit Report: Online education via media platforms and applications as an innovative teaching method

- Work ID: `educ-pmc9247945`
- Track: `education-policy`
- DOI: `10.1007/s10639-022-11188-0`
- PMCID: `PMC9247945`
- Journal: Education and Information Technologies

## Target Work & Canonical Source Anchors

- `pmc_pmc9247945` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9247945&retmode=xml`

The paper is a cross-sectional online questionnaire (Google Forms, N = 968) of English teachers in primary and high schools in Iraq. It reports six tables: demographics (Table 1), attitudes toward full and partial online teaching (Table 2), skills (Table 3), obstacles (Table 4), a t-test and one-way ANOVA table (Table 5) and correlation coefficients (Table 6). Precheck returned tables=6, nhst_scanned=0 and supplements=0. The tables were read and contain percentages, F statistics, p values and summary statistics, so the paper was not released. The cached JATS XML was the only source used.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 demographic percentages, the Table 2 attitude percentages, the Table 5 age ANOVA results, the Table 6 correlation p values, and the Results text that reports the same quantities. The sealed quotes are the Table 5 age ANOVA rows (fully and partially implementing), the Results sentence that gives p = 0.44 for Hypothesis 5, the Table 6 row giving 0.044, the Results sentence giving 45.5% for partial opposition, the Table 2 partial row (48.2, 45.2, 6.5), the Table 2 full row (11.3, 85.1, 3.6), the Table 1 gender and age rows, the Results sentence giving P = 0.2 with the Table 5 gender row giving .02, and the Results sentence giving p = 21 with the Table 6 row giving .021. Text claims beyond these are paraphrased.

## Deterministic Forensic Verification

Six checks are sealed, and all six are discrepancies. No passing check was sealed: the percentage-sum checks need a printed total of 100 to bind, and the paper prints none.

Discrepancies sealed:

1. Age ANOVA, fully implementing (Table 5): F = 2.94 with residual df 162 gives p = 0.0557, which rounds to the printed 0.056. The implied residual df for N = 968 and three age groups is 965, and F(2, 965) = 2.94 gives p = 0.0533. The printed p therefore reproduces only with 162 residual df, which corresponds to 165 respondents. Kernel verdict: DF_SAMPLE_SIZE_MISMATCH.
2. Age ANOVA, partially implementing (Table 5): F = 1.075 with df 162 gives p = 0.344, printed as 0.34. The same residual df appears, so the same question applies. Sealed as a second check on the same table block.
3. Job location and fully implementing (Results text versus Table 6): the text gives p = 0.44 and describes it as not significant; Table 6 prints 0.044 in the first block (Sig. 2-tailed). The two values are separated by 0.396. Under the paper's threshold of p ≤ 0.05 (Table 5 footnote), the two readings give opposite decisions.
4. Partial implementation, No share (Results text versus Table 2): the text gives 45.5% and Table 2 gives 45.2%. The Table 2 partial row has counts 467 (48.2%), 438 (45.2%) and 63 (6.5%), which sum to 968. A count of 440 for 45.5% would make the row sum to 970.
5. Gender t-test, partial implementation (Results text versus Table 5): the text gives P = 0.2 and cites Table 5; the Sig column of Table 5 prints .02. The two values give opposite decisions at p ≤ 0.05.
6. Residence and partial implementation (Results text versus Table 6): the text gives "p = 21" and says residence does not matter; Table 6 prints .021. A p-value cannot be 21, and the table value is below 0.05.

Rows run but not sealed, with reasons:

- Table 1 gender (53.3% male, 47.3% female). The two values sum to 100.6%. Counts that reproduce 53.3% and 47.3% of 968 are 516 and 458, totalling 974, so no 968 partition reproduces both. A 968 partition is reproduced by 52.7% (510) and 47.3% (458), which is a derived reading and not a printed value. The sum check needs a printed total of 100, which the paper does not print, so the row was not sealed.
- Percent-sum checks that do reproduce: Table 2 full implementation (11.3 + 85.1 + 3.6 = 100.0; counts 109 + 824 + 35 = 968), Table 2 partial implementation (48.2 + 45.2 + 6.5 = 99.9; counts 467 + 438 + 63 = 968), and Table 1 age (43.7 + 53.9 + 2.4 = 100.0; counts 423 + 522 + 23 = 968). These are consistent, and they are not sealed for the same reason.

- Table 5 gender t statistics. The partial row prints t = 1.36 and 1.34. In a large sample these give two-sided p near 0.17 to 0.18, which is closer to the text's 0.2 than to the table's .02. The full row prints t = .124 with Sig .98, where a large-sample p would be about 0.90. The paper prints no df for these tests, so neither recomputation is sealed.
- Table 1 job location (56, 16.7, 12.5, 14.9). The values sum to 100.1, within rounding. The first is printed as a whole percent, and counts 541 + 162 + 121 + 144 = 968 reproduce all four. Consistent.
- Table 1 school type (59.5, 32.1, 2, 1.2, 1.4, 3.6). The six values sum to 99.8, within rounding. Consistent.
- Hypothesis 6 is described as significant at p = 0.59, the value printed for the job-location correlation in Table 6. This is a decision-wording error with no statistic to recompute.
- Table 6 "geographical residence" mean and SD appear with SD 1.21 in one row and 1.12 in the other. Same variable; not sealed because N may differ.
- Table 6 footnote reads "significant at the 0.5 level"; presumed 0.05. Text note only.
- Teacher ICT lack: the Results cite 53.6% for teachers to Table 3, but Table 3 has no such row (Table 4 holds it). The text also attributes 69.9% to teachers, while Table 4 gives 69.9% for students and 49.4% for teacher laptops. Not sealed; citation and attribution errors.
- Two data-collection date ranges are given (first week of March to last week of April in the Introduction; late March to mid-April in the Methods). Text only.
- Tables 3 and 4 are multi-select (respondents could choose more than one option), so they are not partitions and were not summed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the age ANOVA, the residual df determines the p value. With df 162 the printed F and p agree; with df 965 (implied by N = 968) they do not. Both figures are recomputed from the F distribution, not printed. For the Table 6 p value, the decision flips at 0.05. For the Table 2 partial row, a 968 partition holds only at 45.2%, and a 45.5% reading would need 440 respondents. For the gender row, the printed values can be reconciled with N = 968 only at 52.7% (derived); the printed 53.3 cannot be. Printed values are the table entries and text quotes; derived values are the F-based p values, the implied counts and the t-distribution approximation. No figure image was used.

## Falsification Checks & Alternative Explanations

Age ANOVA. Alternative: the analysis used a different sample (for example, after exclusions). The Methods report no exclusions, and the paper does not state the analysed N for Table 5. If the analysed N were 165, the printed statistics would be internally consistent but would not match the N = 968 in the abstract and Table 1; the paper would then need to explain the 803 missing respondents. This is a disclosure question for the authors and is not decided here.

Job location (Table 6). Alternative: the text value 0.44 is a typo for 0.044 and Table 6 is correct, or the reverse. The audit cannot decide which is correct. Either way the paper's text and table disagree on the decision.

Gender t-test. Alternative: the Table 5 columns are misread. The .98 in the same Sig column matches the text for full implementation, so the column is identified. A slipped decimal in one place is likely, and the audit does not decide which value is right.

Residence. Alternative: the text lost a decimal prefix and meant 0.21 or 0.021. Neither is printed, and only the second would match Table 6.

Partial No share. Alternative: the text value 45.5 reflects a different denominator (for example, excluding 'don't know'). That reading gives 438 / (968 − 63) = 48.4%, not 45.5%, so the alternative does not reproduce the text figure either.

Gender. Alternative: a missing-gender category exists but is not printed. Such a category would reduce the sum of the printed parts below 100, not raise it, so it does not explain 100.6.

Multi-select items were excluded from summing to avoid a false positive.

## Limitations & Scope of Verdict

This verdict covers the printed content of the cached JATS XML only. The published PDF was not compared, so a typesetting difference between the PDF and the XML cannot be excluded. The raw questionnaire responses, the analysed sample, and the probability-sampling claim are not available to test. The verdict is limited to internal arithmetic and consistency of the printed numbers. It does not judge the study's policy conclusions.
