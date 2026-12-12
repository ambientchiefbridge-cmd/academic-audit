# Audit Report: Using the diffusion of innovations theory to understand factors associated with COVID-19 vaccination among tobacco users

- Work ID: `nutr-pmc11637259`
- Track: `public-health survey`
- DOI: `10.1371/journal.pone.0309780`
- PMCID: `PMC11637259`
- Journal: PLoS One

## Target Work & Canonical Source Anchors

- `pmc_pmc11637259` (`jats_xml`): cached PMC full-text JATS XML for PMC11637259, read through the local source snapshot (SHA-256 recorded in `source_snapshot.json`).

The target work is a 2024 cross-sectional survey of 157 adult tobacco users in Pennsylvania, recruited by email from a tobacco research registry in April 2022. The paper applies diffusion of innovations categories to COVID-19 vaccination timing and reports two logistic regression models (Model 1 for any vaccine receipt, n = 136; Model 2 for early adoption, n = 108) with odds ratios, 95% confidence intervals, and P values in Tables 2 and 3. The precheck found three tables, five figures, and one supplement reference. Table 1 gives sample characteristics for the full sample and for the two vaccination groups. Figures 2 through 5 are bar or frequency displays and were not read as images in this audit. No registry record is associated with this paper.

## Audited Claims & Verbatim Quotes

The Results section prints the odds ratios for the three predictors of any vaccine receipt. The text reads: "being male ( p = 0.0213, OR = 5.608; 95% CI: 1.293-24.324), previously receiving an annual flu vaccine ( p = 0.0136, OR = 4.530; 95% CI: 1.365-15.033)". The third predictor reads: "trusting the federal government a great deal ... ( p = < .0001, OR = 4.294; 95% CI: 2.396-7.698)". The early-adoption predictor, reported in Table 3, reads: "( p = 0.0180, OR = 2.237; 95% CI: 1.148-4.360)".

Table 1 prints the mean age row as "Mean age in years (SD) 50.17 (10.81) 50.98 (11.24) 47.34 (8.72)", with the overall column labeled n = 157, the at-least-one-dose column n = 122, and the not-vaccinated column n = 35.

The methods state the model sizes and exclusions. For Model 1: "A logistic regression model (Model 1, n = 136) was used to predict vaccination status (outcome = received at least 1 dose of the vaccine)." The exclusion count is printed as "Participants were excluded from the model (n = 22)". For Model 2 the paper prints "Another model (Model 2, n = 108) was used to predict vaccinated people who were more likely to be an innovator or adopter" and "Participants with missing model variable data were excluded from the model (n = 15)".

The Discussion prints two odds ratios that differ from the Table 2 values for the same predictors. For sex it reads "(OR = 6.576, 95% CI:1.524-28.381)" and for prior flu vaccination it reads "(OR = 4.4, 95% CI:1.33-14.6)". The abstract prints "Nearly 78% (n = 119) received at least one dose of the COVID-19 vaccine (primary series)."

## Deterministic Forensic Verification

Five kernel checks were run. Four are table_ratio_and_subgroup log-ratio checks on the printed odds ratios and CIs in Tables 2 and 3. The fifth is a subgroup weighted-mean check on the Table 1 age row. All five returned REPRODUCED_CLEAN.

Printed values are the odds ratios, interval endpoints, P values, age means, SDs, and group sizes quoted above. Derived values are the geometric midpoint of each interval (the log-scale CI midpoint), the Wald standard error on the log scale computed from the interval, the implied two-sided P value, and the subgroup-weighted mean. The implied P values are 0.02127 for sex (printed 0.0213), 0.01357 for prior flu vaccination (printed 0.0136), 0.01802 for early-adoption endorsement of mask-related reasons (printed 0.0180), and below 0.00001 for trust in the federal government (printed "< .0001"). The subgroup-weighted mean of the two Table 1 age groups is 50.169, which matches the printed overall mean of 50.17. The total SD consistent with the subgroup SDs lies between 10.8054 and 10.8164, which contains the printed 10.81.

