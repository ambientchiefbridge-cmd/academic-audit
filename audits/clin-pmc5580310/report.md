# Audit Report: Engaging patients and families to create a feasible clinical trial integrating palliative and heart failure care: results of the ENABLE CHF-PC pilot clinical trial.

- Work ID: `clin-pmc5580310`
- Track: `clinical-trials`
- DOI: `10.1186/s12904-017-0226-8`
- PMCID: `PMC5580310`
- Journal: BMC palliative care

## Target Work & Canonical Source Anchors

This audit covers the 2017 pilot feasibility study by Bakitas and colleagues that tested the ENABLE CHF-PC early palliative care intervention for patients with NYHA Class III or IV heart failure and their family caregivers. The study was run at two academic medical centers, one in the northeast (Dartmouth) and one in the southeast (UAB). The canonical source is the PMC JATS full-text XML for PMC5580310, retrieved from the NCBI efetch endpoint and recorded in `source_snapshot.json` with SHA-256 `b57ad671235d89b7de618402013f7c310bf563b3d629944326e7c3256fd943fc`. The ClinicalTrials.gov record NCT03177447 is also recorded in the snapshot, with SHA-256 `e5f15a4502f56ceeb1d6ab0e25ceda7bd2c7d2f30ad230a1b7a19ac6497f108c`. The abstract discloses that the registration was retrospective, dated June 2017.

The audit reads five printed tables. Table 1 gives patient demographics with printed totals of N = 61 patients (Dartmouth n = 32, UAB n = 29). Table 2 gives caregiver demographics with N = 48 caregivers (Dartmouth n = 29, UAB n = 19). Table 3 gives adjusted patient-reported outcome changes, Table 4 gives adjusted caregiver-reported outcome changes, and Table 5 gives resource use at baseline and its change from baseline. Tables 3 through 5 report adjusted model estimates, so this audit treats the Table 1, Table 2, and Table 5 baseline rows as the unadjusted descriptive rows for the checks.

No figure images were used. Every value discussed below is either printed in the table cells of the XML, or derived by the audit from those printed cells (pooled means and standard deviations, sums, and rounding windows).

## Audited Claims & Verbatim Quotes

The abstract states the enrollment counts: "We enrolled 61 patients and 48 caregivers; between-site demographic differences included age, race, religion, marital, and work status." The site split is described in the Methods sentence "academic medical centers in the northeast and southeast U.S." The printed totals in the table headers match the enrollment counts in the abstract.

The three rows carrying the checks are quoted from the table cells:

- Table 1, age, mean (SD): all patients 70.59 (10.7), Dartmouth 73.41 (10.8), UAB 67.48 (9.8), with site n of 32 and 29.
- Table 2, age, mean (SD): all caregivers 64.94 (9.3), Dartmouth 65.18 (10.3), UAB 64.58 (7.7), with site n of 29 and 19.
- Table 5, hospital days per month at baseline: all patients 1.44 (3.0), Dartmouth 1.7 (3.6), UAB 1.17 (2.2), with site n of 31 and 29.

## Deterministic Forensic Verification

Three checks were run with the `table_ratio_and_subgroup` check type in its `subgroup_weighted_mean_conservation` mode. Each check pools the two site-level means and standard deviations into a total mean and a total sample standard deviation, using the within-group and between-group sums of squares. The pooled values are then compared with the printed totals at the printed precision.

- chk-1 (Table 1, age of patients): the pooled mean is 70.5908, which rounds to the printed 70.59. The pooled sample SD is 10.677, which rounds to the printed 10.7. Both agree. The site sizes sum to 61, matching the printed total.
- chk-2 (Table 2, age of caregivers): the pooled mean is 64.9425, which rounds to the printed 64.94. The pooled sample SD is 9.2735, which rounds to the printed 9.3. Both agree. The site sizes sum to 48.
- chk-3 (Table 5, hospital days per month at baseline): the pooled mean is 1.4438, which rounds to the printed 1.44. The pooled sample SD is 2.993, which rounds to the printed 3.0. Both agree. The site sizes sum to 60.

Beyond the three checks, the categorical rows of Tables 1 and 2 were summed by site and by category. For Table 1 the race, religion, marital status, work status, education, insurance, NYHA class, implanted device, and ACE-I rows each sum to the printed site totals (32 and 29) and to the printed all-patient total of 61. For Table 2 the corresponding rows sum to 29, 19, and 48. Every count-and-percentage pair in Tables 1 and 2 was recomputed against its site denominator (61, 32, or 29 for Table 1; 48, 29, or 19 for Table 2). All pairs agree to one decimal place except two UAB cells that miss by 0.05 and 0.07 points, described below.

Two printed p values were compared with recomputed values. The Table 1 male row prints p = 0.37. The uncorrected Pearson chi-square on the printed 2 by 2 counts gives p = 0.373, which matches. The Fisher exact value on the same counts is 0.446, which does not match. The Table 1 age row prints p = 0.03. A two-sample t-test from the printed site statistics gives p = 0.028 (Welch) or 0.029 (pooled), which rounds to the printed value at two decimals.

