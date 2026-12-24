# Audit Report: The Effects of Writing to Learn (WTL) on Academic Achievement and Attitude to Lesson in English Classes

- Work ID: `educ-ej1113903`
- Track: `education-policy`
- DOI: `10.13189/ujer.2016.040928` (printed on page 1)
- Journal: Universal Journal of Educational Research 4(9): 2163-2173, 2016

## Target Work & Canonical Source Anchors

The canonical source is the open-access PDF `pdf_educ-ej1113903` (`oa_pdf`) at `https://files.eric.ed.gov/fulltext/EJ1113903.pdf`, SHA-256 `330f3ee4965524ec57b09dde77ae7f32a17e642cc51a7e12ff1eecddb1856f8d`, 11 pages. The study is a mixed-method, non-equivalent control-group quasi-experiment with 84 eleventh-grade students at one state school: experimental group 1 (EG1, n = 29), experimental group 2 (EG2, n = 32), and a control group (CG, n = 23). The outcomes are a 25-item Simple Past Tense achievement test (SPTAT) and a 28-item attitude questionnaire (AELQ), analysed with Kruskal-Wallis, Mann-Whitney and Wilcoxon tests. Precheck found 25 quoted spans, no star-footnote disclosure lines, and no prior-scrutiny notice. The paper contains only tables and no figure images, so no value was read off a figure.

## Audited Claims & Verbatim Quotes

Five printed claims were checked against each other:

1. Abstract, page 1: "84 students (43 male, 41 female)".
2. Section 2.2, page 3: "EG1 consisted of 29 students (10 males, 19 females), EG2 consisted of 32 students (32 females) and the CG consisted of 23 students (23 males)."
3. Table 7, page 6 (AELQ pre-test Kruskal-Wallis): mean ranks 37.57 (EG1), 41.67 (EG2), 43.96 (CG); chi-square 0.969, p 0.616.
4. Table 11, page 7 (AELQ Wilcoxon, CG row): Negative Ranks 16, mean rank 11.90, sum 178,50; Positive Ranks 7, mean rank 10.64, sum 74,50; Ties 0; Total 23.
5. Section 2.3.1, page 5: "The average difficulty level of these 25 questions was found to be 0.54."

## Deterministic Forensic Verification

Five checks were sealed: two claim-consistency rows (chk-1, chk-2) and three weighted-mean rows (chk-3, chk-4, chk-5). The following rows were run by hand and not sealed.

- Kruskal-Wallis recomputed from printed mean ranks (H = 12/(N(N+1)) x sum(R_i^2/n_i) - 3(N+1), N = 84): Table 5 gives H = 4.582 against printed 4.586 (within rounding of the two-decimal mean ranks); Table 13 gives 13.792 against printed 13.788 (within rounding); Table 10 gives 39.376 against printed 40.333 (not sealed, see below); Table 7 gives -18.12 (see chk-3 below).
- Chi-square p-values at df = 2 for the printed statistics: 4.586 gives p = 0.101 (printed 0.101); 0.969 gives p = 0.616 (printed 0.616); 40.333 gives p = 2.8 x 10^-9 (printed 0.000); 13.788 gives p = 0.0010 (printed 0.001). All four reproduce.
- Wilcoxon z values recomputed with the normal approximation z = (T - n(n+1)/4) / sqrt(n(n+1)(2n+1)/24), using the printed rank sums. Table 11 EG1: 2.539 (printed 2.540). Table 11 EG2: 1.378 (printed 1.379). Table 11 CG: -1.688 with 22 ranked differences (printed -1.689), but -1.931 with the 23 ranked differences that the row prints. Table 8 EG1: 4.703 (printed 4.711). Table 8 EG2: 4.937 (printed 4.948). Table 8 CG: 3.827 (printed 3.839; 3 zero differences dropped, n = 20, T = 2.5).
- Table 3 summary statements: the mean of the 25 printed d values is 0.358, matching the text's 0.36. The mean of the 25 printed p values is 0.4204, and the largest p is 0.52. The text's 0.54 does not reproduce (chk-5). The Table 3 item-total range 0.38 to 0.63 matches the text. Cronbach's alpha and the Spearman-Brown value were not recomputed because no half-test correlation is printed.

Sealed checks:

- chk-1 (claim_consistency, flow, male students): the printed Section 2.2 male counts sum to 10 + 23 = 33; the abstract prints 43. Mismatch. The stages are EG1 (10), EG2 (0) and CG (23). The EG2 zero is 32 students minus 32 females, both printed, and makes the stages exhaustive.
- chk-2 (claim_consistency, flow, female students): the printed Section 2.2 female counts sum to 19 + 32 = 51; the abstract prints 41. Mismatch. The stages are EG1 (19), EG2 (32) and CG (0). The CG zero is 23 students minus 23 males, both printed. Both count pairs total 84, so the two sources give two different splits of the same 84 students. Each count differs from its counterpart by one digit (33 and 43; 51 and 41).
- chk-3 (table_ratio_and_subgroup, Table 7 mean ranks): 84 ranked students must have an overall mean rank of (84 + 1) / 2 = 42.5 (derived). The printed mean ranks weighted by group size give 3434.05 / 84 = 40.88. Mismatch. In rank totals, 1089.53 + 1333.44 + 1011.08 = 3434.05 against 3570, a gap of 135.95. Tables 5, 10 and 13 satisfy the same identity: their printed mean ranks total 3570.3, 3570.0 and 3570.1.
- chk-4 (table_ratio_and_subgroup, Table 11 CG row): 23 ranked differences must have a mean rank of 12.0 (derived). The printed 16 negative ranks at 11.90 and 7 positive ranks at 10.64 give 11.52. Mismatch. Within the row, 16 x 11.90 = 190.4, not the printed sum of 178.50.
- chk-5 (table_ratio_and_subgroup, item difficulty): the text gives an average difficulty of 0.54 for the 25 questions. The 25 printed p values average 0.4204, and the largest is 0.52. Mismatch.

