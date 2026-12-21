# Audit Report: Association of Sleep Duration, Symptoms, and Disorders with Mortality in Adults with Chronic Kidney Disease.

- Work ID: `nutr-pmc5648366`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ekir.2017.05.002`
- PMCID: `PMC5648366`
- Journal: Kidney international reports

## Target Work & Canonical Source Anchors

- `pmc_pmc5648366` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5648366&retmode=xml` (SHA-256: `7229b7174012686e51080df9b0590b2f43695a45a31dbbacc711e40bb98b9ef7`)

The target study is a cohort analysis of adults with chronic kidney disease drawn from the 2005 to 2008 National Health and Nutrition Examination Survey (NHANES), linked to the NCHS mortality file through December 31, 2011. The analytic sample is 1,452 adults. The paper reports a median follow-up of 4.4 years, 234 deaths, and 75 cardiovascular deaths. Sleep duration is classified as under 7 hours, 7 to 8 hours, or over 8 hours, and sleep symptoms and disorders are self-reported. The cached record contains two tables and two figures. The figure images were not read. The precheck found no supplementary files in the cached record.

## Audited Claims & Verbatim Quotes

The six counted checks are the hazard ratios and 95 percent intervals printed in the results. The all-cause claim for sleep under 7 hours is quoted from the results:

> "(HR, 1.50 [95% CI, 1.08-2.10])"

The paired statements for restless legs syndrome and nonrestorative sleep are quoted from the same results section:

> "(HR, 1.63 [95% CI, 1.13-2.35], and HR, 1.69 [95% CI, 1.04-2.75] respectively)"

The abstract prints the restless legs interval as "1.04-275". That is a single-character discrepancy with the body text, recorded below and not counted.

## Deterministic Forensic Verification

Values in this section are printed unless marked as derived. Derived values were computed from printed values. No value was read off a figure image.

Rows run and sealed. Hazard-ratio midpoint rows run: six. Hazard-ratio rows sealed: six, and all six passed. Count-sum rows run: eight (one Table 1 sleep-duration row, six Table 2 symptom pairs, and one participant-flow row). Of these, seven reconcile and one does not. Percentage-pair rows run: six, of which five sum to 100.0 and one does not. Text-to-table comparisons run: about fifteen, of which fourteen agree.

Sealed hazard-ratio checks. Each printed ratio was tested for log-scale midpoint consistency with its printed interval, at the printed two-decimal precision. The derived geometric means of the interval bounds are: 1.506 for all-cause sleep under 7 hours (1.08 to 2.10, printed 1.50); 1.361 for all-cause sleep over 8 hours (0.89 to 2.08, printed 1.36); 1.558 for cardiovascular sleep under 7 hours (0.72 to 3.37, printed 1.56); 1.552 for cardiovascular sleep over 8 hours (0.66 to 3.65, printed 1.56); 1.630 for nonrestorative sleep (1.13 to 2.35, printed 1.63); and 1.691 for restless legs syndrome (1.04 to 2.75, printed 1.69). In every row the rounding windows of the printed ratio and the derived midpoint overlap. The cardiovascular sleep-over-8-hours row is the closest case: its derived midpoint of 1.552 is 0.008 below the printed 1.56, and the overlap holds only because of the rounding windows.

Containment. All six printed ratios lie inside their printed intervals. Containment alone is not a substantive check, so it was not counted separately.

Table 2 daytime sleepiness. The unweighted counts for yes and no are 242 and 1220, a sum of 1462. The printed analytic N is 1452. Missing data can only lower a subgroup count, so it cannot account for a sum above N. The printed weighted percentage for this pair is 19.4 and 80.6, which sums to 100.0. The weighted percentage does not identify which count is wrong. If the yes count were 232, or the no count were 1210, the pair would sum to 1452. Neither alternative can be confirmed from the printed values. This row was not counted because the printed percentages are weighted and do not reproduce from the counts.

Table 2 difficulty staying asleep. The weighted percentages for yes and no are 21.5 and 79.5, which sum to 101.0 (derived). A yes and no pair should sum to 100.0 within rounding. The other five symptom pairs sum to 100.0. If the no value were 78.5, the pair would sum to 100.0. That reading cannot be confirmed from the printed values, so the row is recorded and not counted.

Table 1 count reconciliation. The sleep-duration counts 543, 752, and 157 sum to 1452, which matches the overall N. The printed percentages are survey-weighted and do not reproduce from these counts, so this reconciliation was not counted. A recombination of the printed weighted shares (35.4, 54.7, and 9.9 percent) with the printed group female percentages gives 58.6 (derived), which matches the printed overall female percentage. That is a survey-weighted recombination and was not counted.

