# Audit Report: A randomized controlled trial of a transdiagnostic cognitive-behavioral intervention for Afro-descendants' survivors of systemic violence in Colombia.

- Work ID: `nutr-pmc6287825`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0208483`
- PMCID: `PMC6287825`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6287825` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6287825&retmode=xml` (SHA-256: `e339ae058eb603348886ad773ad63d46aef1de5571158c594a17b9972b7895ec`)
- `ctgov_nct01856673` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01856673` (SHA-256: `fe2bf7418ac2efda67142a6d97d0017d8d938c29d0958ebcefb2c9ab14ebef39`)

The paper reports a two-arm randomized trial of a cognitive-behavioral intervention (CETA) in two Colombian cities, Buenaventura and Quibdó. Precheck found six tables and five figures and no printed test statistics for the NHST scan (`nhst_scanned=0`). The tables were therefore opened before the text. Table 1 holds counts, row percentages and printed p-values, which is deterministic material. Table 2 holds means with 95% confidence intervals and differences. Table 3 holds subgroup mean differences with confidence intervals. The audit covers the categorical rows of Table 1 and the two p-values of Table 4. Tables 2 and 3 were read and are reported below, with the reason each was not sealed.

## Audited Claims & Verbatim Quotes

Table 1 was audited row by row for both sites (Buenaventura with control n = 88 and CETA n = 92; Quibdó with control n = 83 and CETA n = 83). The printed footnote reads: "SD: Standard deviation a Chi-square test, b t test, c Fisher's exact test." Every Table 1 check cites the Table 1 block of the JATS XML (`pone.0208483.t001`), and the two Table 4 checks cite `pone.0208483.t004`. The quoted blocks used as source locators are:

- Gender: "Men 9 (45) 11 (55) 12 (44.4) 15 (55.6) Women 79 (49.4) 81 (50.6) 71 (51) 68 (48.9)"
- Education: "No education 7 (38.9) 11 (61.1) 18 (46.1) 21 (53.9) Primary 39 (54.2) 33 (45.8) 37 (49.3) 38 (51.7) Secondary or above 42 (48.9) 48 (53.3) 28 (53.9) 24 (46.1)"
- Employment: "Employed 18 (56.3) 14 (43.7) 11 (42.3) 15 (57.7) Informal worker 18 (39.1) 28 (60.9) 15 (51.7) 14 (48.3) Unemployed 52 (51) 50 (49) 57 (51.4) 54 (28.6)"
- Marital status: "Partnered 45 (47.4) 50 (52.6) 37 (46.3) 43 (53.7) Single 43 (50.6) 42 (49.4) 45 (52.9) 40 (47.1)"

Table 2 was read for its printed values. Its eight "Diff" rows were checked by arithmetic. Table 3 was read for confidence-interval placement.

## Deterministic Forensic Verification

Rows run: 14 categorical Table 1 variables (seven per site) and the two Table 4 blocks. `contingency` checks run and sealed: 27. Seventeen reproduce and ten are findings.

- P-value checks on Table 1: 11 sealed, 9 reproduce, 2 fail (chk-19 and chk-20). Each names its test with `test_method`: uncorrected chi-square for the chi-square rows, and two-sided Fisher's exact for the two 2 x 2 rows labelled c (Quibdó marital status and Quibdó displaced).
- P-value checks on Table 4 (sessions above the median by community worker): 2 sealed, both reproduce. Uncorrected chi-square gives 0.2003 for Buenaventura and 0.2514 for Quibdó, against the printed 0.20 and 0.25.
- Row-percentage checks on Table 1: 14 sealed, covering 74 printed percentages. Six variables reproduce in full (Buenaventura gender, marital status and displaced; Quibdó gender, displaced and flooring). Eight fail, on 14 cells in total.

Every count column sums to its printed group size in both arms for all 14 variables, once the "Missing data" rows are included.

The percentages are row-wise: each is an arm's count divided by control plus CETA for that row. Table 1 prints no row totals, so each denominator is derived as the sum of the two printed counts, and it is bound that way in `proof.json`. The other 60 percentages follow this rule, which confirms the denominator.

P-value findings:

- Buenaventura flooring (chk-19): printed 0.54; the chi-square test the footnote names gives 0.4655.
- Buenaventura marital status (chk-20): printed 0.66; the same test gives 0.6662, which rounds to 0.67.

