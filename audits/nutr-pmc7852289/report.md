# Audit Report: Alcohol consumption and risk of cardiovascular disease, cancer and mortality: a prospective cohort study.

- Work ID: `nutr-pmc7852289`
- Track: `nutrition-epi`
- DOI: `10.1186/s12937-021-00671-y`
- PMCID: `PMC7852289`
- Journal: Nutrition journal

## Target Work & Canonical Source Anchors

The target is a prospective cohort report from the Kailuan Study in Tangshan, China, on alcohol intake and composite cardiovascular disease, cancer and mortality outcomes. The cached full text is the JATS XML retrieved from the PubMed Central efetch endpoint (SHA-256 recorded in the source snapshot). The article reports 101,510 enrolled participants, 83,732 analysed after exclusions, a mean follow-up of 10.0 years, and two main tables. Table 1 compares baseline characteristics across five alcohol categories plus non-drinkers. Table 2 gives smoking-stratified hazard ratios for the composite outcome, cardiovascular disease, cancer and mortality. Figures 1 and 2 are forest plots stored as images; their estimates were not transcribed. The supplementary Word file (Supplemental Tables 1 to 10 and Supplemental Figures 1 and 2) was read online, but it is not one of the hashed sources of this bundle. Its numbers are reported below and are not sealed.

## Audited Claims & Verbatim Quotes

The claims checked are the overall mean age (51.3 years, n = 83,732), the male count (65,081, 77.7%), the smoking-stratified hazard ratios in Table 2 (ten rows), and two hazard ratios with intervals in the abstract (1.33, 95% CI 1.21 to 1.46; 1.57, 95% CI 1.30 to 1.90). Quotations are taken from the cached source. The Table 1 quotation used for both weighted-mean checks reads, in part, "Men, % 69.3 94.4 98.6 99.7 99.9 100.0", and the Results sentence reads "Of the total 83,732 participants who were included in the analyses, the mean age was 51.3 ± 12.3 years, and 65,081 (77.7%) were men." The Table 2 rows read, for example, "Non-smoker 1.43 (1.28, 1.59) 1 (ref) 1.15 (0.97, 1.36)". The Methods sentence used for every ratio check states that hazard ratios and 95% confidence intervals were calculated with a Cox proportional-hazards model.

Two sums in the text do not close. The study flow subtracts 14,316 participants with missing alcohol data and 3,845 with prior cardiovascular disease or cancer from 101,510, giving 83,349 rather than 83,732; this one is recorded without a verdict. The three printed outcome counts (6,411 cardiovascular events, 2,947 cancers and 6,646 deaths) sum to 16,004, while the Discussion gives "16,044 incident events". This one is sealed as a finding.

## Deterministic Forensic Verification

Rows run: 41. Rows passed: 40. Rows failed: 1. Checks sealed: 15 (14 pass, 1 discrepancy).

Incident-event total (`supplement_conservation`, discrepancy). The abstract and the Results print 6,411 cardiovascular cases, 2,947 cancers and 6,646 deaths, which sum to 16,004. The Discussion prints 16,044 incident events, 40 more. One person can have more than one event, but overlap can only make a count of distinct people or first events smaller than the sum. It cannot make it larger.

Weighted-mean checks (subgroup_weighted_mean_conservation, raw unadjusted Table 1 values, n = 83,732). Age: the six printed column means weighted by the printed column n values give 51.27, against the printed 51.3; the gap of 0.03 is inside two half-units. Male share: the same weighting of the printed percentages gives 77.75%, against the printed 77.7%; the gap of 0.05 is inside two half-units. The same check was not run on other Table 1 rows because they have no printed overall value in the text. The implied number of men from the printed percentages is 65,101 (interval 65,060 to 65,143 after rounding), which contains the printed 65,081.

Log-scale ratio midpoint checks (table_ratio_and_subgroup, log_ratio_ci_midpoint, two decimals). Ten Table 2 rows (non-smoker and smoker composite outcome, and non-smoker cardiovascular disease at two exposure levels) and two abstract ratios were sealed. Each printed ratio lies within rounding of the geometric midpoint of its printed limits. For example, 1.43 (1.28, 1.59) has midpoint 1.4266, and 1.33 (1.21, 1.46) has midpoint 1.3291. The other 22 Table 2 rows (the remaining cardiovascular disease rows and all cancer and mortality rows) and the text ratios 1.15, 1.22, 1.38 and 1.37 were also recomputed by hand and fall within rounding; they were not sealed, so that the sealed set stays at ten Table 2 rows and two abstract rows.