All five sealed checks are findings.

Not sealed, with reasons:

- Table 10, Kruskal-Wallis H: the mean ranks reproduce the rank total (3570.0), but H from them is 39.376 against the printed 40.333. The paper does not state a tie correction, and tie correction can only raise H. The post-test scores are integers, so ties are expected, but no tie counts are printed, so the difference cannot be tested deterministically. The p-value is below 0.001 under either value, so the decision is unchanged.
- Table 8 and Table 11 Wilcoxon z values differ from the normal-approximation recomputation by 0.001 to 0.012 (listed above). No kernel check recomputes a Wilcoxon z from rank sums, so these rows are not sealed. Table 11 EG1 (2.539 against 2.540) and EG2 (1.378 against 1.379) are at the edge of the three-decimal rounding tolerance. The Table 8 values (0.008 to 0.012 apart) are outside it. All Table 8 p-values are below 0.001 under either value.
- Table 5 H (4.582 against 4.586) and Table 13 H (13.792 against 13.788) are within rounding of the two-decimal mean ranks.
- Table 3 Cronbach's alpha (0.81) and the Spearman-Brown value (0.89) were not recomputed; no half-test correlation is printed.
- Tables 4, 6, 9 and 12 report means with two decimals and group sizes. These were not run through a GRIM check, which is not a substantive check at this precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed totals against the totals the printed counts or ranks imply. The values below are derived by the arithmetic shown; none is printed in the paper.

- chk-1 and chk-2: the methods' male total (33) and female total (51) together give 84 students, as do the abstract's totals (43 and 41). If the EG1 split were the abstract's split, EG1 would need 20 males and 9 females (20 + 23 = 43 males; 9 + 32 = 41 females), which changes two counts in the same row. The paper does not state which split is correct.
- Table 7 (chk-3): the rank sum closes at 3570 only if one printed mean rank changes. The implied values are: EG1 42.26 (printed 37.57), EG2 45.92 (printed 41.67), or CG 49.87 (printed 43.96). None is a one-digit change, so no single printed digit explains the gap.
- Table 11 CG row (chk-4): the row reconciles if the negative-rank count is 15 and there is 1 tie. Then 15 x 11.90 = 178.50, the two sums total 253 = 22 x 23 / 2, the row still totals 23 students, and z is -1.688 against the printed -1.689. The printed 16 negative ranks and 0 ties fit none of these. This suggests that the two counts are misprinted and that the test result itself is not affected; the paper does not state this.
- Table 3 (chk-5): for the mean to reach 0.54, the 25 item p-values would need to total 13.50 instead of 10.51, a difference of 2.99. No printed item reaches 0.54.

Rounding bounds: each printed mean rank carries a half-unit of 0.005. For the Table 7 rank sums this adds at most 0.005 x 29 + 0.005 x 32 + 0.005 x 23 = 0.42 to the rank total, so the rank total lies between 3433.6 and 3434.5, far from 3570. For the Table 3 mean the 25 two-decimal values can move by at most 0.005, giving 0.415 to 0.425, far from 0.535 to 0.545. The counts in chk-1 and chk-2 are exact integers.

## Falsification Checks & Alternative Explanations

Each sealed check was rerun under the benign alternatives the paper does not rule out. None clears a check.

- Different time point or attrition for the gender counts (chk-1, chk-2): the paper reports no attrition, exclusions or later enrolment, and the group totals reach 84 in both sources. No stated basis reconciles the splits.
- Tie handling for the Table 7 rank sums (chk-3): average ranks preserve the rank total under ties, so tie correction cannot close the gap.
- Group size for the Table 7 rank sums (chk-3): the printed group sizes sum to 84 and match the other tables, so a different N does not explain the gap.
- Other summary of the item difficulties (chk-5): the mean, median (0.42) and the distinctiveness column (0.358) were all tested. None gives 0.54. The paper states no weighting or item exclusion.
- Different counts for the Table 11 CG row (chk-4): 15 negative ranks and 1 tie would reconcile the row, as shown above. The printed counts are 16 and 0, so the printed row remains inconsistent. The EG1 and EG2 rows of the same table reconcile as printed, with rank totals of 406 and 465.

Table 7 chi-square (hand check): the printed 0.969 cannot be reproduced from the printed mean ranks, because the Kruskal-Wallis H computed from them is negative (-18.12). The pre-test attitude comparison therefore cannot be checked from the printed values, and the paper uses that comparison to describe the groups as similar before the intervention.

## Limitations & Scope of Verdict

The verdict covers the printed statistics in the open-access PDF only. No raw data, questionnaire responses, rank-level data, or supplement were available, so the recomputations depend on the printed summaries and their rounding. The expected mean ranks of 42.5 and 12.0 are derived from the printed group sizes (84 and 23), are not printed in the paper, and are labelled as derived above. The finding that the paper's gender counts differ is a statement about two printed sentences that cannot both be correct; the paper does not state which is correct. The check does not assess the study design, the choice of tests, the validity of the instruments, or whether the intervention produced the reported differences. The post-test significance decisions in Tables 10 and 13 are not changed by any sealed finding on the printed values. The discrepancies listed here concern printed arithmetic, and no conclusion about the authors' intent is drawn.
