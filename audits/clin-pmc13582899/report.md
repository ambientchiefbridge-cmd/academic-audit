# Audit Report: Antecedents and consequences of different indicators of engagement with a digital intervention for tobacco cessation.

- Work ID: `clin-pmc13582899`
- Track: `clinical-trials`
- DOI: `10.1038/s41746-026-02840-x`
- PMCID: `PMC13582899`
- Journal: npj Digital Medicine (2026)

## Target Work & Canonical Source Anchors

The analysed source is the JATS XML of the article (`pmc_pmc13582899`, `jats_xml`, SHA-256 `b8e8d0613eaf751c5808d864dcdd236860d70f743933ae9ddd0a3412b0790884`). The registry record `ctgov_nct04376489` (NCT04376489, the MARS study) was read for the study design. Archived historical registry versions were not retrieved.

The paper reports secondary analyses of the MARS micro-randomized trial: 111 enrolled participants (one excluded for meeting no randomization criteria), a 10-day period with six decision points per day (6,600 in total), and 4,721 decision points at which randomization occurred. Generalized estimating equations with robust standard errors and an independent working correlation were used. Three regression tables are printed in the XML (Tables 1, 2 and 3) with 95% intervals in square brackets and an asterisk for p below 0.05. Figures and the Supplementary Materials (Tables S1 and S2, Sections A to E) were not retrieved, so the per-model exclusion counts and the sensitivity analyses were not verified.

## Audited Claims & Verbatim Quotes

Sealed ratio-interval checks (printed ratio and printed 95% interval, each tested for consistency at the geometric midpoint):

- Table 3, base model, Stress: "0.320* (0.090) 1.377 [1.154, 1.642]".
- Table 3, interaction model, Stress: "0.428* (0.108) 1.534 [1.241, 1.896]".
- Table 3, interaction model, Engagement at previous decision point x Stress: "-0.338* (0.126) 0.713 [0.557, 0.913]".
- Table 2, model 1, Attentional Readiness: "0.930* (0.070) 2.535 [2.208, 2.911]".
- Table 1, model 2, Race (non-white): "-0.161* (0.050) 0.851 [0.772, 0.939]".

The Results sentence "Est = exp(0.930) = 2.535, 95% CI = [2.208, 2.911]" matches Table 2 exactly. The sentence "Est = exp(-0.003) = 0.997, 95% CI = [0.9941, 0.9998]" about time on the initial notification matches Table 1 at printed precision (0.9941 rounds to 0.994). The Results give the age estimate as "exp(0.068) = 1.070, 95% CI = [1.007, 1.138]" and the gender estimate as "exp(0.225) = 1.253, 95% CI = [1.026, 1.529]". Table 1 prints 1.073 [1.007, 1.144] and 1.251 [1.025, 1.528]. The paper states that these text analyses exclude the contextual and attentional predictors and therefore "differ slightly from the corresponding entries in Tables 1 to 3". That statement explains the difference.

The Results also state "Reporting any stressful experience ... was associated with a 37.7% greater likelihood", "exp(0.320) = 1.377" and "exp(0.090) = 1.094" for the stress effect when engagement is present. Each reproduces from the printed Table 3 values (0.320; and 0.428 + (-0.338) = 0.090).

## Deterministic Forensic Verification

Method. Each printed regression row was tested by hand on the log scale, using the printed coefficient as beta, the printed robust SE, and a two-sided normal reference at 95% (1.96). The printed ratio and its interval were converted to the log scale. Under this method 86 of the 90 regression rows in Tables 1 to 3 (32 in Table 1, 36 in Table 2, 22 in Table 3) have at least one set of values within the printed rounding that reproduces the printed ratio and interval. This indicates that the paper's intervals follow this method.

Rounding allowance. For a row whose coefficient and SE are printed to three decimals and whose interval bounds are printed to three or four decimals, the worst-case rounding allowance on a log-scale bound is 0.0020. This is 0.0005 for the coefficient, 1.96 times 0.0005 for the SE, and 0.0005 divided by the bound for the printed endpoint. Gaps larger than this cannot be produced by printed rounding.

