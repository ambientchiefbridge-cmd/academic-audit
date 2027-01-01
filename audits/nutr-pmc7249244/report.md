# Audit Report: Associations of habitual fish oil supplementation with cardiovascular outcomes and all cause mortality

- Work ID: `nutr-pmc7249244`
- PMCID: `PMC7249244`
- Journal: BMJ (2020)

## Target Work & Canonical Source Anchors

- `pmc_pmc7249244` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7249244&retmode=xml` (SHA-256: `599eeeb6ee3b0b60a464cf0f38d9624b99d8c0992f696c98083f928b8156f98f`)

The canonical source is the PMC JATS XML above. The study is a population-based cohort of 427,678 UK Biobank participants aged 40 to 69. Table 1 reports baseline characteristics for all participants and for fish oil non-users (n = 294,240) and users (n = 133,438). Table 2 reports outcome counts for each group and hazard ratios with 95% confidence intervals and P values from Cox models (Model 1 adjusted for age and sex; Model 2 further adjusted for the covariates listed in the table notes). The supplementary tables 1S to 4S and the figure images were not retrieved, so no value from them is used here. Group sizes in Tables 1 and 2 add to the printed totals; the printed counts in the participant-flow sentence (6,160, 32,493, 34,906 and 1,299 exclusions from 502,536) reproduce the analysed total of 427,678 (derived).

## Audited Claims & Verbatim Quotes

The audited claims are the Table 2 hazard ratios and their confidence intervals and P values, the Table 1 overall mean age and body mass index, and the abstract hazard ratios for all cause mortality (0.87), cardiovascular mortality (0.84) and cardiovascular events (0.93). The methods sentence used for the Cox models reads, verbatim: "were explored using Cox proportional hazard models". The Table 2 row for all cause mortality reads, verbatim: "All cause mortality 8781 (3.0) 4147 (3.1) 0.83 (0.80 to 0.86) <0.001 0.87 (0.83 to 0.90) <0.001".

## Deterministic Forensic Verification

Twelve checks were sealed. Ten are table_ratio_and_subgroup checks in log_ratio_ci_midpoint mode on Table 2 hazard ratios (all cause mortality Models 1 and 2, cardiovascular mortality Model 2, myocardial infarction mortality Model 2, stroke mortality Models 1 and 2, cardiovascular events Models 1 and 2, myocardial infarction Model 2, and stroke Model 2). Each passes the kernel's CI midpoint and CI/P consistency test at the printed decimals. Two are subgroup_weighted_mean_conservation checks on the Table 1 overall mean age (55.9) and mean body mass index (27.31); each passes, because the group means weighted by the printed group sizes give 55.93 and 27.31 (derived).

Rows run: 14 hazard-ratio rows and 2 weighted-mean rows. Rows passed: all 16. Rows sealed: 12 (ten hazard-ratio rows under the limit of ten passing rows per table and check type, and two weighted-mean rows). Not sealed but run and passing: Table 2 Model 1 rows for cardiovascular mortality (0.77), myocardial infarction mortality (0.73), myocardial infarction (0.86) and stroke (0.88). Rows sealed as findings: none.

Not sealed, with reasons: (a) The Table 2 non-user percentage for stroke mortality is printed as 0.2. Recomputed from the printed count of 441 over the printed non-user total of 294,240, it is 0.1499 percent (derived), which falls outside the half-unit band around 0.2 at one decimal by 0.0001 percentage points. The contingency kernel fails on these numbers. It could not be sealed, because the source prints the denominator as 294 240 with a space and the gate cannot bind a number in that form to its cell. An intermediate value of 0.15 rounded a second time would give the printed 0.2. No other denominator printed in the paper reproduces the value at its printed precision. (b) All other percentages in Tables 1 and 2 recompute to their printed values at one decimal (derived), but their counts and denominators carry thousands spaces and cannot be bound, so they are not sealed. (c) The Table 2 P value of 0.14 for stroke mortality Model 2 was accepted by the kernel's CI/P check, while the P recomputed from the printed hazard ratio and interval is 0.123 (derived). Over the rounding bounds of the hazard ratio and its limits the P runs from 0.097 to 0.152 (derived), which includes 0.14, so this is inside tolerance. (d) The text reports interaction P values (0.010, 0.009 and 0.005) and stratified results shown in Figures 1 and 2, which are not printed in any table in the main text and were not used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two paths used. For each hazard ratio, the printed confidence interval determines a log-scale midpoint that should equal the printed hazard ratio, and a standard error from the interval determines a z statistic and a two-sided P value. For stroke mortality Model 2, the printed hazard ratio 0.87 and interval 0.73 to 1.04 give z = -1.54 and P = 0.123 (derived), against a printed P of 0.14. Rounding of the three printed values allows a P from 0.097 to 0.152 (derived), so the printed pair is consistent.

For the non-user percentage of stroke mortality, the counterfactual is the denominator. A denominator between about 176,400 and 294,000 would round 441 to 0.2 percent (derived). The printed non-user total is 294,240, which lies outside that range, so the printed percentage does not reproduce from the printed total. Neither the methods nor the table notes state a different denominator for this outcome.

Rounding: the hazard ratios and confidence limits are printed to two decimals. The kernel accepted each sealed midpoint at that printed precision. No value in this section was read from a figure image.

## Falsification Checks & Alternative Explanations

For the stroke mortality percentage, the benign alternatives tested were: the printed non-user denominator (294,240) and the overall total of 427,678 (441 over 427,678 gives 0.10 percent, derived). None reproduces the printed 0.2. For stroke mortality Model 2, the central recomputed P of 0.123 (derived) differs from the printed 0.14 only because the inputs are printed to two decimals; the bounds given above include 0.14.

The Cox proportional hazards model is stated in the methods, so the tail and model assumptions were checked against the text. The methods name two models (Model 1 with age and sex; Model 2 with the listed covariates), and the table notes match the methods. The missing covariate values were handled by multiple imputation, and the analysed totals in Table 1 sum to the printed overall n, so no denominator was removed between groups.

## Limitations & Scope of Verdict

The verdict covers the Table 2 hazard ratios and CI/P consistency for ten sealed rows, the Table 1 overall mean age and mean body mass index, and the methods sentence on the Cox models. It does not cover the percentages in Tables 1 and 2, which are recomputed by hand but not sealed because their counts and denominators are printed with spaces, and it does not cover the stratified and sensitivity results, which are in figures and supplementary tables that were not retrieved. The verdict does not address whether the confounder set is sufficient or whether the cohort design supports a causal reading; those are outside a deterministic recomputation. The one unsealed percentage discrepancy is recorded as a difference between printed and recomputed values only.
