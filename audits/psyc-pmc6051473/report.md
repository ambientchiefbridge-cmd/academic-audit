# Audit Report: Real-time fMRI neurofeedback training of the amygdala activity with simultaneous EEG in veterans with combat-related PTSD.

- Work ID: `psyc-pmc6051473`
- Track: `psych-behavior`
- DOI: `10.1016/j.nicl.2018.04.010`
- PMCID: `PMC6051473`
- Journal: NeuroImage. Clinical

## Target Work & Canonical Source Anchors

The target is a 2018 controlled study of real-time fMRI neurofeedback of left amygdala activity in veterans with combat-related PTSD, with simultaneous EEG. Table 1 lists the experimental group (EG) as 20 participants who started and 15 who completed the study, and the control group (CG) as 11 who started and 8 who completed it. The only source used is the PubMed Central JATS XML record, which is the canonical source anchor for this bundle:

- `pmc_pmc6051473` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6051473&retmode=xml` (SHA-256: `256d0792a621e116f43c144d1bba52348e91888c822e2bb5e411ea0aa2275c7d`)

The record contains five tables and twelve figures. The supplementary file is listed but was not parsed. The record gives a received date of 2017-09-05, an accepted date of 2018-04-05 and a published date of 2018-04-08. Precheck found no retraction, expression of concern, linked newer version, or prior public scrutiny. Degrees of freedom in the printed tests imply the analysed sample sizes used below. Table 2 and the within-group tests use 15 EG completers (t with 14 df) and 8 CG completers (t with 7 df). The between-group change-score tests use t with 21 df, which equals 15 plus 8 minus 2. The session-1 tests use F(1,28) and t(18), which imply 19 EG and 11 CG participants with usable session-1 data. Table 1 lists 20 EG starters, so the analysed session-1 n is an inference from the degrees of freedom and is not stated in the paper.

## Audited Claims & Verbatim Quotes

Four groups of printed statistics were audited. The first is the set of within-group CAPS, HDRS, reexperiencing, avoidance and hyperarousal changes in Table 2, with t, p, q and d. The second is the between-group comparisons of change scores in the Results. The third is the run-level and session-level tests of left amygdala BOLD activity and LA-DLPFC connectivity reported in the Results as t and F statistics with p-values. The fourth is the Cohen's d values printed in the Results and Discussion.

Verbatim source text is carried in the source_locator field of each sealed check in proof.json, generated with the desk.py quote tool and checked by Gate A. The statistic strings below are the only printed text reproduced in this report. For the Table 2 EG total CAPS row, the printed cells are -3.69 and 0.0024 with q 0.004. For the between-group CAPS comparison, the printed string is t (21) = -0.90, p < 0.377. Each claim is restated here in neutral terms.

## Deterministic Forensic Verification

The kernel ran 37 printed test statistics in total: ten Table 2 rows and 27 t or F strings in the Results text. Of these, 26 are sealed as REPRODUCED_CLEAN checks. Eight text p-values, listed below, return MINOR_NHST_DRIFT when the printed less-than sign is read literally and REPRODUCED_CLEAN when the same value is read as an equality. One further text row repeated the same statistic as a Table 2 row, so it was counted once. Two text rows pass and were not sealed: Practice run in session 2, t(18) = 2.26, p < 0.037 (recomputed 0.03645), and Run 2 in session 2, t(18) = 2.56, p < 0.020 (recomputed 0.01968). Each recomputed p is the two-tailed p from the printed statistic and its degrees of freedom, computed with scipy. The range column gives the p-values at the two ends of the printed statistic's rounding interval (half a unit of its last printed digit).

Sealed rows (26):

| Row | Statistic | Printed p | Recomputed p | Range from printed-t rounding |
|---|---|---|---|---|
| EG total CAPS change (Table 2) | t(14) = -3.69 | 0.0024 | 0.00242 | 0.00240 to 0.00245 |
| EG avoidance CAPS change (Table 2) | t(14) = -3.78 | 0.0020 | 0.00203 | 0.00201 to 0.00205 |
| EG hyperarousal change (Table 2) | t(14) = -2.54 | 0.024 | 0.02357 | 0.02334 to 0.02380 |
| EG HDRS change (Table 2) | t(14) = -4.61 | 0.0004 | 0.00040 | 0.00040 to 0.00041 |
| EG reexperiencing change (Table 2) | t(14) = -1.56 | 0.142 | 0.14107 | 0.13990 to 0.14226 |
| CG total CAPS change (Table 2) | t(7) = -1.75 | 0.124 | 0.12359 | 0.12269 to 0.12450 |
| CG reexperiencing change (Table 2) | t(7) = -1.41 | 0.203 | 0.20139 | 0.19998 to 0.20281 |
| CG avoidance change (Table 2) | t(7) = -1.95 | 0.092 | 0.09217 | 0.09149 to 0.09285 |
| CG hyperarousal change (Table 2) | t(7) = 0.30 | 0.776 | 0.77289 | 0.76924 to 0.77655 |
| CG HDRS change (Table 2) | t(7) = -2.28 | 0.056 | 0.05664 | 0.05622 to 0.05706 |
| EG vs CG CAPS change (Results) | t(21) = -0.90 | 0.377 | 0.37833 | 0.37573 to 0.38093 |
| EG 2nd vs 1st session connectivity (Results) | t(14) = 2.71 | 0.017 | 0.01692 | 0.01676 to 0.01709 |
| EG 3rd vs 1st connectivity (Results) | t(14) = 2.55 | 0.023 | 0.02312 | 0.02289 to 0.02334 |
| EG vs CG HDRS change (Results) | t(21) = -0.22 | 0.825 | 0.82800 | 0.82415 to 0.83184 |
| CG 2nd vs 1st connectivity (Results) | t(7) = 0.327 | 0.754 | 0.75323 | 0.75287 to 0.75359 |
| CG 3rd vs 1st connectivity (Results) | t(7) = 0.334 | 0.749 | 0.74816 | 0.74780 to 0.74852 |
| Practice run LA BOLD vs zero (Results) | t(18) = 2.19 | 0.042 | 0.04194 | 0.04152 to 0.04235 |
| Mean LA BOLD across runs, 2nd session (Results) | t(18) = 2.14 | 0.047 | 0.04630 | 0.04585 to 0.04676 |
| Run 1 EG vs CG (Results) | t(28) = 2.51 | 0.018 | 0.01813 | 0.01792 to 0.01834 |
| Run 3 EG vs CG (Results) | t(28) = 1.84 | 0.076 | 0.07639 | 0.07564 to 0.07715 |
| Session 2 group effect on LA BOLD (Results) | F(1,27) = 2.12 | 0.157 | 0.15692 | 0.15645 to 0.15739 |
| Session 3 group effect on LA BOLD (Results) | F(1,25) = 0.90 | 0.351 | 0.35186 | 0.35055 to 0.35318 |
| Session 1 group effect on LA-DLPFC connectivity (Results) | F(1,21) = 0.791 | 0.384 | 0.38387 | 0.38373 to 0.38402 |
| Session 2 group effect on LA-DLPFC connectivity (Results) | F(1,21) = 4.39 | 0.049 | 0.04845 | 0.04834 to 0.04857 |
| Session 3 group effect on LA-DLPFC connectivity (Results) | F(1,21) = 4.55 | 0.045 | 0.04488 | 0.04477 to 0.04499 |
| Transfer vs Run 3 LA BOLD (Results) | t(18) = -1.66 | 0.114 | 0.11423 | 0.11322 to 0.11526 |

Rows that fail only under a literal less-than reading (8 text rows, not sealed):

| Row | Statistic | Printed p | Recomputed p | Rounds to printed value |
|---|---|---|---|---|
| EG total CAPS change (Results text) | t(14) = -3.69 | < 0.0024 | 0.00242 | yes |
| EG avoidance (Results text) | t(14) = -3.78 | < 0.0020 | 0.00203 | yes |
| EG HDRS (Results text) | t(14) = -4.61 | < 0.0004 | 0.00040 | yes |
| Run 3 LA BOLD vs zero (Results) | t(18) = 3.42 | < 0.003 | 0.00305 | yes |
| Transfer run LA BOLD vs zero (Results) | t(18) = 2.52 | < 0.021 | 0.02140 | yes |
| Mean LA BOLD across runs, 1st session (Results) | t(18) = 3.18 | < 0.005 | 0.00519 | yes |
| Session 1 group effect on LA BOLD (Results) | F(1,28) = 4.48 | < 0.043 | 0.04331 | yes |
| 3rd vs 1st connectivity change, EG vs CG (Results) | t(21) = 0.795 | < 0.435 | 0.43551 | see note |

The first seven rows reproduce to their printed precision. For example, the printed EG total CAPS value 0.0024 matches the recomputed 0.00242 when rounded to four decimals. The eighth row's point value is 0.43551, which rounds to 0.436, but the rounding range of the printed t (0.43522 to 0.43579) overlaps the rounding interval of 0.435. Rerun with the operator set to equality, all eight rows return REPRODUCED_CLEAN. The paper writes nearly every text p-value with a less-than sign, including non-significant ones such as p < 0.825, and Table 2 prints three of these same values (0.0024, 0.0020 and 0.0004) without the sign. The sign is therefore read here as the paper's notation for the computed value, not as a separate bound. Under a literal reading these eight strings would each be slightly inaccurate. No significance decision at 0.05 changes under either reading.

Derived checks that are not kernel checks and are not counted:

- Cohen's d. For the within-group tests the printed d equals t divided by the square root of n (sqrt(15) for EG, sqrt(8) for CG, sqrt(19) for the run-level tests). For the group contrasts the printed d equals t times sqrt(1/n1 + 1/n2), which is 0.4378 for 15 and 8 and 0.3789 for 19 and 11. Every printed d reproduces at two decimals under its rounding interval, with one exception listed in the next section.
- Benjamini-Hochberg q-values in Table 2. Applying a step-up BH adjustment to the five printed p-values within each group reproduces every printed q (EG: 0.004, 0.004, 0.030, 0.002, 0.142; CG: 0.207, 0.254, 0.207, 0.776, 0.207). The Results text q-values for the EG rows (below 0.004, below 0.030 and below 0.002) match the table.
- Joint check for the between-group CAPS contrast. The printed p of 0.377 and the printed d of -0.40 are reproduced together only when the absolute t lies between 0.9022 and 0.9035. That interval lies inside the printed rounding of t = -0.90, which is 0.895 to 0.905, so the pair is consistent.
- Sibling-split conservation and count-sum checks. No conservation or count-sum check was run, because the only table with counts (Table 1) prints no total and the paper gives no weighted means.

Discrepancies seen and not counted:

1. Session-2 average effect size. The Results text gives d = 0.50 for the average across the four session-2 runs, with t(18) = 2.14. The same formula reproduces the other six printed d values in this set at two decimals: 0.78 (t 3.42), 0.50 (t 2.19), 0.58 (t 2.52), 0.73 (t 3.18), 0.52 (t 2.26) and 0.59 (t 2.56). For t = 2.14 it gives d = 0.4909, with a range of 0.4898 to 0.4921, which rounds to 0.49. The printed 0.50 is 0.0029 outside the rounding interval of the derived value. No kernel check type tests Cohen's d, and the paper does not state its formula for this value, so this item is not sealed and stays open. The Discussion describes the effect as medium, and 0.49 and 0.50 differ by 0.01.
2. Eight less-than p-values that fail under a literal reading are listed in the table above.
3. The Abstract gives 80% of EG and 38% of CG as showing clinically meaningful CAPS reductions. The paper does not print the counts. Twelve of 15 gives 80%, and three of eight gives 37.5%, which rounds to 38%. Other denominators are possible, so the percentages are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the session-2 average effect size, the printed d of 0.50 would be reproduced by a t of at least 2.158 with 19 participants, which would print as 2.16. The printed t of 2.14 gives d = 0.4909. A Hedges small-sample correction applied to the same t gives g = 0.4702, which also does not round to 0.50. So neither the paired-sample d formula that reproduces the other printed values nor the small-sample corrected form reproduces 0.50 from the printed t. The printed p of 0.047 is consistent with t = 2.14 under its rounding, with a recomputed p of 0.04630 and a range of 0.04585 to 0.04676.

The sensitivity bounds used in this audit are the printed-precision bounds shown in the sealed table. Every sealed row's range overlaps the printed p's rounding interval, which is why each one is counted. No threshold for a future row is asserted here. A reader can verify a row by recomputing its t-to-p mapping from the printed statistic and degrees of freedom.

## Falsification Checks & Alternative Explanations

Tailedness. A two-tailed reading reproduces every counted p-value. A one-tailed reading would give p = 0.00121 for t(14) = -3.69, which does not match the printed 0.0024, so the two-tailed reading is the one the paper's numbers support.

Degrees of freedom. The within-group degrees of freedom (14 for EG, 7 for CG, 18 for the run-level tests) equal n minus 1 for the sample sizes above. The between-group degrees of freedom of 21 and 28 match the group sizes implied above after subtracting two. The Results name the session-1 group follow-up tests as independent-samples t-tests, and that reading is used here for the other group contrasts. Welch corrections were not tested because the paper does not report them.

Multiplicity. The printed q-values in Table 2 reproduce under Benjamini-Hochberg applied separately within each group of five outcomes, as the paper states it applied FDR correction. No alternative correction was needed to reproduce them.

Duplication. The ten Table 2 rows have distinct (t, p) pairs, so no whole-row or cloned-tuple duplication was found. The Results repeat one Table 2 statistic in text; it was counted once.

Alternative explanations for the d discrepancy. The paper does not state the effect-size formula used for the run averages. A pooled-SD formula, a different participant set, or a rounding of the underlying t before printing could in principle give 0.50. None of these can be tested from the printed values, so the item stays open for review.

Alternative explanations for the eight less-than rows. Each recomputed p range overlaps the printed rounding interval, so the difference is a matter of how the text's less-than sign is read, not of a value that disagrees with the table.

Alternative explanation for the session-1 sample sizes. The df imply 19 EG participants with session-1 data while Table 1 lists 20 EG starters. This is consistent with one starter lacking usable session-1 data, but the paper does not say so. It is not counted.

## Limitations & Scope of Verdict

The verdict covers the 26 printed test statistics listed in the sealed table, recomputed from the printed values and degrees of freedom. It does not cover the voxelwise cluster tables (Tables 3, 4 and 5), the figures, which were not parsed and from which no value was read, the supplementary material, which was listed but not parsed, or the partial correlations reported in the Results with r(15), which were not run through the kernel. The verdict does not assess whether the statistical models or the sham-control design are appropriate for the question, and it does not evaluate the clinical claims in the Abstract beyond the printed statistics.

The Discussion and Abstract both describe the EG reductions as significant and the between-group difference as not significant. The printed statistics support those descriptions at the printed precision. The one unresolved item is the session-2 d of 0.50, which the printed t does not reproduce; it is not sealed because no kernel check covers it and the formula is unstated. The eight less-than rows reproduce only when the sign is read as notation for the computed value, and they are listed above. Given these bounds, REPRODUCED_CLEAN is the verdict for the counted set, and it should not be read as covering the uncounted items.
