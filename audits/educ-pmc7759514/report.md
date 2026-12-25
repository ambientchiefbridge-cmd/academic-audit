## Target Work & Canonical Source Anchors

This bundle covers "Perceived Social Support and Its Effects on Changes in the Affective and Eudaimonic Well-Being of Chilean University Students", published in Frontiers in Psychology in 2020 (DOI 10.3389/fpsyg.2020.590513, PMC7759514). The canonical source is the cached JATS full-text XML for PMC7759514. The numeric anchors are the abstract, the sample description in the Participants section, Tables 1 to 3, and the ANOVA paragraphs in the results. The supplementary material was not retrieved, and the raw item-level data are not in the paper.

The study follows 205 first-year students at a Chilean university through two measurements (2017 and 2018). The abstract gives 205 participants, and the sample paragraph states 131 men and 74 women, which sums to 205.

## Audited Claims & Verbatim Quotes

The audit covered the sex and faculty composition of the sample, the paired-sample t tests in Table 1, the percentages in the change-category table (Table 3), and the F statistics and printed p-value thresholds in the results paragraphs. The quoted statements are the following. The sample paragraph states that 74 (36.09%) of the participants were women and that 56.09% (n = 115) belonged to Engineering and Basic Sciences. Table 1 prints the paired t test for affective well-being as t(195) = 4.191 with a significance value of 0.001. Table 3 prints affective well-being change categories with a total of 196 and a footnote of 9 students with incomplete answers. The results state that social support from friends differed by affect group with "F(3,188) = 3.459 (p < 0.01)". The family-support result by eudaimonic group is stated as "F(1,91) = 7.557, p < 0.001". Correlations in Table 2 and the regression claims for the predictive hypothesis were not sealed, because the paper does not print the N behind them.

## Deterministic Forensic Verification

The audit ran 27 kernel checks and sealed all of them. Fourteen reproduce and thirteen do not.

The sample composition percentages were checked against the printed denominator of 205. The men share (131, 63.90%) reproduces. The women share (74, 36.09%) recomputes to 36.10 at two decimals, and the four faculty percentages (115, 56.09; 37, 18.04; 29, 14.14; 24, 11.70) recompute to 56.10, 18.05, 14.15 and 11.71. Each of these five failures is sealed as its own check.

Table 1 was checked as four paired t tests with n-1 degrees of freedom (friends, family, significant others, eudaimonic). All four p values reproduce at three decimals. The affective well-being test (t(195) = 4.191) does not: its two-tailed p is 0.000042, not the printed 0.001. The printed value differs from the recomputed value by 0.00096, beyond the 0.0005 half unit at three decimals. The significance decision at 0.05 is unchanged.

Table 3 was checked in two blocks. The eudaimonic block (96, 110 incomplete) reproduces exactly at its own denominator 206 (96 plus 110). The affective block (196, with 9 incomplete) fails at 205, the denominator given by its own footnote and by the abstract. Of its five printed percentages, four fail (16.0, 16.5, 55.3, 95.1 against recomputed 16.10, 16.59, 55.61, 95.61) and one (7.3) reproduces. Each failing row is sealed separately, and the passing row is sealed on its own. The four failures share one cause, the denominator.

The results paragraphs contain nine F tests with printed p-value thresholds that were sealed as nhst checks. Seven reproduce. Two do not: F(3,188) = 3.459 is printed as p < 0.01 but recomputes to p = 0.0175, and F(1,91) = 7.557 is printed as p < 0.001 but recomputes to p = 0.0072. Both remain below 0.05.

Two further F tests are printed with a comma as the decimal separator (F(3,190) = 3,242 and F(1,91) = 11,372). Their values cannot be bound to the source tokens, so they were not sealed. Their recomputed p values (0.0232 and 0.0011) are consistent with the printed thresholds.

