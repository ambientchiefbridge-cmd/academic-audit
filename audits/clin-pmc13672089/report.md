# Audit Report: Inhaling high THC cannabis acutely increases inflammation but not insulin sensitivity: a quasi-randomized trial.

- Work ID: `clin-pmc13672089`
- Track: `clinical-trials`
- DOI: `10.1038/s41598-026-62837-0`
- PMCID: `PMC13672089`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc13672089` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13672089&retmode=xml` (SHA-256: `699458ea1cae8dc847a8c88f4fe9b39fa170c24b98eabec8d3e69f5119f14e86`)
- `ctgov_nct04114903` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04114903` (SHA-256: `8f4e096d0138a24f2e2cbde2573f117b70deed7b261c20e66cad9f311717020f`)

The paper reports a quasi-randomized trial of one-time use of legal-market cannabis flower in healthy adults aged 21 to 40 recruited in Colorado. Participants were assigned to a THC-dominant product (N = 28), a CBD-dominant product (N = 34), or a THC plus CBD product (N = 46). The Methods state a final analysed sample of n = 108 after six participants were removed for pre-visit cannabis use. The outcomes are inflammatory cytokines, MCP-1, and the Matsuda insulin sensitivity index, analysed with mixed-effects models. The trial is pre-registered as NCT04114903, which is the registry record fetched for this bundle. This audit used the PMC JATS full text and the tables and text it contains. The registry record was not used for any numeric check.

## Audited Claims & Verbatim Quotes

Three numeric claims were selected for deterministic recomputation because they can be reproduced from values printed in the paper.

The first claim is the baseline BMI difference reported in the Table 1 footnote: "There were significant differences by condition for BMI (F(2,105) = 7.33, p = 0.00)". The second claim is the pooled age in the Results text: "Participants averaged 29.7 years of age (SD = 5.4)". The third is the Table 2 correlation matrix, captioned "Correlations between inflammatory markers and Matsuda Index", whose printed entries include "0.70***" and "0.94***". Locators for all three were generated with `desk.py quote` and are stored in `proof.json`.

Two further text statements were compared with the printed tables but were not counted as checks. The Results state that participants were "mostly white (88.0%)", and the Methods state that "Most (83%; N = 95) accepted their assignment". These are discussed under the verification section below.

## Deterministic Forensic Verification

**Check 1, BMI one-way F test (`nhst`).** The three group sizes in Table 1 are 28, 34, and 46, summing to 108. The printed group means and SDs are BMI 27.07 (5.67), 23.71 (3), and 23.82 (3.17). The recomputed grand mean is 24.628. The between-group sum of squares is 225.659 and the within-group sum of squares is 1617.221, giving F(2,105) = 7.3256 (derived). The printed value is 7.33, which agrees at two decimal places. Rounding the printed means and SDs by plus or minus 0.005 gives an F range of 7.2635 to 7.3881 (derived bounds). The corresponding p-value is 0.00105 at the point estimate and lies between 0.00100 and 0.00111 across the bounds (derived), which rounds to the printed 0.00 at two decimal places. The printed p-value is therefore consistent with the printed F and degrees of freedom. The Table 1 footnote attributes the group contrasts to Tukey HSD tests, which were not recomputed.

**Check 2, pooled age mean and SD (`table_ratio_and_subgroup`, subgroup mode).** Using the three printed subgroup means (30.07, 29.62, 29.41) and their sizes (28, 34, 46), the implied pooled mean is 29.6472 (derived). The bounds from rounding each subgroup mean are 29.6422 to 29.6522 (derived). The printed 29.7 requires a pooled value of at least 29.65, which lies inside that interval only in its upper part. The check returned a feasible result, with a total SD range of 5.3892 to 5.4925 (tool output), which contains the printed SD of 5.4. The age claim is therefore consistent with the printed subgroup summaries, although the agreement is at the edge of the rounding interval for the mean and is recorded as such.

**Check 3, correlation matrix feasibility (`correlation_matrix_forensics`, psd_feasibility mode).** The eight-by-eight matrix was built from the lower triangle of Table 2, with the diagonal set to 1 and the upper triangle mirrored. The minimum eigenvalue is 0.0319 (derived), so the matrix is positive semi-definite. The minimum perturbation needed to reach positive semi-definiteness within the two-decimal rounding box is zero (tool output). The printed matrix is therefore mathematically possible as a single correlation matrix.

**Discrepancies not counted as defects.** Three items were observed and are not recorded as checks.

First, the Results text gives white participants as 88.0 percent. The Table 1 race row gives per-group percentages of 92.86, 79.41, and 80.43, which correspond to whole counts of 26, 27, and 37 out of 28, 34, and 46. The total is 90 of 108, or 83.33 percent (derived). The printed 88.0 percent would correspond to 95 of 108, which is 87.96 percent (derived). The text value does not agree with the table counts.

Second, the Methods state that 83 percent (N = 95) accepted their assignment. Ninety-five of 108 is 87.96 percent (derived). The stated 83 percent corresponds to a denominator of about 115 (95 divided by 115 is 82.6 percent, derived). The paper does not explain the difference between the number randomized and the analysed sample of 108, so the acceptance denominator cannot be reconciled from the text.

Third, several percentages in the demographic text were printed by truncation rather than rounding. Income of 60,000 or above is 56 of 108, or 51.85 percent (derived), printed as 51.8. Bachelor's degree or higher is 83 of 108, or 76.85 percent (derived), printed as 76.8. Employment (88 of 108, 81.48 percent) and female share (61 of 108, 56.48 percent) agree with the printed 81.5 and 56.5 under rounding.

Fourth, Table 2 significance stars cannot be reproduced at the stated sample size. At n = 108 (derived), the correlation of 0.29 between pre-use IL-10 and the four-hour Matsuda index gives p = 0.0023, which would carry two stars rather than the printed one. The correlation of 0.28 between pre-use inflammatory composite and pre-use IL-10 gives p = 0.0033, also two stars, and the correlation of 0.25 between the two-hour composite and pre-use IL-10 gives p = 0.0091. The paper does not report the pairwise sample sizes used for the correlations. Printed single stars would hold only if the pairwise N were at most 78, 84, and 105 respectively (derived). The correlation stars therefore depend on a sample size that is not reported.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows how the printed group sizes and summaries feed the three recomputations, and where the discrepancies arise. Printed inputs are the group sizes, means, SDs, and the reported test statistics. Derived outputs are the F statistic, the pooled age mean, and the matrix eigenvalues.

The counterfactual for the race percentage is direct. A white count of 95 of 108 would reproduce the printed 88.0 percent (derived). The table counts give 90, a difference of five participants. The counterfactual for the acceptance figure is a denominator of 115 rather than 108. The counterfactual for the correlation stars is a pairwise N of 78 or fewer for the 0.29 cell to carry a single star.

Sensitivity to rounding was assessed for each recomputation. The F statistic is stable across the rounding box, since the bounds of 7.2635 to 7.3881 contain the printed value and do not cross a decision threshold for the p-value at two decimals. The pooled age mean is the sensitive case. Its bounds of 29.6422 to 29.6522 sit on either side of the 29.65 cut-off, so the printed 29.7 is reproduced only in the upper part of the interval. The correlation matrix is not sensitive to rounding at the two-decimal level, since the minimum perturbation to positive semi-definiteness is zero.

## Falsification Checks & Alternative Explanations

The recomputed checks were tested against benign explanations. For the F statistic, the most likely alternative is that the table was computed from a different model than a one-way ANOVA, such as a model with covariates. The recomputation is a one-way test on printed summaries, so it does not test a covariate-adjusted model, and the agreement with 7.33 is therefore a check on the printed footnote rather than on the mixed-effects analyses. For the pooled age mean, the alternative is that the subgroup sizes in Table 1 differ from those in the analysed sample, but the subgroup sizes sum to the stated n = 108, which makes this less likely. For the correlation matrix, the alternative is that the matrix was built from pairwise-complete observations with different sample sizes per cell. Positive semi-definiteness is not guaranteed under pairwise deletion, so the feasibility result is an observation about the printed numbers and not a statement about the underlying data.

The race and acceptance discrepancies have plausible benign explanations that the paper does not state, including a different denominator, a different subgroup definition, or a transcription error in the text. The audit does not decide among these. The correlation star discrepancy depends on unreported pairwise sample sizes. The mixed-effects coefficients (B, SE, and p) were not recomputed because the raw data and the covariance structure are not available, and no supplement with those values was used.

## Limitations & Scope of Verdict

The verdict covers three recomputable numeric claims drawn from printed tables and text. It does not verify the mixed-effects models, the Fisher or permutation tests, the time-by-group interactions, the figure values in Figures 1 to 3, or the supplementary CONSORT and timing figures. Figures were not read, and no value in this report was taken from a figure image. The registry record was fetched but not used for any numeric claim.

The three discrepancies listed above were observed but not counted, and they are the reason this bundle is referred for review rather than released as a clean verification. The overall verdict REPRODUCED_CLEAN applies to the three checks in the proof file. It does not state that every number in the paper reproduces. The verdict rests on the printed values and the stated rounding conventions, and it does not establish anything about the underlying trial data or participant-level outcomes.
