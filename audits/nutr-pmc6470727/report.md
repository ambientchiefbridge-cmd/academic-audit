# Audit Report: Red and Processed Meat and Mortality in a Low Meat Intake Population.

- Work ID: `nutr-pmc6470727`
- Track: `nutrition-epi`
- DOI: `10.3390/nu11030622`
- PMCID: `PMC6470727`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

The target is a 2019 Nutrients article analysing the Adventist Health Study-2 (AHS-2), a prospective cohort of Seventh-day Adventist men and women recruited in the United States and Canada in 2002 to 2007. The analytic sample is 72,149 participants, with 7,961 deaths over a mean follow-up of 11.8 years, including 2,598 cardiovascular (CVD) deaths and 1,873 cancer deaths. The exposures are unprocessed red meat and processed meat, analysed as log-transformed continuous intakes and as quartile categories against zero intake, with a combined red and processed meat variable. Hazard ratios come from time-dependent Cox regression, reported as uncalibrated estimates and as estimates calibrated with a six-recall regression calibration.

The canonical source is the JATS XML of the article from NCBI E-utilities (`pmc_pmc6470727`). The article contains two tables and one figure. The figure was not analysed, and the supplementary tables S1 to S5 and Figure S1 were not retrieved. Only printed text and tables were used.

Every number in this report is either printed in the article or derived from printed numbers by the author of this audit. Derived values are labelled as such.

## Audited Claims & Verbatim Quotes

The audit tested the following printed quantities against one another and against their own counts and intervals:

- The abstract's four headline hazard ratios: unprocessed red meat, all-cause (HR 1.18, 95% CI 1.07 to 1.31) and CVD (HR 1.26, 95% CI 1.05 to 1.50); combined red and processed meat, all-cause (HR 1.23, 95% CI 1.11 to 1.36) and CVD (HR 1.34, 95% CI 1.12 to 1.60).
- Table 2: 162 printed hazard ratios with intervals across three exposures, three outcomes, three models, and four quartiles plus uncalibrated and calibrated 90th-percentile columns.
- Table 2 count rows: participants and deaths per exposure, each set summing to the printed N.
- Table 1: 14 percentage rows, 70 cells, each tested against its column denominator.
- Results text subgroup estimates: the men's CVD estimate for unprocessed red meat (HR 1.15, 95% CI 0.93 to 1.79) and the other subgroup estimates quoted in the same paragraph.

The Results text states that unprocessed red meat was associated with CVD mortality "but not men (HR: 1.15; 95% CI: 0.93-1.79)". The Methods state that "A 4000-round bootstrap was used to produce bias-corrected and accelerated (BCa) confidence intervals for these hazard ratios" in the context of the calibrated estimates.

## Deterministic Forensic Verification

Rows and cells run: 162 hazard ratios in Table 2 and the Results text, each tested for containment and for the position of the point on the log scale of its interval. 70 percentage cells in Table 1, each tested with the kernel's percentage test using the printed count and its column denominator (column N from Table 2 for twelve rows; female counts for the two women-only rows). Count sums in Table 2 for every exposure and outcome block were reproduced exactly; count-only sums are not treated as substantive.