Sealed checks. Five ratio-interval checks (`log_ratio_ci_midpoint`) were run on rows whose intervals are wider than 0.05 on the ratio scale. All five reproduce. These checks test the printed ratio against its own interval. They do not test the coefficient or the SE, so they do not test the rows reported below.

Rows that do not reproduce. Four rows fail the by-hand check. They are listed here and carry inconclusive dispositions in the inventory, because no kernel check can test them as printed:

1. Table 3, interaction model, Partner status: coefficient 0.227, SE 0.117, ratio 1.264, interval 1.021 to 1.564. The printed coefficient and SE imply a log-scale interval of -0.0023 to 0.4563. The printed interval is log 0.0208 to 0.4472. The gaps are 0.0231 at the lower bound and 0.0091 at the upper bound, both beyond the rounding allowance. The printed ratio 1.264 equals exp(0.2343); exp(0.227) is 1.2548. The interval midpoint implies a coefficient of 0.2340 and an SE of 0.1088. The printed asterisk would not be expected at p below 0.05 from the printed coefficient and SE (z = 1.940, two-sided p = 0.052). The kernel's star test was also run on this row (coefficient 0.227, SE 0.117, level 0.05, normal reference): the smallest p within rounding is 0.0508, which is inside the kernel's half-unit tolerance on 0.05, so that check passes and there is no failing check to seal.
2. Table 3, interaction model, Time during the study: coefficient -0.019, SE 0.002, ratio 0.981, interval 0.974 to 0.988. The implied log-scale interval is -0.0229 to -0.0151; the printed interval is -0.0263 to -0.0121. The gaps are 0.0034 and 0.0030, beyond the allowance. The printed interval implies an SE of 0.0036. The base model in the same table prints SE 0.003 with interval 0.975 to 0.988, whose width matches that SE.
3. Table 1, Income, model 1: coefficient -0.054 (SE 0.049), ratio 0.941, interval 0.861 to 1.043. exp(-0.054) = 0.9474, and the printed ratio differs by 0.0064. The printed interval midpoint (log -0.0538) matches the printed coefficient.
4. Table 1, Income, model 4: coefficient -0.003 (SE 0.055), ratio 0.977, interval 0.896 to 1.110. exp(-0.003) = 0.9970, and the printed ratio differs by 0.0200. The printed interval midpoint (log -0.0027) matches the printed coefficient.

The ratio-interval check passes for rows 3 and 4 because the gap between the printed ratio and its interval midpoint (0.947 and 0.997) is inside the kernel's tolerance of 3 percent of the ratio. The discrepancy in those rows is between the ratio and the coefficient, which these checks do not compare.

Near-threshold rows. Table 1, Time, model 2 (coefficient -0.004, SE 0.001, ratio 0.996, interval 0.993 to 0.999) has an SE printed to one significant figure and a narrow interval, so a ratio-interval check there would test containment only and was not sealed. By hand it reproduces at printed precision. Table 1, Time, models 3 and 4 have coefficients and SEs at the rounding limit and reproduce within rounding.

Stars. Intercepts are never starred, consistently across the three tables, so intercepts are not treated as star mismatches. For non-intercept rows the asterisk agrees with the printed coefficient and SE, except for the Partner status row discussed as item 1 above.

Automated text-table screen. One item was flagged: the Results sentence "declined over time (Est = exp(-0.003) = 0.997, 95% CI = [0.9941, 0.9998]" against the Table 1 time row for engagement with the initial notification, printed 0.997 [0.994, 0.9998]. The model and outcome are the same. The other estimate in the sentence, exp(-0.003) = 0.997, matches. The four-decimal lower bound 0.9941 rounds to the printed 0.994. The item is explained by rounding.

