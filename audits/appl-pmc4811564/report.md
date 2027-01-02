# Audit Report: Increased Duration of Paid Maternity Leave Lowers Infant Mortality in Low- and Middle-Income Countries: A Quasi-Experimental Study.

- Work ID: `appl-pmc4811564`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1001985`
- PMCID: `PMC4811564`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc4811564` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4811564&retmode=xml` (SHA-256: `6e98bd834cac294877cfd90ea4e73eec688798c00c788aac38633ec4d3d461fd`)

The paper is a difference-in-differences study of paid maternity leave and infant, neonatal and post-neonatal mortality in 20 low- and middle-income countries, using birth histories from the Demographic and Health Surveys for 2000 to 2008. The analytic samples are 282,751 live births for infant and post-neonatal mortality and 304,201 for neonatal mortality (Table 1 and the Methods). The audit used the PMC JATS XML recorded in the source snapshot. The supplementary tables (S2 to S6), the S1 Text control-country analysis and the Demographic and Health Survey microdata were not retrieved, so no check depends on them.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audited claims are the three risk ratios for the fully adjusted model, reported in the Results as "each additional month of paid leave was associated with a 13% (RR = 0.87, 95% CI 0.81, 0.93), 9% (RR = 0.91, 95% CI 0.83, 1.00), and 18% (RR = 0.82, 95% CI 0.64, 1.05) reduction in infant, neonatal, and post-neonatal mortality." The methods quote used for all three is "We also estimated the fully adjusted model on the risk ratio (RR) scale."

Text-against-table comparisons were run by hand and all matched. The abstract's 7.9 (95% CI 3.7, 12.0) fewer infant deaths matches Table 3, Model 3, printed as -7.9 (-12.0, -3.7). The Results' 13.6 (95% CI 7.1, 20.0) for the highest household SES quintile matches Table 3, Model 2. The short-birth-interval estimates of 32.9 (22.7, 43.1), 14.2 (10.4, 18.0) and 15.7 (10.8, 20.7) match Tables 3, 4 and 5, Model 2. The neonatal estimate of 2.9 (95% CI -0.2, 6.0) fewer deaths matches Table 4, Model 3, printed as -2.9 (-6.0, 0.2). The sample sizes in the text match the Table 1 totals. The average rates of 55.2, 30.7 and 23.0 per 1,000 match the Table 1 total row (5.52%, 3.07%, 2.30%). The average leave lengths of 7.6 (SD 5.4) and 12.2 (SD 3.8) weeks for treated countries and 12.2 (SD 3.0) for control countries match Table 2. These comparisons are not sealed as claim-consistency checks because the text states the estimates as reductions while the tables print signed values, and a text-table match alone does not establish that either value is correct.

## Deterministic Forensic Verification

Three checks were sealed, all `table_ratio_and_subgroup` in `log_ratio_ci_midpoint` mode with `ratio_kind` RR and `ci_level` 0.95. Each compares the printed ratio with the geometric midpoint of its printed interval, sqrt(lower x upper), to two decimals. The recomputed midpoints are 0.8679 for 0.87 (0.81, 0.93), 0.9110 for 0.91 (0.83, 1.00) and 0.8198 for 0.82 (0.64, 1.05). The differences from the printed ratios are -0.0021, +0.0010 and -0.0002. All three are inside the half-unit rounding tolerance of 0.005. The intervals are wider than 0.05 on the ratio scale, so none of the checks is containment-only. Rows run: 3. Rows passed: 3. Rows sealed: 3.

Counts were reconciled by hand and are not substantive checks on their own, because they are counts without a printed percentage that reproduces. Treated-country infant, neonatal and post-neonatal counts sum to 48,188, 53,939 and 48,188. Control-country counts sum to 234,563 (infant and post-neonatal) and 250,262 (neonatal). These sum to the printed totals of 282,751 and 304,201. The Model 3 sample sizes reproduce exactly when the Zimbabwe counts are removed: 282,751 minus 8,035 equals 274,716, and 304,201 minus 8,955 equals 295,246. Ten count reconciliations were run (three treated sums, three control sums, two totals and two Model 3 sample sizes), and all passed.

The percentages in Table 1 are labelled weighted percent death, and the Methods state that all analyses used respondent-level sampling weights. Survey-weighted means are outside the weighted-mean check, and the weights are not printed. A count-weighted average of the printed country rates is therefore only a reference value: 6.47% for treated countries against the printed 6.08%, and 5.34% for the total against the printed 5.52%. These differences are attributed to the survey weights and are not treated as findings. The table percentages were not sealed.

The exposure coefficients were compared with their printed intervals by hand. In all nine printed models (Tables 3 to 5, Models 1 to 3) the estimate lies at the midpoint of its interval within half a unit of the printed decimal, for example -7.9 with (-12.0, -3.7) in Table 3, Model 3, and -4.4 with (-8.0, -0.9) in Table 5, Model 3. No stars or p values are printed for these coefficients, so no nhst or regression_consistency check was run. Standard errors and t statistics are not printed, so a regression_consistency check would test containment only and is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

The 13% relative reduction in infant mortality is described in the abstract as "reflecting" 7.9 fewer deaths per 1,000 live births. The paper does not state the baseline for that percentage. Against the overall average infant rate of 55.2 per 1,000 (Table 1, total row, survey-weighted), 7.9 is 14.3%, with bounds of 14.2% to 14.4% from the printed rounding of 7.9 and 55.2. Against the treated-country average of 60.8 per 1,000, 7.9 is 13.0%. Back-solving the baseline that a 13% figure requires gives 58 to 64 per 1,000 at the rounding bounds of 13%. The 13% figure itself matches the risk ratio of 0.87 from the RR-scale model, which is a different model from the linear probability estimate of 7.9. The 13% relative reduction is therefore left unsealed. The baseline is not stated, so the check is not deterministic.

The sensitivity results in the text (FTE units, unweighted estimates, lead and lag terms, and control selection) are reported in supplementary tables that were not retrieved. Their printed values are not recomputed here.

## Falsification Checks & Alternative Explanations

The midpoint check tests whether each printed ratio is consistent with its interval on the log scale. The paper states that the fully adjusted model was also estimated on the RR scale, and the methods quote identifies the scale on which the three intervals were produced. The check does not show which estimator generated the intervals. A log-link model would produce intervals that are symmetric on the log scale, as these are, so the passing result is consistent with that estimator. It does not establish it.

The neonatal and post-neonatal intervals include 1 (0.83 to 1.00 and 0.64 to 1.05). The paper reports these as reductions and states that the neonatal effect varies across specifications. The intervals are reported as printed here and no significance conclusion is drawn from them.

Infant mortality is not a sum of the neonatal and post-neonatal estimates in this paper. In Model 3 the printed values are -7.9 for infant, -2.9 for neonatal and -4.4 for post-neonatal, so the two parts sum to -7.3. The neonatal sample (304,201 births, or 295,246 in Model 3) is larger than the infant and post-neonatal sample (282,751, or 274,716 in Model 3). Because the samples differ, the paper does not state that the parts add up, and the gap of 0.6 is not a finding. The same holds for Table 1, where the total infant rate of 5.52% differs from the sum of 3.07% and 2.30%.

A common alternative explanation for the size of the estimate is residual confounding by coincident policy changes, which the paper acknowledges in its limitations. That is a design question and is not testable with the printed values.

## Limitations & Scope of Verdict

The verdict covers the printed ratios in the Results text, the sample-size reconciliations in Table 1 and Tables 3 to 5, and the text-against-table comparisons listed above. It does not cover the supplementary tables, the survey microdata or the country-level policy data, none of which were retrieved. The survey-weighted percentages in Table 1 and the regression estimates were not tested against their weights or standard errors, because neither is printed. The 13% relative-reduction wording is unsealed because its baseline is not stated. The paper's own discussion, that the estimates are robust to specification but subject to residual confounding, is not evaluated here. The verdict is REPRODUCED_CLEAN: the three sealed checks reproduce the printed ratios within rounding, and no sealed check failed.