Sealed as FINDING_CONFIRMED: four checks. Two log-midpoint checks (Table 2 cancer Model 2 Q4; Results text men's CVD subgroup). Two contingency checks for Table 1 rows that miss their denominator (female, married).

Sealed as REPRODUCED_CLEAN: five checks. Four log-midpoint checks for the abstract's headline hazard ratios, and one contingency check covering nine Table 1 rows that reproduce (blacks, smokers, daily alcohol users, postmenopausal, current HRT users, diabetes, hypertension, hypercholesterolemia, aspirin users). Postmenopausal and HRT rows use the female count as denominator.

Not sealed, with reasons:

1. Table 2, calibrated 90th-percentile hazard ratios (27 cells). The Methods name a BCa bootstrap for these estimates, so the symmetric log-midpoint test does not apply. Several calibrated intervals are visibly asymmetric, for example all-cause Model 3, 1.51 (1.22 to 1.98), which is consistent with a bootstrap interval.
2. Table 2, p-trend values. No trend statistic is printed, so the values cannot be recomputed.
3. Table 1, continuous rows (age, BMI, total energy, dietary medians and means). The means and SDs are printed to one decimal with n in the tens of thousands, so no GRIM or GRIMMER test can fail at that precision.
4. Supplementary Tables S1 to S5 and Figure S1 were not retrieved, so subgroup and never-smoker results that appear only there were not tested.
5. Table 2, Results text subgroup values other than the men's CVD estimate (for example women's CVD HR 1.30, 1.03 to 1.64; Blacks' CVD HR 1.69, 1.18 to 2.40). Each was tested by hand against its midpoint and falls within rounding tolerance. They were not sealed as separate checks.
6. The Results text calibrated p-values (for example p = 0.017 for CVD, Model 3, calibrated). These depend on the bootstrap distribution, which is not printed, so they cannot be recomputed.
7. Table 1, four cells that miss by 0.05 to 0.06 points: graduate degree Q1 987 / 6,431 = 15.348% (printed 15.4) and Q3 817 / 6,359 = 12.848% (printed 12.9); multivitamin Q1 3,238 / 6,431 = 50.350% (printed 50.4); zero-intake exercise 9,812 / 46,613 = 21.050% (printed 21.1). The Methods state that missing data were imputed in five datasets, so the averaged counts need not be whole numbers. A value within half a unit of each printed count reproduces each printed percentage, so these misses are not deterministic.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four sealed mismatches grouped by where they appear. The cancer cell and the subgroup sentence are interval-geometry failures: a point estimate sits away from the midpoint of its own log-scale interval. The Table 1 failures are denominator failures: a printed percentage does not equal the printed count over the column N.

For the cancer cell, the printed interval for Model 2 Q4 is 0.95 to 1.37 with point 1.19. Its geometric midpoint is 1.14 (derived: sqrt(0.95 x 1.37) = 1.141), so the point lies 4.1% above the midpoint. The Q3 cell in the same row carries the identical interval with point 1.14, which matches the midpoint. Both intervals include 1, so the printed null reading is unchanged.

For the subgroup sentence, the printed interval 0.93 to 1.79 has geometric midpoint 1.29 (derived), and the point 1.15 lies 11% below it. If the upper limit were 1.42, the midpoint would be 1.15 (derived). Under either reading the interval includes 1.

For the Table 1 cells, the female Q1 count of 4,306 over 6,431 is 66.96% (derived), printed 66.0. A percentage of 66.0 with that count implies a denominator of 6,520 to 6,529 (derived), above the column N, so no denominator the column can supply reproduces it. The married Q1 cell is 68.56% (derived), printed 68.0, and its implied denominator of 6,479 to 6,489 (derived) is also above 6,431. Averaged imputed counts cannot explain either cell, because the printed percentages would need counts about 62 and 36 lower (derived).

## Falsification Checks & Alternative Explanations

For the cancer cell, the required fields were the interval-method question, the rounding bounds and the Methods quote. The Methods name a bootstrap only for the calibrated estimates, so the uncalibrated cell has no stated asymmetric method. The rounding bounds on a two-decimal midpoint are about 0.5%, so the 4.1% gap is outside them. The alternative that this interval comes from an unstated asymmetric method was considered and not used to clear the check, because no such method is named for uncalibrated estimates.

For the subgroup sentence, no interval method is named. The text gives the estimate and interval only, with no subgroup denominator, so the alternative of a different denominator does not apply to the midpoint test.

For the Table 1 checks, the Methods state that multiple imputation was used for missing data. Under that statement the analysed sample has the full column N, so the column N is the stated denominator. Averaging counts over imputed datasets can move a printed count by less than half a unit, which covers the four unsealed cells and not the female or married cells. The table footnotes give no per-variable denominator, and none is printed for any row. The alternative that the female and married rows use a different N was tested: both would need a denominator above 6,431, which the column cannot supply.

The four abstract hazard ratios passed the midpoint test, and their values match the uncalibrated Model 3 cells in Table 2.

## Limitations & Scope of Verdict

The verdict covers the printed text and tables of the JATS XML. Figure 1, the supplementary tables and the supplementary figure were not retrieved. The verdict does not assess confounding, the choice of covariates, the proportional-hazards assumption, the calibration design, or the population attributable risk estimates, which cannot be recomputed without the prevalence inputs. Two sealed subgroup and cancer findings are about printed interval geometry and do not say which printed value is correct. The Table 1 findings are descriptive and do not touch the mortality results. None of the four findings affects the abstract's headline hazard ratios, which reproduce.