Participant flow. The printed exclusions (7, 64, 31, 69, 35, 12, and 150) sum to 368 (derived). The printed 1,820 CKD participants minus 368 gives 1,452 (derived), which matches the analytic N. The pregnancy and eGFR under 15 exclusions are not printed, so the earlier steps (11,791 examined, 1,395 without creatinine or albuminuria data, giving 10,396 derived) cannot be reconciled further.

Text-to-table comparisons. About fifteen percentages and means quoted in the Table 1 results paragraph agree with the table, including the comparisons for diabetes, congestive heart failure, albuminuria, and health insurance. One does not. The exclusion paragraph gives the included-sample mean age as 60.5 years, and Table 1 gives the overall mean as 60.4 years. This difference is recorded and not counted.

Abstract. The abstract prints the restless legs interval upper bound as 275, where the body text prints 2.75. The body value passes its check. The abstract entry is recorded here and not counted.

Table 1 flags. The P < 0.05 flags in Table 1 do not name the pairwise comparisons, the test, or any adjustment for multiple comparisons. They were not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the comparisons tested: sleep duration and symptoms as exposures, the Cox hazard ratio with its interval, and the mortality outcomes. It does not show estimated values.

Sensitivity of the sealed checks. The rounding windows used by the checks are plus or minus 0.005 on the printed ratio and on each printed bound. Across that window the derived midpoint values listed above stay within the window of the printed ratio in every row. The closest row is the cardiovascular sleep-over-8-hours check, where the printed ratio exceeds the derived midpoint by 0.008. A ratio of 1.55 would sit at the midpoint and remain inside the rounding window of the printed value. The interval width is wide (the log-scale width is about 1.7 for that row), so the midpoint test has little resolution and passes easily.

Counterfactual values for the unreconciled rows. For the daytime sleepiness pair to sum to 1452, one count must be 10 lower: either the yes count would be 232 or the no count would be 1210. For the staying-asleep percentages to sum to 100.0, the no value would be 78.5 rather than 79.5, or the yes value would be 20.5 rather than 21.5. These are the values the printed sums imply. They do not establish which number is printed in error.

## Falsification Checks & Alternative Explanations

Alternative denominators for Table 2. The analytic N is 1,452. A subgroup count can only fall below N through missing responses. The daytime sleepiness sum of 1462 is above N, so the missing-data explanation does not apply. A different denominator (for example, a weighted total) would not produce integer counts of this kind. The remaining explanation is a printed count error or a different sample for that item, and the paper does not disclose a different sample.

Alternative interval method. The midpoint test assumes a log-scale symmetric interval. The paper does not disclose an asymmetric method, and the methods section describes Cox proportional hazards models. The check passes under that assumption, so the assumption did not need to be relaxed.

Alternative reading of the abstract. The abstract value 275 could be a typographical omission of the decimal point. The body text prints 2.75, and that value passes its check. The abstract entry is not evidence against the body value.

Alternative explanation for the included-sample age. The 60.5 and 60.4 values may come from different rounding of the same mean, or from different analytic samples. The paper does not state which applies.

Alternative explanation for the staying-asleep percentages. The 101.0 sum may come from a rounding or transcription error in one of the two cells. Both readings are consistent with the printed values, so neither was counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the six counted hazard-ratio checks. Each check tests whether the printed ratio is consistent with its printed interval on the log scale. It does not test the model, the covariate set, the handling of missing data, the proportional-hazards assumption, or the causal reading of the associations.

The hazard-ratio midpoint test has limited resolution for wide intervals. The derived midpoints pass easily under these intervals, so the sealed checks confirm internal arithmetic consistency and not a claim about the underlying data.

Parts of the record were not examined. The figure images were not read, so the event rates and adjusted hazard ratios in Figures 1 and 2 for other categories were not checked. No raw NHANES data were available, so no value could be regenerated from microdata. The weighted percentages in Tables 1 and 2 cannot be reproduced from the unweighted counts, so the count and percentage rows are recorded here and not counted.

The discrepancies recorded above (the daytime sleepiness count sum, the staying-asleep percentage sum, the abstract interval, and the included-sample mean age) are not counted. A reviewer may judge them differently. The daytime sleepiness count is the discrepancy most likely to be read as a finding, because a subgroup count above the analytic N cannot be explained by missing data.

The verdict makes no statement about the study's conclusions, its exposure measurement, or the adequacy of its design. It describes only what the printed numbers reproduce.
