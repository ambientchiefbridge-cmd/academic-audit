# Audit Report: Impact of an opioid use disorder medication implementation intervention on hospitalization and emergency department utilization in the Veterans Health Administration.

- Work ID: `appl-pmc11938673`
- Track: `applied-econ`
- DOI: `10.1186/s12888-025-06722-6`
- PMCID: `PMC11938673`
- Journal: BMC psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc11938673` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11938673&retmode=xml` (SHA-256: `2ef0e370bebddab90b98bcac01bbfb459af40180a0e9f5904ed1841ca1d5541c`)

The target is a 2025 controlled interrupted time series evaluation of the Stepped Care for Opioid Use Disorder Train the Trainer (SCOUTT) initiative in the Veterans Health Administration. The Methods report 35 intervention clinics and 35 matched comparison clinics. The analysis covers a pre-implementation year (9/1/2017 to 8/31/2018) and a post-implementation year (9/1/2018 to 8/31/2019). Table 1 reports 7,488 intervention patients and 7,558 comparison patients with opioid use disorder. The source is the JATS full text only; no trial registry entry is attached to this bundle. The paper's main conclusion is that SCOUTT did not substantially change hospitalization or emergency department use relative to comparison clinics.

## Audited Claims & Verbatim Quotes

Claim 1 (Table 1, sex): "Sex Male Female 6943 615 91.9 8.1 6858 630 91.6 8.4". The comparison counts sum to 7,558 and the intervention counts sum to 7,488.

Claim 2 (Table 1, race and ethnicity): "1463 405 5196 244 250 19.4 5.4 68.8 3.2 3.3 1476 417 5162 239 194". The five categories sum to 7,558 for comparison and 7,488 for intervention.

Claim 3 (Table 1, marital status, Charlson comorbidity index, and clinic type): "Married Not married b Unknown 2282 5256 20 30.2 69.5 0.3 2432 5025 31 32.5 67.1 0.4", "3548 1731 2279 46.9 22.9 30.2 3789 1550 2149 50.6 20.7 28.7", and "Clinic type Primary care Mental health Pain 3613 2638 1307 47.8 34.9 17.3 4172 2293 1023 55.7 30.6 13.7".

Claim 4 (Results, hospitalization between-group trend): "(aOR 0.98, 95% CI: 0.96-1.00, p = 0.068)". This is a printed adjusted odds ratio with its interval and p value. It was not sealed as a check (see the verification section).

Claim 5 (Methods, population): "The sample included patients who were ≥ 18 years old, had ≥ 1 visit in an intervention or comparison clinic in the post-implementation period". This sentence is the methods quote for the five Table 1 checks.

## Deterministic Forensic Verification

Scope of the run. I ran the total-column conservation check on the five categorical variables in Table 1 (sex, race and ethnicity, marital status, Charlson comorbidity index, and clinic type). Each variable's comparison-column counts were checked against the printed comparison total of 7,558, and each variable's intervention-column counts against the printed intervention total of 7,488. Both columns of all five variables reconcile exactly: every category sum equals the printed total. Every printed percentage in these blocks was derived from its count and denominator. All 32 percentage cells reproduce within the printed rounding bound of plus or minus 0.5 point. The largest gap between a derived and a printed percentage is 0.05 point.

Sealed. Five checks are sealed as substantive checks, one per variable, using the comparison column. Their printed inputs are the counts (printed) and the denominator (printed). The derived inputs are the sums and the recomputed percentages. Five substantive checks clear the two-check minimum for a REPRODUCED_CLEAN verdict. The intervention-column counts for the same five variables were also recomputed by hand, and they match; they are not entered as separate checks.

Sibling variables. Because every variable in the table reconciles, no sibling split failed.

Single rows. The Received MOUD rows (318 of 7,558, printed 4.2%; 472 of 7,488, printed 6.3%; 461 of 7,558, printed 6.1%; 1,016 of 7,488, printed 13.6%) are single rows and do not partition the patient total. Their printed percentages reproduce from the printed denominators, so no conservation check applies.

Results rows (not sealed). The Results section prints 14 adjusted odds ratios with two-decimal 95% intervals and p values, covering the hospitalization and ED models. Four of these are the between-group comparisons: hospitalization level change (aOR 0.93, 95% CI 0.82-1.05, p = 0.235), hospitalization trend change (aOR 0.98, 95% CI 0.96-1.00, p = 0.068), ED level change (aOR 0.98, 95% CI 0.90-1.07, p = 0.643), and ED trend change (aOR 0.99, 95% CI 0.98-1.00, p = 0.172). A log-scale approximation from the printed intervals gives implied p values ranging from about 0.0001 to 0.25 across the 14 rows. For example, the printed p = 0.148 for the comparison-group hospitalization trend (aOR 0.99, 95% CI 0.98-1.00) compares with an approximate implied value of about 0.05. Two-decimal endpoints are too coarse for this approximation to confirm or contradict the printed p values, and no kernel check was sealed for these rows. The Table 2 percentages and confidence intervals were not checked; interval containment alone is not substantive.

Standardized mean differences. The table prints standardized mean differences without a stated formula. For the sex row, a pooled-SD calculation on the printed proportions gives a magnitude of about 1.0 on a percentage scale, which matches the printed -1.0. This was not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram traces the five sealed checks: each variable's printed counts are summed against the printed total, and the printed percentages are recomputed from the same counts. The diagram separates printed values from derived values.

Rounding sensitivity. For an integer printed percentage, the rounding bound is plus or minus 0.5 point. A percentage would be flagged only if the derived and printed values differed by more than 1.0 point. The largest gap in this table is 0.05 point, so no percentage approaches that threshold. The counts are integers and the sums match exactly, so no count sensitivity applies.

Counterfactual for the Results rows. The approximation above does not determine what the printed p values would be under the exact unrounded intervals. A value that would reproduce a printed p value cannot be stated from the two-decimal endpoints without the model's unrounded estimates, which the paper does not print. The printed p values are therefore reported as printed and were not tested.

## Falsification Checks & Alternative Explanations

The methods quote is "The sample included patients who were ≥ 18 years old, had ≥ 1 visit in an intervention or comparison clinic in the post-implementation period". The sample definition matches the Table 1 columns, and the column totals (7,558 and 7,488) are the population that the methods describe.

The alternative I checked is a different denominator. A sensitivity analysis in the appendix restricts the sample to patients with visits in both periods, but Table 1 does not describe that restriction, and its totals equal the full comparison and intervention columns. Under the full-sample reading, every row reconciles exactly. No alternative explanation is needed for the sealed checks.

For the Results rows, the alternative explanation would be the rounding of the printed intervals and estimates, which the paper does not expand beyond two decimals. That explanation is consistent with the printed values but cannot be tested from the printed text, so those rows are left unsealed.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to the patient-characteristics counts in Table 1. It does not assess the difference-in-differences or interrupted time series models, the adjusted odds ratios that carry the paper's conclusion, or the sensitivity and secondary analyses in the appendices. Those are not validated by this bundle.

The supplementary appendices (A to C) were listed by the precheck but were not analysed. Figure images 1 and 2 were not read, and no figure value appears in this report. Table 2 percentages, confidence intervals, and mean counts were not recomputed, because the means need standard deviations that the table does not print.

Every count and percentage in this report is either printed in Table 1 or derived from those printed counts, as labelled above. The adjusted odds ratios, p values, and confidence intervals are printed values that were not recomputed.