Percentages and counts checked by hand, not sealed. Each Table 1 column of marital status, education, occupation, household income, smoking, exercise and sodium intake sums to 100.0%. The women reported as 22.3% of the sample match 18,651 of 83,732 (22.27%). The share of women in the non-drinker column, derived from the printed male percentage, lies between 96.47% and 96.79%, which contains the printed 96.7%.

Sums that do not close (not sealed). The participant flow gives 83,349 against 83,732, a gap of 383. The Table 2 smoking-stratified counts sum to 83,667 against 83,732 in Table 1, a gap of 65 distributed as 36, 9, 5, 5 and 10 across the five columns. The beverage-type rows of Table 1 sum to 97.9, 99.7, 101.1, 100.7 and 101.0 per column; these categories are not mutually exclusive, so they are not a partition and are not a finding.

Composite outcome count (not sealed). The Results say the composite of cardiovascular disease, cancer or mortality "was 9485 events". Supplemental Table 2 prints 9,485 as the count for non-drinkers alone. The six groups there are 9,485, 927, 652, 804, 838 and 124, which sum to 12,830. The Results figure therefore appears to omit the five drinking groups. The supplementary file is not a hashed source of this bundle, so its cells cannot be verified by the gate and the comparison is listed here unsealed with both values. The same table's cardiovascular, cancer and death counts sum to 6,411, 2,947 and 6,646, matching the text and supporting 16,004.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the participant flow, the reported sample of 83,732 would be reproduced exactly if 383 participants were counted in both exclusion groups, that is, if the 3,845 prior-disease participants were counted across all 101,510 rather than only among those with alcohol data. That is one reading the text does not rule out. The alternative reading, in which the 3,845 are a subset of the 87,194 participants with alcohol data, leaves a gap of 383 that the text does not explain. The supplementary flowchart may resolve the question; it is an image and was not read.

For the outcome counts, changing the Discussion total from 16,044 to 16,004 would close the sum, which is a single-digit difference in the tens place. A misprint there is the likeliest reading. No hazard ratio uses the total.

For the ratio midpoints, the rounding bounds of the limits move the geometric midpoint by at most about 0.005 in every sealed row, so all sealed rows are consistent with the printed estimates under rounding; the same holds for the 26 rows recomputed by hand. For the weighted means, the maximum gap allowed by two half-units is 0.10 percentage points or years, and both observed gaps are below that bound.

## Falsification Checks & Alternative Explanations

The log-midpoint test is a consistency check, not a test of whether the hazard ratios are correct. A ratio whose printed limits are symmetric on the log scale can still reflect a misspecified model. The test shows only that the printed estimate and its interval agree with each other.

The weighted-mean checks use raw column means from Table 1. They do not test adjusted estimates, and the paper's hazard ratios are adjusted for age, sex, socio-economic status, lifestyle, medication, body mass index and fasting glucose. Because the raw means carry no adjustment, the weighted-mean check tests arithmetic consistency of the table only.

For the incident-event total, the alternatives considered were overlap between outcomes, which could only lower the total, and a further outcome type, which the paper does not name. Neither explains a total above the sum.

Alternative explanations for the participant-flow gap include overlap between exclusion groups, a flowchart that counts participants at a different stage, and a typographical error in one of the three printed numbers. The text does not settle which applies, so the gap is listed as inconclusive. The Table 2 count gap of 65 could reflect participants lacking covariates used in the Cox models; the paper does not state the analysis sample for Table 2, so it is not treated as a finding. The beverage-type sums exceed 100 in three columns, which points to multiple beverage types per drinker.

No retraction, expression of concern, correction or public scrutiny was found by the automated checks for this article. Cited-reference checks returned a rate-limit error and were not completed.

## Limitations & Scope of Verdict

This verdict covers only what the cached JATS XML and the text, tables and abstract in it allow a reader to recompute. The forest-plot estimates in Figures 1 and 2 are images and were not read. The supplementary flowchart and figures are images and were not read, and the supplemental hazard ratios were not recomputed. The verdict FINDING_CONFIRMED rests on one count total in the Discussion, which does not affect the reported hazard ratios. The other 14 sealed checks reproduced within rounding. The unsealed discrepancies above are not explained; they are listed with their printed values so a reader can check them. The analysis was not rerun from the underlying cohort data, which are not public. The checks test internal arithmetic and consistency of the printed numbers only.
