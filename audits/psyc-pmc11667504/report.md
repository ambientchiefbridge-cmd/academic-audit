# Audit Report: Semaglutide and first-time Alzheimer's diagnosis in patients with type 2 diabetes: a target trial emulation using TriNetX electronic health records

- Work ID: `psyc-pmc11667504`
- Track: `psych-behavior`
- PMCID: `PMC11667504`

## Target Work & Canonical Source Anchors

- `pmc_pmc11667504` (`jats_xml`): cached full text of PMC11667504 (JATS XML). The paper is an emulated target trial using de-identified TriNetX electronic health records from December 2017 to May 2021, with Cox proportional hazards models on propensity-score matched groups and a three-year follow-up after the index prescription.

The primary comparison is new semaglutide users against new users of insulins, metformin, DPP-4 inhibitors, SGLT2 inhibitors, sulfonylureas, thiazolidinediones and other GLP-1 receptor agonists. Table 1 reports baseline characteristics before and after matching for the semaglutide and insulin groups, with 17,104 and 708,989 patients before matching and 17,087 per group after matching. Hazard ratios and 95% confidence intervals are given in the text and in figures. The figure values are not in the cached text.

## Audited Claims & Verbatim Quotes

- Primary comparison (Results 3.2): "with a HR of 0.33 (0.21 to 0.51) compared with insulins and 0.59 (0.37 to 0.95) compared with other GLP-1RAs (Figure 2A )."
- Sex comparison (Discussion): "in women with a HR 0.22 (0.12 to 0.42) than in men with HR 0.48 (0.24 to 0.93), though the confidence intervals overlapped"
- Method for hazard ratios: "Hazard ratios (HRs) and 95% CIs were calculated."

## Deterministic Forensic Verification

Rows run: four kernel checks (chk-1 to chk-4), one per hazard ratio with a printed confidence interval in the cached text. Each check uses the log-ratio CI midpoint mode of the table ratio kernel. Each mode tests whether the printed ratio sits at the log-scale midpoint of its printed interval within rounding, and whether a printed interval that excludes 1 is consistent with the printed p-value. No p-value is printed in the text for these ratios, so only the midpoint test runs. Rows sealed: four, if the verify step reports ok true.

- chk-1, semaglutide vs insulins: ratio 0.33, interval 0.21 to 0.51. The log-scale midpoint is 0.327, which rounds to 0.33. The kernel reports no anomaly.
- chk-2, semaglutide vs other GLP-1 receptor agonists: ratio 0.59, interval 0.37 to 0.95. The log-scale midpoint is 0.593, which rounds to 0.59. No anomaly.
- chk-3, women: ratio 0.22, interval 0.12 to 0.42. The log-scale midpoint is 0.224, which rounds to 0.22. No anomaly.
- chk-4, men: ratio 0.48, interval 0.24 to 0.93. The log-scale midpoint is 0.472, so the printed 0.48 lies 0.008 above it. The kernel reports no anomaly, because the asymmetry z is 0.046, far below its 0.35 threshold. The comparator for this estimate is not stated in the text.

Table 1 hand recomputation. Hand recomputation of Table 1 was not entered as kernel checks. The kernel contingency mode needs printed counts, and no counts are printed for the percentages. The following items were recomputed by hand from the printed percentages and summary statistics.

- Sex percentages within each column sum to 100.0 (semaglutide before matching: 52.0 + 40.4 + 7.6; insulin before matching: 44.6 + 51.2 + 4.2; matched semaglutide: 52.0 + 40.4 + 7.6; matched insulin: 53.1 + 39.8 + 7.1).
- Ethnicity percentages within each column sum to 100.0 or 99.9, consistent with rounding.
- Race percentages do not sum to 100. Semaglutide before matching sums to 97.1, insulin before matching to 96.7, matched semaglutide to 97.0, and matched insulin to 97.1. The table prints no other or multiple category, so the missing share cannot be assigned from the printed values.
- Matched age standardized mean difference: the printed value is 0.03. The printed means and SDs (58.1 and 12.1 against 58.0 and 14.8) give a pooled-SD SMD of about 0.007. Allowing for rounding of the printed means gives a range of 0.000 to 0.015, and the printed 0.03 lies outside that range.
- Pre-matching age SMD recomputes to 0.517 and prints as 0.52, and pre-matching female SMD recomputes to 0.149 and prints as 0.15. Both reproduce.
- The unknown sex category in the matched semaglutide group is not printed as a count. From the printed women count of 8,881 and men count of 6,895 out of 17,087, the implied unknown share is 7.7 percent, while the table prints 7.6.

Consistency of the sex-stratified counts. The text states 8,881 women and 6,895 men in each balanced group in the sex-stratified analyses. These counts agree with the printed semaglutide percentages in Table 1, but the printed insulin female share of 53.1 percent implies a larger female count than 8,881 in the overall matched insulin group. The sex-stratified groups were matched separately, so the two sets of counts may describe different samples. The paper does not state this, and the difference is recorded without a conclusion.

Overall risk ratio. The text gives overall three-year risks of 0.33 percent and 0.16 percent, a ratio of 2.06, which supports the word "twice" at the precision printed. The Discussion range of a 40 to 70 percent decrease matches the printed hazard ratios of 0.59 (a 41 percent decrease) and 0.33 (a 67 percent decrease).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the path from printed hazard ratios and intervals to the midpoint test, and separately from printed Table 1 values to the hand recomputations. No counterfactual value was derived for the primary result. The only sensitivity analysis is the rounding bound. For chk-4, the printed midpoint of 0.472 lies outside the rounding range of the printed 0.48, which is 0.475 to 0.485. Replacing the printed lower limit 0.24 with 0.25 would move the log-scale midpoint to 0.482, which rounds to 0.48. Since the kernel reports no anomaly for this ratio, the discrepancy is recorded here as a size estimate and not as a kernel failure. The discrepancy is small on the ratio scale.

## Falsification Checks & Alternative Explanations

The midpoint test assumes a symmetric Wald interval on the log scale. Cox model intervals are commonly of that form, so the test is an appropriate arithmetic check here. A different interval method would produce asymmetric intervals and would explain a midpoint offset. The paper does not state an interval method beyond the description of hazard ratios and 95 percent confidence intervals, so this alternative cannot be excluded from the text.

The checks confirm the arithmetic of the printed ratios and intervals. They do not test causal validity. The study compares new users of drugs in an observational health-record database, and residual confounding, prescribing patterns and differences in follow-up between groups are not addressed by any check here. The paper reports that matching balanced more than 50 covariates. The matched SMD column in Table 1 is at or below 0.04 for every printed covariate, so the balance statement is consistent with the table. Whether matching on the printed covariates removes confounding is a design question and is outside the scope of the kernel.

## Limitations & Scope of Verdict

The audit used the cached JATS full text. Figures 2 to 4 carry the confidence intervals and p-values for the obesity, sex and comparator subgroups, and those values were not read, so they are not checked here. Supplementary Tables S1 to S8 and Figures S1 to S4 were not accessed. The verdict REPRODUCED_CLEAN is limited to the four hazard ratio midpoint checks in proof.json. It states that those printed ratios and intervals are arithmetically consistent under the midpoint test. It does not state that the association is causal, that the emulation is valid, or that the figure values agree with the text. The hand-recomputed Table 1 items are listed above with their values and are not part of the kernel verdict.
