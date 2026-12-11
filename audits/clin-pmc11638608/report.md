# Audit Report: Vitamin D in patients with low tumor-burden indolent non-Hodgkin lymphoma treated with rituximab therapy (ILyAD): a randomized, phase 3 clinical trial.

- Work ID: `clin-pmc11638608`
- Track: `clinical-trials`
- DOI: `10.1016/j.eclinm.2024.102959`
- PMCID: `PMC11638608`
- Journal: EClinicalMedicine

## Target Work & Canonical Source Anchors

The target is the ILyAD phase 3 randomized, double-blind, placebo-controlled trial of vitamin D3 (2000 IU daily) against placebo with weekly rituximab in low tumor-burden follicular, marginal zone, or small lymphocytic lymphoma, published in EClinicalMedicine in 2024 by Friedberg and colleagues. The registry identifiers in the text are NCT03078855 for the trial. The canonical source is the PMC JATS XML record for PMC11638608, which carries the full text, Table 1, and Table 2 as text. The precheck recorded three supplements, which were not retrieved; the figures are not needed for the checks below.

The primary analysis population is 206 evaluable and treated patients: 135 randomized to vitamin D and 71 to placebo, from 211 enrolled. Two patients were later found ineligible and three withdrew before receiving study drug. The primary endpoint is event-free survival, analyzed with a histology-stratified grouped Cox model adjusted for site and age, using a 1-df robust Wald test of treatment.

## Audited Claims & Verbatim Quotes

Claim 1, the primary hazard ratio. The Results state: "the estimated HR for vitamin D supplementation from the primary analysis was 1.28 (95% CI, 0.83-1.98, P = 0.26)". The Methods state the Wald test: "The primary analysis was based on a 1-df robust Wald test of treatment in the histology-stratified grouped Cox model, adjusted for site and age."

Claim 2, Table 1 demographics. The table reports arm sizes of 135 and 71 and column percentages for sex, race, ethnicity, body mass index, histology, FLIPI, FL grade, Ann Arbor stage, baseline vitamin D, PTH, and supplement use. The footnote states: "Frequency (column percent) is reported unless otherwise specified." The first verified row reads: "Male 57 (42) 31 (44) Race White 120 (89) 62 (87)".

Claim 3, response at week 13. The Results state: "At week 13, 172 patients (84%) responded to treatment using Lugano criteria". The same paragraph reports 110 complete and 62 partial responses, which sum to 172.

Claim 4, race in the summary. The abstract states "182 (89%) white" for the 206 patients.

Claim 5, adverse-event denominators. Table 2 is headed "Vitamin D N = 137 (%)" and "Placebo N = 72 (%)".

## Deterministic Forensic Verification

Two checks were run, and both return REPRODUCED_CLEAN.

1. `table_ratio_and_subgroup` in log-ratio mode on HR 1.28 with CI 0.83 to 1.98 and printed P = 0.26. The log-scale midpoint is 1.282 and the asymmetry z is 0.007 (derived). No anomaly was raised. The implied Wald p is 0.2657 (derived), which rounds to 0.27, so the printed 0.26 agrees with the point estimate only under input rounding. Under the rounding bounds the p range is 0.2535 to 0.2781 (derived), which contains 0.26.

2. `contingency` on the sex-by-arm table (57 and 78 for vitamin D; 31 and 40 for placebo; row totals 135 and 71) with 50 printed column percentages from Table 1. Each percentage was checked with its printed count and footnoted denominator at 0 decimals. All 50 match (0 mismatches). The female totals of 78 plus 40 equal 118, matching the Results.

Printed values are the HR, CI, P, arm sizes, counts, and percentages. Derived values are the log-scale midpoint, the asymmetry z, the Wald p and its bounds, the female counts, and the denominators for the rows with missing data, which are taken from the table footnotes.

No value was read from an image. Table 1 and Table 2 are present as text in the XML.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the hazard ratio, the printed point estimate sits at the log-scale center of the printed interval (midpoint 1.282, derived). The Wald p from the printed bounds is 0.2657 (derived), which rounds to 0.27. Across the rounding bounds of the three printed values, the p ranges from 0.2535 to 0.2781 (derived), so 0.26 is reachable under input rounding. This is a Wald approximation from the interval and does not reproduce the stratified Cox model.

