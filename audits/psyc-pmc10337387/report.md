# Audit Report: Investigating the Impact of User Trust on the Adoption and Use of ChatGPT: Survey Analysis

- Work ID: `psyc-pmc10337387`
- Track: `psych-behavior`
- DOI: `10.2196/47184`
- PMCID: `PMC10337387`
- Journal: Journal of Medical Internet Research

## Target Work & Canonical Source Anchors

The study is a web survey of 607 adults in the United States who use ChatGPT at least monthly, analysed with a partial least squares structural model of Trust, Intent to Use and Actual Use. The canonical source is the PMC JATS XML full text (`pmc_pmc10337387`, SHA-256 `11c8dc9a24f0f4b111c6ad5a52d787078e7d0a1be9297aae40195a474ee3bb0b`). The publisher PDF was not retrieved, and no supplement was identified in the source. The printed sample size is N = 607 in the Results and in the Table 1 header. The Methods state that Actual Use was a single item coded 1 (once a month) to 4 (almost every day).

## Audited Claims & Verbatim Quotes

The audited statements were: the Results usage-frequency counts (182, 158, 149 and 118 respondents, with printed percentages of 30, 26, 24.5 and 19.4); the primary-use and education counts with their percentages; the Table 1 row "How frequently do you use ChatGPT" printed as 3.33 (1.10); the Table 2 Trust row printed as 0.711 and 0.221; and the abstract sentence giving the Trust effect on Actual Use as a direct effect of beta 0.302 (95% CI 0.229 to 0.374). Each quotation is stored in `proof.json` with its source locator. The Results also state "path coefficients of 0.711 and 0.221 for Trust on Intent to Use and Actual Use, respectively", which matches Table 2.

## Deterministic Forensic Verification

Six kernel checks were run and all six were sealed: three `contingency` checks (`chk-1` to `chk-3`), one `table_ratio_and_subgroup` subgroup weighted-mean check (`chk-4`), and two `claim_consistency` matched checks (`chk-5` and `chk-6`). The three contingency checks contain 11 percentage cells in total; all 11 reproduce at their printed decimals, and the 11 passing cells are sealed inside those three checks. The usage-frequency counts sum exactly to 607 (182 + 158 + 149 + 118), so the row total was used. The primary-use counts also sum to 607 (219 + 203 + 135 + 44 + 6), but the paper does not state that these categories are mutually exclusive, so no total was imposed on that row. The education counts were tested without a total.

Three checks fail and are sealed as findings.

Finding 1 (`chk-4`, tier 2): Table 1 prints a mean of 3.33 (SD 1.10) for Actual Use with N = 607. The Results counts on the Methods coding (1 to 4) give a mean of 2.334 and a sample SD of 1.101. The printed mean is 0.996 above the count-based value, against a rounding allowance of 0.01. The printed SD reproduces from the same counts, so the mismatch is confined to the mean. Changing the leading digit of the printed mean from 2 to 3 would close the gap.

Finding 2 (`chk-5`, tier 2): the Trust path into Actual Use is printed as 0.221 in Table 2 and in the Results sentence quoted above. The abstract gives the same path as a direct effect of beta 0.302, with a 95% CI of 0.229 to 0.374. The Results paragraph on H3 and the Discussion repeat 0.302 as the direct effect, so both values appear in the body of the paper. The two values differ by 0.081, and the table value lies outside the abstract interval.

Finding 3 (`chk-6`, tier 3): the lower 95% limit of the indirect effect (beta 0.113) is printed as 0.001 in the abstract and as 0.003 in the Results paragraph on H4. The estimate and the upper limit (0.227) are the same in both places. The gap of 0.002 is twice the rounding allowance. Both limits are above zero, so the significance statement does not change.

Recomputed values that agree with the print and were not sealed as kernel checks: the Intent to Use R-squared of 0.505 equals beta squared for a single predictor (0.711 squared is 0.5055, with rounding bounds 0.5048 to 0.5062). Adjusted R-squared values reproduce: 0.504 for Intent to Use (one predictor, computed 0.50418) and 0.095 for Actual Use (two predictors, computed 0.09501). The path intervals' midpoints are within rounding of their point estimates (H1 midpoint 0.710 against 0.711; H2 0.115 against 0.114; the indirect interval 0.115 against 0.113; H3 0.3015 against 0.302). These rows agree with the print, so there is no discrepancy to seal.

