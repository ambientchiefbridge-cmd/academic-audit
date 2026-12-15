# Audit Report: Perfluoroalkyl and polyfluoroalkyl substances and body size and composition trajectories in midlife women: the study of women's health across the nation 1999-2018

- Work ID: `nutr-pmc8384652`
- Track: `nutrition`
- DOI: `10.1038/s41366-021-00848-9`
- PMCID: `PMC8384652`
- Journal: International journal of obesity (2005), 2021

## Target Work & Canonical Source Anchors

- `pmc_pmc8384652` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8384652&retmode=xml` (SHA-256 recorded in `source_snapshot.json`)

The target is a 2021 longitudinal analysis of serum per- and polyfluoroalkyl substances (PFAS) and body size and composition in midlife women from the Study of Women's Health Across the Nation (SWAN) Multi-Pollutant Study. The analytic sample is 1,381 women, followed for up to 18 years, with a mean of 10.9 observations per participant. Outcomes are weight, waist circumference, body fat mass and proportion fat mass. The paper reports linear mixed-effect models by tertile of PFOS (Table 2) and of n-PFOA (Table 3), and baseline characteristics in Table 1.

Provenance labels used below: P marks a value printed in the JATS tables or text. D marks a value computed by this audit from printed values. No value was read off a figure image, and the supplementary tables (Tables S1 to S29) were not retrieved.

## Audited Claims & Verbatim Quotes

The Results state that the sample is 1,381 women, derived from 1,400 enrolled participants less 19 without body size assessments (P). The Methods sentence that fixes this sample is quoted in the proof anchors. Table 1 prints the baseline distribution by race, study site, education, financial strain, smoking status, passive smoking, alcohol intake and menopausal status.

Four Table 1 blocks were checked as count-sum reconciliations against the stated sample of 1,381: race (700, 298, 177 and 206), study site (250, 228, 308, 363 and 232), smoking status (871, 366 and 144), and passive smoking (824, 319 and 238). The Results text also reports, for the highest tertile of PFOS at baseline, a predicted weight difference of 4.3 kg with a ratio of 1.06 (P), which matches the printed Table 2 geometric means of 73.9 and 69.6 kg (D: difference 4.3 kg). It also reports a proportion of fat mass of 42.4% against 40.6%, a difference of 1.81 points (P), which matches Table 2.

## Deterministic Forensic Verification

Four substantive checks were run with the contingency kernel, each as a single-column table of counts. For every block the counts sum to 1,381 (D), which matches the stated analytic sample (P). For every printed percentage the denominator is 1,381 and the printed value reproduces when the exact quotient is rounded to one decimal place (D). Race reproduces at 50.7, 21.6, 12.8 and 14.9 percent. Study site reproduces at 18.1, 16.5, 22.3, 26.3 and 16.8 percent. Smoking status reproduces at 63.1, 26.5 and 10.4 percent. Passive smoking reproduces at 59.7, 23.1 and 17.2 percent.

Table 2 and Table 3 were checked by hand against their own printed means. For each of the 48 printed geometric-mean ratios (weight, waist circumference and fat mass, at four visits, for both tertile comparisons and both exposures), the printed ratio lies within the range implied by the rounding bounds of the two printed geometric means (D). The printed differences in mean proportion fat mass were also checked against the difference of the printed means in the same row. Each difference reproduces within rounding bounds except one cell, discussed below. The predicted means in Tables 2 and 3 come from covariate-adjusted models, so they are not used as substantive conservation checks under the brief.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a count-sum and denominator reconciliation. The sum of each block fixes the denominator of every printed percentage. Under a different denominator, the education block reproduces at 1,374 (D), which is the sum of its printed counts (248, 442, 337 and 347). Under 1,374, the three printed percentages 18.0, 24.5 and 25.3 reproduce, and the fourth printed value, 21.2 percent for the high school row, would have to read 32.2 percent, since 442 divided by 1,374 is 32.17 percent (D). With 32.2 in place of 21.2, the four printed percentages sum to 100.0 (D). Without that change, the block sums to 89.0 percent. The correction of one digit is therefore the only change that restores the printed block, and it is treated as a single-cell typographical error.

The difficulty-of-paying block sums to 1,375 (D), and its three printed percentages (6.4, 24.9 and 68.7) reproduce at that denominator. The block is consistent with six non-responses, which the paper does not state. Rounding bounds for the one-decimal percentages are half a unit in the last place, so a printed value is consistent only if the exact quotient lies within 0.05 of it (D).

## Falsification Checks & Alternative Explanations

For each check the required falsification field, a methods quote, was supplied. The quote is the Methods statement that the analytic sample is 1,381 women. No check in this bundle relies on a p-value, so the model-adjustment and tailedness fields do not apply.

Alternative explanations were considered for each discrepancy below. A different denominator explains the difficulty block (1,375), and a plausible reading of missing data explains the education block (1,374) if the high school percentage is corrected. The alcohol and menopausal blocks each miss their printed percentages by less than 0.2 point, which is below the threshold for a counted discrepancy under the brief.

Discrepancies seen but not counted. These are listed for the record and were left out of the checks.
- Table 1 education block. Counts sum to 1,374 against 1,381, and the high school percentage 21.2 is inconsistent with its count 442, which gives 32.2 percent (D). Treated as a single-cell typographical error.
- Table 1 alcohol block. The printed 53.0 percent for the first alcohol category gives 733 divided by 1,381, which is 53.08 percent (D). The gap is 0.08 point, below 0.2 point, and is not counted.
- Table 1 menopausal block. The printed 11.1 percent for natural postmenopausal gives 154 divided by 1,381, which is 11.15 percent (D). The gap is 0.05 point, below 0.2 point, and is not counted.
- Table 2, proportion fat mass, Year 10, tertile 2 versus tertile 1. The printed difference is 1.92 with interval 1.13 to 2.71. The printed means in the same row are 41.0 and 42.3, so the difference is 1.3, with rounding bounds of 1.2 to 1.4 (D). The same tuple appears in Year 5, tertile 3 versus tertile 1. This is a single-cell value contradicted by the other cells of its row, and it is not counted.
- Results text, n-PFOA paragraph. The fat mass values are given as 87.6 versus 83.9, which are the waist circumference values. Table 3 prints baseline fat mass of 28.0 versus 25.1 kg, with ratio 1.12 (P). The text is contradicted by the table and is treated as a transcription error.
- Table 1 difficulty block. Sums to 1,375 against 1,381. Not counted, as noted above.

## Limitations & Scope of Verdict

The verdict covers the count-sum and denominator reconciliation of four Table 1 blocks, which were the substantive checks. It also records a hand-check of the Table 2 and Table 3 ratios and differences, which were not counted because they come from covariate-adjusted models. The mixed-effect models, the supplementary tables and the figures were not reproduced. The raw SWAN data are not available, so the trajectory slopes and interaction p-values could not be recomputed. The verdict is a statement about internal arithmetic in the printed tables only. It does not assess the causal interpretation, the choice of covariates, the exposure measurement, or the selection of the analytic sample. The discrepancies above are not counted as findings, and the audit makes no statement about intent.
