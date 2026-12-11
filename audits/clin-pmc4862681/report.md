# Audit Report: Initiating Antiretroviral Therapy for HIV at a Patient's First Clinic Visit: The RapIT Randomized Controlled Trial

- Work ID: `clin-pmc4862681`
- Track: `clinical`
- DOI: `10.1371/journal.pmed.1002015`
- PMCID: `PMC4862681`
- Journal: PLoS Medicine (2016)

## Target Work & Canonical Source Anchors

The target is an open-access (CC BY 4.0) randomized controlled trial of single-visit antiretroviral therapy initiation in two public-sector clinics in Johannesburg, South Africa, published in PLoS Medicine on 10 May 2016. The canonical source is the PMC JATS XML full text, recorded as `pmc_pmc4862681` (`jats_xml`, SHA-256 `86775b5e23efd74333f3ef91e1169be6837e23678af000e082c2131d7571df1f`). The trial registry record NCT01710397 is cached as `ctgov_nct01710397`. The primary outcome is viral suppression at 10 months (initiated, retained, and suppressed to 400 copies/ml or fewer). The secondary outcomes include initiation within 90 days, retention in care, and time to initiation. The analysis population is 377 patients (187 rapid, 190 standard), drawn from 463 enrolled.

Tables 1 and 2 appear as text in the cached XML, and their cell values were used as printed. Figures 1 to 3 were not read.

## Audited Claims & Verbatim Quotes

The primary outcome is stated as: "the study was viral suppression within 10 mo of study enrollment. As presented in Table 2 , viral suppression by 10 mo was 64% (119/187) in the rapid arm and 51% (96/190) in the standard arm, indicating a risk difference of 13% (3%-33%) and a crude relative risk of 1.26 (1.05-1.50).". The primary risk ratio is stated as: "suppression by 10 mo was 64% (119/187) in the rapid arm and 51% (96/190) in the standard arm, indicating a risk difference of 13% (3%-33%) and a crude relative risk of 1.26 (1.05-1.50). 10.1371/journal.pmed.1002015.t002 Table 2 ART initiation, 10-mo retention in care, and 10-mo".

The initiation outcome is stated as: "in the rapid arm and 72% (136/190) of participants in the standard arm had initiated ART, equating to a risk difference of 25% (95% CI 19%-33%) and a crude relative risk of 1.36 (1.24-1.49) ( Table 2 ). In adjusted analysis ( S1 Table ), neither age, sex, nor baseline CD4 count affected". The retention outcome is stated as: "study enrollment, was 81% (151/187) in the rapid arm and 64% (121/190) in the standard arm, for a risk difference of 17% (5%-23%) and a crude relative risk of 1.27 (1.12-1.44). Table 2 also indicates that 86% (31/36) of patients in the rapid arm who were not retained".

The enrollment flow is stated as: "Results Between May 8, 2013, and August 29, 2014, 603 patients were screened for study eligibility and 463 provided written informed consent and were enrolled in the study ( Fig 2 ). Of the 140 screened but excluded prior to randomization,". The statistical method is stated as: "found after randomization not to be eligible for ART or not to meet study inclusion criteria. We compared the proportions of patients achieving each dichotomized study outcome and present crude risk ratios (RR) and risk differences (RD) with 95% confidence intervals".

## Deterministic Forensic Verification

Five checks were run. Values are labeled as printed (read from the article), derived (computed by the audit from printed counts), or figure-read (none).

1. Primary outcome table totals. Printed counts are 119 of 187 suppressed in the rapid arm and 96 of 190 in the standard arm. The row totals 187 and 190 match the printed arm denominators (derived). The printed percentages of 64% and 51% reproduce as 63.6% and 50.5% (derived).
2. Crude primary risk ratio. From the printed counts the RR is 1.2595 (derived), with a Wald 95% CI of 1.0545 to 1.5042 (derived). This matches the printed 1.26 (1.05 to 1.50) after two-decimal rounding.
3. Initiation within 90 days. From 182 of 187 and 136 of 190, the RR is 1.3597 (derived), with a Wald 95% CI of 1.2393 to 1.4918 (derived). This matches the printed 1.36 (1.24 to 1.49).
4. Retention at 10 months. From 151 of 187 and 121 of 190, the RR is 1.2680 (derived), with a Wald 95% CI of 1.1154 to 1.4413 (derived). This matches the printed 1.27 (1.12 to 1.44).
5. Enrollment flow. The printed 603 screened and 463 consented give 140 excluded before randomization (603 - 463, derived), matching the printed 140. The arm counts of 229 standard and 234 rapid sum to 463 (derived). The printed reasons, 109 ineligible plus 31 refused, also sum to 140 (derived).

