# Audit Report: An evaluation of a common elements treatment approach for youth in Somali refugee camps.

- Work ID: `psyc-pmc5981655`
- Track: `psych-behavior`
- DOI: `10.1017/gmh.2018.7`
- PMCID: `PMC5981655`
- Journal: Global mental health (Cambridge, England)

## Target Work & Canonical Source Anchors

- `pmc_pmc5981655` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5981655&retmode=xml` (SHA-256: `e5feb506bd3b303bc2cad59731aa0e434e10f8d0e47cee79083db73ffc1d31eb`)

This is an uncontrolled pilot evaluation of the Common Elements Treatment Approach for youth (CETA-Youth) delivered by lay counselors to children and caregivers in three Somali refugee camps. Of 45 children eligible for treatment, the text reports 38 enrolled and 37 completers with paired pre and post assessments; Table 3 reports N = 37. Pre-post change is tested with paired t tests for normally distributed scores and Wilcoxon rank-sum tests for non-normal scores (marked with a dagger in Table 3). The primary inferential outputs are the Table 3 statistics and the matching Results text.

Table 2 reports sample characteristics with N = 37 in its caption. Several printed percentages in that table do not reproduce with a denominator of 37, as described below. Figure 1 is a participant flowchart and was not used as numeric data.

## Audited Claims & Verbatim Quotes

Four printed test statistics with their p-values were audited:

- Table 3, child well-being (t = 4.58, printed p "=.0001", d = 0.75): "Child well-being 47.48 (15.98) 62.72 (15.34) 4.58 =.0001 0.75 Caregiver scales".
- Table 3, child internalizing (t = 8.35, printed p "<.0001", d = 1.37): "Achenbach: Internalizing with qualitative items 25.73 (12.01) 7.77 (10.14) 8.35 <.0001 1.37".
- Table 3, child PTS (t = 10.39, printed p "<.0001", d = 1.71): "20.84 (8.69) 5.57 (5.89) 10.39 <.0001 1.71 Child well-being".
- Results, caregiver externalizing (Z = 4.625, printed p "< 0.001"): "caregiver-reported externalizing symptoms from baseline ( Mdn = 7) to post-treatment ( Mdn = 2); Z = 4.625, p < 0.001, with a large effect size ( r = 0.82)."

The Methods sentence used for the falsification field: "treatment completers experienced statistically significant changes from pre- to post-treatment, we conducted paired sample t tests for normally distributed outcomes and Wilcoxon Rank-sum tests for non-normally distributed outcomes."

Text sentences checked against the table: the child well-being result is given as "t(4) = −4.58, p < 0.001," and the internalizing result as "t(36) = 8.35, p < 0.001."

## Deterministic Forensic Verification

Rows run: 4 nhst recomputations. Rows sealed: 4. All four are REPRODUCED_CLEAN.

- Child well-being, t = 4.58 with 36 degrees of freedom (37 paired completers): the recomputed two-sided p is 0.0000538, which rounds to the printed 0.0001 at four decimals.
- Child internalizing, t = 8.35 with 36 degrees of freedom: recomputed p is 6.1e-10, below the printed bound 0.0001.
- Child PTS, t = 10.39 with 36 degrees of freedom: recomputed p is 2.2e-12, below 0.0001.
- Caregiver externalizing, Z = 4.625 (normal approximation, two-sided): recomputed p is 3.7e-6, below the printed bound 0.001.

Degrees of freedom: the Methods specify paired t tests, and the text reports t(36) for the paired internalizing and PTS results, so df = 36 is used for all t rows. The Table 3 t statistics do not print df.

Effect-size arithmetic (derived, not sealed because no kernel check type tests effect sizes): for paired t rows, d = t / sqrt(37) gives 1.373 (printed 1.37), 1.708 (printed 1.71) and 0.753 (printed 0.75). The Table 3 values reproduce. For the Wilcoxon rows, r = Z / sqrt(37) gives 0.815 for child externalizing (Table 3: 0.82; Results text: 0.85), 0.816 for caregiver internalizing (Table 3: 0.82; text: 0.85), 0.760 for caregiver externalizing (Table 3: 0.76; text: 0.82), and 0.850 for caregiver PTS (Table 3: 0.85; text: 0.76). The Table 3 column matches Z / sqrt(37) in all four rows. The Results text values do not match in all four rows, and the text values for caregiver externalizing and caregiver PTS appear to be transposed.

Count reconciliations not counted: the eligibility counts (45 eligible, 8 not enrolled, 38 enrolled) sum to 46, not 45. Using 46 as the eligible total reproduces the printed 17% (8 / 46 = 17.4%) and 83% (38 / 46 = 82.6%). Table 2 percentages reproduce with other denominators, not with 37: child sex 44.44% equals 16 / 36; caregiver sex 82.86% equals 29 / 35; child education percentages are all multiples of 1/32.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the only recomputation used for sealing: a printed test statistic and its degrees of freedom produce a two-sided p-value, which is compared with the printed bound at its printed precision. At four printed decimals the rounding half-unit is 0.00005. The child well-being p-value of 0.0000538 is 0.0000038 above that boundary, so it rounds to the printed 0.0001; this row sits close to its rounding edge.

Under the text's degrees of freedom of 4, the child well-being result would give p = 0.0102 instead of below 0.001. With df = 36, the paired-design value used elsewhere in the paper, the printed p is reproduced. Under df = 4 the decision at alpha = 0.05 is unchanged, so this is not counted as a finding.

Sensitivity of the Wilcoxon effect sizes to N: with N = 37, the Results text's r = 0.82 for caregiver externalizing would require Z = 0.82 x sqrt(37) = 4.99, against the printed Z of 4.625. The text's r = 0.76 for caregiver PTS would require Z = 4.62, against the printed Z of 5.168. The printed Z values reproduce the Table 3 effect sizes (0.76 and 0.85), so the Table 3 values are the ones consistent with the printed Z statistics at N = 37.

## Falsification Checks & Alternative Explanations

Alternative explanation for the child well-being df: the text may use a different test (for example, a df of 4 from a different subsample). The printed table value of 4.58 is paired with N = 37 in the same table, and the Results description of "t(4)" is not otherwise supported by any printed sample size. This alternative is not tested further.

Alternative explanation for the Table 3 p-values: the caregiver rows are Wilcoxon rank-sum statistics with normal approximation. The two-sided normal p-values were used; an exact Wilcoxon p would differ. The Z values are printed without an exact p, so only the bound is tested.

Independent-samples comparison of child age, Results paragraph (printed p = 0.043, non-participants n = 8, mean 13.75, SD 2.31; participants n = 37, mean 11.21, SD 3.18): a pooled-variance t test with those printed values gives p = 0.039, and Welch gives p = 0.021. The printed p is not reproduced by either variant, and the test variant is not stated. Both variants fall below 0.05, so the significance decision is unchanged, and this is not counted.

Discrepancies between text and printed values, not counted:

1. Results internalizing: text gives s.d. = 1.97 at baseline and s.d. = 1.66 at follow-up. The table gives SDs of 12.01 and 10.14. The text values equal SDs divided by sqrt(37), which are 1.974 and 1.667. The follow-up value differs from 1.667 by 0.007, which is below the 0.2-point tolerance.

2. Means in the text differ from Table 3 by 0.01 for three rows: internalizing follow-up (7.76 vs 7.77), PTS baseline (20.83 vs 20.84), and PTS follow-up (5.56 vs 5.57). The text t of 10.38 for PTS compares with 10.39 in the table. These are within rounding tolerance.

3. Effect sizes for the four Wilcoxon rows differ between text and table, as described above. Because no kernel check type recomputes r from Z and N, these are reported here and not sealed. They are the main unresolved discrepancy in this paper.

4. Eligibility counts sum to 46 against a stated eligible total of 45, as described above. The printed 17% and 83% reproduce with 46.

5. Counselor load: the text states 17 counselors provided CETA to 2.29 participants on average. With 37 participants, 37 / 17 = 2.18 and 37 / 16 = 2.31; no integer count of counselors gives 2.29 from 37 participants. The denominator for this average is not printed.

6. Table 2 denominators: child sex 44.44%, caregiver sex 82.86%, and child education percentages reproduce with denominators of 36, 35 and 32 respectively, not the caption's N = 37. No missing-data rule is printed.

7. Child PTS mean: text 20.83 versus table 20.84, as noted above.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the four sealed p-value recomputations. The runbook requires at least two substantive checks for this verdict; four were sealed. Each uses a printed statistic and the df implied by the paper's paired design.

Not audited: the means and SDs in Table 3 (the paired t statistics cannot be recomputed without the SD of change scores), the Wilcoxon exact p-values, the effect sizes as an independent kernel check, the caregiver and child qualitative counts, the Table 4 minutes, and the Cronbach alpha values. The study is uncontrolled with 37 completers, and the paper states this limitation. No retraction, expression of concern or prior scrutiny was found by precheck.

The Results effect-size discrepancies and the eligibility and denominator mismatches are reported above as unresolved text and table issues. They do not change any sealed check.
