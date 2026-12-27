# Audit Report: Association between clinician team structure and continuous pulse oximetry overuse among infants hospitalized with bronchiolitis: An Eliminating Monitor Overuse Trial substudy.

- Work ID: `nutr-pmc13458530`
- Track: `nutrition-epi`
- DOI: `10.1002/jhm.70420`
- PMCID: `PMC13458530`
- Journal: Journal of hospital medicine

## Target Work & Canonical Source Anchors

The paper is a secondary analysis of the Eliminating Monitor Overuse (EMO) SpO2 trial, a cluster-randomized trial in 36 hospitals (NCT05132322). It asks whether the type of frontline clinician (residents, attendings or advanced practice providers) is associated with continuous pulse oximetry overuse in infants aged 8 weeks to 23 months with bronchiolitis not on supplemental oxygen. The analysed observations were 4,167 in total, 4,134 with a recorded frontline clinician, and 4,051 in the adjusted model after 83 observations with missing covariates were excluded.

Two canonical sources were used, both pinned by the SHA-256 digests in `source_snapshot.json`: the PMC JATS full-text XML (`pmc_pmc13458530`) and the ClinicalTrials.gov record (`ctgov_nct05132322`). The XML contains Table 1 (patient observations by frontline clinician) and Table 2 (overuse by clinician type, unadjusted and adjusted). The supplementary Appendix Tables 1 and 2 were not present in the cached source and were not retrieved. The paper contains no figures used in this audit.

## Audited Claims & Verbatim Quotes

The Results state: "Clinician team structure was recorded for 4134 observations (99.2%). Of these, 2550 (61%) involved frontline care provided by residents, 1145 (27%) by attendings, 427 (10%) by APPs". The Abstract gives the same three shares with the base "Among 4167 inpatient observations".

Table 1 prints the row "8 weeks-5 months and preterm | 53 (2.0) | 27 (2.4) | 9 (2.1) | 89 (2.2)" and the row "8 weeks-5 months and not preterm | 653 (25.6) | 330 (28.9) | 109 (25.5) | 1097 (26.5)". The column headers print "Intern/resident (n = 2550)", "Attending physician (n = 1145)", "Advanced practice provider (n = 427)" and "Total (N = 4134)".

The primary result is stated as: "the odds of overuse were 47% higher among patients with frontline care delivered by attendings compared with residents (adjusted odds ratio: 1.47 [95% confidence interval [CI]: 1.12-1.93], p = .01)". The unadjusted estimate is "OR = 1.31 [95% confidence interval [CI]: 1.03-1.67], p = .03", and the adjusted estimate for advanced practice providers is "aOR: 0.91, 95% CI: 0.61-1.35, p = .65".

## Deterministic Forensic Verification

Table 1 has 33 count rows across eleven blocks. Each row was run for the three clinician columns (n = 2550, 1145, 427) and for the total column (N = 4134), giving 132 printed percentages. Every printed percentage was recomputed as its count divided by the column n and rounded half-up to the printed decimal. Four checks were sealed in `proof.json`:

1. `chk-t1-pass-rows` (REPRODUCED_CLEAN): 31 rows, 124 percentage cells. All reproduce to the printed decimal.
2. `chk-t1-age-8w-preterm` (CONTINGENCY_MARGIN_IMPOSSIBILITY): the resident cell prints 53 (2.0%), and 53 of 2,550 is 2.078%, which rounds to 2.1%. The attending and APP cells in that row, and the total cell, reproduce.
3. `chk-t1-age-8w-notpreterm` (CONTINGENCY_MARGIN_IMPOSSIBILITY): the attending cell prints 330 (28.9%), and 330 of 1,145 is 28.821%, which rounds to 28.8%. The other three cells of the row reproduce.
4. `chk-text-shares-base` (CONTINGENCY_MARGIN_IMPOSSIBILITY): the Results sentence gives 61%, 27% and 10% "of these" 4,134 observations. On that base the shares are 61.68%, 27.70% and 10.33%, so the first two do not round to the printed values.

Rows run: 33 of 33 count rows, 132 of 132 Table 1 percentages, plus the three shares in the Results sentence. Rows sealed: all 33 (31 in one passing check, 2 in failing checks). Table 2 printed percentages were not sealed: footnotes b and c state that they are mixed-effects model estimates with random intercepts, not raw proportions, and no kernel mode reproduces a model-based marginal estimate from printed counts. The arithmetic of the count sums was also checked. The three group totals of Table 2 (2,490 + 1,124 + 425 + 9 + 3) add to 4,051, and the group exclusions (60, 21 and 2) add to the 83 observations stated in the text. These sums reconcile exactly; count-only sums are recorded but not counted as checks.

Near-threshold rows: 48 of the 132 printed percentages lie within 0.02 percentage points of a rounding boundary. All of them reproduce. The closest are the attending 12-24 hour cell (225 of 1,145 = 19.651%, printed 19.7%), the total never-on-oxygen cell (862 of 4,134 = 20.851%, printed 20.9%) and the resident neurological impairment cell (37 of 2,550 = 1.451%, printed 1.5%).

