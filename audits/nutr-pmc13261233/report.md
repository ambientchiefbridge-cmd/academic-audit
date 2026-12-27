# Audit Report: Association between semaglutide 2.4 mg and risk of cardiovascular events in people with overweight or obesity without atherosclerotic cardiovascular disease in the real-world: The SCORE - primary prevention study.

- Work ID: `nutr-pmc13261233`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ajpc.2026.101521`
- PMCID: `PMC13261233`
- Journal: American journal of preventive cardiology

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML of the article (`pmc_pmc13261233`, SHA-256 recorded in `source_snapshot.json`). The study is a retrospective cohort using Komodo Research Data claims from 1 January 2016 to 31 December 2024. Adults aged 45 years or older with overweight or obesity, at least three ASCVD risk factors and no diabetes were classified by semaglutide 2.4 mg initiation. Before matching the cohorts contained 48,185 initiators and 1,819,969 non-users. After 1:2 propensity-score matching they contained 48,184 initiators and 96,368 non-users, as printed in the Results and in the Table 1 and Table 2 headers.

Three ClinicalTrials.gov records are cited in the article (NCT03574597, NCT06874751 and NCT07141914). They were retrieved as source anchors, but their registered outcomes were not compared with the published outcomes in this audit. No registry-diff check was run.

The article's tables (Table 1 patient characteristics, Table 2 outcomes) are the primary numeric sources. The supplementary files (Tables S1 to S8 and Figures S1 to S5) were not retrieved, and the patient-level data are privately held by the data vendor and are not publicly deposited.

## Audited Claims & Verbatim Quotes

The Results state that "A total of 48,184 individuals on semaglutide 2.4 mg were matched to 96,368 individuals not on semaglutide 2.4 mg". Table 2 prints the primary hazard ratios as follows: rMACE-3 0.59 (0.48, 0.72), p < 0.001; rMACE-5 0.65 (0.54, 0.77), p < 0.001; MACE-3 0.73 (0.57, 0.92), p < 0.01; and MACE-5 0.75 (0.62, 0.91), p < 0.01. These four values are the same in the abstract. The Results give event counts that match Table 2: rMACE-3 114 and 377, rMACE-5 168 and 505, MACE-3 97 and 261, MACE-5 151 and 391.

The Results text gives the rMACE-3 confidence interval as "HR: 0.59 [0.48, 0.73]" and the 3-point heart failure interval as "HR: 0.44 [0.31, 0.62]". Table 2 prints (0.48, 0.72) and (0.31, 0.61) for the same two rows. The Discussion repeats the table values for rMACE-3 ("0.59 (0.48, 0.72)").

Table 1 prints, after matching, a female share of 68.7% to 69.2% by column, and the Results state "68.9% were female". The Results also state "most had commercial insurance (84.7%)" and "dyslipidemia (71.8%)" among the baseline comorbidities.

## Deterministic Forensic Verification

Rows run and sealed. Table 1 was run for both periods: 89 count-and-percentage rows per period, giving 178 printed percentages before matching and 178 after matching. All 356 percentages were recomputed as count divided by the printed column N and rounded half-up to one decimal; all 356 reproduce exactly. Table 2 was run for all 19 outcome rows: 38 event percentages (count divided by N = 48,184 or 96,368, rounded to two decimals), all reproducing. These were sealed as three contingency checks (before matching, after matching, and Table 2 events).

Hazard ratios. All 19 Table 2 hazard ratios were checked against their printed confidence intervals and p values on the log scale. Ten rows (rMACE-5, rMACE-3, MACE-3, MACE-5, 3-point HF, 2-point HF, incident T2D, MORAE, MAKE and all-cause hospitalization) were sealed as log-ratio midpoint and p-value checks; all ten pass. The remaining nine rows were recomputed by hand, because each check type is limited to ten passing sealed rows. Their Wald p values over the rounding bounds of the HR and CI limits are: MI 0.293 to 0.344 (printed 0.325); stroke 0.537 to 0.591 (printed 0.573); HF hospitalization 0.0044 to 0.0085 (printed under 0.01); coronary revascularization 0.689 to 0.742 (printed 0.698); all-cause mortality 1.9e-11 to 3.9e-9 (printed under 0.001); CV-related mortality 7.3e-6 to 6.8e-5 (printed under 0.001); urgent HF visit 0.446 to 0.475 (printed 0.459); ESKD 0.255 to 0.295 (printed 0.273); AKI 0.0032 to 0.0073 (printed under 0.01). Every printed value lies inside its range or is consistent with its inequality.

Text against table. Two matched comparisons of the upper confidence limit were sealed. The Results rMACE-3 limit (0.73) and Table 2 limit (0.72) differ by 0.01. The kernel tolerance for a matched difference is the sum of the two half-units of the printed decimal (0.005 + 0.005 = 0.01), so this gap is at the tolerance boundary and passes. The same holds for the 3-point HF limit (0.62 in the text, 0.61 in Table 2). Both values are printed for one confidence limit and cannot both be roundings of one unrounded number, so the pair is recorded as a text-table inconsistency inside tolerance, not as a finding.

Derived values. For the comparison of the matched cohort, Table 1 column counts give the pooled share of female patients as 99,533 of 144,552 (68.9%) and of dyslipidemia as 103,689 of 144,552 (71.7%). Using the printed column means for age, the pooled post-matching mean is 55.13 (rounding bounds 55.08 to 55.18), which includes the printed 55.2. The pooled SD of 6.6 is derived from the printed column SDs and means.

Partition checks. The sex, age, race and ethnicity, region, index year, number of risk factors and BMI-category rows each sum to the printed column N in both periods (for example 48,185 and 1,819,969 before matching; 48,184 and 96,368 after matching). The insurance rows do not sum to N (48,703 and 1,865,637 before matching) because footnote 2 states that primary and secondary plans are both included, so they are not a partition and were not counted as a conservation check.

Sealed checks: 15 in total (3 contingency, 10 log-ratio midpoint and p-value, 2 matched). All 15 reproduce. No check failed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that could change a sealed result is a transcription or rounding difference in a printed value. For the percentages, a single misprinted count would have produced a percentage that does not reproduce at one decimal; none did. For the hazard ratios, the p value implied by each printed interval was compared with the printed p over the rounding bounds of the three printed numbers. A printed p would have failed only if it lay outside that range; none did.

Rounding sensitivity. For the two text-table limits, the gap of 0.01 sits exactly at the tolerance. A printed gap above 0.01 would fail the kernel and be sealed as a mismatch. The paper does not state which value is intended, so the pair was not sealed.

Derived values that would move the verdict if they were printed differently are the pooled dyslipidemia share (71.7%, derived) and the pooled age mean (55.13, derived). Neither is a printed quantity, so neither was sealed. The Results dyslipidemia share of 71.8% matches the non-use column alone (69,150 of 96,368 = 71.8%) and not the pooled share.

Incidence rates. Implied person-time (events divided by the printed rate per 1000 person-years) is about 37,300 to 37,500 for the semaglutide cohort and about 72,800 to 73,400 for the non-use cohort for most outcomes. It is lower for incident T2D (about 36,870), MORAE (about 36,080) and all-cause hospitalization (about 36,650). These totals are consistent with follow-up ending at each outcome's first event, which the paper does not state. No kernel check tests rates, so this was not sealed.

## Falsification Checks & Alternative Explanations

Alternative explanation for the text-table differences: the Results text and Table 2 may have been typed from different output versions. The printed material cannot distinguish this from rounding. Both differences equal the kernel tolerance, so they are recorded as inside tolerance rather than as findings.

Alternative explanation for the dyslipidemia figure: the 71.8% could be the non-use share, a pooled share computed on a different denominator, or a typographical difference. The paper does not state the population for that sentence, so the comparison is inconclusive and was not sealed.

Alternative explanation for the insurance sums: multiple plans per patient. Footnote 2 states that primary and available secondary plans are included, which explains sums above N; the percentages reproduce on N.

E-values. The point-estimate E-value for rMACE-3 (HR 0.59) is 2.78, matching the printed 2.8. For rMACE-5 (HR 0.65) it is 2.45, while the printed value is 2.5. The printed 2.5 is reproduced for any HR between 0.645 and about 0.6495, so it sits within rounding of the printed HR. No kernel check applies to E-values.

Negative controls, as-treated analyses and subgroup analyses (Tables S7 and S8, Figure S5) depend on supplementary files that were not retrieved. They were not tested.

## Limitations & Scope of Verdict

The verdict covers the numbers printed in the article's Table 1, Table 2, abstract and Results text, as recorded in the canonical JATS XML. Patient-level records are privately held and were not re-analysed, so the Cox models, propensity scores and cumulative-incidence curves were not re-estimated. The supplementary files were not retrieved. The three ClinicalTrials.gov records were not compared with the published outcomes.

The verdict does not assess whether the matching or the outcome definitions are appropriate, and it does not assess the causal interpretation in the Discussion. Comparisons with the SCORE and SCORE-Clinical ASCVD studies in the Discussion (hazard ratios 0.43 and 0.55) were not checked, because those source articles were not part of this audit.

Of 19 Table 2 hazard ratios, 10 were sealed and 9 were recomputed by hand. Of the 19 event rows, all were sealed. The pooled dyslipidemia share and pooled age mean are derived values and were not sealed.
