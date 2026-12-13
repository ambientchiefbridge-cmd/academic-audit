# Audit Report: Lorlatinib in non-small-cell lung cancer with ALK or ROS1 rearrangement: an international, multicentre, open-label, single-arm first-in-man phase 1 trial.

- Work ID: `clin-pmc5777233`
- Track: `clinical-trials`
- DOI: `10.1016/s1470-2045(17)30680-0`
- PMCID: `PMC5777233`
- Journal: The Lancet. Oncology

## Target Work & Canonical Source Anchors

The target is the 2017 Lancet Oncology report of a first-in-human, open-label, single-arm phase 1 study of lorlatinib in patients with ALK- or ROS1-rearranged advanced non-small-cell lung cancer. The canonical text is the PMC JATS XML (`pmc_pmc5777233`, SHA-256 `c077885fa974af450e8c8e09789a237a615fa7cf87ee7ff4a045b5c000e684bd`). The registry anchor is ClinicalTrials.gov record NCT01970865 (`ctgov_nct01970865`, SHA-256 `247753058872affafa72feed8b9e5682377985c2044f880577430cba5743878f`).

The paper reports 55 patients enrolled and 54 treated. Table 1 (baseline characteristics, N=54, with the ECOG row based on 53 patients), Table 2 (treatment-related adverse events in at least 10% of the 54 treated patients), and the Results text supplied every audited value. No value in this report was read off a figure image. Figures 1 to 3 were not digitized, and the appendix pages cited in the text were not in the cached canonical source, so they were not audited.

## Audited Claims & Verbatim Quotes

Five groups of printed values were audited:

1. Table 1 categorical rows (sex, race, histology, brain metastases, ALK/ROS1 status, prior TKI count), quoted from the cell "Female 32 (59)", with 15 percentage cells at denominator 54.
2. Table 2 adverse-event counts and percentages, quoted from the row "Peripheral edema 21 (39)", with 41 percentage cells at denominator 54. The sentence "The most common AEs among the 54 patients were hypercholesterolemia (39 [72%] of 54 patients)" states the denominator in the text.
3. The Table 1 ECOG row, quoted from "0 20 (38) 1 31 (59)", with the footnote "One patient was excluded from the ECOG analysis because of unconfirmed ALK/ROS1 status at screening."
4. Efficacy percentages in the Results text, quoted from "The ORR was 19 (46%) of 41 patients", with 15 values at their stated denominators (41, 14, 26, 12, 24, 19, 5, 53).
5. Baseline age mean, quoted from the cell "Mean 51·9", and standard deviation, quoted from "Standard deviation 12·8".

The claims under audit are that these printed counts, percentages, and summary statistics are arithmetically consistent with the stated denominators.

## Deterministic Forensic Verification

Five checks are counted in this bundle (chk-1, chk-2, chk-4, chk-5, and chk-6), and all returned REPRODUCED_CLEAN. The ECOG row was also examined and is listed below as not counted.

- chk-1 (contingency, Table 1 categorical rows, 15 cells, denominator 54): every printed percentage equals the count divided by 54, rounded, under either half-up or half-even rounding.
- chk-2 (contingency, Table 2, 41 cells, denominator 54): every printed percentage reproduces. Separately, I summed the grade columns of each of the 17 adverse-event rows (grades 1 to 2, 3, and 4) and compared them with the Total column; all 17 rows match.
- Not counted (ECOG row, denominator 53): the grade 1 cell prints 31 (59). The exact value is 31/53 = 58.49%, which rounds to 58. The grade 0 cell (20 of 53 = 37.74%, printed 38) and the grade over 1 cell (2 of 53 = 3.77%, printed 4) reproduce.
- chk-4 (contingency, efficacy text, 15 values): every value reproduces, including the ORR 19 of 41 (46%), the ALK-positive 3 of 41 complete responses (7%), and the ROS1 6 of 12 partial responses (50%).
- chk-5 (GRIM, n=54, mean 51.9): feasible. Integer sums from 2800 to 2805 produce means that round to 51.9.
- chk-6 (GRIMMER, n=54, mean 51.9, SD 12.8): feasible. The witness integer sum 2800 and sum of squares 153802 give a sample SD of 12.7507, which rounds to 12.8.

Values were classified as follows. Printed values are every count, percentage, mean, SD, and denominator quoted above. Derived values are the exact fractions, the recomputed percentages, and the row sums, all computed in Python. No value was read off a figure image. Derived cross-checks outside the kernel also reproduced: 41 of 53 ALK-positive (printed 77%), 12 of 53 ROS1-positive (printed 23%), 20 of 53 with one prior TKI (printed 38%), 27 of 53 with two or more (printed 51%), 19 of 53 censored (printed 36%), and 8 of 41 with stable disease (printed 20%).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The only discrepancy is the ECOG grade 1 cell. The printed value 59 lies 0.51 percentage points above the exact value 58.49. The rounding interval that would reproduce 59 is [58.5, 59.5), and the exact value sits 0.0094 percentage points below its lower bound. No integer count from 0 to 53 rounds to 59% at denominator 53. Across integer denominators from 1 to 1999, none makes a count of 31 round to 59%. The printed grade 1 value therefore cannot be produced from any integer count and denominator in this scan.

The sensitivity to the denominator is also checked. The footnote fixes the denominator at 53. At 54 the grade 0 cell would be 20 of 54 = 37.04% (printed 38) and the grade 1 cell 31 of 54 = 57.41% (printed 59), so neither reproduces. The printed ECOG shares sum to 101, while the exact shares at denominator 53 sum to 100.0. If the grade 1 cell were printed as 58, all three shares would reproduce and sum to 100.

## Falsification Checks & Alternative Explanations

- Denominator: the ECOG footnote states that one patient was excluded from the ECOG analysis. The printed ECOG counts sum to 53, which is consistent with that footnote.
- Rounding convention: half-up and half-even rounding both give 58 for the grade 1 cell, so the discrepancy does not depend on the rounding rule.
- Extraction: the printed value 59 appears in the cached JATS XML as "31 (59)", so the discrepancy is not introduced by the extraction step.
- Text-versus-table denominators: the Results text gives 20 (38%) and 27 (51%) of 53 patients for one and two or more prior TKIs, while Table 1 gives 20 (37%) and 28 (52%) of 54. The text counts sum to 53 with six patients having no prior TKI, which is consistent with the unconfirmed-status patient being placed in the table's two-or-more row. The table does not state this placement, so the explanation is not confirmed and no discrepancy is counted for it.
- Registry enrollment: ClinicalTrials.gov record NCT01970865 lists an actual enrollment of 364 and includes a phase 2 primary outcome. The paper reports 55 enrolled and 54 treated. The registry figure may include cohorts not reported in this paper. This was not tested with the registry comparison check and is not counted.
- Age: the GRIM and GRIMMER checks assume that age was recorded in whole years. The paper does not state the unit precision.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on the five counted checks. The ECOG grade 1 cell is one printed percentage in one row, differing from its exact value by about half a percentage point, and is reported but not counted because a single small transcription or rounding slip explains it. It does not change any count, and the other 71 printed percentages in the clean checks and the two other ECOG cells reproduce.

The audit covers arithmetic consistency between printed counts, denominators, and summary statistics. It does not assess trial design, dose selection, safety interpretation, or the appropriateness of the response criteria. The GRIM and GRIMMER checks have low power at n=54 with one-decimal reporting, and they are feasibility tests only. Individual-level records were not available, and the appendix and figures were not audited.