Text-against-table comparisons: the Abstract shares reproduce on 4,167 (2,550/4,167 = 61.20%, 1,145/4,167 = 27.48%, 427/4,167 = 10.25%). The overall overuse figure "1204 observations (29.1%)" reproduces (1,204/4,134 = 29.12%). The Table 2 adjusted difference of 5.2 percentage points (95% CI 1.6-8.9) is 36.0 minus 30.7 on the printed rounded values, which is 5.3; the true difference could lie between 5.20 and 5.40, so 5.2 is within rounding. The 7.7 fewer alarms per patient-day in the Discussion reproduces from 0.052 x (6.7 - 0.5) x 24 = 7.74; the alarm rates come from cited prior work and were not retrieved.

Log-scale recomputation of the model odds ratios (hand calculation, not sealed): the adjusted OR of 1.47 with CI 1.12-1.93 has a CI midpoint of 1.470 and a Wald p of about 0.006, which is consistent with the printed .01. The unadjusted OR of 1.31 with CI 1.03-1.67 gives a midpoint of 1.312 and p of about 0.028, consistent with .03. For the advanced practice provider OR of 0.91 with CI 0.61-1.35, p = .65 is reached only when the unrounded OR is about 0.912, which lies within the rounding of 0.91 (0.905 to 0.915). These p-value checks depend on the model's standard errors, which are not printed, so they were not sealed as kernel checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the resident cell in the 8 weeks-5 months and preterm row, the printed count 53 gives 2.078% over the column n of 2,550. The kernel was rerun under each benign alternative denominator: 2,535 (the resident age-block sum) gives 2.091%, 2,490 (the analysed resident n in Table 2) gives 2.129%, and 4,134 gives 1.282%. None prints 2.0%. A printed 2.0% over 2,550 needs a count of 50, 51 or 52. The row's printed total of 89 equals 53 + 27 + 9, so the printed count and total agree with each other and the percentage is the single mismatch.

For the attending cell in the 8 weeks-5 months and not preterm row, the printed count 330 gives 28.821% over 1,145. Over the attending age-block sum of 1,142 it gives 28.897%, which would print 28.9%. That denominator is not the table's denominator, because the other attending cells of the same block then fail (412 gives 36.077%, printed 36.0%; 204 gives 17.863%, printed 17.8%; 116 gives 10.158%, printed 10.1%). A count of 331 over 1,145 gives 28.908%, which prints 28.9%, so a one-digit change in the count would close the gap. The total column (1,097) includes fellow and other observations and does not decide between the two readings.

For the Results sentence, the shares reproduce on 4,167 total observations (61.20%, 27.48%, 10.25%) and not on the 4,134 base the sentence names. The kernel was rerun on both bases. The discrepancy is a base or label mismatch in the sentence, and no count changes.

Headline impact: the three sealed items are single cells or one base label in Table 1 and one sentence. The adjusted odds ratio, its interval and the overall overuse figure are not recomputed from these cells, so the headline impact is recorded as does_not_affect_headline at severity tier 3.

## Falsification Checks & Alternative Explanations

Missing data. The Table 1 footnote states that column percentages may not sum to 100% due to missing data. Column sums confirm shortfalls: resident age blocks sum to 2,535 of 2,550 and attending blocks to 1,142 of 1,145; the resident oxygen block sums to 2,544 of 2,550; the neurological and prior ICU blocks sum to 2,511 and 2,512 resident observations. The total age block sums to 4,116 of 4,134, an 18-observation shortfall equal to the resident (15) and attending (3) shortfalls, with 12 fellow and other observations in the total column only. These shortfalls are explained by the footnote and are not sealed. They do not explain the two sealed cells. The resident cell fails on its block sum (2,535) as well as on the column n. The attending cell alone would print 28.9% on its block sum (1,142), but three other attending cells of the same block then fail, while all of them reproduce on 1,145.

Subgroup denominators. The fellow (9) and other (3) observations are omitted from the three clinician columns and appear only in the total column. The 83 observations excluded for missing covariates are distributed across groups as 60 residents, 21 attendings and 2 APPs, which accounts for the difference between 4,134 and 4,051 in the adjusted analysis.

Table 2 model estimates. The unadjusted APP overuse estimate of 30.9% cannot be a whole-count proportion of 425 (131 gives 30.8%, 132 gives 31.1%). This is consistent with the footnote that the estimates come from a mixed-effects model. It is therefore not treated as a finding.

Alternative readings of the Results sentence. The sentence could refer to the 4,167 observations in the Abstract. Under that reading all three shares reproduce, so the sentence is recorded as a base mismatch and not as a change in counts.

Supplementary sensitivity models. The hospital-level sensitivity analyses (Supporting Information S1 Appendix Table 2) were not retrieved. The conclusion that the adjusted estimate is robust to hospital-level covariates is therefore neither confirmed nor contradicted here.

## Limitations & Scope of Verdict

The verdict covers the printed content of the JATS full-text XML and the cached ClinicalTrials.gov record. The individual-level data were not downloaded; the Data Availability statement says they are available from the corresponding author on reasonable request. The model estimates in Table 2 and the adjusted odds ratios cannot be recomputed from source data. The verdict therefore rests on the Table 1 arithmetic, the Results sentence, and hand recomputation of the log-scale intervals and p-values. The findings are small percentage and base mismatches in descriptive counts; they do not test the primary analysis. No judgement is made about how the errors arose or about the authors' intent. The registered outcome of the parent trial was not compared with the substudy outcome in a sealed check.