Row count. Rows checked by hand: 90 regression rows. Rows with a rounding-consistent reading: 86. Rows without one: 4 (items 1 to 4 above). Checks sealed: 5 ratio-interval checks, all reproduced. Checks that failed: 0 sealed; 4 hand-found discrepancies unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed, derived and figure-read values are kept apart here. Every coefficient, SE, ratio and interval is printed in Tables 1 to 3. Every log-scale value, implied SE, implied interval, gap and p-value is derived from those printed values by the arithmetic above. No value was read from a figure.

For the partner-status row, the value that would reproduce the printed interval is an SE of 0.1088 at the printed coefficient 0.227, or a coefficient of 0.2340 at the printed SE 0.117. Under those derived values the asterisk (z = 2.151, two-sided p = 0.031) would be expected. For the study-time row, the value that would reproduce the printed interval is an SE of 0.0036 at the printed coefficient -0.019.

Sensitivity. The headline claim concerns the interaction term for engagement and stress, with ratio 0.713 [0.557, 0.913]. That row passes the ratio-interval check, and the stress main effects reproduce by hand. The two covariate rows that fail are not part of the headline claim, so the unsealed discrepancies do not change the interpretation of the headline interaction. The study-time coefficient in the base model reproduces, which suggests that the interaction-model SE is the misprinted value rather than the interval, but the paper does not say which.

## Falsification Checks & Alternative Explanations

Alternative 1: a different interval method. If the intervals came from a t reference, a model-based SE, or an adjusted method, the 86 rows that reproduce under a normal Wald method would not be expected to reproduce. The Methods state robust standard errors and a GEE model with an independent working correlation, and no footnote gives a different method.

Alternative 2: rounding. The allowance for printed precision is 0.0020 on the log scale. The failing gaps are about 1.5 to 12 times that allowance (time row 1.5 to 1.7; partner row 4.5 to 11.5). Printed rounding does not account for them.

Alternative 3: different exclusions per model. The table footnotes refer to Section E of the Supplementary Materials for per-model exclusion rules. Exclusions change which decision points enter a model, and so can change the estimate and its interval. They do not change the relation among one row's coefficient, SE and interval, because those three values come from the same fit. The Supplementary Materials were not retrieved, so the exclusion counts were not checked.

Alternative 4: a single printed cell is wrong. The interaction-model Partner status and Time rows differ from the base-model rows of the same covariates, and the base-model rows reproduce. The data do not show which printed cell was changed, so this report states the inconsistency and does not name a corrected value as the printed one.

Alternative 5: text and table differ. The text values for age and gender differ from Table 1, and the paper gives the reason (no contextual or attentional predictors in the text analyses). The other text sentences checked agree with the tables at printed precision.

Counts in the Results were recomputed. The following reproduce at printed precision: 756 of 1,200 (63.0 percent), 562 of 756 (74.3 percent), 562 of 1,200 (46.8 percent, printed as 47), 718 of 1,139 (63.0 percent), 688 of 718 (95.8 percent), 688 of 1,139 (60.4 percent), 455 of 688 (66.1 percent), 539 of 688 (78.3 percent) and 149 of 688 (21.7 percent). Also 2,382 + 1,200 + 1,139 = 4,721, 110 x 10 x 6 = 6,600, 38 + 69 + 4 = 111, and 35 + 34 + 12 = 81 non-Hispanic participants. The 30 Hispanic participants are 27.0 percent of 111.

## Limitations & Scope of Verdict

The verdict covers the regression tables printed in the article's XML and the Results and Methods text. It does not cover the figures, the Supplementary Materials (Tables S1 and S2 and Sections A to E), or archived registry versions, none of which were retrieved. The checks test internal consistency of printed numbers; they do not test whether the model or its covariates are appropriate, or whether the stress association is causal. The paper states that its associations are observational.

The sealed verdict is REPRODUCED_CLEAN because the sealed ratio-interval checks reproduce. Four printed rows that fail by hand are reported above as unsealed. No kernel check can test them as printed, because the regression check needs the coefficient and the interval on the same scale and the printed intervals are on the ratio scale. The findings concern printed cells and do not identify which cell was intended.
