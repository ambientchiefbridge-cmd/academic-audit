# Audit Report: Sodium-glucose cotransporter 2 (SGLT2) inhibitor initiation and hepatocellular carcinoma prognosis.

- Work ID: `nutr-pmc9467321`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0274519`
- PMCID: `PMC9467321`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2022 retrospective cohort in PLoS One by Hendryx, Dong, Ndeke and Luo. It uses SEER-Medicare linked data to compare all-cause mortality among 3,185 patients aged 66 or older with hepatocellular carcinoma diagnosed between 2014 and 2017 and pre-existing type 2 diabetes. Of these, 137 (4.3%) had SGLT2 inhibitor use recorded in the Part D file. The canonical source is the PMC JATS XML anchored in `source_snapshot.json`, SHA-256 `562e16c0cc9586483b7e21cee108ce2b3da886083655e2eb63917edbf03e7604`. The numeric sources used here are Tables 1 to 3 as printed in that XML.

Printed values used: the cohort counts, the crude death counts (78/137 and 2348/3048), and the hazard ratios with 95% intervals in Tables 2 and 3. Derived values: total deaths 2,426 (76.2%), which is the sum of 2348 and 78 over 3185; crude mortality 56.9% for users and 77.0% for non-users. These derived values match the percentages printed in the text. Figures 1 and 2 were not used as numeric sources. The subgroup range of "14% to 60%" stated in the Results is therefore not checked here.

## Audited Claims & Verbatim Quotes

Three groups of printed numbers were audited. First, the Table 1 p values for surgery, sex and chronic kidney disease were recomputed from the printed counts. Second, the Table 2 and Table 3 hazard ratios were checked for log-scale midpoint agreement with their 95% intervals. The Table 1 race and ethnicity column of SGLT2 users was also examined for internal arithmetic consistency; that item is reported under falsification and is not counted.

The methods statement used as the falsification anchor reads: "Chi-square tests were used to evaluate differences for categorical covariates". The Cox model statement reads: "multivariable Cox proportional hazards regression models were used to estimate adjusted hazard ratios". The Table 1 footnote reads: "*—Numbers shown by—have been suppressed to protect confidentiality because of small cell counts." Each quoted locator in `proof.json` was produced by `desk.py quote` against the cached JATS source.

## Deterministic Forensic Verification

Six checks reproduced within rounding. No finding is recorded.

1. Surgery row (contingency). Printed counts 726 of 3048 and 50 of 137 give percentages 23.82 and 36.50, both reproduced. The uncorrected Pearson chi-square is 11.434, with p = 0.00072, which rounds to the printed 0.0007. The Yates-corrected p of 0.00104 would not round to the printed value.
2. Sex row (contingency). Percentages 68.27 and 68.61 reproduce. The uncorrected chi-square is 0.007, p = 0.934, which rounds to the printed 0.93.
3. Chronic kidney disease row (contingency). The non-user percentage 43.41 reproduces from 1323 of 3048. The uncorrected chi-square is 4.458, p = 0.0347, which rounds to the printed 0.03.
4. Table 2 main hazard ratio, 0.68 (0.54 to 0.86). The geometric midpoint of the interval is sqrt(0.54 x 0.86) = 0.6815. Under rounding bounds the midpoint lies in 0.6761 to 0.6866 and the printed ratio lies in 0.675 to 0.685, so the ranges overlap.
5. Table 2 duration of 12 months or more, 0.60 (0.41 to 0.88). The midpoint is 0.6007. The Wald p implied by the interval is about 0.009.
6. Table 3 sensitivity analysis 1, duration under 12 months, 0.52 (0.37 to 0.75). The midpoint is 0.5268. Under rounding bounds the midpoint range is 0.5215 to 0.5321 and the printed ratio range is 0.515 to 0.525, so the ranges overlap at 0.5215 to 0.525. This check is within bounds and is not an exact reproduction.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The race and ethnicity rows of Table 1 print SGLT2-user counts of 69 (Non-Hispanic White), 59 (Asian or Pacific Islander) and 52 (Hispanic/Latino). These sum to 180 against a printed SGLT2-user column total of 137. Each row also prints a total and a non-user count, so each user cell can be derived independently. Total minus non-users gives 1624 - 1555 = 69, 518 - 488 = 30 and 684 - 656 = 28 (derived). The printed totals and non-user counts reproduce their own percentages: 518/3185 = 16.26, 684/3185 = 21.48, 488/3048 = 16.01 and 656/3048 = 21.52 (derived, all matching the printed values). With the row-derived cells, 69 + 30 + 28 = 127, leaving 10 SGLT2 users for the two suppressed rows (Non-Hispanic Black and Others), which is consistent with the small-cell suppression footnote. The row-derived cells give 30/137 = 21.90 and 28/137 = 20.44 percent (derived). The printed 59 (11.11) and 52 (9.79) are contradicted by the other cells in their own rows. The printed 11.11 and 9.79 equal 59/531 and 52/531 (derived); the 531 denominator is not stated in the paper. Because each conflicting cell is contradicted by the printed row arithmetic and the column reconciles once the row-derived values are used, this is a transcription-level discrepancy and is not counted as a finding.

For the chronic kidney disease users percentage, the printed count and denominator give 72/137 = 52.55, and the printed 52.95 does not match that value. The rounding bound for 52.55 is 52.545 to 52.555, so 52.95 misses by 0.40 points. Because the count and denominator together identify the cell, this is handled as a single-cell typo and not counted.

Table 3 sensitivity analysis 3 gives a hazard ratio of 0.66 for 12 months or more, with interval 0.41 to 1.07. The Wald two-sided p implied by that interval is about 0.09. The Results describe this as "only borderline significant". That is a wording judgment about a derived value, so it is recorded here and not counted.

## Falsification Checks & Alternative Explanations

The race and ethnicity column was examined as a candidate column-margin impossibility. The alternatives considered were a transcription error in individual cells, a different denominator in the percentages, and a suppression footnote that masks a larger total. The row arithmetic resolves it: total minus non-users gives SGLT2-user counts of 30 and 28 for the two conflicting rows, and those values reconcile the column with the printed total of 137. The conflict is therefore explained by two cells that their own rows contradict, which the audit rules treat as a typo-level transcription discrepancy, not a finding. It is listed below and not counted.

The following discrepancies were seen but not counted. First, the Table 1 total for marital status "No" is printed as 1004, but 1004 plus 38 gives 1042, the printed percentage 32.72 matches 1042 over 3185, and the three marital totals sum to 3185 only with 1042. This is a single-cell typo. Second, the Table 1 Regional stage count for non-users is printed as 797, but the row total 824 minus 32 gives 792, and the printed 25.98 percent matches 792 over 3048. This is also a single-cell typo.

Third, the Table 1 p value for diabetes duration is printed as 0.19. A Welch t test from the printed means and SDs gives t = 1.38 and p = 0.171, and a pooled-variance test gives p of about 0.15. The significance decision is unchanged, so this is not counted. Fourth, the Table 1 cirrhosis p value is printed as 0.99, and the uncorrected chi-square gives 0.985. This is at the rounding edge.

Fifth, the Results report the cause-specific liver-cancer hazard ratio as 0.58 with interval 0.42 to 0.89. The log-scale midpoint of that interval is 0.611, with rounding-bounds range 0.606 to 0.617, while the printed ratio range is 0.575 to 0.585. The standardized asymmetry is 0.28 standard errors, which is below the 0.35 threshold used by the routine's midpoint check. The methods do not describe an asymmetric interval method. This is recorded as an unresolved discrepancy and not counted. Sixth, the Table 3 wording noted above is recorded, not counted. Seventh, the Table 1 race and ethnicity SGLT2-user cells for Asian or Pacific Islander (printed 59, 11.11) and Hispanic/Latino (printed 52, 9.79) are contradicted by their row totals and non-user counts, which give 30 and 28 (derived); this is a transcription discrepancy and is not counted.

## Limitations & Scope of Verdict

This audit covers the printed tables, the Results and Methods text, and the three sensitivity analyses as printed. It does not cover the figures, which were not read as images. The subgroup range in the Results is not checked. Individual-level Medicare and SEER data were not available, so the adjusted Cox models cannot be re-estimated. The uncorrected chi-square form is assumed for Table 1 because it is the form that reproduces the printed p values; the Yates form does not.

The overall verdict, REPRODUCED_CLEAN, applies only to the six checks listed above. Several Table 1 cells (the race and ethnicity user cells, the marital status total, the Regional stage non-user count, and the chronic kidney disease user percentage) contain transcription-level discrepancies that are contradicted by other printed cells; they are recorded and not counted. No supplement was available for this work, and no statement is made about the study's conclusions beyond the arithmetic.
