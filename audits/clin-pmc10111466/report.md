# Audit Report: Cardiovascular Benefits of Icosapent Ethyl in Patients With and Without Atrial Fibrillation in REDUCE-IT.

- Work ID: `clin-pmc10111466`
- Track: `clinical-trials`
- DOI: `10.1161/jaha.121.026756`
- PMCID: `PMC10111466`
- Journal: Journal of the American Heart Association

## Target Work & Canonical Source Anchors

- `pmc_pmc10111466` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10111466&retmode=xml` (SHA-256: `c8561989031c82b0a1a3878dace8a739c0b8cd5bdf9694195a7656b15c149763`)
- `ctgov_nct01492361` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01492361` (SHA-256: `4296843cf9cd65f17a713d65bb5dea3cce42c1661ee852d52e60bc116dc737da`)

The target is a post hoc subgroup report from REDUCE-IT, a randomized trial of icosapent ethyl (IPE) versus mineral oil placebo in statin-treated patients. The paper analyzes the 8179 randomized patients by baseline atrial fibrillation or flutter (AF) before randomization, and by time-varying AF hospitalization during the study. The printed subgroup sizes are 751 patients with prior AF and 7428 without, which sum to 8179. The printed in-study AF hospitalization count is 211 (2.6%). The paper states that the subgroup analyses were post hoc, that the trial was not powered for them, and that no multiplicity adjustment was applied. The primary source is the JATS full text of PMC10111466. The ClinicalTrials.gov record NCT01492361 is the registration the paper names. It was retrieved and hashed but was not used in any check in this bundle.

## Audited Claims & Verbatim Quotes

Four sets of printed values were audited. The first is the AF hospitalization count and percentage among patients with prior AF, which the paper prints as 46 of 368 (12.5%) in the IPE arm and 24 of 383 (6.3%) in the placebo arm. The second is the same measure among patients without prior AF, printed as 81 of 3721 (2.2%) and 60 of 3707 (1.6%). The third is the overall in-study AF hospitalization count, printed in the Discussion as 127 patients on IPE and 84 on placebo, together with the printed overall percentages of 3.1% and 2.1%. The fourth is the overall hazard ratio of 1.50 with a 95% confidence interval of 1.14 to 1.98 and a P value of 0.004.

All counts, denominators, percentages and hazard ratio values in this bundle are printed values from the paper, except where marked as derived. The arm totals 4089 and 4090 are derived as sums of the printed prior-AF and non-prior-AF denominators, and the derived totals sum to the printed 8179. The Figure 1 to Figure 3 forest plots were not read as image data, so no value in this bundle was taken from a figure.

## Deterministic Forensic Verification

Four checks were run. Three checks of type `contingency` verify that the printed counts, totals and percentages agree at the printed precision. A fourth check of type `table_ratio_and_subgroup` verifies the log-scale midpoint of the printed hazard ratio interval against the printed ratio, and the printed P value against the interval.

The prior-AF check (`chk_prior_af_hosp_contingency`) uses a 2 by 2 table with 46 events and 322 non-events in the IPE arm, and 24 events and 359 non-events in the placebo arm. The row totals 368 and 383 sum to the printed prior-AF total of 751. Derived values: 46 of 368 is 12.5% and 24 of 383 is 6.27%, which rounds to the printed 6.3%.

The non-prior-AF check (`chk_no_prior_af_hosp_contingency`) uses 81 events and 3640 non-events in the IPE arm, and 60 events and 3647 non-events in the placebo arm. The row totals 3721 and 3707 sum to the printed non-prior-AF total of 7428. Derived values: 81 of 3721 is 2.18% and 60 of 3707 is 1.62%, which round to the printed 2.2% and 1.6%.

The overall check (`chk_overall_af_hosp_contingency`) uses 127 events and 3962 non-events in the IPE arm, and 84 events and 4006 non-events in the placebo arm, with derived row totals 4089 and 4090. The table totals sum to 8179. Derived values: 127 of 4089 is 3.11% and 84 of 4090 is 2.05%, which round to the printed 3.1% and 2.1%. The printed pair 127 and 84 also equals the sums of the subgroup counts, 46 plus 81 and 24 plus 60.

The hazard ratio check (`chk_overall_hr_ci_midpoint`) uses the printed ratio 1.50 and interval 1.14 to 1.98. Derived values: the log-scale midpoint is 1.502, which rounds to 1.50. The implied standard error on the log scale is 0.1408, and the implied two-sided P value is 0.00399, which rounds to the printed 0.004. The Cox model itself was not re-fit, so these values depend only on the printed interval.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path from printed subgroup counts to a two by two table, and then to a comparison with the printed percentages, hazard ratio midpoint and P value.

Rounding bounds were computed for each printed percentage. For the prior-AF percentages, the printed 12.5% with denominator 368 admits only the count 46, and the printed 6.3% with denominator 383 admits only 24. For the non-prior-AF percentages, the printed 2.2% with denominator 3721 admits the counts 81, 82 and 83, and the printed 1.6% with denominator 3707 admits the counts 58, 59, 60 and 61. For the overall percentages, the printed 3.1% with derived denominator 4089 admits the counts 125 through 128, and the printed 2.1% with derived denominator 4090 admits the counts 84 through 87. The printed counts 81, 60, 127 and 84 are therefore consistent with their printed percentages but are not uniquely determined by them.

The Discussion states a 1.0 percentage point absolute difference in AF hospitalization for the overall population. That value is the difference of the printed rounded percentages, 3.1 minus 2.1. The difference computed from the printed counts and derived denominators is 1.05 percentage points. The counts-based value is outside the printed rounding of 1.0 and falls within rounding of 1.1, so the printed 1.0 appears to come from the rounded percentages. This is reported as a discrepancy and is not counted as a defect.

## Falsification Checks & Alternative Explanations

The main alternative explanation for a percentage mismatch is a different denominator. The printed subgroup denominators 368, 383, 3721 and 3707 sum to the printed population sizes 751, 7428 and 8179, and the text states that data from patients who developed AF were not censored. No denominator mismatch was found in the printed population.

A second alternative is that the P values come from a different test than an unadjusted two by two comparison. The methods state that time-to-event comparisons used stratified log-rank tests and stratified Cox models, and that the time-varying AF hospitalization analysis used a frailty model. The printed P values for the AF hospitalization proportions (0.007 and 0.09) are therefore not re-tested here, because the paper does not name the test used for those proportions. The overall hazard ratio P value was checked only against the printed interval, which is consistent.

Two wording differences were noted but are not counted. The Results describe the 1.50 hazard ratio as a Kaplan-Meier result, while the methods say hazard ratios came from stratified Cox models. The hazard ratio is consistent with the interval, so the label does not change any check. The Discussion 1.0 percentage point difference is discussed above.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers four arithmetic checks: the three AF hospitalization count sets and the overall hazard ratio interval. Each check reproduced the printed values at the printed precision. The verdict does not assess whether the subgroup analyses are valid, the choice of subgroups, the post hoc design, or the statistical power, and it does not endorse the paper's risk-benefit interpretation.

Individual patient records were not in the cache, so no check depends on record-level data. The Cox models and the frailty model were not re-fit, and the serious bleeding percentages and the interaction P values could not be recomputed because the subgroup bleeding counts are not printed in the text. The forest plots in Figures 1 to 3 and the supplementary Figures S1 to S8 were not read as image data. The registration record NCT01492361 was retrieved but was not compared against the paper in this run. The one-point discussion difference is reported for transparency, and the audit does not treat it as an error in the study data.