For Table 1, the footnoted non-missing denominators reproduce every printed percentage. Using the full arm denominators instead would change eight of the twelve items that use footnoted denominators (derived): the Hispanic vitamin D cell would print 7 rather than 8, the non-Hispanic vitamin D cell 91 rather than 92, the non-Hispanic placebo cell 89 rather than 93, and five baseline vitamin D cells 11, 29, 56, 25, and 59 rather than 12, 30, 58, 26, and 60.

Three printed numbers do not reproduce from the stated population, and they are not counted as findings.

Discrepancy A, race. The abstract and Results give 182 (89%) white of 206. The table counts sum to 182 of 206, which is 88.3% (derived). The printed 89% equals the vitamin D arm alone, 120 of 135 (88.9%, derived). This looks like an arm percentage carried into the overall sentence.

Discrepancy B, week-13 response. The Results give 172 of 206 responders as 84%. The exact value is 83.5% (derived), which rounds to 83 at 0 decimals. The text also states that both arms are at 84%. Placebo cannot reach 84% from 71 patients at 0 decimals: 59 of 71 is 83.1% and 60 of 71 is 84.5%, which rounds to 85 (derived). A denominator of 204 reproduces all three printed figures: 113 of 134 is 84.3%, 59 of 70 is 84.3%, and 172 of 204 is 84.3% (derived). The paper does not state a response denominator of 204, so this is recorded as an undisclosed denominator and not as a defect.

Discrepancy C, adverse-event denominators. Table 2 uses 137 vitamin D and 72 placebo, which sum to 209 (derived), against 135 and 71 (206) in Table 1 and the text. For the first 18 grade-specific rows transcribed from Table 2 (through COVID-19 grade 3), the printed vitamin D percentages match the 137 denominator in all 18 rows and the 135 denominator in 17, and the placebo percentages match 72 in all 18 rows and 71 in all 18 (derived). The text says 206 were evaluable and treated, and three withdrew before receiving study drug. The paper does not explain the extra patients, so this is recorded as an uncounted discrepancy.

## Falsification Checks & Alternative Explanations

The required falsification field for REPRODUCED_CLEAN, `methods_quote`, is supplied for both checks. For the hazard ratio, the quoted Wald test sentence matches the reported method. For Table 1, the footnote quote defines the column percentages, and the footnotes name the patients with missing baseline vitamin D and PTH values.

Alternative explanation for Discrepancy A: an arm percentage transcribed into the overall sentence. This is consistent with the printed 89% but cannot be confirmed from the text.

Alternative explanation for Discrepancy B: a response denominator of 204, with one patient per arm not assessed at week 13. This reproduces the printed figures exactly, but the paper does not state it.

Alternative explanation for Discrepancy C: a safety population that includes patients beyond the 206 analyzed. This would reconcile the 137 and 72 denominators, but the text describes the 206 as treated and the three withdrawals as having received no study drug, so this reconciliation is not supported by the text.

Alternative explanation for the hazard ratio p-value: rounding of the printed interval or estimate. The bounds reproduce 0.26, so no defect is claimed.

## Limitations & Scope of Verdict

The verdict covers the printed text and the two checks above. The Kaplan-Meier curves, the three-year EFS percentages with their intervals, the subgroup hazard ratios, the overall survival figures, and Tables 3 and 4 were not recomputed, because the individual-level data are not available and the Methods do not give enough detail to rebuild them deterministically.

The supplementary files, including Supplementary Figure S1 on PTH and the baseline vitamin D distribution, were not retrieved. The baseline vitamin D SD of 11.4 is consistent with the arm-level SDs of 11 and 12, but those SDs are printed as whole numbers, so the bound is wide and the check was not counted.

The sample-size calculation in the Methods was not recomputed beyond a consistency read of the 81% power and the 60.4% three-year target from a 40% control rate and HR 0.55. The arithmetic is consistent with a 2:1 allocation, but a full power recomputation depends on follow-up assumptions the text does not fully state.

Discrepancies A to C are reported as they appear in the text. They are not claims about data handling, and they are open to the benign readings listed above. The verdict is REPRODUCED_CLEAN on the two counted checks, with those discrepancies reported for independent review.