Counts that can be summed were checked. The sex counts sum to 205, the faculty counts sum to 205, and the affective categories sum to 196 with 9 incomplete (205). The eudaimonic categories sum to 96 with 110 incomplete (206). This is one more than the 205 participants, and `e-t3-eud-total` seals it as a flow mismatch.

## Counterfactual Mechanism & Sensitivity Analysis

For the sample composition, the printed rounding pattern is one unit below the rounded value in each of the five percentages that fail. This pattern is consistent with truncation rather than rounding. A denominator other than 205 was tested. The percentages do not reproduce at 204 or 206 for the men and women rows, so the 205 denominator is the one the paper's counts support.

For the affective block of Table 3, all five printed percentages reproduce at 206, the denominator implied by the eudaimonic block. At 205 four of five fail. The paper does not state that the affective block uses 206. The footnote (196 plus 9 incomplete) and the abstract (205) both support 205. The sealed checks use 205. If the paper's true affective denominator were 206, the four failures would not stand, and the discrepancy would be a single count disagreement between the abstract and the footnote.

For the paired t test, the two-tailed p at 195 degrees of freedom is 0.000042. A one-tailed p (0.000021) also does not reproduce 0.001. The printed value is therefore not produced by either tailedness.

For the two F tests that fail, the threshold statements are the only elements affected. The F distribution gives p = 0.0175 for F(3,188) = 3.459 and p = 0.0072 for F(1,91) = 7.557. No correction is stated in the paper, and the recomputed values are the uncorrected F-distribution p values. The decision at 0.05 is unchanged for both. For the second test, the printed degrees of freedom may be the error: with F(3,91) = 7.557, p is 0.0001 and the printed threshold holds.

Partial eta squared values were compared with F(df1, df2) using eta squared = F x df1 / (F x df1 + df2). The affect-group values match. The five eudaimonic-group tests are printed with one numerator degree of freedom and do not match (for example, F(1,89) = 20.590 prints eta squared 0.410 and recomputes to 0.188). With three numerator degrees of freedom, as expected for four change categories, F values of 20.590, 11.006, 11.372 and 7.557 give the printed 0.410, 0.268, 0.273 and 0.199. The fifth, F = 214.267, gives the printed 0.322 only if F is 14.267. No kernel mode covers eta squared, so these were not sealed and are recorded in the inventory.

## Falsification Checks & Alternative Explanations

Each failing check was tested against the alternative that the printed denominator is wrong. For the sample composition, the 205 denominator is stated in the abstract and is the sum of the printed sex and faculty counts. For Table 3, the affective block's own footnote gives 205. No printed footnote gives 206 for that block.

Table 2 correlations were checked under N = 205 as an assumption. Under that assumption, 44 of 45 star levels match their p values. The exception is r = 0.23 (affective well-being T1 with others support T2), printed ** where the two-tailed p is 0.0009. Because the paper does not print the N used for the correlations, and pairwise deletion would change it, these were not sealed as checks.

The results also state a claim about the eudaimonic and family F tests that cannot be checked with the printed values alone because the model is not printed. Those statements are listed as untested in the inventory.

Table 1 and the results text report the same means and standard deviations (affective well-being M = 4.06, SD = 5.54 at the first measurement; M = 2.60, SD = 5.84 at the second). The values match; no kernel mode compares them sealed as a check.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text in the cached full-text XML. The supplementary material was not retrieved, and the paper's raw item-level data are not available, so no recomputation of regressions, the predictive hypothesis, or the eta squared values was possible. The sample size behind the correlations in Table 2 is not stated.

The findings are rounding and denominator discrepancies, one paired-test p value, and two F-test threshold statements. None of the failing checks bears on the paper's headline claim that social support is positively associated with well-being, which rests on correlations and models that were not recomputed. The headline impact is recorded as not affecting the headline finding, and the severity tier is set to the table arithmetic tier because of the Table 3 denominator disagreement.

The count of 206 implied by the eudaimonic block conflicts with the abstract's 205. The paper does not say which of the two counts is correct.

![Count and percentage verification diagram](diagrams/mechanism.svg)
