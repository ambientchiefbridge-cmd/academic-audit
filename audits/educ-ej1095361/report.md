# Audit Report: Effects of Concept Mapping Instruction Approach on Students' Achievement in Basic Science

- Work ID: `educ-ej1095361`
- Track: `education-policy`
- Journal: Journal of Education and Practice, vol. 7, no. 8 (2016)
- Verdict: FINDING_CONFIRMED, with two sealed text-against-table discrepancies (a reported mean and a critical F value), neither of which changes a test decision

## Target Work & Canonical Source Anchors

The audited article is a 2016 quasi-experimental study of concept mapping in basic science, carried out in Ebonyi State, Nigeria. It uses a pretest-posttest non-equivalent control group design with 122 junior secondary students: 70 in the treatment group and 52 in the control group, drawn from two schools. The analysis uses group means and standard deviations (Tables 1 to 3) and two analysis of covariance tables (Tables 7 and 8).

The canonical source is the open-access PDF `pdf_educ-ej1095361` (`oa_pdf`), at https://files.eric.ed.gov/fulltext/EJ1095361.pdf, SHA-256 `5f1a4c8f6bec7e1145ae5c54315bd012e7e90fc625e2db3d6a319e97915edfd1`. The first page's title and author list match the cached work record. The PDF has six pages. Tables 1, 2 and 3 appear on page 3 and Tables 7 and 8 on page 4. The PDF contains no figures. No supplement is part of the cached PDF, and none was retrieved.

## Audited Claims & Verbatim Quotes

1. Results, Research Question 1 (page 3): "From table 1, it can be observed that the adjusted mean achievement score for the experimental group is 47.72 and the adjusted mean achievement score for control group is 37.0000." Table 1 (page 3) prints "70 47.07 11.43" for the treatment group and "52 37.00 9.42" for the control group. The sentence attributes 47.72 to Table 1, which prints 47.07. This is sealed as `chk-t1-treatment-mean-text-vs-table`.

2. Table 7 (page 4), ANCOVA for achievement by teaching method and gender with interaction: "Main Effects 2677.913 2 1338.957 15.581", "Teaching Methods 2173.051 1 2173.051 25.287 3.84", "Gender 238.508 1 238.508 2.775", "2 - Way Interaction Teaching Methods & Gender 28.048 1 28.048 .326 3.84", "Explained 6508.676 4 1627.169 18.935", "Residual 10054.349 117 85.935", "Total 16563 121 136.885". The Main Effects row is discussed below and is not a discrepancy, because the paper does not state how the sums of squares were adjusted.

3. Table 8 (page 4), ANCOVA for the treatment group only: "Covariates 2298.366 1 2298.366 23.235", "Gender 88.758 1 88.758 .897 3.89", "Explained 2387.124 2 1193.562 12.066", "Residual 6627.519 67 98.918", "Total 9014.643 69 130.647".

4. Critical values. The Results text for Hypothesis 1 gives the critical F as 3.84 at alpha 0.05, which matches Table 7. For Hypothesis 3 the text reads "the ANCOVA table (Table 7) reveals that for the two-way interaction" the "critical value is 3.89", while the interaction row of Table 7 prints 3.84. This is sealed as `chk-t7-interaction-critical-f`. For Hypothesis 2 the text and Table 8 both print 3.89.

5. Summary of results (page 5): concept mapping is said to foster "both achievement and retention in basic science". The methods describe one achievement test and no retention measure.

## Deterministic Forensic Verification

Kernel checks sealed: 2. Failing (CLAIM_CONSISTENCY_MISMATCH): 2. Passing and sealed: 0.

Sealed discrepancies:
- `chk-t1-treatment-mean-text-vs-table` (matched, mean, 2 decimals). The text gives 47.72 and Table 1 gives 47.07. The gap is 0.65. The tolerance at two decimals is 0.01, so the gap is 65 times the tolerance.
- `chk-t7-interaction-critical-f` (matched, critical F, 2 decimals). The text gives 3.89 for the two-way interaction in Table 7 and the table row prints 3.84. The gap is 0.05 against a tolerance of 0.01.

Reported but not sealed:
- Table 7 Main Effects. Teaching Methods 2173.051 and Gender 238.508 sum to 2411.559, against a printed joint Main Effects value of 2677.913, a difference of 266.354. This is not sealed. When group sizes are unequal (70 and 52 here) and each main effect is adjusted for the other, the two adjusted sums of squares need not add up to the joint sum of squares. The paper does not state the adjustment method, so the difference is not a deterministic error.

