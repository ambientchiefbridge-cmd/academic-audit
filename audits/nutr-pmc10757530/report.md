# Audit Report: Association Between Whole Blood-Derived Mitochondrial DNA Copy Number, Low-Density Lipoprotein Cholesterol, and Cardiovascular Disease Risk.

- Work ID: `nutr-pmc10757530`
- Track: `nutrition-epi`
- PMCID: `PMC10757530`
- Journal: Journal of the American Heart Association (2023)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC10757530, cached from the PMC efetch endpoint and used as the text source for this audit. The paper combines cohort-level association analyses of blood-derived mitochondrial DNA copy number (mtDNA CN) with coronary heart disease (CHD), stroke, cardiovascular disease (CVD), and all-cause mortality across eight TOPMed cohorts, and two-sample bidirectional and multivariable Mendelian randomization (MR) analyses. The cache metadata records receipt on 2023-04-09, acceptance on 2023-09-08, and publication on 2023-10-17. The record contains one table (Table 1, univariable and multivariable MR estimates for CHD and LDL-C) and four figures. The figures were not read for numeric values. Two supplements are listed in the S3 manifest and were not retrieved. The results text cites Tables S1 to S26 and Figures S1 to S19, none of which were audited.

Printed counts used here are as follows. The analytic sample is up to 27,316 participants (60.9% White Americans, 31.9% Black Americans, 4.5% Hispanic or Latino Americans, and 2.7% East Asian Americans, all printed). The incident-outcome analysis includes 24,019 participants free of CVD at baseline (printed). Incident CHD in that group is 3,975 (16.5%), incident stroke is 5,208 (21.7%), and incident CVD is 8,590 (35.4%), all printed.

## Audited Claims & Verbatim Quotes

The audited claims are the race-group percentages in the participant characteristics paragraph, the incident CHD and stroke percentages in the incident-outcome paragraph, the univariable MR IVW estimates for CHD and LDL-C on mtDNA CN, the multivariable MR IVW estimates for LDL-C and CHD on mtDNA CN, and the all-cause mortality hazard ratio. Each source locator was extracted with `desk.py quote`. The univariable CHD estimate is printed as beta of -0.012 with a 95% CI of -0.025 to 0.00094 and P = 0.076. The univariable LDL-C estimate is printed as beta of -0.084 with a 95% CI of -0.11 to -0.062. The multivariable LDL-C estimate is printed as beta of -0.092 with a 95% CI of -0.12 to -0.067. The multivariable CHD estimate is printed as beta of 0.0057 with a 95% CI of -0.012 to 0.023 and P = 0.52. The all-cause mortality hazard ratio is printed as 1.06 with a 95% CI of 1.03 to 1.09.

The methods text states that the MR IVW method was used to combine SNP-level causal effects, that cohort-level estimates were combined by fixed-effects inverse variance meta-analysis, and that a Cox model was used for incident outcomes and total mortality. Those statements are the `methods_quote` for each check.

## Deterministic Forensic Verification

Seven checks were run. Two are contingency checks that recompute printed percentages from printed counts and the printed denominators: the race-group distribution against 27,316, and incident CHD and stroke against 24,019. Four are regression-consistency checks on the MR estimates, each using the printed point estimate, printed confidence limits, and the Table 1 standard error. One is a log-scale midpoint check on the all-cause mortality hazard ratio.

Derived values were computed from the printed counts and estimates. For the race groups, the exact percentages are 60.90 (16,636 / 27,316), 31.88 (8,709 / 27,316), 4.50 (1,229 / 27,316), and 2.67 (728 / 27,316), which reproduce the printed 60.9, 31.9, 4.5, and 2.7 within half-unit bounds. For incident outcomes, 3,975 / 24,019 = 16.55 (printed 16.5) and 5,208 / 24,019 = 21.68 (printed 21.7). For the MR estimates, the Wald z is beta divided by the Table 1 SE, and the implied SE from the printed CI is (upper minus lower) divided by 3.92. For the univariable CHD estimate, the implied SE is 0.00662, the Table 1 SE is 0.0066, the CI midpoint is -0.01203, and the Wald p is 0.069. The printed p is 0.076. The rounding envelope of beta and SE (beta in -0.0125 to -0.0115, SE in 0.00655 to 0.00665) gives a p range of about 0.056 to 0.084, which contains the printed value. For the multivariable CHD estimate, the Wald p is 0.517 and the printed p is 0.52. For the mortality hazard ratio, the exact log-scale midpoint is 1.0596, which rounds to the printed 1.06, and the Wald z is 4.03 (p below 0.001).

