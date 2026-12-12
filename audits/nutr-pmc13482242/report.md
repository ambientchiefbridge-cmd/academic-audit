# Audit Report: COVID-19 Impact on Health Behaviors and Survey Engagement in Older African Americans: Longitudinal Cohort Study.

- Work ID: `nutr-pmc13482242`
- Track: `nutrition-epi`
- DOI: `10.2196/79432`
- PMCID: `PMC13482242`
- Journal: JMIR formative research

## Target Work & Canonical Source Anchors

The target is a 2026 open-access article in JMIR Formative Research (DOI 10.2196/79432, PMCID PMC13482242), published 2026-08-03 by a team at Oregon Health & Science University. The audited source is the JATS XML record for the PMC article, retrieved from the canonical E-utilities efetch URL and identified by SHA-256 `bc40f184f64732bb4ca3ad0fdfcb4def2416df17cb16721be9c97f7e9e008c88`. The cached source contains five tables and five figure blobs, and one supplement file was listed (Multimedia Appendix 1, Tables S1 to S6), which was not available to this audit.

The study describes 59 older African American participants from the Minority Aging Research Study (Table 2, total N=59). Weekly survey responses were analyzed for 32 weeks, and actigraphy results are reported for 15 participants with valid data (Table 4, analytic n=15). Precheck reported zero retracted references, but its reference lookup returned HTTP 429 (Too Many Requests) and checked zero references, so that result is not evidence that no retracted references are cited, and citation checks were not completed.

## Audited Claims & Verbatim Quotes

The abstract states the sample composition and the engagement comparison. The verbatim sentence is: "Of 59 participants (mean age 76.6, SD 6.1 years; male: 11/59, 19%) included in the survey data analysis, 43 (73%) were classified as high-engagement (completed at least 50% of the weekly surveys) and 16 (27%) as low-engagement."

The abstract also reports the Mini-Mental State Examination comparison as "lower mean Mini-Mental State Examination scores (28.1, SD 1.4 vs 28.9, SD 1.0; P=.04)". Table 2 prints the same means with different SDs, namely 28.1 (1.3) for the low-engagement group and 28.9 (1.2) for the high-engagement group. The Table 2 row is quoted verbatim as "MMSE d , mean (SD) 28.6 (1.2) 28.9 (1.2) 28.1 (1.3) .04". The Table 2 age row is quoted as "Age (years), mean (SD) 76.6 (6.1) 76.8 (6.1) 76.1 (6.1) .69".

The medication-change odds ratio is quoted from Table 3 as "Medication changes -0.50 0.18 0.60 (0.42-0.86)". The methods sentence that defines the outcome model is quoted as "Generalized linear mixed models (GLMMs) with a logit link", and the reporting sentence is quoted as "Results are reported as ORs with 95% CrIs." The abstract step-count result, quoted verbatim, is "mean daily step count decreased significantly (20.1%; 1646, SD 1306 to 1315, SD 1149 steps; P <.001)".

## Deterministic Forensic Verification

Seven checks were run through the kernel and assigned the verdict REPRODUCED_CLEAN, which is the only verdict the printed values support in these checks.

Three GRIM checks test whether integer MMSE totals can produce the printed means. For n=59 and mean 28.6, integer totals from 1685 (1685/59 = 28.559) to 1690 are compatible. For n=43 and mean 28.9, totals 1241 (28.860), 1242 and 1243 are compatible. For n=16 and mean 28.1, totals 449 (28.0625) and 450 (28.125) are compatible. All three are feasible. The integer assumption rests on the instrument definition (MMSE totals are integer scores), not on a statement in the methods. At one decimal place a GRIM test cannot fail for any sample of 10 or more, so these three checks are weak on their own. The more informative test is joint: the stratum totals must add to the overall total, and 1241 + 449 = 1690 (derived) lies inside the feasible range for n=59 (1690/59 = 28.644, which rounds to 28.6), so a single integer allocation satisfies all three printed means.

Two subgroup checks test whether the strata conserve the total. For MMSE, the n-weighted stratum mean is (43 x 28.9 + 16 x 28.1) / 59 = 28.683 (derived), with rounding bounds 28.633 to 28.733 (derived). The printed total 28.6 is compatible only if the unrounded strata lie near the low end of their intervals, that is, a weighted mean between 28.633 and 28.650 (derived). For age, the weighted mean is 76.610 (derived), with bounds 76.560 to 76.660 (derived), which is compatible with the printed 76.6. The pooled SD computed from the printed stratum SDs is 6.055 (derived), which sits at the lower edge of the interval [6.05, 6.15) implied by the printed 6.1, so it is feasible only at that edge.

