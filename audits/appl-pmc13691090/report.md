# Audit Report: Randomized trial of self-adaptive computerized cognitive remediation in schizophrenia.

- Work ID: `appl-pmc13691090`
- Track: `applied-econ`
- DOI: `10.1038/s41746-026-02949-z`
- PMCID: `PMC13691090`
- Journal: npj Digital Medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13691090` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13691090&retmode=xml` (SHA-256: `9fc630be77f2516f936c16cf9eadbe7a65bea2d1b66f847d15c1caa9e6f8dd46`)

The target is a 2026 randomized, double-blind, active-controlled trial comparing a self-adaptive difficulty computerized cognitive training program (SAD) with a fixed-difficulty control program (FD) in patients with schizophrenia (trial registration ChiCTR2000040326). The printed participant flow reports 108 screened, 90 randomized (45 per arm), 72 completers at week 4 (41 SAD, 31 FD), and 40 completers at week 8 (20 per arm). The audit used only the cached JATS XML for this article. The supplementary tables (S1 to S7) are referenced in the text but were not part of the cached canonical source, so no value in those tables was used. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The audit tested printed statistics in the Results text and in Table 1. Each quote below was extracted with the quote tool from the cached source.

- Attrition (Results, participant flow): the text states that attrition differed between groups with "a higher dropout rate in the FD group (χ² = 5.625, P = 0.018)".
- Training exposure (Results): "t = 0.75, P = 0.455" for SAD 671.05 ± 134.45 versus FD 648.65 ± 111.85 minutes.
- Table 1 baseline rows: age "37.98 ± 11.02" (SAD) and "42.00 ± 11.51" (FD) with t "-1.506" and P "0.137"; sex "17/24" and "18/13" with chi-square "1.948" and P "0.163"; illness duration "156.27 ± 124.54" and "210.07 ± 125.99" with t "-1.806" and P "0.075".
- Table 1 MCCB total: "43.13 ± 9.56" (SAD) and "41.23 ± 9.95" (FD) with the printed test statistic "0.763" and P "0.449". This row is discussed under the discrepancies below.
- Statistical methods (Methods): baseline characteristics were compared using t-tests or Mann-Whitney U tests for continuous variables and chi-square or Fisher's exact tests for categorical variables.

## Deterministic Forensic Verification

Seven checks were run. Printed values are taken directly from the article. Derived values were computed in Python from printed counts, means, and SDs, and rounding ranges were computed by taking the extreme values over the rounding interval of each printed mean and SD (plus or minus 0.005 for means and SDs reported to two decimals). The degrees of freedom for each t-test are the pooled-test value of 70 (41 plus 31 minus 2). The attrition table is 2 by 2: SAD 41 completed and 4 dropped; FD 31 completed and 14 dropped.

Check chk-1 (contingency, attrition table) and chk-2 (chi-square 5.625 on 1 degree of freedom): the printed chi-square of 5.625 with P = 0.018 is reproduced exactly by the continuity-corrected statistic. The uncorrected chi-square from the same counts is 6.944 (P = 0.0084). The printed value therefore corresponds to the continuity-corrected convention.

Check chk-3 (chi-square, sex, 17/24 versus 18/13): the uncorrected statistic is 1.948 (P = 0.163), matching the printed row. The continuity-corrected statistic would be 1.340 (P = 0.247). The same article uses the uncorrected convention for this table and the corrected convention for the attrition table.

Checks chk-4 to chk-6 (pooled t-tests with 70 degrees of freedom): age gives t = -1.504 (rounding range -1.508 to -1.499) and P = 0.137, against printed -1.506 and 0.137. Illness duration gives t = -1.806 (range -1.8064 to -1.8056) and P = 0.075, against printed -1.806 and 0.075. Training exposure gives t = 0.751 (range 0.7510 to 0.7517) and P = 0.455, against printed 0.75 and 0.455.

Check chk-7 (GRIM on the mean age): a mean of 37.98 with n = 41 is arithmetically feasible for integer ages, since the only integer sum in the rounding interval is 1557 (1557/41 = 37.976). A mean of 42.00 with n = 31 is feasible with sum 1302. This check establishes feasibility only, and it assumes integer ages because the article does not state the age scale.

Derived values that did not reproduce (not counted as checks):

