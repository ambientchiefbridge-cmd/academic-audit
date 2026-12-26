# Audit Report: Association between self-objectification and emotional eating among female college students: the sequential indirect role of social comparison and body satisfaction

- Work ID: `educ-pmc13581934`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1803124`
- PMCID: `PMC13581934`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The audited article is a cross-sectional study of 820 female college students recruited at two comprehensive universities in Yunnan, China. It reports correlations (Table 5), two hierarchical regression tables (Tables 1 and 2), group comparisons (Tables 3 and 4), and a bootstrap indirect-effect table (Table 6). The canonical source is the JATS XML record for PMC13581934, retrieved from the NCBI E-utilities efetch endpoint (SHA-256 recorded in `source_snapshot.json`). The source text was used as printed. Figure 1 (a path diagram with standardized coefficients) was not retrieved, and no values were read from it.

The paper prints 820 valid questionnaires out of 910 distributed (Section 2.2). The grade, hometown, family-structure and relationship-status percentages in Section 3.1.1 are printed against an n of 820. The paper reports that its data were collected in June 2023 and that its analysis used SPSS 25.0 with PROCESS 3.3 and 5,000 bootstrap resamples.

## Audited Claims & Verbatim Quotes

Six checks are sealed in `proof.json`. Two are discrepancies and four reproduce. The first discrepancy is a text value for the social comparison indirect pathway. Section 3.3 states that this pathway has "ab = 0.020, 49.90% of total effect", while Table 6 prints 0.050 for the row "Ind1: Self-objectification → Social comparison → Emotional eating". The second discrepancy is the effective response rate, which Section 2.2 states as 90.01% after "A total of 910 questionnaires were distributed" and "820 valid questionnaires were retained".

The four reproducing checks cover the printed percentages in Section 3.1.1. These are grade (five groups), hometown, family structure and relationship status. Each sentence prints counts and percentages against n = 820, and each count set sums to 820.

Other statements were compared with the tables by hand and are listed in the examination inventory. These include the correlation values in the Abstract and Section 3.2 against Table 5, the effect sizes in the Abstract against Table 6, and the statement that the two BMI and self-objectification median splits produced groups of 410 each. The Abstract's correlation ranges match Table 5 (0.11 to 0.33 for the positive correlations; −0.28 to −0.17 for body satisfaction).

## Deterministic Forensic Verification

Counts of rows: 10 kernel checks were run and sealed. Six are findings (chk-1 and chk-10 claim_consistency; chk-2 contingency; chk-7 regression_consistency; chk-8 and chk-9 nhst). Four are REPRODUCED_CLEAN (chk-3 to chk-6, contingency partitions).

chk-1 compares the text value 0.020 with the Table 6 value 0.050 under the matched mode. Both sides name the same unstandardized pathway, sample (820), covariates and scale. The gap is 0.030 against a tolerance of 0.001 (two half-units at three decimals). The product of the printed Table 2 coefficients reproduces the table value. The Table 2 coefficient for self-objectification on social comparison is 0.09, and the coefficient for social comparison on emotional eating is 0.56, giving 0.0504. The printed 49.90% share of the 0.100 total effect implies 0.050 as well.

chk-2 tests 820 of 910 as a percentage. The printed 90.01% does not match any integer count over 910 at two decimals: 819/910 = 90.00%, 820/910 = 90.11%, and 821/910 = 90.22%. The difference is 0.10 percentage points. This is a tier 3 minor discrepancy.

chk-7 tests the BMI row of the emotional eating model in Table 2. The printed b of −0.004 and SE of 0.19 give t between −0.024 and −0.018, but the printed t is +0.02. Table 1 prints −0.02 for BMI.

chk-8 tests a star in Table 3. Z = −2.74 (social comparison by family structure) carries ***, defined as p < 0.001. The two-tailed p is 0.0061, so two stars are supported. The difference remains significant at 0.05.

chk-9 tests the statement that urban students scored "significantly higher" in self-objectification. Table 3 prints Z = −1.21 with no star. The two-tailed p is 0.226, above the paper's threshold of 0.05.

chk-10 tests the statement that the BMI median split "produced equal groups of 410 participants each". The two low-BMI cells in Table 4 sum to 425 (224 + 201) and the two high-BMI cells to 395 (213 + 182).

chk-3 (grade) reproduces the printed percentages: 166 gives 20.24%, 119 gives 14.51%, 197 gives 24.02%, 181 gives 22.07%, and 157 gives 19.15%. Their sum is 820. chk-4 (hometown) gives 559 as 68.17% and 261 as 31.83%, summing to 820. chk-5 (family structure) gives 195 as 23.78% and 625 as 76.22%. chk-6 (relationship status) gives 548 as 66.83% and 272 as 33.17%. Each set of counts sums to 820.

Table recomputations were done by hand and are not sealed as kernel rows. For Table 1, all four t values equal b divided by SE within the half-unit rounding bounds of b and SE. For Table 2, every printed t value falls inside the same bounds, across the three outcome columns, except the BMI row of the emotional eating model (chk-7). The model F statistics are consistent with the printed R-squared values and N = 820. Across R-squared rounding bounds, F(4,815) lies between 11.86 and 14.16 (printed 13.65), F(6,813) between 19.36 and 21.15 (printed 20.28), F(7,812) between 28.10 and 29.91 (printed 29.70), and F(8,811) between 7.05 and 8.22 (printed 7.64). The power-analysis effect size f2 = 0.07/0.93 = 0.075 matches the text.

The three indirect-effect products from Table 2 reproduce Table 6: Ind1 = 0.0504, Ind2 about 0.021 (bounds 0.0195 to 0.0226, containing 0.020), and Ind3 = 0.0064. The comparison values C1 to C3 equal the differences of the Table 6 point estimates (0.030, 0.044 and 0.014).

Rows not sealed, with reasons:
- Harman first-factor variance (Section 2.5): 8.572 is printed as 26.21% of variance. The denominator, the total standardized item variance, is not printed. The implied value is 32.70, which is not an integer. Using the 34 items named across the four scales gives 25.21%. Not sealed because the denominator is unstated.
- Table 6 shares: the direct (23.95%) and total indirect (76.45%) shares add to 100.40%. The three pathway shares add to the printed 76.45%. The paper prints no 100% total to bind, so this is recorded without a sealed row.
- Table 3 and Table 4 H and Z statistics: the statistics themselves cannot be recomputed from printed medians and interquartile ranges. Their stars were tested against the printed values; all agree except chk-8.
- Table 5 correlations: no p values are printed. Significance marks agree with r and N = 820 by hand.

Table 1 and Table 2 report different coefficients for social comparison (0.55 in Table 1; 0.56 in Table 2) and self-objectification (t = 0.66 in Table 1; t = 0.75 in Table 2). Table 2 adds grade, family structure, hometown and relationship status as covariates, so these are different models and are not compared as one quantity.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, replacing the text value 0.020 with 0.050 clears the matched comparison. Using the printed Table 2 coefficients, the social comparison pathway is 0.09 times 0.56, which gives 0.050. Table 6 prints 0.050 with CI 0.026 to 0.075, and the total effect is 0.100, so the 49.90% share is consistent with 0.050. The sentence's own share supports the table, not the text value. The other pathway value printed in the same sentence, 0.020, is the Ind2 value in Table 6, which is a different pathway.

For chk-2, the sensitivity analysis asks which denominator or count would reproduce 90.01%. Only the denominator 911 reproduces it (820/911 = 90.01%). The paper states 910 questionnaires distributed and does not state 911, so this alternative is not cleared. Changing the numerator to 819 or 821 does not reproduce the printed value at any denominator near 910. The printed value therefore differs from the stated counts by 0.10 percentage points, and the verdict for this row is unchanged by any benign alternative that the paper states.

For chk-7, a t of −0.02 clears the row. For chk-8, two stars clear it. For chk-9, |Z| would need to reach 1.96. For chk-10, no pairing of the four Table 4 groups by BMI or by self-objectification gives 410 and 410.

The indirect-effect conclusions are not altered by any of the six discrepancies. Ind1 remains the largest separate pathway in Table 6 (0.050 against 0.020 and 0.006), and the 95% bootstrap intervals in Table 6 do not change. The rounding bounds on the Table 2 coefficients keep each product inside the range of its Table 6 value. The response-rate difference does not enter any test statistic in the paper.

## Falsification Checks & Alternative Explanations

For chk-1, the first alternative is a different covariate set. Section 3.3 names the covariates (grade, family structure, hometown, relationship status and BMI) and Table 6's footnote states that effects are unstandardized. The product check reproduces 0.050 from Table 2 with no other assumption. The second alternative is a transcription from another row. The printed 0.020 equals the Ind2 value, and Ind2 is a different pathway. The paper's own 49.90% share of the total effect supports 0.050.

For chk-2, the alternative denominator is 911, which reproduces 90.01%. The paper does not state 911, and it states 910 questionnaires distributed. The exclusion criterion (missing more than 15% of items) is an item-level rule with no count attached, so it does not provide another denominator. The paper does not state how many questionnaires were excluded at each step beyond 910 minus 820.

For chk-7, the Table 2 note states no absolute-value convention, and the other negative coefficients carry negative t values. For chk-8 and chk-9, Section 2.4 states two-tailed tests; one-tailed p values (0.0031 and 0.113) do not clear either row, and a multiple-testing adjustment would only raise p. For chk-10, ties at the median could explain unequal groups, but the text states equal groups.

For chk-3 to chk-6, the methods quote is the statement that 820 valid questionnaires were retained after excluding invalid responses. Each percentage uses n = 820 as its denominator, and each set of counts sums to that n.

The unsealed items each have a stated reason in the sections above.

## Limitations & Scope of Verdict

This audit covers the printed text, the six tables and the Section 3.1.1 percentages in the cached JATS XML. Raw data are not published (the paper states that the authors will make them available), so Table 3 rank statistics, Table 1 and Table 2 standard errors, and Table 6 bootstrap intervals were not recomputed from data. Figure 1 was not retrieved and no values were read from it. The recomputations described above are arithmetic on printed values, and each is stated as derived or printed in the text.

The verdict is FINDING_CONFIRMED with six defects, all located in the text, one percentage, one t value and one star. None of them changes the paper's reported direction of effects. The audit does not assess the causal interpretation, the choice of median splits, the cross-sectional design, the sampling method or the measurement instruments, all of which the paper itself discusses in Section 4.4. The findings are limited to what the printed numbers support.