Percentage findings:

- Quibdó employment, Unemployed, CETA: printed 28.6; 54/111 = 48.649.
- Buenaventura education, Secondary or above, control: printed 48.9; 42/90 = 46.667.
- Quibdó health care regime, Missing data row: printed 25 and 75 from counts 1 and 2; the row-wise values are 33.3 and 66.7.
- Quibdó education, five cells: Primary, CETA printed 51.7 against 38/75 = 50.667; No education printed 46.1 and 53.9 against 18/39 = 46.154 and 21/39 = 53.846; Secondary or above printed 53.9 and 46.1 against 28/52 = 53.846 and 24/52 = 46.154.
- Buenaventura health care regime, Subsidized: printed 47.8 and 52.2; 78/163 = 47.853 and 85/163 = 52.147.
- Buenaventura flooring, Tile, CETA: printed 52.5; 41/78 = 52.564.
- Buenaventura employment, Employed, CETA: printed 43.7; 14/32 = 43.750 exactly.
- Quibdó marital status, Partnered, CETA: printed 53.7; 43/80 = 53.750 exactly.

The last two sit exactly on the rounding boundary. The kernel accepts half-up and half-even rounding, and both give 43.8 and 53.8, so it flags them. They are the weakest of the ten findings.

Not sealed, with reasons:

- Fisher-labelled p-values on the 3 x 2 and larger tables. The kernel computes Fisher's exact test only for 2 x 2 tables. A separate exact computation in SciPy gives 0.143 for Quibdó flooring (printed 0.14) and 0.424 for Quibdó health care regime when the Missing data row is included as a category (printed 0.42), so both reproduce. For Buenaventura health care regime it gives 0.067 against a printed 0.08; the uncorrected chi-square gives 0.078, which rounds to the printed value, so that cell may carry the wrong test label. It is above 0.05 either way.
- Two-sample t-test p-values (age, traumatic experiences, and the mean-scale rows). The paper does not state Student or Welch.
- Baseline Carlisle screen (a precheck lead). With the printed one-decimal means and standard deviations, the kernel's Welch-based run flags Buenaventura as `BASELINE_DISTRIBUTION_ANOMALY` (adjusted p 0.00063). That flag rests on three variables with identical printed means (post-trauma stress, women's dysfunction, men's dysfunction), which give p = 1.0. Each printed mean carries ±0.05 rounding. Setting those three pairs to the edges of their rounding spans (control high, CETA low) gives p about 0.18 to 0.23, and the same kernel run then returns `REPRODUCED_CLEAN` (adjusted p 0.285). The flag therefore depends on rounding and on an unstated t-test variant, so it is not sealed. The Quibdó run was `REPRODUCED_CLEAN`.
- Table 2 "Diff" rows. All eight reproduce from the printed FU-BL values within rounding (for example, Buenaventura total: -0.74 minus -0.28 gives -0.46, printed -0.46). No kernel mode binds a difference of two printed differences, so they are reported, not sealed. The Table 2 p-values have no printed test statistic.
- Table 2 and Table 3 confidence intervals. Each point estimate lies inside its interval, so containment passes. Four Table 3 intervals are not symmetric about their estimates. Two of them also conflict with their own significance markers. Buenaventura partnered anxiety is marked p<0.001, but its interval of -0.96 to 0.30 includes zero; an upper bound of -0.30 would be symmetric about the estimate of -0.63. Buenaventura single post-trauma stress is marked p<0.05, but its interval of -0.67 to 0.53 includes zero (estimate -0.36, midpoint -0.07; a symmetric upper bound would be -0.05). The other two are Quibdó single post-trauma stress (-0.04, interval -0.33 to 0.34, midpoint 0.005) and Quibdó single dysfunction (-0.02, interval -0.35 to 0.39, midpoint 0.02). The kernel's midpoint mode applies to ratios on the log scale, not to mean differences, so these are reported, not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values come from Table 1 in the JATS text. Derived values are the row totals (sums of printed counts), the exact percentages (count divided by row total), and the kernel's p-values recomputed from the printed counts. No value was read from a figure image.

A printed percentage reproduces when the exact value rounds to it under half-up or half-even rounding. The 14 misses fall into three groups:

