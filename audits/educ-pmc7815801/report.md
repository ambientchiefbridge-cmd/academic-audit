# Audit Report: Assessment of knowledge, perception, and awareness about self-medication practices among university students in Nepal

- Work ID: `educ-pmc7815801`
- Track: `education`
- DOI: `10.1016/j.heliyon.2021.e05976`
- PMCID: `PMC7815801`
- Journal: Heliyon

## Target Work & Canonical Source Anchors

The audited paper is a descriptive cross-sectional questionnaire study of 620 students drawn from three universities in Nepal, one public and two private. Table 1 reports 400 male and 220 female respondents, 215, 233 and 172 respondents in three age bands, and 384 public and 236 private university respondents. Table 2 reports counts of students endorsing items on the safety and adverse effects of self-medicated drugs, compared by university type and by gender with chi-square statistics and p-values. The canonical source is the PMC JATS full-text XML, anchored in `source_snapshot.json`. Every value used in this audit is printed in Table 1, Table 2, or the Results and Methods text. No figure image was read. Figures 1 to 4 are described here only by their captions.

## Audited Claims & Verbatim Quotes

Table 1 is the descriptive base for the sample. Its rows are quoted from the table as "Male 400 64.52", "Female 220 35.48", "17-21 215 34.68", "21-25 233 37.58", "25-29 172 27.74", "Public 384 61.94" and "Private 236 38.06".

The Results section states that "The prevalence of self-medication among participants was 95.4% (n = 620)". The Results section also states that the practice of self-medication "between male and female, and between private and public university students was almost identical with no statistically significant differences (p > 0.05)". The Discussion states that "there was no statistical difference among the gender and type of university". Table 2 is the table that tests these comparisons, and its footnote states "p values from Chi-square or Fisher Exact tests for comparisons between types of university". The Statistical analysis section says "statistical analysis was done by applying descriptive statistics".

## Deterministic Forensic Verification

Three checks were counted, all on Table 1, and all reproduced.

Check chk-1 covers the gender rows. The counts 400 and 220 sum to 620, the stated sample size. The printed percentages reproduce from those counts over 620 at two decimals: 400 gives 64.52 and 220 gives 35.48 (derived values 64.516 and 35.484). The verdict is REPRODUCED_CLEAN.

Check chk-2 covers the three age bands. The counts 215, 233 and 172 sum to 620. The derived percentages are 34.68, 37.58 and 27.74 at two decimals, matching the printed values. The verdict is REPRODUCED_CLEAN.

Check chk-3 covers the university-type rows. The counts 384 and 236 sum to 620. The derived percentages are 61.94 and 38.06 at two decimals, matching the printed values. The verdict is REPRODUCED_CLEAN.

The verdict counts only these three checks. The Table 2 chi-square and p-value statements are not counted, for the reason given in the next sections.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a chi-square statistic with one degree of freedom, the p-value falls below 0.05 only when the statistic is at least 3.84 (derived from the chi-square distribution). The printed statistic for the gender comparison of analgesic adverse effects is 3.6. Under the printed rounding bound of 3.55 to 3.65, the derived p-value is between 0.056 and 0.059, so the printed "<0.05" would require a statistic about 0.24 larger than the printed value. The same arithmetic applies to the printed statistics 2.2, 2.8, 1.5, 3.3, 1.4, 0.46 and 0.82 for other gender rows, and to the printed 3.2 for the university-type dependency row, where the derived p-values are 0.14, 0.09, 0.22, 0.07, 0.24, 0.50, 0.37 and 0.07 respectively (all derived). Those printed p-values are therefore inconsistent with the printed statistics under the chi-square distribution.

A second sensitivity test uses the Table 2 counts themselves. Taking the printed Table 1 group sizes (384 public, 236 private, 400 male, 220 female) as upper bounds on the denominators of a yes/no comparison, the largest chi-square statistic attainable for the analgesic adverse-effects university row is 1.23 (derived), against a printed 14.6. Under the same bounds the attainable maxima are 6.48 for overuse against a printed 11.6, 4.82 for hepatotoxicity against 11.3, 9.76 for antiulcerants against 14.3, 7.95 for anti-allergic against 15.7, 4.33 for cough preparations against 17.6, and 1.62 for drugs with beverages against 11.5 (all derived). The per-item denominators are not printed, and the paper does not state which test (chi-square or Fisher) produced each p-value, so these sensitivity results are reported and not counted.

## Falsification Checks & Alternative Explanations

Fisher exact p-values were computed from the same 2x2 layouts under group-size denominators. For the gender row of drugs with beverages and fruit juices, the Fisher p is 0.044 (derived), which matches the printed "<0.05", while its chi-square p is 0.37. That row is therefore consistent with the paper's footnote if Fisher was used, and it is excluded from the discrepancy count on that basis. The other gender and university rows have Fisher p-values above 0.05 under the same denominators, so the Fisher explanation does not reconcile them, but the denominators themselves are not printed.

The Results text reports a prevalence of 95.4% with n = 620. No integer count out of 620 rounds to 95.4 at one decimal. The nearest counts give 95.3 (591 of 620, derived 95.32) and 95.5 (592 of 620, derived 95.48). The miss is 0.03 points, which is below the 0.2-point tolerance, so the value is recorded and not counted. Similarly, the stated 14.6% for students who knew the detailed drug information has no exact count out of 620 (90 gives 14.52 and 91 gives 14.68), with a miss below the tolerance, and it is not counted.

The Results and Discussion say there was no statistical difference by gender or university type, and the Results sentence attributes this to the practice of self-medication. Table 2, which the Results cite for these comparisons, prints p-values below 0.05 for all 18 gender and university comparisons. The text and the table therefore describe the same comparisons differently. Table 2 concerns perceptions and adverse-event knowledge, while the text sentence concerns practice, so the scope of the statement is not fully clear. This is recorded as a text-table tension and is not counted.

The Table 2 counts are "Data is represented as number". The Public and Private column for analgesic adverse effects shows 236 of 236 private respondents endorsing the item. That pattern is consistent with the group totals in Table 1 but leaves no room for the chi-square statistic printed for that row, as noted above.

Alternative explanations considered: the Table 2 counts could describe multi-select responses, so that the denominator for each row is not the group size; the chi-square statistic could come from a multi-category variable with more degrees of freedom; and the p-values could have been taken from Fisher tests on small expected counts. Each of these would change the recomputation, and none is printed in the paper.

## Limitations & Scope of Verdict

The verdict covers three Table 1 count and percentage checks. It does not cover the Table 2 chi-square and p-value statements, because the test used for each row and the per-item denominators are not printed, so a deterministic recomputation of those statements is not possible from the article. The questionnaire in the supplementary file was not examined, no raw survey data were available, and the figures were not read as images. The discrepancies above are unresolved. A REPRODUCED_CLEAN verdict here means only that the Table 1 counts and percentages reproduce. It does not validate the survey instrument, the sampling method, or the conclusions about self-medication behavior.