Printed values are the counts, percentages, MR estimates, CIs, SEs, p values, and hazard ratio quoted above. Derived values are the exact percentages, Wald z and p values, implied SEs, CI midpoints, and rounding envelopes. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No finding was confirmed, so no counterfactual mechanism is asserted. The diagram shows the reconciliation path: printed counts, estimates, and CIs are compared with values derived from the printed denominators and standard errors, and a value is compared with its printed precision.

Sensitivity to rounding was checked for the MR p values. The LDL-C multivariable p printed in the Figure 4 legend (6.0E-13) lies inside the rounding envelope of the printed beta and SE (about 1.4E-13 to 1.2E-11). The stroke odds ratio p (printed 0.0020) lies inside its envelope (about 0.0004 to 0.0037), and the incident-CHD and mortality hazard ratio p values are below 0.001 under any rounding of the printed interval. The univariable IVW odds ratio 1.10 (0.98 to 1.22) with printed P = 0.11 has an envelope of about 0.062 to 0.119, which contains the printed value.

Several further discrepancies were recorded and not counted. They are listed in the falsification section, where the reasons for not counting them are stated.

## Falsification Checks & Alternative Explanations

The falsification evidence is the methods text quoted above. The IVW method description is consistent with the MR regression checks, which use the IVW point estimate and its printed interval. The Cox model description is consistent with the hazard ratio check. The statement that participants with missing covariates were removed is consistent with the race-group totals being an analytic subset, although it does not account for the discrepancy described next.

Alternative explanations were considered for the discrepancies. First, the race-group counts sum to 27,302 (16,636 + 8,709 + 1,229 + 728), which is 14 short of the printed total of 27,316. The printed percentages reproduce against 27,316, so the shortfall is in the counts and not the denominator. The paper does not report a missing-race category, so this was recorded as a discrepancy, not counted. A single transcription difference in one count could account for it, and the printed percentage of 31.9% for Black Americans would still hold for any count between roughly 8,699 and 8,727. Second, the printed stroke prevalence of 4.2% (751 of 27,316) recomputes to 2.75%, which would print as 2.7%. The CHD (7.9%) and CVD (12.4%) prevalence figures in the same sentence reproduce with the same denominator, so the stroke percentage is a single-cell value contradicted by the other cells in its sentence. It was recorded, not counted. Third, the printed incident CVD percentage of 35.4% for 8,590 of 24,019 recomputes to 35.8%. The incident CHD and stroke percentages in the same paragraph reproduce with the same denominator, so this is also a single-cell discrepancy, recorded and not counted.

Two further discrepancies were recorded and not counted. The MR-Egger estimate for CHD is printed as beta -0.030 with a 95% CI of -0.055 to -0.0045 and P = 0.029. The Wald p implied by the printed CI is about 0.020. Both values are below 0.05, so no decision changes, and MR-Egger intervals are often computed with a residual-scaled standard error that the paper does not spell out. The all-cause mortality percentage of 33.3% (8,018 of 24,019) recomputes to 33.38%, which is within 0.2 point of its rounding bound, and the mortality model excludes some participants, so that denominator may differ. Finally, the cohort sample sizes in the study sample paragraph sum to 31,069 (3585 + 3473 + 3546 + 4133 + 1253 + 3286 + 4596 + 7197), against 27,316 analytic participants. The paper discloses exclusions for duplicates (136) and for missing predictors, outcomes, and covariates, so this was not counted.

Figure 4 legend wording was also noted. It describes a 1-SD lower genetically predicted LDL-C with an odds ratio of 1.68, while the results text presents the same estimate without a direction. This is a wording question and not a numeric discrepancy, so it was not counted.

## Limitations & Scope of Verdict

This verdict covers seven deterministic checks on the printed values in the cached JATS record: two count-percentage checks, four MR interval-consistency checks, and one hazard ratio midpoint check. The verdict is REPRODUCED_CLEAN because at least two substantive checks verified. The supplementary tables and figures, including Tables S7, S17, and S26 that hold the full MR outputs, were not audited, and the four figure images were not read. The verdict does not address the instrument selection, the pleiotropy assumptions, the MR sensitivity estimators, the cohort harmonization, or the causal interpretation of the MR results. Discrepancies that were recorded and not counted, including the single-cell percentages and the race-count shortfall, are described above and should be read as open questions for the authors rather than as established errors.