The five checks reproduce. The retention risk difference interval and the other discrepancies below were not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram is a schematic of the five checks and does not depict the trial's causal pathway. For each ratio, the sensitivity question is whether the rounding of the printed counts or of the printed interval endpoints could move the implied interval across the printed value. The printed ratios and intervals stay consistent under the two-decimal rounding of the endpoints for the primary, initiation, and retention ratios. The counterfactual for the retention risk difference is different: the printed 5% to 23% interval cannot be produced by the Wald method that reproduces the primary risk difference, or by the Newcombe score method. The Wald interval from the same counts is 8.2% to 25.9% around a point estimate of 17.1% (derived), and the Newcombe interval is 8.0% to 25.7% (derived). A value of 5% for the lower limit would require a materially different variance or a different denominator, and neither is stated.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries the Data Analysis methods quote, which states that crude risk ratios and risk differences with 95% confidence intervals were computed, and that adjusted models were used only for baseline predictors. The methods do not name the interval method used for risk differences. The adjusted estimates are reported only in supplementary tables that were not in the cached files, so no adjusted value was checked.

The following printed values do not reproduce under the audit's recomputation. They are reported for reviewer attention and are not counted as defects, because each depends on an unstated method or could be a transcription difference.

- Retention risk difference interval. The article reports a risk difference of 17% (5%-23%) for retention at 10 months, in both the Results text and Table 2. The point estimate from the printed counts is 17.06% (derived). The Wald interval is 8.19% to 25.94% (derived), and the Newcombe score interval is 8.05% to 25.71% (derived). The printed midpoint of 14% is about three points below the point estimate. The article labels the risk difference as crude, so an adjusted estimate is an unlikely explanation. A different interval method or a transcription error would each account for the difference, and the audit cannot choose between them from the article.
- Primary risk difference in the text. The Results paragraph reports a risk difference of 13% (3%-33%). Table 2 reports 13% (3%-23%). The Wald interval from the printed counts is 3.2% to 23.0% (derived), which matches the table, so the text upper bound of 33% is the value that does not reproduce.
- Initiation risk difference point estimate. The article reports 25% for initiation within 90 days. The point estimate from 182/187 and 136/190 is 25.75% (derived), which rounds to 26%. The printed interval 19% to 33% matches the Wald interval 18.9% to 32.6% (derived).
- Standard-arm visit-purpose row. Table 1 lists the standard-arm purpose categories as 100, 8, 109, and 11, which sum to 228 against the printed arm size of 229 (derived). No missing-data note for that row was found in the cached text. The rapid-arm row sums to 234, which matches.
- Abstract enrollment count. The abstract and author summary describe 377 patients enrolled. The Results and Table 1 describe 463 consented and enrolled, with 377 in the analysis. The 377 figure is the analysed sample, so the abstract wording conflates the two.
- Attrition counts. The survival section reports 22 of 136 standard and 30 of 182 rapid initiators dropping out of care after initiation. Table 2 gives 15 of 190 standard and 31 of 187 rapid randomized patients as initiated but not retained. The attrition definition (loss to follow-up within 10 months after initiation) differs from the retention definition (any visit in months 5 to 10), so these counts are not directly comparable and were not counted.
- Tables and figures. Table cell values are limited to the text version in the cached XML, and figures were not read. Any value that appears only in an image is outside the scope of this report.

## Limitations & Scope of Verdict

The verdict covers five checks: the primary 2x2 table totals, three crude risk ratios (primary, initiation within 90 days, and retention), and the enrollment flow arithmetic. It does not assess the randomization procedure, the blinding limits of an unblinded trial, the viral-load measurement schedule, the imputation rule for missing viral load (missing results counted as failures), the post-randomization exclusions, or the causal reading of the intervention effect. The sensitivity analysis and subgroup analyses are described in the text but were not recomputed. The retention risk difference interval, the initiation point-estimate rounding, the standard-arm row total, the abstract count, and the attrition definition are reported as discrepancies and are not counted as defects. Whether any of these reflects a transcription error, an unstated interval method, or a different denominator cannot be determined from the published article.
