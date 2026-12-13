# Audit Report: The Effect of a Parent Advocacy Intervention on Service Access for Autistic Youth

- Work ID: `clin-pmc13674376`
- Track: `clinical-trials`
- DOI: `10.1002/aur.70357`
- PMCID: `PMC13674376`
- Journal: Autism Research

## Target Work & Canonical Source Anchors

The target is a secondary moderation analysis of a randomized trial of ASSIST, a 12-week group program that teaches parents of transition-aged autistic youth how to access adult disability services, compared with written materials alone. The study asks whether parents' baseline knowledge, perceived advocacy skills and empowerment change the effect of program modality on whether the youth received at least one needed service at follow-up. The analyzed sample is 138 parents. The trial enrolled 185 parents, and 149 completed interviews at both the 6-month and 12-month visits.

The canonical sources are the PMC JATS full text (`pmc_pmc13674376`, SHA-256 `9e591f0d2ed5ab9ce8665739a8560abf3612b8dbbd84f6b9f8f89c9df782cdad`) and the ClinicalTrials.gov record (`ctgov_nct04173663`, SHA-256 `6a2c00720d59bd548dae98e197a47a2b8b304c1f88585e481141c2dbbd01c790`). Both were read from `.desk/cache/clin-pmc13674376/`. No figure image was used for any value.

## Audited Claims & Verbatim Quotes

The Methods define the analytic outcome: "In this study, the primary outcome was defined as receipt of at least one new needed service a year after completing the intervention." The Methods also state that three logistic regressions were fit, one per advocacy indicator, each with the modality-by-indicator interaction.

The sample description states that "One hundred and eighty-five participants enrolled in the multi-site RCT," and that after exclusion "a total of 138 participants who were included in the present study, with n = 69 in the treatment group and n = 69 in the comparison group." The Table 1 parent characteristics are the population for the descriptive checks.

The Results state that "There was a statistically significant interaction between empowerment and intervention modality," and that for perceived advocacy skills "a statistically significant interaction was detected." The printed interaction p-values are 0.020 (Table 3) and 0.028 (Table 4).

## Deterministic Forensic Verification

Three contingency checks were run on the printed Table 1 distributions. The parent education counts (5, 18, 17, 47, 42, 9) sum to 138 and their printed whole-number percentages (4, 13, 12, 34, 30, 7) match. The parent income-band counts, including 12 who preferred not to disclose, sum to 138 and their ten percentages match. The parent race counts (5, 13, 113, 3, 4) sum to 138 and match their printed percentages. All three returned REPRODUCED_CLEAN.

These checks confirm only that the descriptive tables are internally consistent with a denominator of 138. They do not test the outcome models.

No registry_diff check was counted in this bundle. The registered primary outcomes (ClinicalTrials.gov NCT04173663) include the number of services a family applied for and the number a family is receiving, and the registered secondary outcomes include unmet service needs. The paper's analytic outcome is a binary indicator of receipt of a needed service, which is a derived form of the registered interview family but is not one of the registered primary measures by name. The registered enrollment of 185 matches the paper's stated enrollment. The analyzed 138 is a disclosed subset of the 185.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All values in this section are derived from printed numbers unless marked as printed. The printed interaction estimates are -1.31 (SE 0.56, p 0.020) for perceived advocacy skills in Table 3 and -0.05 (SE 0.02, p 0.028) for empowerment in Table 4. The printed simple slopes in the text are b = 0.71 (p = 0.069) for perceived advocacy skills under ASSIST and b = 0.03 (p = 0.028) for empowerment under ASSIST.

The printed simple slopes reproduce under an effect coding with ASSIST at -0.5 and the comparison group at +0.5. Under that coding the ASSIST slope is the main effect plus -0.5 times the interaction: 0.05 + 0.655 = 0.705 for advocacy skills (printed 0.71; derived bounds 0.6975 to 0.7125) and 0.01 + 0.025 = 0.035 for empowerment (derived bounds 0.0275 to 0.0425, which overlaps the printed 0.03). Under 0/1 coding the ASSIST slope would equal either the main effect (0.05 or 0.01) or the main effect plus the interaction (-1.26 or -0.04), and neither equals the printed value. The paper does not state its coding, so the reconciliation is conditional on that assumption.

Of the 15 non-intercept rows in Tables 2 to 4, 13 match exp(estimate) at the printed two-decimal precision. The two exceptions are the Table 2 modality row (exp(-0.24) = 0.787, printed 0.78) and the Table 3 services row (exp(0.16) = 1.174, printed 1.18). Both are within the rounding window of the printed estimate: the Table 2 value requires an estimate of -0.243 or below, and the Table 3 value requires an estimate of 0.161 or above, where the printed estimate is 0.16. The sensitivity of the printed p-values to rounding of estimate and SE is wide for the small coefficients; for example the empowerment main effect (0.01 with SE 0.01) gives a p-value range from about 0.003 to 0.74, which contains the printed 0.507.

The attrition-related sample counts are consistent: 163 of 185 (88.1 percent) and 157 of 185 (84.9 percent) retained, and 69 plus 69 equals 138. The 11 excluded eligible participants equal 149 minus 138. The percentage of parents with a bachelor's or graduate degree is 98 of 138, or 71.0 percent, matching the Limitations text.

## Falsification Checks & Alternative Explanations

The registry comparison was not counted because the paper's analytic primary outcome is a derived binary from a registered interview family rather than a registered primary measure by name. The text does not describe it as a secondary or post hoc analysis, and the registration history was not cached. The lexical comparison of the paper's outcome wording with the registered measures gives no shared content tokens, but that comparison is weak because the registered wording uses the plural "services" where the paper uses "service." This uncertainty is why the bundle does not count the registry check.

The enrollment-to-analysis drop from 185 to 138 is explained in the text by the completion requirement at both visits and by excluding parents with no baseline unmet need. It is not an undisclosed sample change.

Alternative explanations were considered for the interaction results. Because the models were fit with a model-building approach using AIC, the covariates were chosen after fit. The authors state limited power for interactions and a small sample for moderation, so the printed significant interactions are exploratory. The baseline distributions do not differ by eligibility group, as the text reports for all ps greater than 0.087, but those comparisons were not recomputed here because per-participant data are not published.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the three descriptive contingency checks on Table 1. It does not verify the moderation models, the simple-slope tests, the Johnson-Neyman region, the thresholds of 136.32 and 4 on the empowerment and advocacy scales, or the statement that roughly one-fourth of the sample exceeded both thresholds, because per-participant data and the model covariance matrix are not published.

The coding assumption behind the simple-slope reconciliation is stated in the text as a conditional, and the supplementary materials were not cached. The registry primary-outcome comparison is reported as an open question rather than a verified defect: the registered primary outcomes are service counts, and unmet service needs appear among the registered secondary measures. A reviewer may decide that the derived binary outcome is a legitimate secondary-to-primary mapping, or that it is an undisclosed endpoint change; the audit does not resolve that.

All values in this report are printed in the paper, derived by the arithmetic stated above, or derived from the check outputs. None were read from a figure image.
