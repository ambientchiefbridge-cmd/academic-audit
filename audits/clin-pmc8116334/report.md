# Audit Report: A phase 2 study of isatuximab monotherapy in patients with multiple myeloma who are refractory to daratumumab

- Work ID: `clin-pmc8116334`
- Track: `clinical-trials` (Correspondence letter)
- DOI: `10.1038/s41408-021-00478-4`
- PMCID: `PMC8116334`
- Journal: Blood Cancer Journal (2021)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC8116334, pinned in `source_snapshot.json`. The item is a Correspondence letter that reports Part B (phase 2) of study NCT02514668, an isatuximab monotherapy cohort in daratumumab-refractory relapsed or refractory multiple myeloma. The analysis population is stated as N = 32 in the all-treated population. The paper contains one table (Table 1, baseline characteristics) and one figure (a swimmer plot with a CD38 receptor density scatter). The letter states that overall response was not reached, with one minimal response and 17 stable-disease best responses.

The registry record for NCT02514668 lists the whole study at 55 enrolled (actual) and Part B overall response rate as a primary outcome. Because the registered count covers Part A and Part B together, the registered enrollment was not compared directly with the Part B analysis population of 32.

## Audited Claims & Verbatim Quotes

The methods sentence that fixes the denominator for the baseline table reads: "Patient baseline characteristics ( N = 32) are shown in Table 1." Three Table 1 splits were selected for deterministic reconciliation against that denominator. Each split is a partition of the patients into categories, so the category counts should sum to 32 and the printed percentages should reproduce from the counts.

1. Age group: "<65 years, n (%) 8 (25.0)", followed by "65-74 years, n (%) 14 (43.8)" and "≥75 years, n (%) 10 (31.3)".
2. ISS stage: "Stage I 12 (37.5)", followed by "Stage II 9 (28.1)", "Stage III 10 (31.3)", and "Unknown 1 (3.1)".
3. Number of daratumumab lines: "1 27 (84.4)", "2 4 (12.5)", and "3 1 (3.1)".

All quotes were extracted with `desk.py quote` from the JATS table block for Table 1 and match the source text.

## Deterministic Forensic Verification

Check 1 (`supplement_conservation`, denominator mode, age groups). The printed counts are 8, 14, and 10. They sum to 32, which equals the stated N (derived sum, printed counts). The printed percentages reproduce at one decimal: 8/32 = 25.0, 14/32 = 43.75, which rounds to 43.8, and 10/32 = 31.25, which rounds to 31.3 (all derived).

Check 2 (`supplement_conservation`, denominator mode, ISS stage). The printed counts are 12, 9, 10, and 1, including the "Unknown" category. They sum to 32 (derived). The printed percentages reproduce: 12/32 = 37.5, 9/32 = 28.125, which rounds to 28.1, 10/32 = 31.25, which rounds to 31.3, and 1/32 = 3.125, which rounds to 3.1 (all derived).

Check 3 (`supplement_conservation`, denominator mode, daratumumab lines). The printed counts are 27, 4, and 1, which sum to 32 (derived). The printed percentages reproduce: 27/32 = 84.375, which rounds to 84.4, 4/32 = 12.5, and 1/32 = 3.125, which rounds to 3.1 (all derived).

In the same table, every other split was also reconciled and every one sums to 32 with matching percentages: prior lines (10 and 22), daratumumab therapy type (15 and 17), daratumumab duration (14 and 18), best response with daratumumab (3, 7, 10, 2, 6, and 4), and the three time-interval splits (14/18, 20/12, and 27/5). Those splits are not counted as separate checks because they describe the same table and no sibling split failed.

Printed values: the N of 32, all counts, and all percentages. Derived values: sums, reproduced percentages, and rounding. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism of the reproduction is a partition check. Each Table 1 split uses the same denominator, N = 32, and each category count is an integer. Because the category counts are integers, a printed percentage can reproduce only for some counts out of 32, and each printed percentage was tested against its count.

Rounding sensitivity: at a denominator of 32, one count changes a percentage by about 3.1 points (derived, 1/32 = 3.125), which is far larger than the 0.05-point half-unit at one decimal. The printed percentages therefore match their counts directly, without relying on a rounding allowance.