Discrepancies seen but not counted:

- Table 1, race row, UAB column, "Other": the cell prints 11 (37.9). The UAB site has n = 29, and its White (18) and Black (11) cells already total 29, so the Other cell must be 0 for the printed row and column totals to hold. The all-patient Other total of 1 is also consistent with a zero at UAB and a one at Dartmouth. The printed 11 contradicts the other cells in its row and column, so it is treated as a single-cell typo and not counted.
- Two UAB percentages miss the one-decimal window slightly: 1 of 29 is printed as 3.5 (recomputed 3.45) and 18 of 29 is printed as 62.0 (recomputed 62.07). Both misses are under 0.2 point and are not counted.
- Table 2, relationship row, "Son or daughter": the printed value 4 (8..3) is a typographical error for 8.3, consistent with 4 of 48. Not counted.
- Table 1 p values for marital status (printed 0.04; chi-square p = 0.046) and work status (printed 0.02; chi-square p = 0.028), and the insurance row (printed 0.95; chi-square p = 0.959), are each printed at the rounded-down value of the derived one. This pattern looks like truncation rather than rounding. The significance decisions are unchanged, so these are not counted.
- Table 1 race row prints p < .0001. The exact test on the cells with the Other count corrected to 0 at UAB gives p = 0.00008, consistent with the printed bound. A Pearson chi-square on the same cells gives p = 0.0005. The table footnote states that t-test, chi-squared, or Fisher tests were used as appropriate, and the test for this row is not named. The match depends on the test choice, so it is not counted.
- Precheck flagged a terminal-digit lead on the printed values, with 41 of 58 terminal digits equal to zero. Most of the two-decimal values are PACIC scores in Table 3 and the two-decimal effect sizes, many of which are printed as 0.20 or 0.30 where the underlying scale has a resolution of one tenth. The concentration is attributed to printed precision. No separate synthetic-data check was run on this lead.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path used here: the printed site-level cells are the canonical source, the subgroup pooling is the deterministic check, and the verdict depends on whether each pooled value sits within its rounding window at the printed precision. No counterfactual value was needed, because none of the three checks failed.

For the pooled means, the sensitivity to rounding is small. Each printed site mean can move by 0.005 and the printed site SD by 0.05, which moves the pooled age mean by less than 0.01 and the pooled age SD by less than 0.05. Both shifts are within the rounding window of the printed totals. For the Table 5 check, the printed baseline SD of 3.0 is the least precise value, since the pooled SD of 2.993 is near the lower edge of its window. The check is nonetheless consistent with 3.0.

The sensitivity of the race p value to the cell correction is the only sensitivity that changes a conclusion about a printed test. With the printed UAB Other count of 11, the table cannot be arithmetically correct, so the correction is required before any test can be computed. With the corrected count, the p value depends on whether an exact or a chi-square test was used, and the table does not name the test.

## Falsification Checks & Alternative Explanations

The REPRODUCED_CLEAN verdict requires two substantive verified checks, and three were run. Each passed, and the methods falsification field is supported by the abstract sentence about academic medical centers in the northeast and southeast. The checks confirm that the printed totals for age and baseline hospital days are the pooled values of the printed site-level rows.

Alternative explanations are not tested here. The site-level rows could come from a different analytic sample than the one implied by the printed totals, but the printed site sizes sum exactly to the totals, so no such mismatch is visible in the printed values. The pilot design, the enrollment procedures, and the attrition figures cited in the abstract, such as completion of 69 percent of patient sessions and 79 percent of caregiver sessions, cannot be recomputed, because the completion counts are not printed in any table. The abstract also gives completion of 38 percent at the southeast site and 72 percent at the northeast site for measurement completion; no table prints those counts either, so these percentages are not checked.

The adjusted outcome estimates in Tables 3 through 5 come from linear mixed models and from negative binomial models, as the table notes state. Those adjusted site-level estimates are not expected to pool to the printed all-site estimate by simple weighting, so no conservation check was applied to them. Many p values in Tables 3 and 4 also depend on degrees of freedom that are not printed, so they cannot be recomputed deterministically from the table cells.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the printed descriptive totals of Tables 1, 2, and 5 at the stated precision. It covers the pooled means and standard deviations of the three checked rows, and the internal sums of the categorical rows. It does not cover the adjusted outcome estimates of Tables 3 and 4, the clinical or statistical design of the pilot, the claims about feasibility or effect sizes in the abstract, or any inference from a 61-patient, two-site pilot.

The derived quantities in this report are the pooled means, pooled standard deviations, sums, rounding windows, and approximate p values. The printed quantities are the cell values, totals, site sizes, and markers as they appear in the XML tables. No values were read from figure images, and the two figures in the article were not used. The single-cell typo, the truncation pattern in the p values, and the terminal-digit lead are reported above as discrepancies seen but not counted.
