# Audit Report: Moral Intelligence: An Antidote to Examination Malpractices in Nigerian Schools

- Work ID: `educ-ej1053974`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: Universal Journal of Educational Research

## Target Work & Canonical Source Anchors

The target is a 2015 survey article by Olayiwola Idowu Olusola and Oluwagbemiga Samson Ajayi in the Universal Journal of Educational Research, volume 3, issue 1, pages 32 to 38. The canonical source is the open-access PDF hosted by ERIC at `https://files.eric.ed.gov/fulltext/EJ1053974.pdf`, recorded in `source_snapshot.json` with SHA-256 `30eedd1dfd4df36f85b7020f4b178472b7382b8d452c8bd1234dfbd55f03b098`. The PDF runs seven pages, about 4,800 words, with seven statistical tables and one appendix figure containing pie charts.

The design is a descriptive survey. The paper states that 240 students were sampled from six schools (40 per school), that 230 questionnaires were valid, and that 226 students entered the one-way ANOVA after four non-responses on the living-arrangement item. The four non-responses match the "No Response" row of Table 1, and the 230 total matches the printed frequency totals in Table 1.

Values in this report are labelled by origin. Printed values are numbers that appear in the text or in a table. Derived values are numbers this audit computed from printed values using the formulas named in each check. The Appendix pie-chart labels were read off the figure image. They were used only as a visual cross-check against Table 1, and no check depends on them.

## Audited Claims & Verbatim Quotes

Three printed claims were tested with deterministic checks.

The first claim concerns the sex difference in moral intelligence. The paper reports: "difference were found in male (M=86.27, SD=14.144) and female students (M= 80.87, SD= 16.61; t (228) = 2.637, p =.009) moral intelligence" (page 1). The same values appear in Table 4 on page 4.

The second claim concerns the one-way ANOVA across living arrangements. The paper reports: "level in moral intelligence scores for students under the five different living arrangement: F (4, 221) = 3.90, p =.004" (page 1). Table 5a on page 4 gives the same F and p.

The third claim concerns the group summaries in Table 5b. The printed total row reads: "Total 226 83.3982 15.80776 1.05152" (page 4).

The methods statement that governs all three tests reads: "Data collected were analyzed using descriptive statistics of frequency and percentage, Pearson Product Moment Correlation Test, t-test and ANOVA." (page 1). Each locator above was confirmed with the quote extraction tool.

## Deterministic Forensic Verification

Check 1 is an `nhst` check on the sex difference. The inputs are t = 2.637, df = 228, two-tailed, and reported p = .009. The verdict is REPRODUCED_CLEAN. The pooled-variance t derived from the Table 4 means, SDs and group sizes (108 male, 122 female) is 2.6367 (derived). Each printed mean was treated as rounded to four decimals and each SD to five decimals, which gives a derived t interval of 2.6366 to 2.6367. The printed t of 2.637 lies within the rounding interval of the derived value. The two-tailed p for the derived t is 0.00895 (derived). The printed t rounds to a p between 0.008927 and 0.008952 (derived), which rounds to the printed .009. The printed standard errors in Table 4, 1.36106 and 1.50350, equal SD divided by the square root of n (derived).

Check 2 is an `nhst` check on the living-arrangement ANOVA. The inputs are F = 3.90, df = (4, 221), and reported p = .004. The verdict is REPRODUCED_CLEAN. The printed F has a rounding interval of 3.895 to 3.905, which gives an upper-tail p between 0.004380 and 0.004453 (derived), rounding to .004. Between-group and within-group sums of squares were derived from the Table 5b group summaries as 3710.243 and 52513.876. These give F = 3.9036 (derived; bounds 3.90347 to 3.90364 under the rounding of each printed mean and SD) and p = 0.00439 (derived). The printed mean squares and F, 927.568, 237.619 and 3.904, agree within the same rounding bounds.