The text-level discrepancies below were reviewed and are not counted as checks. The 26.4% figure was tested against every integer count and denominator from 1 to 32. No pair reproduces 26.4% at one decimal. The closest pair is 5 of 19, which gives 26.3% (derived, 26.316). That is 0.034 point outside the printed rounding interval of [26.35, 26.45), which is below the 0.2-point threshold, so it is not counted.

Discrepancies seen but not counted:

- The text says two of 32 enrolled patients were not evaluable, which gives 30 evaluable (derived). The Figure 1 legend describes 31 patients as evaluable for response, one of whom had no evaluable response, which gives 30 with an evaluable response (derived). The totals agree, but the legend's count of 31 evaluable patients does not match the text's count of 30. Not counted, because the difference is in wording.
- The discussion gives a disease control rate of 26.4% for patients with a last daratumumab dose under 6 months. The printed 58.3% for the 6-month-or-longer group reproduces as 7 of 12 (derived), and the overall DCR of 37.5% reproduces as 12 of 32 (derived). The complement of 7 of 12 within 12 of 32 gives 5 of 20 = 25.0% (derived). This relies on the 6-month and 24-week groups being identical, which the paper does not state. Not counted, for the reason above.
- The text states that "the majority of patients (60%) received daratumumab combination therapy just prior to isatuximab." Table 1 gives combination therapy as 17 (53.1%) and "Dara as last line prior to Isa" as 19 (59.4%). The 60% figure matches the last-line row, not the combination row. Not counted, because the label in the text differs from the table row.
- The text states that 62.5% had "<6 months" between the last daratumumab dose and the first isatuximab dose. Table 1 gives the category as "<24 weeks, 20 (62.5)". Twenty-four weeks is about 5.5 months, so the unit does not match. Not counted.
- The text states that "15% received ≥2 prior daratumumab lines." Table 1 gives 4 and 1 patients in those categories, which is 5 of 32 = 15.6% (derived). A printed 15 is consistent with truncation of 15.6. Not counted, because truncation is not a finding under the audit rules.
- The text gives 72.7% of 11 patients with dexamethasone, 66.7% for the three patients with CD38 receptor density at or above 150,000 per cell, and 37.5% for the 16 patients below that threshold. These reproduce as 8 of 11, 2 of 3, and 6 of 16 (derived). They are consistent with each other and with 19 patients measured (3 + 16). They are not counted as checks.

## Falsification Checks & Alternative Explanations

For Checks 1 to 3, the alternative explanation that the categories were drawn from a different denominator (for example the 30 or 31 evaluable patients, the 13 patients with determined cytogenetic status, or the 19 patients with CD38 measurements) was tested. The category counts sum to 32 and not to any of those denominators, and the printed percentages reproduce from 32, so the split is most consistent with the stated N of 32 (derived). The methods sentence fixes the denominator explicitly.

A second alternative is that the Table 1 values were entered from a different population such as the Part A cohort. The registry lists 55 enrolled across both parts, but the letter describes Part B as the all-treated population of 32. The letter describes Part A only in a summary sentence, so no Part A counts are available for comparison. The alternative cannot be tested from the material reviewed, and the checks are restricted to the stated Part B population.

A third alternative is that a category is missing and a row is omitted. For the age and ISS splits the sums equal 32 exactly, so no omitted category is indicated. For the daratumumab-line split the sum is also 32 exactly. An omitted category would have to be zero, which is consistent with the printed percentages.

## Limitations & Scope of Verdict

The verdict covers three Table 1 partitions of the stated N of 32. It does not cover the efficacy results beyond the DCR and response counts, the survival medians, the pharmacokinetic analyses, the safety tables, or the supplementary tables, which were not part of the text reviewed. The swimmer plot and the CD38 scatter were not read from the figure image, so no values from either figure were used.

The discrepancies listed above concern wording and count differences in the text. None is treated as a confirmed defect, and none is counted toward the verdict. The verdict makes no claim about the clinical meaning of the response rates in a 32-patient single-arm cohort.
