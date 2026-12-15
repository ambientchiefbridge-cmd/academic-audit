# Audit Report: Management of malignant pleural effusions using an indwelling tunnelled pleural catheter and non-vacuum collection system.

- Work ID: `clin-pmc13007156`
- Track: `clinical-trials`
- DOI: `10.1136/bmjresp-2025-003894`
- PMCID: `PMC13007156`
- Journal: BMJ open respiratory research

## Target Work & Canonical Source Anchors

The target is a single-centre prospective observational cohort reporting 40 patients who had a 15.5 Fr tunnelled pleural catheter placed with a non-vacuum drainage system for recurrent symptomatic malignant pleural effusion. The Results section states that 41 patients were consented and 40 proceeded to catheter placement. Enrolment ran from 1 April 2019 to 30 September 2023 according to the Methods.

Two canonical sources are pinned in `source_snapshot.json`: the article's JATS XML (`pmc_pmc13007156`, SHA-256 `81f6d22a0f62f434fd71ca790b361e5f4b189748364d20a1f0fdc3b1d82816cf`) and the ClinicalTrials.gov record for NCT03831386 (`ctgov_nct03831386`, SHA-256 `de6dfbd58b256e97025097e9ad62e12d5afc3a41784376a2ecb3f6e9900b917d`). The registry record was cached but none of the checks below uses it. All numbers in this report come from the article text and tables, and every number is labelled as printed, derived or read from a figure.

The article has two tables (Table 1 patient characteristics, Table 2 outcomes) and three figures (flow diagram, VAS-Dyspnoea bar graph, Kaplan-Meier pleurodesis curve). The precheck found one online supplemental file, which was not retrieved or parsed for this bundle.

## Audited Claims & Verbatim Quotes

Printed values checked against the article's own arithmetic:

- Table 1, sex (n=40): "Female 26 (65) Male 14 (35)".
- Table 1, type of malignancy (n=40): "Lung cancer 19 (47.5) Breast cancer 9 (22.5) Other * 9 (22.5) Melanoma 3 (7.5)".
- Results text, pleurodesis outcome categories: "15 (37.5%) achieved pleurodesis, 5 (12.5%) patients were lost to follow-up and 22 (55.0%) of patients did not achieve pleurodesis".
- Figure 3 caption: "Among all 40 patients, 15 (37.5%) achieved pleurodesis" and "5 patients were lost to follow-up and assumed not to have achieved pleurodesis".
- Results text, infection subgroups: "A total of 6 (15.0%) patients experienced a catheter-related infection", followed by 3 (7.5%) cellulitis and 3 (7.5%) pleural space infection.

Printed values that do not agree with one another and were not counted (see the discrepancy list below):

- Results text, malignancy percentages: "lung cancer in 19 patients (48.7%)", with 23.1%, 23.1% and 7.7% for the other categories. Table 1 prints 47.5, 22.5, 22.5 and 7.5 for the same counts.
- Table 2, "Any catheter-related complication, n (%) 17 (42.5)". The Abstract and Results print 19 (47.5%) for the same outcome, and the Discussion gives 48% for this cohort.
- Two-week VAS-Dyspnoea IQR: Table 2 and the Results text print "(IQR: 6, 50)". The Figure 2 caption prints "(IQR: 6, 34)".

## Deterministic Forensic Verification

The three counted checks are `supplement_conservation` in `denominator_conservation` mode. Each sums printed subgroup counts against a main-text denominator of 40 (or 6 for the infection subgroup) and then tests whether the printed percentages reproduce at that denominator. Percentages are computed as count divided by denominator, rounded to one decimal.

- chk-2, Table 1 malignancy (clean). Counts 19 + 9 + 9 + 3 = 40. Printed percentages 47.5, 22.5, 22.5 and 7.5 reproduce at n=40.
- chk-3, Table 1 sex (clean). Counts 26 + 14 = 40. Printed percentages 65.0 and 35.0 reproduce at n=40.
- chk-4, catheter-related infection subgroups (clean). Counts 3 + 3 = 6, matching the printed total of 6. Printed 15.0 percent (6/40) and 7.5 percent (3/40) reproduce at n=40.

