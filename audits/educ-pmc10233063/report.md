# Audit Report: Daily automated feedback enhances self-regulated learning: a longitudinal randomized field experiment

- Work ID: `educ-pmc10233063`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2023.1125873`
- PMCID: `PMC10233063`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The article reports a randomized field experiment on a learning diary with automated feedback. Students registered for the study (N = 256, printed) and were assigned to a learning diary with feedback (LDF, n = 129, printed) or without feedback (LD, n = 127, printed). After dropouts, 194 participants remained (LDF n = 98, LD n = 96, printed), and 62 dropped out (printed). The canonical source is the PMC full-text JATS XML, source `pmc_pmc10233063` (`jats_xml`). Table 1 to Table 8, the Methods sections on participants, missing data and multilevel analysis, the dropout analysis paragraph and the MANOVA paragraph were read from that file. The supporting material and the data repository were not retrieved, so no statement about them is tested here.

![Audit mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Five groups of numerical claims were tested. First, Table 1 reports group means and a participant mean for age, diary entries and self-efficacy. Second, Table 1 and the Results text report gender counts, dropout comparisons and a dropout chi-square, Chi2(1) = 0.28 with p = 0.60 (printed). Third, the text gives a dropout t-test, t(254) = -1.85 with p = 0.07 (printed). Fourth, the MANOVA paragraph gives two F statistics, F(7, 186) = 1.04 with p = 0.41 and F(7, 186) = 10.97 with p < 0.001 (printed). Fifth, Table 6 (evening block) and Table 7 print regression coefficients, standard errors and p-values, with star markers defined by the Table 6 footnote.

The verbatim passages used as kernel locators are the Table 1 block, the Methods sentence giving N = 256 and the group sizes, the missing-data sentence stating the final sample of 194, the MANOVA sentence, the Table 7 rows for planning and procrastination, and the Table 6 evening outcome row with its footnote. These were extracted with the repository quote tool from the cached source.

## Deterministic Forensic Verification

Sixteen kernel checks were sealed. Six reproduced: the age and diary-entry subgroup means in Table 1, the text t-test (t(254) = -1.85, p = 0.07), both MANOVA F statistics, and the transformative-planning coefficient in Table 7 (0.26, SE 0.09, p = 0.003). The F(7, 186) = 1.04 statistic gives p = 0.4047 (derived), which rounds to 0.40, not the printed 0.41; it was accepted as reproduced at the printed decimal places, within the kernel's half-unit rounding tolerance. Ten checks failed.

1. Self-efficacy, Table 1: the LDF mean 3.73 (n = 98) and LD mean 3.77 (n = 96) average to 3.75 (derived), with rounding range 3.745 to 3.755 (derived). The participant mean printed in the same row is 4.01 (printed), 0.26 above that range.
2. Informative procrastination, Table 7: coefficient -0.01 (printed), SE 0.07 (printed), p 0.981 (printed). The normal-reference p is 0.89 (derived), with rounding bounds 0.82 to 0.95 (derived).
3. Transformative procrastination, Table 7: coefficient -0.04, SE 0.22, p 0.883 (all printed). The normal-reference p is 0.857 (derived), with bounds 0.834 to 0.876 (derived).
4. Evening effort, Table 6: coefficient 0.09 and SE 0.09 (printed), starred *** (p < 0.001 by the footnote). The z statistic is 1.00 (derived), giving p 0.32 (derived) with bounds 0.27 to 0.37 (derived).

5. Self-efficacy, Table 1 against Table 4: the mean for the 194 participants is 4.01 in Table 1 and 3.75 in Table 4, with the same SD of 0.92 (all printed).
6. Gender by group, Table 1: 58 of 98 and 59 of 96 women give an uncorrected chi-square p of 0.746, Yates 0.859 and Fisher 0.771 (derived). The printed p is 0.365.
7. Gender by completion, Table 1: 117 of 194 and 30 of 62 women give p of 0.098, 0.132 and 0.107 (derived). The printed p is 0.158.
8. Dropout by group: 129 and 127 were randomized and 98 and 96 completed, so 31 dropped out of each group. The chi-square is 0.005 with p 0.944 (derived). The text prints 0.28 and p = 0.60.
9. Confirmative procrastination, Table 7: coefficient -0.23, SE 0.06, p 0.002 (printed). The normal-reference bounds are 0.00002 to 0.00054 (derived).
10. Effort, feedback effect, Table 6: 0.18 with SE 0.05 and no star (printed). The z statistic is 3.6 and p is 0.0003, with an upper bound of 0.0015 (derived). By the footnote, an estimate without a star has p of 0.05 or more.

In checks 6 to 8 the remaining cells are a printed total minus a printed count.

The examination inventory lists each sealed check with its identifier. The other entries cover the primary claim, the abstract, the supplement, and the unsealed or explained items.

## Counterfactual Mechanism & Sensitivity Analysis

For each failing regression check, three reference distributions were run: normal, t with 30 degrees of freedom and t with 193 degrees of freedom. The informative procrastination check fails under all three, with bounds 0.82 to 0.95 (derived) against the printed 0.981. The transformative procrastination check fails under all three, with upper bounds 0.876 (normal), 0.877 (t, df 30) and 0.877 (t, df 193) (derived) against the printed 0.883. The effort check fails under all three, with bounds 0.26 to 0.38 (derived) against a printed claim of p below 0.001.

The Table 7 confirmative procrastination row depends on the reference distribution, which the paper does not name. A t reference gives 0.002 only with 33 degrees of freedom or fewer. The satisfaction row 1.53 (SE 0.49, p = 0.002, printed) needs at least 57, although it rests on the fewest observations of the two (396 and 223 against 1,237 and 1,348, printed). The Methods describe maximum likelihood estimation in Stata 15.1 on 194 students. No single reference fits both rows, so the row is sealed as a failure. The effect is significant on every reading. The transformative procrastination row would fit only with 4 degrees of freedom or fewer.

For the effort row, an SE of 0.09 or more would be needed for an estimate of 0.18 to carry no star. The baseline row of the same model prints SE 0.09 beside an estimate of 0.09 with three stars. Exchanging the two SEs does not repair both rows, so the correct values cannot be identified from the paper.

For the three contingency failures, every variant the kernel computes was run (uncorrected chi-square, Yates-corrected chi-square and Fisher exact test). None reproduces the printed value at three decimals, so the mismatch does not depend on the choice of test. The subgroup checks have no alternative denominator that the paper prints, because the participant count 194 is stated in the text, the Table 1 header and the Methods sentence. The rounding tolerance for each printed mean is ±0.005, already included in the ranges above.

The feedback effects that the paper reports as significant are not contradicted. The reproduced coefficient for transformative planning keeps its direction and significance, and the MANOVA and dropout t statistics keep their printed p values. One failure touches the abstract: the effort effect is described as absent, while the printed estimate and SE give p below 0.002. The other failures concern baseline comparisons that stay non-significant, a pair of exchanged means, three p values whose decisions do not change, and one star on a baseline covariate.

## Falsification Checks & Alternative Explanations

A first alternative is that the Table 1 participant column refers to a different set of students, for example all 256 registrants. The table and the Methods text both print n = 194 for that column, so no alternative denominator is stated. A second alternative is that the means are medians or trimmed means. Nothing in the table or text says so, and the subgroup check treats them as means as printed.

A third alternative concerns the dropout self-efficacy statistic. The text reports t(254) = -1.85 with p = 0.07 and describes a small trend in which dropouts reported higher self-efficacy. The printed dropout mean is 3.75, below the participant mean of 4.01, so the printed direction is opposite to the text. Table 4 gives 3.75 for the participants, which suggests that the two cells in Table 1 were exchanged. With the cells exchanged, the direction agrees with the text and the group means average to the participant mean. Using the printed means and SDs, the Student t is -2.02 (derived), two-sided p 0.045 (derived), with bounds 0.036 to 0.055 (derived) that exclude the printed Table 1 p of 0.066. No kernel check computes a t test from means and SDs, so this is listed as unsealed. If it holds, the dropout self-efficacy difference would be significant at 0.05, contrary to the text.

A fourth alternative concerns Table 8. The self-motivation effect size printed as 0.20 does not follow from F(1, 192) = 20.99, which gives partial eta-squared 0.098 (derived). The other Table 8 effect sizes agree with the same formula within rounding (derived), so the self-motivation value is the only one that does not fit. No kernel type tests effect sizes.

A fifth alternative concerns the prose. The Discussion says that process feedback did not affect procrastination, but Table 7 prints a significant confirmative procrastination effect (printed p = 0.002), and a later paragraph says only confirmative feedback reduced procrastination. This is a contradiction between prose and table, which no kernel type tests.

## Limitations & Scope of Verdict

The verdict rests on the cached full-text JATS XML and the printed tables. The supporting material and the data repository were not retrieved, so model covariates, the exact multilevel specification and the reference distribution could not be checked beyond what the article body states. The causal claims about feedback effects are not testable from printed coefficients alone, and the primary inventory entry is recorded as untested for that reason.

Unsealed items, with reasons: the Table 1 group and dropout comparisons for the scale rows (means and SDs only, and no kernel check computes a test from them); the dropout self-efficacy t and p (same reason); the Table 8 self-motivation effect size (no kernel check tests an effect size); the self-efficacy diary mean, 4.22 in Table 4 and 4.55 in Table 5, where Table 4 averages person means and Table 5 reports a model mean; and the prose contradiction on procrastination. Each is recorded in this report with its printed and derived numbers.

The verdict is FINDING_CONFIRMED, with unclear headline impact and severity tier 2 (table arithmetic). The impact is unclear because the abstract says effort was not affected by feedback, and the printed effort estimate and SE do not support that. Every sealed discrepancy rests on printed values and on a deterministic kernel computation.