Checks run and passing: 11 contingency percentage cells, of which 11 pass; 1 subgroup check that fails; 2 matched claims that fail. Substantive checks for the verdict: 3 passing contingency checks plus the 3 failing checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Finding 1, the count-based mean is 2.334 under the stated coding. The printed 3.33 would be reproduced only if every category were shifted up by one point (codes 2 to 5, giving 3.334). The Methods rule out that coding. With the printed mean of 2.33 instead of 3.33, the subgroup check passes (gap 0.0034, inside the 0.01 allowance), and the printed SD range is unchanged (1.0969 to 1.1058).

For Finding 2, the printed indirect effect of 0.113 is not the product of the printed paths. The product is 0.711 x 0.114 = 0.081, with rounding bounds of 0.0806 to 0.0815. Reproducing 0.113 would require an Intent to Use to Actual Use coefficient of 0.159 (0.113 / 0.711), which lies inside that path's printed interval (0.001 to 0.229), or a Trust to Intent to Use coefficient of 0.991 (0.113 / 0.114), which lies outside its printed interval (0.656 to 0.764). The 0.302 figure equals the printed direct path plus the product (0.221 + 0.081 = 0.302). If 0.302 is the total effect, the abstract's description of it as a direct effect is the reporting difference; the printed direct path is still 0.221. The indirect-effect discrepancy was not sealed because no kernel mode computes a product of path coefficients.

## Falsification Checks & Alternative Explanations

Finding 1 was rerun under the benign alternatives. A different denominator is not available: the four counts sum exactly to the printed N, and no missing data are disclosed. A different coding would clear the mismatch (codes 2 to 5 give 3.334), but the Methods state that the item was coded 1 (once a month) to 4 (almost every day), so this alternative is excluded by the paper. A different SD assumption does not change the mean test. The check therefore stands.

Finding 2 was rerun under two alternatives. First, the 0.302 value may be a total effect, since 0.221 + 0.711 x 0.114 = 0.302. That explains the origin of 0.302, but it does not remove the conflict, because the paper calls the value direct and the table prints the direct path as 0.221. Second, the 0.221 value may refer to a different path or population. The Results sentence and Table 2 both print 0.221 for the Trust path into Actual Use, and the Methods describe one population, so this alternative is not supported. The mismatch stands.

Finding 3 was rerun under one alternative. A second bootstrap run could move a limit in the third decimal, but the paper reports one bootstrap analysis, and the estimate and upper limit are identical in both places. The alternative is not supported by the text.

Not sealed, with reasons:
- Indirect effect of Trust on Actual Use, printed as 0.113 (95% CI 0.003 to 0.227). The product of the printed paths is 0.081. No kernel mode tests a product of path coefficients, so this is listed as unsealed.
- Table 3 (Heterotrait-Monotrait ratios, printed as "Original estimate, bootstrap mean (SD), 95% CI"). The Trust to Intent to Use ratio is 0.896 with CI 0.827 to 0.962. The text says the ratios are below 0.90 and therefore indicate discriminant validity. The point estimates are below 0.90, but the upper bound of the printed interval exceeds 0.90. No kernel covers HTMT, so this is not sealed.
- Table 1 item means and SDs for the Trust and Intent to Use items. These have no subgroup counts, so no conservation check can be run.
- Cronbach alpha, rho A, rho C and AVE in Table 2. They cannot be recomputed from the printed data.
- Sample-size statements (607 in the Results and in the Table 1 header) agree with each other. This is a text-to-table match with no discrepancy.

## Limitations & Scope of Verdict

The verdict covers the JATS XML text and tables only. The publisher PDF was not retrieved, and the raw survey responses and the model input file are not available, so the structural estimates were taken as printed and were not refitted. The Table 1 item scale unit is not stated beyond the 1 to 4 coding in the Methods. The Finding 1 result concerns a single descriptive mean and does not affect the path estimates. The Finding 2 result concerns the printed value of one path and a conflict between two printed values; it does not establish which value the authors intended. The indirect-effect and HTMT observations are reported as unsealed and do not contribute to the verdict. The verdict is FINDING_CONFIRMED on three kernel-failing checks, with the headline impact of Findings 1 and 3 recorded as not affecting the headline and that of Finding 2 recorded as unclear.