Percentage checks were also recomputed from printed counts and are reported as derived values, not as kernel verdicts. 122 of 157 is 77.71 percent, 35 of 157 is 22.29 percent (printed 22.3), and 119 of 122 is 97.54 percent, all matching the printed values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question for each odds-ratio check is whether the printed point estimate is the geometric midpoint of the printed interval within rounding. For the sex odds ratio the midpoint is 5.6081 with rounding bounds 5.6070 to 5.6093, which contains the printed 5.608. For prior flu vaccination the midpoint is 4.5299 (bounds 4.5290 to 4.5308), and for trust the midpoint is 4.2947 (bounds 4.2941 to 4.2953). For early adoption the midpoint is 2.2372 (bounds 2.2366 to 2.2379). All four printed odds ratios are reproduced within their rounding bounds.

The P value sensitivity is derived from each interval. For sex the implied P is 0.02127 and the printed P is 0.0213; for prior flu vaccination the implied P is 0.01357 and the printed P is 0.0136; for early adoption the implied P is 0.01802 and the printed P is 0.0180. The trust result gives a z statistic of 4.894 and an implied two-sided P well below 0.0001, consistent with the printed "< .0001". No printed P value was reproduced only by a narrow margin.

The sample-size arithmetic does not reconcile as printed, and these items are not counted. Model 1 is printed as n = 136 after 22 exclusions from the 157 analyzed participants, which gives 135 (157 minus 22). A denominator of 158 would reproduce the printed Model 1 n (158 minus 22 equals 136) and the printed overall female percentage (118 of 158 is 74.68 percent). Only that one overall percentage matches 158; the other overall percentages in Table 1 match 157, so 158 is not a consistent explanation for the whole table. Model 2 is printed as n = 108 after 15 exclusions from the 122 vaccinated participants, which gives 107. Table 1 prints 74.68 percent female for the overall column, whereas 118 of 157 is 75.16 percent. The abstract prints n = 119 for receipt of at least one dose, whereas Table 1 prints 122 for that group and 119 for fully vaccinated participants.

The Discussion odds ratios differ from the Table 2 values for the same predictors. The sex odds ratio of 6.576 (interval 1.524 to 28.381) and the prior flu vaccination odds ratio of 4.4 (interval 1.33 to 14.6) are each consistent with their own printed intervals on the log scale, with geometric midpoints of 6.5767 and 4.4066. Neither matches Table 2. The paper does not identify a different model for these figures, so the cause is not determined here.

## Falsification Checks & Alternative Explanations

Each check carries the relevant methods quote as its falsification field. The alternative explanation for the sample-size mismatches is that the analytic sample differs from the 157 in Table 1 because of missing covariates, which the methods describe as exclusions. That explanation would account for the Model 1 and Model 2 exclusion counts only if the exclusion counts themselves were printed with a different base; as printed, the arithmetic does not close by one participant in each model, so the explanation is not sufficient on the printed numbers. A second alternative is that the Discussion odds ratios come from a model with different covariates. The methods describe Model 1 and Model 2 covariate sets only by reference to a supplement, which was not evaluated.

A third alternative for the Table 1 female percentage is a typographical error in the percentage or in the count. Because the printed count of 118 and the printed percentage cannot both be correct for n = 157, one of them is inconsistent with the printed sample size. This audit does not determine which.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the printed odds ratios, confidence intervals, P values in Tables 2 and 3, and to the Table 1 age subgroup summary. Five kernel checks were run, which meets the two-check minimum for a clean verdict. No individual-level data were analyzed, so the model fits, the covariate sets, and the exclusions could not be recomputed. The supplementary appendix, which describes the survey items and the covariates, was not evaluated. The four count and percentage discrepancies listed above are reported as observations and are not counted as defects; they do not alter the odds-ratio verdicts because those depend only on the printed intervals. Figures 2 through 5 were not read as images.