One ratio check tests the medication-change row. The log-scale midpoint of the interval 0.42 to 0.86 is exp((ln 0.42 + ln 0.86) / 2) = 0.6010 (derived), which rounds to 0.60. One regression check tests the log-odds row for medication change, with estimate -0.50, SE 0.18, and interval (-0.8675, -0.1508) (derived). The point estimate lies inside the interval, and the SE implied by the interval width is 0.1828 (derived).

No value in this section was read off a figure image. Every number is either printed in the source text or derived by the author of this bundle from printed values, as marked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in these checks is the rounding interval. A printed mean of 28.6 with n=59 is possible for any integer total in the range that rounds to it, and the checks confirm that such a total exists. A printed OR of 0.60 with interval 0.42 to 0.86 requires a log-odds estimate near -0.51 (derived: exp(-0.5108) = 0.600), while the printed estimate is -0.50. Using the printed estimate, exp(-0.50) = 0.6065 (derived), which would round to 0.61. The printed OR of 0.60 is therefore consistent with the interval midpoint but not exactly with the printed log-odds estimate at two decimals. The gap is within rounding of the printed estimate, so no check was counted against it.

Sensitivity to the reported digits is small in the descriptive checks. For the MMSE total, the feasible weighted-mean window is 28.633 to 28.650, which is about 0.017 wide (derived). For the step-count percentage, (1646 - 1315) / 1646 = 20.109% (derived), with bounds 20.055% to 20.164% (derived), so the printed 20.1% is consistent. For the sleep percentage, (7.1 - 6.9) / 7.1 = 2.817% (derived), with bounds 1.418% to 4.196% (derived), so the printed 2.8% is consistent but the rounding of the input means leaves a wide window. These percentage checks were arithmetic verifications and were not counted as kernel checks.

The Table 3 overnight-visitors row shows a discrepancy at the log scale. Its interval 0.31 to 0.64 has a midpoint of 0.4454 (derived), while the printed OR is 0.44 and the printed log-odds estimate of -0.82 gives 0.4404 (derived). Because these are posterior credible intervals, a symmetric log-scale midpoint is not guaranteed, so this row was not counted.

## Falsification Checks & Alternative Explanations

The obvious alternative explanation for the descriptive matches is that the table values were produced from the same sample and rounded consistently. That explanation is consistent with the GRIM and subgroup results. A second explanation for the subgroup checks is that Table 4 uses a different analytic partition (15 of 59 participants). The Table 4 weighted age mean is (15 x 75.9 + 44 x 76.8) / 59 = 76.571 (derived), which is compatible with the Table 2 total of 76.6, so the two partitions agree on the total mean.

Three discrepancies were seen but not counted. First, the abstract reports SDs of 1.4 (low engagement) and 1.0 (high engagement) for MMSE, while Table 2 prints 1.3 and 1.2 for the same groups. Second, the Table 5 intercept for daily steps has P=.27 printed, while a Wald z test on the printed estimate (3261 / 2842 = 1.147, derived) gives two-sided P=0.251 (derived). The methods do not state the degrees of freedom, so a t-based P cannot be recomputed deterministically. Third, the Table 3 overnight-visitors midpoint discussed above.

The methods also describe the models inconsistently. The GLMM sentence reports ORs with 95% CrIs, while the same paragraph states that alpha .05 applies to frequentist analyses and that CrIs excluding 1 apply to Bayesian estimates. The model software is named as PROC GLIMMIX, while the table footnote describes posterior means. This ambiguity limits what can be said about how the intervals were produced, so the audit does not characterize the estimation method beyond the printed labels.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is scoped to the seven arithmetic checks listed above. It does not mean the mixed models were re-estimated. No participant-level data were available, and the supplement (Tables S1 to S6 in Multimedia Appendix 1) was not reviewed, so the sensitivity analyses named in the methods were not checked. The reference-level citation lookup returned HTTP 429, so citation-level integrity was not assessed. The integer-score assumption for MMSE is an instrument property rather than an explicitly stated analysis fact.

The verdict also does not address the model specification, the choice of covariates, or the handling of missing data under the missing-at-random assumption described in the methods. The three discrepancies listed above were not counted and are reported for the reader to weigh. All values in this report are either printed in the source text or derived by arithmetic from printed values, and each derived value is labeled as such. No value was read off a figure image.