- Five cells miss by a point or more: Quibdó unemployed CETA, Quibdó primary education CETA, Buenaventura secondary education control, and both Quibdó missing-data cells.
- Seven cells miss by 0.053 to 0.064 points: four in Quibdó education, two in Buenaventura health care regime and one in Buenaventura flooring.
- Two cells are exact ties at the half-unit boundary: Buenaventura employed CETA and Quibdó partnered CETA.

For the Quibdó employment cell, the printed count of 54 over a row total of 111 gives 48.6. The printed 28.6 implies a count of about 31.75 out of 111. No integer count gives 28.6 with a denominator of 111 (31 gives 27.9; 32 gives 28.8). The Buenaventura education secondary control cell would be reproduced by 44/90 (48.9), but a control count of 44 would make the control column total 90, not 88, so the printed percentage is inconsistent with the printed counts. The Quibdó missing-data row gives 25 and 75 only if the CETA count were 3 (a 1:3 ratio), which would make that column total 84, not 83.

The two sealed p-value findings do not change a significance decision. Buenaventura flooring: 0.4655 (uncorrected chi-square) and 0.4649 (likelihood-ratio G test), both above 0.05 and both against the printed 0.54. Buenaventura marital status: 0.666 against the printed 0.66, both non-significant at 0.05.

## Falsification Checks & Alternative Explanations

Benign alternatives were rerun for each finding.

- Denominators. For a count of 54, only 189 gives 28.6 among denominators from 54 to 700. 189 is not a row total in this table, and the arm totals are 83. No plausible denominator reproduces the printed value.
- Rounding conventions. The kernel tests half-up and half-even. Under half-down, the tie cells print as 43.7 and 53.7, but the other cell in each row (56.25 and 46.25) would then print as 56.2 and 46.2, not the printed 56.3 and 46.3. No single convention reproduces both cells in either row, so the tie cells are sealed as tier 3 rounding misses.
- Test variants for the sealed p-values. For Buenaventura marital status, uncorrected chi-square (0.666), Yates-corrected (0.778) and Fisher (0.765) all miss 0.66. For Buenaventura flooring, the uncorrected chi-square (0.4655) and the G test (0.4649) both miss 0.54. The paper's footnote names a chi-square test and no other test is claimed.
- Test variants for the sealed clean checks. Each clean p-value matched one named variant at the printed precision. Buenaventura and Quibdó gender and displaced rows match the uncorrected chi-square (Fisher for the Quibdó displaced row, which has p = 1.00 in every variant). Quibdó marital status matches Fisher's exact (0.437), not the chi-square variants (0.390 and 0.482).
- Missing data. The "Missing data" rows are printed in the body and are excluded from the sealed p-value checks' counts. This exclusion is a stated choice of the table, not an inference. The Quibdó missing-data row of the health care regime block is included in its percentage check and is one of the misses.
- Model adjustment. Table 1 is an unadjusted baseline summary, so no model adjustment applies to the counts or the sealed p-values.

## Limitations & Scope of Verdict

The verdict is `FINDING_CONFIRMED`. The ten sealed findings are two baseline p-values and eight variables with row-percentage misses, all in Table 1. Their arithmetic is deterministic: the printed values do not reproduce from the printed counts under the test and row-wise rule the table uses, and no benign alternative reproduces them. The audit makes no claim about how the values were produced and no claim about intent.

The largest mismatch is the Quibdó employment percentage, printed as 28.6 where the counts give 48.6. The paper-level severity is tier 2 because of that cell, the other cells that miss by a point or more, and the flooring p-value; the last-digit misses are marked tier 3. The findings do not affect the headline: they describe participants at baseline, no significance decision changes, and the outcome models were not recomputed.

Not covered: the Fisher-labelled r x c tests (no kernel mode); the two-sample t tests (unstated variant); the Carlisle screen (rounding-dependent); the Table 2 Diff rows and confidence intervals (containment only, no binding mode); the Table 3 confidence-interval midpoints (no binding mode for mean differences); the supplementary files, which were not retrieved; and the ClinicalTrials.gov outcome set, which was not compared. The verdict covers the Table 1 counts, percentages and categorical p-values and the two Table 4 p-values only.