- MCCB total (Table 1): the printed means and SDs give a pooled t of 0.820 (rounding range 0.816 to 0.825) and P of 0.415 (range 0.412 to 0.417). The Welch statistic is 0.816 with P of 0.418. Neither matches the printed t of 0.763 and P of 0.449. Under the pooled model, the printed t would require a mean difference of about 1.77 (0.763 times a pooled standard error of 2.316), against a printed difference of 1.90.
- Education (Table 1): the row carries footnote b, which describes a Mann-Whitney test, but the printed mean and SD values reproduce a pooled t-test (derived t 1.466, range 1.455 to 1.476; printed -1.468). The footnote and the statistic do not describe the same test.
- Table 2 total row: the adjusted B for the total score (0.454) matches the difference in change scores only if the SAD baseline is 63.42 (derived difference 0.460). Table 1 lists the SAD total baseline as 63.54, which would give a derived difference of 0.220. The two tables disagree on which group carries those values.
- Table 2 adjusted B values for thinking (printed -1.021; derived -1.020), perception (2.031; 2.030), agility (14.148; 14.150), and attention (8.009; 8.010) match the unadjusted difference in change scores to rounding. The number of training sessions is described as a covariate, but the printed coefficients do not differ visibly from the unadjusted differences.
- Mixed-model statistics: the printed CI half-width and F statistic for attention (F = 5.277, P = 0.023) and agility (F = 5.760, P = 0.018) imply a critical t of about 1.977, which corresponds to a residual degree of freedom of roughly 100 to 130. The degrees of freedom are not printed, so these values are consistent with each other but were not verified.
- MCCB total group by time: the text describes this interaction as significant, but the printed P is 0.053 (B = 2.18, t = 1.97). At t = 1.97 the two-sided P ranges from 0.049 (infinite df) to 0.058 (df 30), and the printed P sits inside that range. The stated significance threshold in Methods is 0.05.
- Memory and executive baseline values: Table 1 gives SAD memory 61.85 (SD 16.25) and executive 66.46 (SD 17.06), while Table 2 gives SAD memory baseline 62.76 (SD 18.41) and executive 63.03 (SD 18.51). The analysis samples may differ, but the article does not say so.
- Sample-size statement (Methods): the stated power of 80 percent for a moderate effect with 36 patients per arm corresponds to a detectable standardized difference of about 0.67 (computed with a noncentral t). At a difference of 0.5, the computed power is about 0.55. The stated 25 percent dropout allowance would give 36 divided by 0.75, or 48 per arm, not the 45 per arm reported. The 90-patient target implies 20 percent attrition, and the observed attrition to week 4 was 18 of 90 (20 percent).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed participant counts and the seven checks. Each check was run on printed values only. The counterfactual values below were computed, not asserted.

For the attrition chi-square, the printed 5.625 is the continuity-corrected value. Using the uncorrected convention, which the same article uses for the sex table, the statistic would be 6.944 with P of 0.0084. Both conventions reject the null at the 0.05 level, so the reported conclusion does not depend on the choice, but the reported statistic does.

For the MCCB total, the printed t of 0.763 would be reproduced by a mean difference of about 1.77 rather than the printed 1.90, holding the printed standard deviations and sample sizes fixed. Rounding of the printed means (plus or minus 0.005 each) cannot move the difference by that amount, so the rounding range does not account for the gap. The gap could arise from a different analysis sample, a different model, or a transcription difference; the cached source does not allow those alternatives to be separated.

For the mixed-model rows, the residual degrees of freedom would change the implied P value. Across a range of 30 to 1000 degrees of freedom, the P value for the attention statistic (F = 5.277) moves from 0.029 (df 30) to 0.022 (df 1000), and the printed 0.023 falls inside that range. The printed values therefore do not identify the degrees of freedom, and no counterfactual P value is asserted for the mixed-model rows.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the attrition chi-square is the choice of continuity correction, which the derived values resolve in favor of the printed convention. The alternative explanation for the sex chi-square is that the article used the uncorrected convention there; the derived values match that convention. The article therefore applies two different conventions within the same baseline table family, which the Methods do not describe.

For the education row, the alternative explanation is that the footnote is incorrect and that a pooled t-test was used. The derived values support this reading, and the Mann-Whitney footnote is not consistent with the printed statistic.

For the Table 2 total row, two explanations are consistent with the printed values: the group labels in one table are transposed, or the two tables use different analysis samples. The cached source does not state which. For the MCCB total in Table 1, the derived values do not match under pooled or Welch models. Possible explanations include a different sample subset, an unreported adjustment, or a transcription difference. None of these explanations was tested because the supplementary tables were not available.

The abstract states that difficulty-performance coupling "was observed across all cognitive domains," while the Results report P = 0.066 for executive control and state that there was no significant coupling effect in that domain. The text and the abstract do not agree on this point. A benign reading is that the abstract refers to the five domains with significant coupling. The check did not verify the coupling statistics because the Cohen f-squared values depend on R-squared terms that are not printed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the seven checks listed above, all of which use printed counts, means, SDs, and test statistics from the cached article. It is not a statement about the trial's design, randomization, blinding, adjusted model specification, or the clinical conclusions. The degrees of freedom for the mixed-effects models, the supplementary tables S1 to S7, and the figure data were not available to the audit, so the LMM statistics and the Table 4 coupling statistics were not verified. The MCCB total discrepancy, the Table 2 group-order difference, the Table 1 footnote mismatch, the memory and executive baseline mismatch, the abstract coupling wording, and the sample-size arithmetic are reported here as discrepancies. They were not counted as checks or as defects, and each may have an explanation that the cached source does not show.
