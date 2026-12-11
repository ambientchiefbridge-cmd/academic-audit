# Audit Report: Long-Term Safety and Immunogenicity of AZD1222 (ChAdOx1 nCoV-19): 2-Year Follow-Up from a Phase 3 Study.

- Work ID: `clin-pmc11359581`
- Track: `clinical-trials`
- DOI: `10.3390/vaccines12080883`
- PMCID: `PMC11359581`
- Journal: Vaccines
- Registry: `NCT04516746`

## Target Work & Canonical Source Anchors

The target is the 2-year follow-up of a phase 3 AZD1222 study, published in Vaccines in 2024. The canonical source is the PMC JATS XML record, retrieved as `pmc_pmc11359581` (`jats_xml`); the retrieval hash is recorded in the bundle's `source_snapshot.json`. The paper reports two tables and three figures. Table 1 summarizes adverse events before and after non-study COVID-19 vaccination in the AZD1222 group. Table 2 reports the incidence of first positive anti-SARS-CoV-2 nucleocapsid antibody response in the fully vaccinated analysis set (FVAS). The text states a follow-up of "2 years (study day 730)" with a data cutoff of 21 March 2023. The linked registry record, `NCT04516746`, lists an actual enrollment of 32,450 participants. The precheck recorded one supplement file, which was not opened.

## Audited Claims & Verbatim Quotes

The audit targeted the percentages printed in Table 1 for the prior, after, and overall columns, and in Table 2 for the four response periods. The Table 1 footnote reads: "Percentages were based on the number of participants in the safety analysis set in the AZD1222 group for each period." The Table 2 footnote reads: "The FVAS included all participants who were SARS-CoV-2 seronegative at baseline, received both doses, and remained in the study for ≥15 days post-second dose without prior."

Two further text sentences were used for context. The first reads: "For analyses censored at non-study COVID-19 vaccination, median follow-up duration after the first dose was considerably shorter for both groups: 328.0 days (range: 1-848) for the AZD1222 group." The second reads: "covering a follow-up duration of 2 years (study day 730)." Both were located through the `desk.py quote` lookup.

## Deterministic Forensic Verification

Four `contingency` checks were run in `reported_percentages` mode. Each check takes a printed count, its denominator, and the printed percentage at one decimal, and tests whether the exact percentage rounds to the printed value. Each check's `claimed_verdict` is `REPRODUCED_CLEAN`. Together they cover fifteen Table 1 cells (five per column) and four Table 2 cells. The one-row table argument in each check is the printed count and its complement within the stated denominator; the kernel uses it only for margin checks.

Table 1 prior column: 42 of 21,587 (0.2), 43 (0.2), 621 (2.9), 4,750 (22.0), and 2,516 (11.7). Table 1 after column: 20 of 14,667 (0.1), 20 (0.1), 456 (3.1), 3,344 (22.8), and 4,369 (29.8). Table 1 overall column: 62 of 21,587 (0.3), 63 (0.3), 1,039 (4.8), 6,955 (32.2), and 6,622 (30.7). Table 2: 2,925 of 19,409 (15.1), 421 of 19,409 (2.2), 2,504 of 14,520 (17.2), and 1,678 of 6,850 (24.5). All nineteen printed values lie inside their rounding ranges.

Arithmetic outside the kernel. Patient-years in Table 1 reconcile: 20,223 plus 17,088 equals the printed overall 37,311 (derived). The printed adjusted rates were recomputed as events divided by patient-years, following the footnote definition. All nine printed rates agree with the computed rate to two decimals, with a largest difference of 0.0049 (derived). In Table 2, the sub-period event counts sum to the first-row count, 421 plus 2,504 equals 2,925 (derived). The time column in Table 2 is in thousands of person-years and the incidence rate is per 1,000 person-years, following the table header order. The sub-period times sum exactly to the first-row time, 6.31 plus 9.16 equals 15.47 (derived). Each printed rate lies inside the range implied by its events and the rounded time, for example 2,925 divided by 15.47 gives 189.08 with a rounding range of 189.01 to 189.14 (derived), and the printed value 189.05 falls inside it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each percentage, the counterfactual value is the count that would need to be printed for the rounded percentage to differ. Every printed percentage lies within 0.05 percentage points of the exact value (derived), so no counterfactual count was needed to reproduce the printed values. The derived ranges appear in each check's `counterfactual_summary`.

For the Table 2 time and rate columns, the rounding sensitivity is the range implied by the two-decimal time values. The four printed rates (189.05, 66.72, 273.28, and 487.90) each fall inside their implied ranges, which are 189.01 to 189.14, 66.67 to 66.77, 273.21 to 273.51, and 487.08 to 488.50 (all derived). Because the sub-period times sum exactly and the sub-period events sum exactly, no alternative reading of these columns was needed. Per participant, the first-row time corresponds to about 0.80 years of follow-up (15.47 thousand person-years divided by 19,409, derived), which is within the stated two-year study period. The corresponding figure for Table 1 is 1.73 years per participant (37,311 divided by 21,587, derived).

Printed values are the counts, denominators, percentages, and table time and rate entries. Derived values are the exact percentages, rounding ranges, adjusted rates, sub-period sums, and per-participant follow-up. No value was read off a figure image, and the three figures were not used.

## Falsification Checks & Alternative Explanations

Each percentage check quotes the relevant table footnote as its methods field, which establishes the denominator for each column. The Table 1 footnote supports the statement that percentages use the safety set for each period. The Table 2 footnote supports the statement that the FVAS includes only participants who were seronegative at baseline and who were not vaccinated with a non-study COVID-19 vaccine before 15 days post-second dose.

The time and rate columns were checked against two alternative readings of the header order. Under the header order, the first numeric column is time and the second is rate. Under the swapped order, the rates would be 15.47, 6.31, 9.16, and 3.44, and the times would be 189.05, 66.72, 273.28, and 487.90. The swapped reading fails the sub-period test: 66.72 plus 273.28 does not equal 189.05, and the 487.90 row would exceed the 273.28 row it is nested within. The header order is therefore the consistent reading. This test uses only printed values and does not depend on the figures.

The printed value for the overall column, related adverse events of special interest, is given as "84/< 0.1" in Table 1. The computed rate is 84 divided by 37,311, which is below 0.01, so the printed bound is looser than the arithmetic supports. This is recorded as a formatting difference, not a count.

## Limitations & Scope of Verdict

The verdict covers only the four `contingency` percentage checks, which together reproduce nineteen printed percentages from their printed counts and denominators. The adjusted rates, sub-period sums, and time-to-rate reconciliations were recomputed but were not submitted as kernel checks, and they were not counted toward the verdict. The verdict does not extend to the safety conclusions, the immunogenicity results, the seroconversion incidence described in the text, or the mortality figures, none of which were recomputed. The registry record was not compared against the paper's stated outcomes as a kernel check. Table 1 notes that one participant was excluded from the FVAS in error and was not corrected in Table 2, so Table 2 counts may differ by one from the intended set. The citation lookup returned an HTTP 400 error, so no reference check was completed. The supplement file was not opened.