The pleurodesis outcome partition was also examined and is reported as an uncounted discrepancy. Printed counts 15, 5 and 22 sum to 42 (derived) against 40, and the printed percentages 37.5, 12.5 and 55.0 each reproduce at n=40 but sum to 105.0 (derived). If the five lost patients are a separate category, the non-achieved count implied by 40 is 20 (derived). If they are counted inside "not achieved", as the Figure 3 caption states, it is 25 (derived). Neither equals the printed 22.

Checks not run, with reasons. The Wilcoxon matched-pairs p = 0.07 for the VAS-Dyspnoea change cannot be recomputed because only medians and IQRs are printed and no individual-level data are available. The between-group comparisons in the Results (age p = 0.39, baseline VAS p = 0.41) have the same limitation. The Kaplan-Meier curve in Figure 3 was not digitised, so no value taken from it is used here. No `grim`, `grimmer` or `sprite_milp` check applies because the article reports medians and IQRs rather than means and SDs.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

At n=40, each patient changes a percentage by 2.5 points (1/40 = 0.025), and all printed percentages in the counted checks are exact multiples of 2.5, so the counted checks have no rounding slack and reproduce exactly.

For the pleurodesis partition, one count-and-percentage pair would make the partition conserve: "did not achieve" as 20 (50.0 percent) under the separate-category reading, or 25 (62.5 percent) under the Figure 3 caption reading. The printed pair "22 (55.0%)" is the same pair that appears for left-sided effusions in Table 1 ("Left 22 (55.0)") and for a catheter count earlier in the Results, so a transcription of that pair into the pleurodesis sentence is a plausible benign explanation. Under the never-finding rule for a single printed value that the article's other values contradict, the partition is not counted.

A consistency check on the deaths reported in the Results supports the n=40 denominator. The text prints 62.5 percent of patients missing the two-week score who died with the catheter in place (16 patients, derived from 40 minus the printed 24) and 20.8 percent of those with a score (24 patients). Derived counts are 10 and 5, which sum to the printed 15 deaths (37.5 percent of 40). This is recorded as context, not as a counted check.

## Falsification Checks & Alternative Explanations

For the counted checks, the alternatives are a different denominator or an undisclosed exclusion. The Table 1 header prints n=40, and each printed percentage reproduces exactly at 40, so no alternative denominator is needed. The infection subgroups are nested inside the printed total of 6, which reproduces at 15.0 percent of 40.

For the pleurodesis partition, four explanations were considered. A transcription of one count-and-percentage pair fits the evidence and is the reason the partition is not counted. A denominator of 42 or 35 does not reproduce the printed 37.5 percent for 15 patients. An undisclosed exclusion of 3 patients would be needed under the caption reading, and none is disclosed. The online supplemental file was not retrieved and may contain a clarification.

Discrepancies seen but not counted. (a) The pleurodesis partition, described above. (b) The Results text percentages for malignancy (48.7, 23.1, 23.1 and 7.7) reproduce at a denominator of 39 (19/39 = 48.72, 9/39 = 23.08, 3/39 = 7.69, derived), not at 40, while the table counts sum to 40; a mismatch that disappears under a denominator the article does not state is not counted. (c) The complication count of 17 (42.5) in Table 2 is one printed cell that the Abstract and Results (19, 47.5 percent) and the Discussion (48 percent) contradict. (d) The two-week IQR upper bound of 34 in the Figure 2 caption against 50 in Table 2 and the Results text is a single printed value. None of these changes a significance decision.

The methods quote used for all three checks is the article's statement that discrete variables were described by number and percentage.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on three counted checks: the Table 1 malignancy and sex partitions and the catheter-infection subgroups. It covers those checks only and makes no claim about the study's clinical conclusions. The pleurodesis partition, the 39-denominator malignancy percentages, the 17 versus 19 complication count and the IQR upper bound of 34 versus 50 were seen and listed above but not counted.

The audit covers the article text, Table 1 and Table 2, and the Figure 2 and Figure 3 captions. Figure 1 (flow diagram) and Figure 3 (Kaplan-Meier curve) were not digitised, and no value was read off a figure image for any check. The online supplemental table, the registry record NCT03831386 and individual-level data were not used. Without individual-level data, the Wilcoxon p-value and the between-group comparisons were not recomputed.
