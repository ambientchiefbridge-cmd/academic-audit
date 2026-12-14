# Audit Report: Effects of walking training with blood flow restriction on the hemodynamics and perceptual responses among sedentary college students: A randomized crossover trial

- Work ID: `educ-pmc13362102`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0352582`
- PMCID: `PMC13362102`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The audited article is a randomized crossover trial in PLoS ONE (DOI 10.1371/journal.pone.0352582) of sedentary college students. It reports hemodynamic and perceptual responses to walk training performed at 0%, 40%, 60%, and 80% of limb occlusion pressure (LOP). The sample is 60 participants, split evenly by sex (Table 1, "Total (n = 60)"). Hemodynamics were measured at baseline, immediately after the intervention (T1), and five minutes after the intervention (T2). The abstract reports that heart rate increased significantly in the 60% LOP condition at T1 (3.82, 95% CI 0.72 to 6.91, p = 0.016) and at T2.

The canonical source is the PMC JATS XML record for PMC13362102, retrieved from the NCBI E-utilities efetch endpoint, with the SHA-256 recorded in the scaffold anchor. The audit uses the article text and the four tables in that XML. The three figure images, the ten S3 figure files counted by precheck, and the two supplementary files were not examined. The Methods state that the hemodynamic outcomes were analyzed with a generalized estimating equation (GEE) model, which is the source of the Table 4 estimates, confidence intervals, and p-values. No model output or raw data was available.

## Audited Claims & Verbatim Quotes

Three groups of printed values were audited: the sex counts in Table 1, the Table 4 GEE estimates with their 95% confidence intervals and p-values, and the Table 1 and Table 2 descriptive statistics with their confidence intervals. The abstract's heart-rate claim and its "approximately 5.6%" relative increase were also examined.

Verbatim passages used in the audit, extracted with `desk.py quote`:

- Table 1 heading and sex rows: "Total (n = 60)" with "Sex Male 30 (50) - Female 30 (50) -".
- Table 4, heart rate rows: "HR T1 1.00 (-2.40, 4.40) 0.564 3.82 (0.72, 6.91) 0.016".
- Abstract: "3.82, 95%CI: 0.72 to 6.91, p = 0.016, beats/min".
- Methods: "Generalized estimating equation (GEE) model was used to analysis the effects of different levels of LOP on hemodynamics in sedentary college students."

## Deterministic Forensic Verification

Printed values are the values in the paper. Derived values were computed by the auditor from the printed values and are not printed in the paper.

Printed values, Table 1: the sex counts sum to the printed total (30 + 30 = 60), and each printed percentage (50) equals 30 / 60. This count reconciliation was sealed as an `economics_forensics` cross-table sample conservation check.

Derived values, Table 4 p-values: for the three heart-rate contrasts with significant or near-significant results, the auditor computed a Wald z from the printed estimate and the half-width of the printed confidence interval, z = estimate / ((upper - lower) / (2 x 1.959964)), and then a two-tailed p. For 60% LOP at T1 (estimate 3.82), z = 2.4191 and p = 0.0156, which rounds to the printed 0.016. For 60% LOP at T2 (estimate 3.10), z = 2.2591 and p = 0.0239, which rounds to the printed 0.024. These two rows were sealed as `nhst` checks with test_type z. The 40% LOP at T1 row (estimate 1.00, printed p 0.564) gives a derived p of 0.5643 and was reported here but not sealed.

Derived values, Table 2: the printed MAP means satisfy MAP = DBP + (SBP - DBP) / 3 within rounding bounds in all 12 condition-time cells (for example, 75.38 + (119.98 - 75.38) / 3 = 90.2467, printed 90.25). The mean of double products cannot be reproduced from the printed means, so the DP row was not checked.

Derived values, Table 1 and Table 3 confidence intervals: for the age, height, body mass index, thigh circumference, and dry-weight rows, and for the step number and RPE rows at 0% LOP, the printed 95% interval is reproduced from the printed mean, SD, and n = 60 with t(59) = 2.0010, within rounding. The limb occlusion pressure rows are the exception (see the counterfactual section).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram plots the printed Table 4 heart-rate estimates with their confidence intervals for the T1 and T2 time points. The 60% contrasts are the only ones whose intervals exclude zero, and the sealed checks use those two rows.

The following discrepancies were observed but not counted as findings:

1. Table 4, SBP T2, 40% vs 0%: the printed estimate is 1.63, but the printed interval (-1.47, 4.37) is centered on 1.45. The Wald p from the printed interval is 0.274 (rounding range 0.272 to 0.276), against the printed 0.302. Both values are above 0.05, so the significance decision does not change.
2. Table 4, SpO2 T2, 60% vs 0%: the printed estimate -0.17 with interval (-0.69, 0.35) gives a Wald p of 0.522 (range 0.505 to 0.538), against the printed 0.893. Both values are above 0.05.
3. Table 4, MAP T2, 40% vs 0%: the printed estimate 0.01 with a symmetric interval (-2.07, 2.07) gives a Wald p of 0.992 (range 0.989 to 0.996), against the printed 1.000. Both values are above 0.05.
4. Table 1, limb occlusion pressure rows: the left row (194.1 +/- 32.0, printed CI 185.0 to 201.6) and the right row (195.0 +/- 31.0, printed CI 185.8 to 202.1) have printed interval midpoints of 193.3 and 193.95. A t interval with n = 60 is centered on the printed mean, which would give (185.83, 202.37) and (186.99, 203.01). The printed widths are close to the n = 60 widths, but the centers are about 0.8 and 1.0 units lower. No kernel check type covers descriptive-mean interval centering, and the printed intervals still contain the printed means, so this was not counted. It is flagged for review.
5. Abstract, heart rate "relative increase of approximately 5.6% from baseline": the printed Table 2 values give 4.88% (3.82 / 78.23, 0% baseline), 5.04% (3.82 / 75.73, 60% baseline), and 4.97% (3.82 / mean of the four baselines). The baseline is not stated, so this was not counted.

The sealed checks are not sensitive to these discrepancies. Each sealed row reproduces at its printed value, so no alternative value is needed.

## Falsification Checks & Alternative Explanations

For the interval and p-value mismatches in Table 4 (items 1 to 3), the paper's GEE may use a robust or small-sample correction that the printed values do not show, which would explain a p that differs from a normal-theory Wald p. The auditor could not determine which explanation applies to those three cells from the printed values. Across all 36 estimate cells of Table 4, 33 printed p-values fall inside the range of normal-theory Wald p-values allowed by rounding of the printed estimate and bounds. That pattern supports a Wald p-value as the method used for the table, so the three exceptions read as isolated cell-level irregularities, and none of them changes a significance decision.

For the limb occlusion pressure rows, an alternative explanation is a transcription error in the printed means or limits. A second explanation is that the interval was computed on a different centering value. Both are plausible from the printed numbers alone, and the paper does not describe either.

For the 5.6% claim, a denominator the paper does not disclose could explain the difference. The baseline choices tested here do not reproduce 5.6%, and no other baseline in Table 2 was found to do so.

No whole-row duplication was observed in Tables 1 to 4, so no cloned-tuple finding is considered.

## Limitations & Scope of Verdict

The audit covers the printed values in the JATS XML abstract and tables only. Model output, raw data, the GEE specification, the supplementary files, and the figure images were not examined. The p-values for Table 4 were checked against a normal-theory Wald p derived from the printed estimate and interval, which is a consistency test and not a reproduction of the GEE fit.

The REPRODUCED_CLEAN verdict rests on three sealed checks: one sex-count reconciliation and two heart-rate p-value checks. The discrepancies above are reported but do not change those three checks. The verdict describes arithmetic consistency of the printed statistics only. It does not assess the study design, the outcome measures, or the substantive conclusions.