Recomputed without a sealed check (all reproduce to the printed decimals):
- Every mean square and F value in Tables 7 and 8: 20 values, each a sum of squares over its df and each F over the residual mean square (85.935 for Table 7, 98.918 for Table 8).
- Table 7 Explained row equals Covariates + Main Effects + Interaction exactly: 3802.715 + 2677.913 + 28.048 = 6508.676.
- Table 7 Total: Explained + Residual = 16563.025, against the printed integer 16563, which is within the 0.5 rounding of an integer total. Total MS 16563.025 / 121 = 136.885.
- Table 8: Covariates + Gender = Explained (2298.366 + 88.758 = 2387.124), and Explained + Residual = Total (2387.124 + 6627.519 = 9014.643), both exact.
- Table 1 treatment row from Table 2: n-weighted mean (30 x 45.30 + 40 x 48.40) / 70 = 47.071, against printed 47.07; pooled SD 11.429, against printed 11.43.
- Table 3 treatment means (45.30 and 48.40) equal the Table 2 male and female means.
- Sample sizes: 70 + 52 = 122; Table 7 total df 121 = 122 - 1; Table 8 total df 69 = 70 - 1.
- Table 1 control mean 37.00 with n = 52, against the conventional subgroup means 35.90 (male) and 38.50 (female): the only integer split that reproduces 37.00 at two decimals is 30 male and 22 female. The control sex counts are not printed, so this is not sealed.

The Table 1 and Table 2 means are described in the Results text as adjusted. A weighted-mean check is informative only for raw means, so the pooled-SD and weighted-mean agreement above is reported without a sealed check.

Not recomputable: the interaction and gender p values in the Results text are not printed with standard errors, and no p value for any Table 7 or Table 8 term is printed. F values and degrees of freedom were therefore checked against their mean squares only. Computed two-sided p values for reference: teaching method F(1, 117) = 25.287, p = 1.8 x 10^-6; interaction F(1, 117) = 0.326, p = 0.569; gender in Table 8 F(1, 67) = 0.897, p = 0.347.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the critical value, replacing 3.89 with the table's 3.84 removes the second discrepancy. The interaction F of 0.326 is below both values, so the decision to retain the null hypothesis is the same either way. The exact 5 percent critical value on df (1, 117) is 3.92 (derived), and 0.326 is below that as well.

For the text value, the treatment-minus-control difference implied by the sentence is 47.72 - 37.00 = 10.72 points. Table 1 implies 47.07 - 37.00 = 10.07 points, a gap of 0.65 points, or 1.4 percent of the treatment mean. The Table 1 treatment mean reproduces from Table 2 (47.071), so the printed table value is the one consistent with the printed subgroup rows. The teaching-method F does not depend on these means, since it is computed from sums of squares.

Interaction and gender: the interaction F of 0.326 and the gender-in-treatment F of 0.897 are both far below any threshold used in the paper, and neither sealed discrepancy touches them.

## Falsification Checks & Alternative Explanations

Main Effects sums of squares (not sealed). The Explained row equals the covariate, joint main-effects and interaction rows added together (3802.715 + 2677.913 + 28.048 = 6508.676). That is the usual layout when terms are entered in blocks: covariate first, then the two main effects together, then the interaction. Within the main-effects block, each factor may be reported after adjustment for the other one. In an unbalanced design those two adjusted values do not have to sum to the block value. The printed numbers are compatible with that layout, and the paper does not name its method.

Matched mean discrepancy. Both sides carry the same adjustment label, taken from the paper's own Results paragraph on Table 1; the Table 1 column heading itself reads Mean. The text may refer to a covariate-adjusted mean that the paper does not print. No covariate values or adjusted means appear anywhere in the paper, so such a value cannot be recomputed. The sentence, however, assigns 47.72 to Table 1, and Table 1 prints 47.07 in that row. Both sides are labelled adjusted in the paper's own description. The gap of 0.65 points is not within rounding under either reading.

Critical values. The sentence for Hypothesis 3 names Table 7 and the two-way interaction, and states alpha 0.05, so it refers to the same row that prints 3.84. Rounding cannot turn 3.84 into 3.89. The value 3.89 is the one printed in Table 8 for a different test, which is a possible source of the difference, though the paper does not say so. Separately, 3.84 equals the large-sample limit of F(1, df) at alpha 0.05 (3.841), not F(1, 117) (3.922), and 3.89 is not F(1, 67) (3.984). Use of tabled approximations would explain these last two differences, so they are listed without a sealed check. Each tested F (25.287, 0.326, 0.897) lies far from every threshold printed or computed, so no decision in the paper changes.

Control-group composition. The control group's male and female counts are not printed. The only integer split that reproduces its mean of 37.00 from the conventional subgroup means is 30 male and 22 female. That is an inference, not a printed fact, and it is not sealed.

Retention. The summary of results refers to retention. No retention measure is described in the methods or reported in a table. This is a qualitative claim without data, and it is reported as inconclusive.

## Limitations & Scope of Verdict

The verdict covers the two sealed text-against-table discrepancies and the recomputation of the printed tables and text. It does not cover the study design, the sampling description (two schools, simple random sampling, a coin toss to assign treatment), the reliability coefficient of 0.97, or the validity of the achievement instrument, which are described in the text and cannot be checked from printed numbers. The PDF contains no figures, so no values were read from images. No supplement was retrieved. The paper prints no p values for the ANCOVA terms, so p values quoted above are computed from printed F values and df and are not compared with any printed p. The sum-of-squares type is not stated. The sealed discrepancies do not change the direction of the teaching-method result or any hypothesis decision. The verdict does not assess whether the treatment effect is causal, since the design is quasi-experimental with non-equivalent groups.
