# Audit Report: Association of mortality and aspirin prescription for COVID-19 patients at the Veterans Health Administration.

- Work ID: `nutr-pmc7877611`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0246825`
- PMCID: `PMC7877611`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The source is the PMC full-text JATS XML for PMC7877611 (PLOS ONE, 2021, DOI 10.1371/journal.pone.0246825), retrieved and hashed as recorded in `source_snapshot.json`. The study is a retrospective cohort of Veterans Health Administration patients with a first positive COVID-19 PCR result, comparing all-cause mortality at 14 and 30 days by pre-diagnosis aspirin prescription. The Results text gives the analysed cohorts as 28,350 patients (14-day) and 26,346 patients (30-day). Propensity-score matching produced arms of 6,814 (14-day) and 6,300 (30-day) patients each.

The numeric content audited is printed in the XML as text: Table 1 (cohort characteristics, 14-day and 30-day), Table 2 (14-day complete and matched cohorts), Table 3 (30-day complete and matched cohorts), and Table 4 (odds ratios with 95% confidence intervals). The supplementary tables (S1 and S2, DOCX files) were not retrieved, and the two figures are images that were not analysed. The Data Availability statement says patient-level data are restricted, so every check uses printed aggregates only.

## Audited Claims & Verbatim Quotes

The Results text states: "leaving 28,350 patients in the 14-day mortality cohort, and 26,346 in the 30-day mortality cohort (Fig 1)". These sizes equal the column headers of Table 1.

The Results text states: "In both cohorts, approximately 24% of patients were prescribed aspirin prior to COVID-19 diagnosis." The printed counts give 6,842 of 28,350 (24.1%) and 6,324 of 26,346 (24.0%), both derived.

The Results text states: "unadjusted odds ratios of 0.68 (95% CI of 0.57–0.80) at 14 days, and 0.68 (95% CI of 0.59–0.77) at 30 days". The Abstract states "OR 0.38, 95% CI 0.32–0.46" and "OR 0.38, 95% CI 0.33–0.45" for the adjusted estimates. Table 4 prints the same four ratios and intervals.

The Results text states that the matched cohorts show a drop "from 6.3% (control group) to 2.5% (treatment group)" at 14 days and "from 10.5% (control group) to 4.3% (treatment group)" at 30 days. The printed matched counts give 427 of 6,814 (6.27%), 170 of 6,814 (2.49%), 661 of 6,300 (10.49%) and 272 of 6,300 (4.32%), which round to the stated values.

The text describes the comorbidity profile: more than half had hypertension, more than 30% had chronic pulmonary disease and diabetes, and "15% had congestive heart failure". The printed values are 61.9%, 32.3% and 36.5%, and 14.5% (14-day column; 14.6% in the 30-day column). The 15% figure is an approximation of 14.5% to 14.6% and is not tested further.

The Results text gives mean age "58 years each", mean CAN score "44 each", and mean Charlson index "2.7 each". The printed means are 58.44 and 58.41, 44.43 and 44.45, and 2.66 and 2.66, which round to the text values.

## Deterministic Forensic Verification

The percentage cells were recomputed from each printed count and its printed column denominator (the cohort size in the column header). Tables 1 to 3 contain 120 printed percentage cells: the mortality row, five comorbidity rows and six race rows, across two columns in Table 1 and four columns in Tables 2 and 3. Of these, 109 reproduce at their printed precision and 11 do not.

The eleven cells that do not reproduce are: Table 1 14-day Black or African American, 9,883 of 28,350 = 34.86% (printed 35.5%); Table 1 30-day American Indian or Alaska Native, 302 of 26,346 = 1.15% (printed 1.2%); Table 1 30-day Black or African American, 9,374 of 26,346 = 35.58% (printed 36.2%); Table 1 30-day Native American or other Pacific Islander, 276 of 26,346 = 1.05% (printed 1.1%); Table 2 complete no-aspirin Black or African American, 7,399 of 21,508 = 34.40% (printed 35.1%); Table 2 complete aspirin Black or African American, 2,484 of 6,842 = 36.31% (printed 36.6%); Table 2 complete aspirin White, 3,759 of 6,842 = 54.94% (printed 54.0%); Table 3 complete no-aspirin Asian, 268 of 20,022 = 1.34% (printed 1.4%); Table 3 complete no-aspirin Black or African American, 7,020 of 20,022 = 35.06% (printed 35.8%); Table 3 complete aspirin American Indian or Alaska Native, 60 of 6,324 = 0.95% (printed 1.0%); Table 3 complete aspirin Black or African American, 2,354 of 6,324 = 37.22% (printed 37.5%). Each is sealed as its own FINDING_CONFIRMED check with verdict CONTINGENCY_MARGIN_IMPOSSIBILITY.

Rows that reproduce were sealed as REPRODUCED_CLEAN in grouped checks: the mortality and comorbidity rows of each table (three checks, 60 cells, all reproducing), and the race rows excluding the failing cells (three checks, 49 cells). In each race block the counts sum exactly to the printed column total, so the block was also run as a partition check with the column totals as the reconciliation.

Subgroup conservation was run on the raw (unadjusted) means and standard deviations for age, Charlson index and CAN score, in the 14-day and 30-day cohorts. All three variables were run in each cohort against the complete-cohort split of that table; all six checks reproduce the printed overall mean and SD at printed precision. The four odds-ratio rows were run through the log-scale midpoint check with a 95% confidence level and the printed bound p < 0.001; all four pass.

In total, 27 checks were sealed: 11 FINDING_CONFIRMED and 16 REPRODUCED_CLEAN. The count of checks matches the checks list printed by verification.

Several count reconciliations also hold exactly. The complete-cohort columns of Table 2 and Table 3 sum to the Table 1 cohort sizes (21,508 + 6,842 = 28,350; 20,022 + 6,324 = 26,346). The deaths in those columns sum to the Table 1 mortality counts (785 + 171 = 956; 1,257 + 274 = 1,531). Every comorbidity and race count in the complete cohorts sums to the Table 1 count in the same row. These sums are count-only and were not sealed as separate checks, but they show that the counts are consistent in every failing row, so the discrepancies lie in the printed percentages.

Four odds ratios were recomputed by hand from the printed counts, outside the kernel because the survivor counts are derived rather than printed. The complete-cohort unadjusted ratios are 0.677 (Wald 95% CI 0.572 to 0.800) at 14 days and 0.676 (0.591 to 0.773) at 30 days. The matched-cohort ratios are 0.383 (0.319 to 0.459) at 14 days and 0.385 (0.333 to 0.445) at 30 days. All four reproduce the printed values at two decimals. Their Wald z statistics have absolute values of 4.6, 5.7, 10.4 and 12.8, which agree with the printed p < 0.001 bound. These four are reported as derived and are not sealed as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing cell, the counterfactual is the count that would reproduce the printed percentage. Using the printed column total, the count implied by each printed value lies in a narrow band: for example, 35.5% of 28,350 implies between 10,051 and 10,078 Black or African American patients, whereas the printed column total and the other race rows fix that count at 9,883. The race rows in each block sum to the column total, so a change in one count would also require a change in another row. No such change is printed.

The failing cells were rerun with each printed cohort size as an alternative denominator (28,350; 26,346; 21,508; 6,842; 6,814; 20,022; 6,324; 6,300). Only one alternative reproduces a failing value: 60 of 6,300 = 0.95%, rounded to 1.0%, for the Table 3 complete aspirin American Indian or Alaska Native cell. The other rows in that column reproduce on 6,324 (for example 3,421 of 6,324 = 54.1%), so the cohort size printed in the header is the column denominator.

A second alternative removes the "Race not reported" row from the denominator. On that basis 302 of 24,261 gives 1.2% and 276 of 24,261 gives 1.1% (Table 1, 30-day), and 60 of 5,933 gives 1.0% (Table 3, complete aspirin). These three values reproduce, but the same alternative does not reproduce the other rows in those columns: 13,997 of 24,261 gives 57.7% against a printed 53.1%, and 3,421 of 5,933 gives 57.7% against a printed 54.1%. The header denominator reproduces those rows, so it is treated as the block denominator.

The sensitivity to rounding is small in absolute terms for several failing cells. The three cells that are closest to a rounding boundary miss it by 0.004, 0.002 and 0.001 percentage points (302 of 26,346 = 1.1463%, 276 of 26,346 = 1.0476%, and 60 of 6,324 = 0.9488%). Each is sealed with its exact value so that the size of the miss is visible. The largest misses are 0.64 and 0.62 percentage points (Table 1, 14-day and 30-day Black or African American rows).

The race percentages are descriptive. The Methods state that race was not included in the matching covariates, and the Table 4 odds ratios are not computed from the race rows. All eleven findings are therefore classed as tier 2 table arithmetic, with headline_finding_impact set to does_not_affect_headline.

## Falsification Checks & Alternative Explanations

Denominator explanation. The main alternative is that the printed percentages use another denominator. The header cohort size reproduces the mortality and comorbidity rows in every column and the race rows that are not listed as findings. This makes it the table's denominator, and the eleven rows that fail it are not explained by a different denominator. The alternatives that reproduce a single failing value are discussed above and are rejected for that reason.

Rounding convention. The kernel accepts either half-up or half-even rounding. None of the eleven values reproduces under either convention, and the largest of the three closest misses is still outside the half-unit boundary.

Missing data. The Methods do not state a missing-data rule, and the table captions and footnotes state none. "Race not reported" is printed as a category within each race block, and those blocks sum to the cohort size, so the missing category is included in the denominator. Removing it does not reproduce the other rows (see the sensitivity section).

Cohort mixing. The matched and complete cohorts were compared. The matched columns have their own sizes (6,814 and 6,300) and their race blocks reproduce on those sizes. The only cross-cohort coincidence is the 6,300 alternative for the complete aspirin American Indian or Alaska Native cell, which is rejected above.

Transcription. Each failing cell was read from the XML table text, and every quote used as a source locator was anchored to the cached source. The published PDF and table images were not compared, so a difference between the PDF and the XML cannot be excluded for these cells.

Consistency of counts. The counts in each failing row conserve with the printed column totals and with the complete-cohort split, so the counts are not the source of the discrepancy. The discrepancy is between the printed percentage and its own count and denominator.

Adjusted estimates. The adjusted odds ratios in Table 4 were computed on the matched cohort. The matched 2 by 2 counts reproduce the printed 0.38 values, which indicates that the printed adjusted estimates follow the matched cohort counts, not a separate adjustment model. The model itself cannot be re-executed from the printed material.

## Limitations & Scope of Verdict

The verdict covers the printed aggregates in Tables 1 to 4 and the text statements that quote them, as found in the cached JATS XML. It does not cover the supplementary tables (not retrieved), the two figure images (not analysed), or the propensity-score matching procedure, which cannot be re-executed without patient-level data.

The FINDING_CONFIRMED verdict states that eleven printed race percentages in Tables 1 to 3 do not reproduce from their own printed counts and cohort sizes. It does not establish the cause of those values, and the printed percentages may have been computed from a different source that the paper does not describe.

The p < 0.001 statements are checked only as bounds implied by the printed confidence intervals and the Wald approximation; no p-values were printed.

Sealed checks: 27. Percentage cells run: 120 (109 reproduce, 11 do not). Mean and SD sets run: 6. Odds-ratio rows run: 4. Derived, unsealed quantities: the four hand-computed odds ratios, the 24% prevalence, and the approximate 15% congestive heart failure statement. Seven passing cells lie within 0.002 percentage points of a rounding boundary (Table 1 14-day Race not reported and 30-day Male; Table 2 matched aspirin mortality; and Table 2 matched no-aspirin mortality, Chronic Pulmonary Disease, White and Race not reported); they reproduce under both rounding conventions and are listed here for transparency.
