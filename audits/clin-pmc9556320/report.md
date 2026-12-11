# Two-year semaglutide effects (STEP 5): recomputation of printed tables and registry comparison

## Target Work & Canonical Source Anchors

The target is the article "Two-year effects of semaglutide in adults with overweight or obesity: the STEP 5 trial" (Garvey et al., Nature Medicine, 2022; DOI 10.1038/s41591-022-02026-4; PMC9556320). The canonical source is the PMC JATS XML record, registered in this bundle as source id pmc_pmc9556320. The trial registration is ClinicalTrials.gov NCT03693430, cached as a ClinicalTrials.gov v2 JSON record under source id ctgov_nct03693430. The registry record reports an actual enrollment of 304, a primary-outcomes block with two entries, and a posted results section for the primary outcomes.

Three printed tables in the article were used: Table 1 (baseline characteristics), Table 2 (co-primary, confirmatory, and supportive endpoints), and Table 3 (adverse events). Only the table text and the methods statements in the article body were read. The nine figures were not read, and no value in this bundle was read from a figure image. Supplementary Table 4 and the extended data were not in the cache.

## Audited Claims & Verbatim Quotes

Claim 1 concerns the co-primary responder endpoint at week 104. Table 2 states: "≥5% weight loss at week 104 111/144 (77.1%) 44/128 (34.4%) OR 5.0 (3.0 to 8.4); P < 0.0001" (xpath .//table-wrap[@id='Tab2']).

Claim 2 concerns the sex distribution in the two arms of Table 1: "Sex a Female 123 (80.9%) 113 (74.3%) Male 29 (19.1%) 39 (25.7%)" (xpath .//table-wrap[@id='Tab1']).

Claim 3 concerns the endpoint structure. The statistical analysis section states: "The two co-primary endpoints were analyzed independently of each other" (xpath .//sec[@id='Sec8']).

Claim 4 concerns the registry. The registry record lists the primary outcomes "Percentage Change From Baseline (Week 0) to Week 104 in Body Weight" and "Number of Participants Who Achieved (Yes/no): Body Weight Reduction More Than or Equal to 5%", with an enrollment count of 304 of type ACTUAL.

## Deterministic Forensic Verification

Four kernel checks were run. All four reproduce.

The first check compared the registry record with the paper. The primary outcomes in the registry are the same two endpoints that the paper names as co-primary, and the registry enrollment of 304 equals the 152 plus 152 participants in Table 1. The registry also posts in-trial counts of 111 of 144 and 44 of 128 for the 5% threshold, and 89 of 144 and 17 of 128 for the 10% threshold, which match Table 2.

The second check entered the Table 2 responder counts as a two-by-two table with row totals 144 and 128. The printed percentages are 77.1% and 34.4%. The computed values are 111/144 = 77.08% and 44/128 = 34.38%. Both round to the printed values, and the rounding bounds of plus or minus 0.05 percentage points keep both inside the printed values.

The third check applied the same procedure to the sex counts in Table 1, with row totals of 152 per arm. The computed values are 123/152 = 80.92% and 113/152 = 74.34%, which match the printed 80.9% and 74.3%. The male counts 29 and 39 sum to 152 per arm with the female counts.

The fourth check tested whether the reported odds ratio of 5.0 with interval 3.0 to 8.4 is centred on its estimate on the log scale. The geometric midpoint of the printed bounds is sqrt(3.0 x 8.4) = 5.02, and propagating the half-unit rounding of each printed bound gives a range of 4.96 to 5.08. The printed estimate 5.0 lies inside that range.

The values in this section fall into three groups. Printed values are the table cells, the percentages, the odds ratios and intervals, and the registry fields. Derived values are the percentages recomputed from counts, the crude odds ratios, the geometric midpoint, and the rounding bounds, which were obtained by evaluating each printed value at plus or minus half of its last printed digit. No value was read from a figure image.

![Mechanism diagram of the week-104 responder counts](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The counterfactual tested here is whether the odds ratios in Table 2 could be recovered from the printed counts alone. Crude odds ratios from the printed counts are (111 x 84) / (33 x 44) = 6.42 for the 5% threshold, (89 x 111) / (55 x 17) = 10.57 for the 10% threshold, and (75 x 119) / (69 x 9) = 14.37 for the 15% threshold. The printed odds ratios are 5.0, 7.2, and 9.4. The methods state that categorical endpoints were analysed by logistic regression with the randomised factor and a baseline covariate, with multiple imputation of missing data. Under that stated model the printed odds ratios are expected to differ from crude ratios, and the adjusted estimates cannot be recomputed from the printed counts, so they are reported here and not counted as verified. The registry record's logistic-regression output for the 5% comparison is an odds ratio of 4.99 with interval 2.95 to 8.42, which agrees with the printed 5.0 (3.0 to 8.4) after rounding.

Table 2 treatment differences agree with the difference of the printed least-squares changes. For body weight, -15.2 minus -2.6 gives -12.6, matching the printed -12.6. For waist circumference, -14.4 minus -5.2 gives -9.2, matching the printed value. For systolic blood pressure, -5.7 minus -1.6 gives -4.1, and the rounding bounds give a range of -4.2 to -4.0, so the printed -4.2 is inside the bounds. For the lipid rows, a ratio of printed percentage changes, (1 + change_s) / (1 + change_p) - 1, lies within the rounding bounds of the printed relative differences for total cholesterol, LDL, VLDL, triglycerides, insulin, and C-reactive protein. Those ratio values are derived and are reported only as consistency observations.

## Falsification Checks & Alternative Explanations

The registry comparison was limited to the cached record, whose last update is dated 2023-07-05. No amendment history beyond that record was examined.

The difference between crude and printed odds ratios has a benign explanation in the stated methods: covariate adjustment and multiple imputation. The registry's own logistic output matches the printed value, which is consistent with that explanation. The difference was not treated as a defect.

Table 3 exposure rates were checked for internal consistency. Events divided by the printed rate per 100 patient-years imply about 301.7 patient-years for semaglutide (from 1,606 events at 532.3) and about 267.9 for placebo (from 1,004 events at 374.8). The serious-adverse-event rows give windows of 297.5 to 302.5 and 264.9 to 268.5, and the nausea rows give the same denominators. This consistency was observed but was not counted, because no kernel check type covers exposure denominators.

The precheck baseline lead for Table 1 flagged several variables with p values at or near 1.0. Those values arise from identical rounded group means (for example fasting glucose 5.3 and 5.3, and LDL 2.9 and 2.9), so they are an expected consequence of one-decimal reporting and were not counted as a randomisation anomaly. The systolic blood pressure p value of 0.0102 is consistent with a normal approximation to the printed interval, which gives about 0.009, and the rounding bounds give 0.007 to 0.011.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the four listed deterministic checks only. Patient-level data were not available in the cache, so the analysis-of-covariance, logistic, mixed-model, and multiple-imputation estimates were not re-estimated and no adjusted estimate is verified. The verdict does not assess the trial's clinical conclusions, its safety interpretation, or its randomisation procedure. The supplementary tables and extended data were not examined.