Check 3 is a `table_ratio_and_subgroup` check in the `subgroup_weighted_mean_conservation` mode, applied to the five subgroups in Table 5b. The verdict is REPRODUCED_CLEAN. The subgroup n values sum to 226, matching the printed total. The n-weighted mean of the printed subgroup means is 83.39822 (derived), inside the printed rounding interval of 83.39815 to 83.39825. The feasible pooled SD range derived from the subgroup means and SDs under their rounding intervals is 15.8077 to 15.8078 (derived), which contains the printed total SD of 15.80776.

Outside the counted checks, the percentages in Tables 1 and 2 were recomputed from their printed frequencies over 230 (derived). Every printed one-decimal percentage reproduces, and each block of Table 1 sums to 230. The Pearson correlation of r = -.371 with N = 230 gives t(228) = -6.03 (derived) and p below .001 (derived), consistent with the printed "P .000" and with the text's p < 0.05.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed group data feed the three checks. The sensitivity analysis varies only the rounding of printed values. Within those bounds no check's decision changes. For the sex comparison, a Welch unequal-variance test on the same summaries would give t = 2.6625 and df = 227.67 (derived), with p = 0.0083 (derived). The printed df of 228 matches the pooled test, so the pooled test is the procedure the printed df implies. Under either test the result is significant at .05.

For the ANOVA, the printed df of (4, 221) equal k minus 1 and N minus k, with k = 5 and N = 226 (derived). The printed F and p are therefore reproduced by the pooled one-way ANOVA with no alternative denominator required.

The Tukey comparison of mother only against father and mother together has a printed mean difference of 8.71685 and a printed standard error of 3.16851 (Table 5c). From these, the studentized range statistic is 3.8906 at k = 5 and df = 221 (derived), with a derived p of 0.0499 against the printed Sig. value of .050. The printed value is consistent with the derived value after rounding, and this margin is discussed under falsification below.

## Falsification Checks & Alternative Explanations

Several benign explanations were tested. First, the sex comparison could have used a Welch test. The printed df of 228 rules this out, and the Welch result reaches the same significance decision. Second, the living-arrangement analysis could have used a different denominator. The 226 cases in Table 5b equal 230 minus the four "No Response" cases in Table 1 (derived), so the exclusion is visible in the printed frequencies. Third, the 240 students sampled (40 per school across six schools) and the 230 valid questionnaires differ by 10 (derived); the paper states 230 valid questionnaires without listing the 10 excluded ones. Fourth, every printed Tukey mean difference in Table 5c equals the difference between the printed Table 5b means, to four decimals (derived).

Discrepancies seen but not counted, because each falls within rounding or does not change a decision:

- Table 5c marks the mother-only against father-and-mother contrast with a significance asterisk and Sig. .050. The derived Tukey p is 0.0499. This is consistent with the printed value after rounding, but the margin from the .05 threshold is less than 0.001. It is not counted.
- The derived sums of squares (3710.243 and 52513.876) differ from the printed values (3710.273 and 52513.886) by 0.030 and 0.010. Both printed values fall within the rounding bounds of the derived sums of squares, so the difference is not counted.
- The text spells the test "Turkey HSD" where the standard name is Tukey HSD. The results text says "very level" where Table 2 says "Very High". These are wording items and are not statistics.
- Table 3 reports an SD of 15.700 for moral intelligence on N = 230, while Table 5b reports a total SD of 15.80776 on N = 226. The two describe different analytic samples, so they are not compared.

## Limitations & Scope of Verdict

The verdict covers the arithmetic consistency of the printed statistics in Tables 1 through 5c and in the Results text. It does not cover the validity of the adapted instruments. The paper reports reliability coefficients of 0.833 and 0.818, but these cannot be recomputed without item-level data, which the paper does not publish. Individual scores are unavailable, so raw-data re-execution was not possible. The sampling procedure, the causal language in the Discussion and Recommendations, and the conclusion about training effects are outside this audit. No trial registry, funding or conflict-of-interest statement, supplementary file, or overlap screen was examined.

The study is a cross-sectional survey, and the checks here do not test whether its conclusions follow from that design. The overall verdict is REPRODUCED_CLEAN with three verified checks. Each check was recomputed from printed values only, and every derived number in this report was computed by the audit from those printed values.
