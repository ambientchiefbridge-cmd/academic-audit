# Audit Report: Cardiovascular autonomic neuropathy defined by indices of heart rate variability is associated with cardiovascular disease: a longitudinal cohort study of participants with type 1 diabetes.





- Work ID: `nutr-pmc12351983`
- Track: `nutrition-epi`

## Target Work & Canonical Source Anchors

- `pmc_pmc12351983` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12351983&retmode=xml` (SHA-256: `381e1660572f24f3743a71034fb9fc1725953a40714a08ce3b635aed32ea8daa`)
- `ctgov_nct00360815` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00360815` (SHA-256: `f75ce2ba6a7519d60cb5bc2d875f4dca068a006b57a3c9cfac292d95afbaac45`)
- `ctgov_nct00360893` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00360893` (SHA-256: `e05f765a954ba0f2bf00cb2ce07459d2ed9d729fe29636857e4227e8516cd738`)

The target is a longitudinal cohort analysis from the Epidemiology of Diabetes Interventions and Complications (EDIC) study. The analysis covers 997 adults with type 1 diabetes who had digital resting 12-lead ECG data at EDIC year 22 (2015). Cardiovascular autonomic neuropathy (CAN) is defined from two heart rate variability indices, SDNN and rMSSD, using the cut-offs SDNN < 17.13 and rMSSD < 24.94 ms. Table 1 compares 369 participants without and 628 with ECG-derived CAN. Table 2 is the final generalized estimating equation model for CAN. Table 3 gives Cox hazard ratios for any-CVD and MACE over EDIC years 22 to 29.

The auditable inputs are the JATS full text (cached as PMC12351983_fullText.xml) and the two ClinicalTrials.gov records. Table values were transcribed from the JATS tables. Figures 1 and 2 were not read, and the supplementary material was not retrieved, so Supplementary Tables 1 and 2 are outside this audit.

Row counts for this bundle: 12 binary rows of Table 1, 6 coefficient rows of Table 2, and 10 hazard-ratio rows of Table 3 were examined. Six checks were sealed, one per Table 2 coefficient row, each recomputing a two-sided p-value from the printed z-value. The remaining rows were checked outside the kernel and are not sealed, for the reasons given in the verification section.

## Audited Claims & Verbatim Quotes

The Results state that higher mean pulse rate was the most significant risk factor for ECG-derived CAN. The Table 2 row reads "Mean pulse rate (per 1 bpm) 1.08 (1.07, 1.10) 11.85 < 0.0001". The Results also state the any-CVD hazard ratio of 2.37 with interval 1.43 to 3.94, which matches the unadjusted row of Table 3. The Table 1 binary rows report a count and a percentage for each CAN group, for example "Sex (% female) 479 (48.0) 196 (53.1) 283 (45.1) 0.01".

The Methods state that odds ratios and p-values for Table 2 were generated with generalized estimating equation models, and that Table 1 differences were tested with the Wilcoxon rank-sum test for quantitative characteristics or the Chi-square test for categorical characteristics. Every sealed check is anchored to a verbatim JATS locator produced by the desk quote tool.

## Deterministic Forensic Verification

Sealed checks (nhst, z-statistic, 6 checks). For each Table 2 row the printed z-value was converted to a two-sided normal p-value and compared with the printed p-value at four decimals. All six pass: pulse rate z 11.85 gives p below 0.0001 (printed below 0.0001); HbA1c z 6.68 gives p below 0.0001; age z 5.72 gives p below 0.0001; sex z 3.78 gives p 0.00016 (printed 0.0002); AER z 3.24 gives p 0.00120 (printed 0.0012); history of hypertension z 2.36 gives p 0.01827 (printed 0.0183). The covariate order stated in the Methods (by absolute z) holds in Table 2.

Table 2 confidence intervals (checked off-kernel, not sealed). The kernel's regression check needs the beta and interval on one scale, and the odds-ratio scale is not symmetric, so it could not be bound to the printed tokens without a log transform that the binding validator rejects. The check was run by hand. The rounding envelope for each z-value, obtained by moving the odds ratio and both interval endpoints by half a unit of the printed decimal, is: pulse rate 7.69 to 17.35; HbA1c 6.62 to 7.23; age 5.19 to 6.15; sex 3.70 to 3.95; AER 1.98 to 9.87; hypertension 2.31 to 2.40. Each printed z-value lies inside its envelope. Because these rows test the same printed statistic as the sealed checks, they add no further count.

Table 1 binary rows (checked off-kernel, not sealed, 12 rows). Count sums reconcile in all 12 rows: No plus Yes equals the printed overall count in each row, and the overall counts are 997 = 369 + 628. Percentages reproduce at the 997, 369 and 628 denominators for six rows: treatment group, sex, current smoker, activity, eGFR below 60, and AER of 30 or more. Chi-square p-values recomputed from the uncorrected Pearson statistic match the printed values for those rows, for example sex p 0.0140 (printed 0.01) and treatment p 0.0862 (printed 0.09). These comparisons need the complementary cells (for example 207 = 369 minus 162), which the paper does not print, so they are not bindable to a printed token and are not sealed.

Table 1 rows that do not reproduce at 997 are as follows. ACE inhibitor or ARB use derives to 60.28, 55.83 and 62.90 percent against printed 60.6, 56.1 and 63.3. Beta-blocker use derives to 13.94, 8.94 and 16.88 percent against printed 14.0, 9.0 and 17.0. Calcium channel blocker use derives to 11.94, 8.94 and 13.69 percent against printed 12.0, 9.0 and 13.8. Lipid-lowering agent use derives to 62.89, 59.08 and 65.13 percent against printed 63.3, 59.4 and 65.5. All four rows reproduce at a shared denominator of 991, with 367 in the No group and 624 in the Yes group. At that denominator the derived values are 60.65, 56.13 and 63.30 for the ACE row, and every cell of the four rows lies within rounding. The paper does not state this denominator, and it implies 6 participants (2 in the No group, 4 in the Yes group) absent from these rows. These four rows are recorded as discrepancies without a finding, because a mismatch that disappears under a plausible undisclosed denominator is treated as a non-finding.

Two percentage discrepancies smaller than 0.2 point are recorded without a finding. Cohort overall derives to 50.351 percent against printed 50.3, a miss of 0.001 point. Alcohol No derives to 49.051 percent against printed 49.0, a miss of 0.001 point. Two p-values differ from the printed value without changing the decision at alpha 0.05: the calcium channel blocker row (recomputed 0.0255 at 997, printed 0.02) and the lipid-lowering row (recomputed 0.0563 at 997, printed 0.05). Both recomputed values stay on the same side of 0.05 as the printed values.

Table 3 (checked off-kernel, not sealed). The column headed z-value matches the square of the z-statistic implied by each confidence interval. For each of the ten rows, the square root of the printed value lies inside the range of z implied by the interval. Examples: unadjusted any-CVD 11.1 gives 3.33 against an interval-implied range of 3.31 to 3.36; MACE unadjusted 8.72 gives 2.95 against 2.94 to 2.96. Chi-square p-values with one degree of freedom match the printed p-values for nine of ten rows. The exception is MACE unadjusted, which recomputes to 0.003147 against printed 0.0032, a miss of 0.000003 that does not change any decision. Because the column is a Wald chi-square, the Methods' description of z-tests does not match the printed numbers. This labelling point is recorded without a finding.

Incidence rates in the follow-up paragraph. The paper reports 88 any-CVD events among 873 participants (1.36 per 100 person-years) and 50 MACE events among 947 participants (0.74 per 100 person-years). If every participant contributed at most seven years, which matches EDIC years 22 to 29, the maximum person-years are 6,111 for any-CVD and 6,629 for MACE. The minimum possible rates are then 1.44 and 0.754 per 100 person-years. The printed rates are below these minima, and they imply 6,471 and 6,757 person-years. No kernel check type takes person-time inputs, and the consort_and_km_conservation mode requires Kaplan-Meier risk tables that the paper does not print. This discrepancy is therefore recorded for orchestrator review and not sealed. It is the principal item for review.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed counts to the sealed and off-kernel checks. Under the kernel's rounding convention, a one-decimal percentage is flagged only when the derived and printed values differ by more than two half-units, that is by more than 0.1 point. At the 997 denominator, these cells differ from the printed value by more than 0.1 point and would be flagged: ACE inhibitor or ARB (overall 0.32, No 0.27, Yes 0.40), beta-blocker Yes (0.12), calcium channel blocker Yes (0.11), and lipid-lowering (overall 0.41, No 0.32, Yes 0.37). At the 991 denominator the largest difference across all twelve cells of the four rows is 0.046 point (ACE overall), which is inside the threshold.

The printed percentages in the four medication rows point to 991 participants with non-missing values, not 997. For the ACE inhibitor or ARB row and the lipid-lowering row, the denominators 991, 367 and 624 are the only set consistent with all three printed percentages. For the beta-blocker and calcium channel blocker rows several denominator sets fit, and 991, 367 and 624 is one of them. The paper does not state the denominators. A count that would reproduce a printed percentage at 997 is therefore not unique, and the counts that do reproduce it do not reconcile with the printed No and Yes cells.

Sensitivity of the Table 1 chi-square p-values to the continuity correction is reported for completeness. With Yates correction the sex row gives 0.0168, which would print as 0.02 rather than 0.01. The uncorrected value matches the printed value, so the uncorrected reading is the one used.

## Falsification Checks & Alternative Explanations

Each of the six sealed nhst checks carries the required falsification field methods_quote, quoting the Table 2 Methods sentence on odds ratios and p-values from generalized estimating equation models.

Benign alternatives were considered for each row that is not sealed. A denominator of 991 explains the mismatches in the four medication rows, and the paper does not state a missing-data rule, so this is recorded as an undisclosed denominator rather than a finding. A Yates-corrected test changes the sex and alcohol p-values to 0.0168 and 0.6033, which match the printed values less well than the uncorrected test does. The Table 3 z-value column matches the square of the z-statistic, which is a labelling difference that does not change any p-value.

The incidence-rate discrepancy has one alternative explanation that the paper does not rule out: person-time may have been computed over a different follow-up window or from a different start date. The Results describe seven years of follow-up through EDIC year 29, so this alternative would need a definition the paper does not state. It is listed for review and is not a sealed finding.

The Results and Table 3 give different unadjusted any-CVD hazard ratios for what the paper calls the same model: 2.52 with interval 1.46 to 4.33 in the time-dependent paragraph, and 2.37 with interval 1.43 to 3.94 in the table and the Cox paragraph. One possible explanation is that the paragraph describes a different model from the table row. The paper does not state this, so the discrepancy is recorded without a finding. The MACE unadjusted hazard ratio of 3.33 appears with intervals 1.56 to 7.10 and 1.50 to 7.41 in two places. Both intervals are symmetric on the log scale, so each is internally consistent with its model.

The prevalence in the Discussion (about 64 percent) is an average over seven years. The Table 1 prevalence at EDIC year 22 derives to 628 of 997, or 63.0 percent. The two figures refer to different time points, so no conflict is recorded.

## Limitations & Scope of Verdict

The verdict covers six sealed nhst checks on printed Table 2 values from the JATS full text. Those checks confirm that each printed p-value follows from its printed z-value within rounding. The verdict does not cover the raw DCCT/EDIC data held by the NIDDK repository, and it does not refit the Cox or GEE models. The off-kernel Table 1 and Table 3 comparisons and the Table 2 interval envelopes support the description above but are not part of the sealed verdict.

The verdict does not cover the incidence-rate arithmetic in the Results. That discrepancy is recorded here and is not sealed, because no kernel check type takes person-time inputs. Supplementary Tables 1 and 2, the images of Figures 1 and 2, and the DCCT/EDIC composite definitions were not examined. The findings are limited to what the printed numbers support, and they do not address the clinical interpretation of ECG-derived CAN.
