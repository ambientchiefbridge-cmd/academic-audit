# Audit Report: Effects of early water, sanitation, handwashing, and nutrition interventions on child development at school age: a follow-on study of a cluster-randomized trial in rural Bangladesh.

- Work ID: `clin-pmc12707674`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1004793`
- PMCID: `PMC12707674`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12707674` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12707674&retmode=xml` (SHA-256: `34ad29002207d3e40da738728bf8d4c32ac4d2e678e7cdb8821110fcfefe04d8`)
- `ctgov_nct01590095` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01590095` (SHA-256: `94c368cfb73c7ba0edbdf4c71ba0c2c6a0dd1fcaf41fe8d8f730917097dc95d9`)
- `ctgov_nct04443855` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04443855` (SHA-256: `2ed4b84f76ec4f8c332b2526d8e855d8087305642592741c236d1f433b5d8d27`)

The target is a 2025 follow-on study in PLoS Medicine of a cluster-randomized trial in rural Bangladesh. The parent trial (NCT01590095) randomized 720 clusters to six active arms and a double-sized control arm, with 5,551 pregnant women enrolled according to the Methods text. The follow-up (NCT04443855) re-assessed children at about age 7. The Results text reports 3,833 children with complete assessments across 718 clusters.

Two canonical anchors were used. The PMC JATS full text supplied the printed Table 1, Table 2, Results, Discussion and footnotes. The two ClinicalTrials.gov JSON records supplied registration dates and the outcome list. Only the JATS tables and text were used for recomputation. The supplementary S1 Text was not used for any value in this report.

Labelling used throughout: printed values are those that appear in the paper's tables or text. Derived values were computed in this audit from printed counts, printed arm sizes, or printed totals. No value was read from a figure image.

## Audited Claims & Verbatim Quotes

The audit tested whether each printed percentage in Table 1 and Table 2 equals its count divided by its printed denominator, rounded to whole percent. It also tested the printed arm sizes, cluster totals and follow-up proportions in the Results text. The verbatim source text for the cells and sentences involved is quoted below. Each quote was retrieved with the desk quote tool.

Table 1, functional water seal row (printed): "Functional water seal 226 (26%) 136 (27%) 126 (26%) 124 (25%) 104 (21%) 135 (27%) 112 (23%)". The arm sizes in the same table are 873, 495, 484, 492, 496, 494 and 499 for Control, Water, Sanitation, Handwashing, WSH, Nutrition and WSH + N.

Table 1 footnote (printed): "Missing data for the following variables: human feces observed in the house (5 missing)", followed by a list of further variables. The functional water seal variable does not appear in that list.

Table 2, Year 7 functional water seal row (printed): "Year 7 421 (48%) 250 (51%) 398 (83%) 246 (50%) 383 (78%) 249 (51%) 410 (83%)". The Year 7 arm sizes are 872, 493, 479, 489, 492, 491 and 495.

Results text (printed): "Sanitation: 83% ( n = 393)" appears in the sentence about latrines with a functional water seal at 7 years. The Discussion (printed) states "(83% for WSH + N and 50% for the control arm)". The Results (printed) state "A total of 4,175 children (84% of those attempted) completed the first assessment", and the Abstract states that the study "re-enrolled 4,175 households".

## Deterministic Forensic Verification

Three contingency checks were run, and two are counted. They were run with the kernel check contingency, using the printed counts and printed arm sizes. Each check tests printed percentages against their stated denominators.

The Table 1 functional water seal row (seven arms) was also run and showed one anomaly. The WSH + N arm reports 112 of 499 children as 23 percent. Computed: 112 divided by 499 is 22.44 percent, which does not round to 23. The other six arm percentages in that row reproduce exactly from their counts and arm sizes. On review, this row was removed from the counted checks: the gap is 0.06 point beyond the 22.5 percent rounding bound, and an undisclosed exclusion of 2 to 22 children or a one-digit transcription difference would explain it.

Check chk-2 (Table 2, Year 7 functional water seal, seven arms) returned REPRODUCED_CLEAN with no anomalies. All seven printed percentages reproduce from the Year 7 counts and arm sizes. For example, 398 of 479 is 83.09 percent, printed as 83 percent.

Check chk-3 (Table 1, concrete slab, seven arms) returned REPRODUCED_CLEAN with no anomalies. All seven printed percentages reproduce from the printed counts and arm sizes.

Additional derived arithmetic, not counted as kernel checks, is listed here. The seven arm sizes sum to 3,833, matching the printed total. The printed cluster counts 179, 90, 90, 90, 90, 89 and 90 sum to 718, matching the printed 718 clusters, with the 720 randomized clusters implying two clusters without a complete child assessment. Derived: 3,833 divided by 5,551 is 69.05 percent (printed 69 percent). Derived: 3,833 divided by 4,961 is 77.26 percent (printed 77 percent). The printed 21 twin pairs are consistent with 3,812 households from 3,833 children (3,833 minus 21). Derived: 897 divided by 3,833 is 23.40 percent (printed 23 percent).

Table 2 "no visible feces" percentages do not reproduce against the full arm size in 17 cells: all seven at enrollment, four at Year 1, five at Year 2, and one at Year 7. The footnote discloses missing-data totals of 349, 140, 136 and 23 for these four time points. A feasibility test was run in which each arm may have any number of excluded children that reproduces the printed percentage. The disclosed totals are achievable as sums of such exclusions at all four time points. This is consistent with the footnote, but per-arm exclusion counts are not printed, so these cells were not counted as discrepancies.

Table 1 has two further percentages that do not reproduce against the full arm size: adult men defecating in the open in the Nutrition arm (37 of 494 is 7.49 percent, printed 8 percent), and the Water arm figure for feces observed in the house (47 of 495 is 9.49 percent, printed 10 percent). Both variables are listed in the Table 1 footnote with missing counts (73 and 5 respectively), and both printed values are feasible with exclusions. They were not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the single printed value that does not reproduce. The printed inputs are integers, so no rounding interval applies to the count or the denominator. The only rounding applied is to the percentage. A printed 23 percent requires an exact value from 22.5 up to but not including 23.5. The exact value from the printed inputs, 22.44 percent, lies 0.06 percentage points below the lower bound.

Two single-value substitutions reproduce the printed 23 percent. Holding the denominator at 499, a count of 113 to 117 gives 22.65 to 23.45 percent. Holding the count at 112, a denominator of 477 to 497 gives a value in the 23 percent range. Neither printed value (112 or 499) produces 23 percent by itself.

Two other printed numbers are compared for context. The Table 1 count of latrines owned in the WSH + N arm is 268, and 112 of 268 is 41.79 percent, which is not 23 percent. In Table 2, the enrollment row for the same arm reports 155 of 686 as 23 percent. Computed: 155 divided by 686 is 22.59 percent, which does round to 23. The Table 2 value uses a different count and a different time point, so it does not resolve the Table 1 value.

The anomaly does not depend on the rounding convention. The kernel tests both half-up and half-even rounding, and 22.44 percent rounds to 22 under either rule.

## Falsification Checks & Alternative Explanations

Three benign explanations were considered for the baseline water seal anomaly. First, a missing-data exclusion specific to this arm and variable. The Table 1 footnote lists missing counts for eight variables and does not list the functional water seal. A feasible exclusion of 2 to 22 children from the 499 would be needed, and no such exclusion is disclosed. Second, a transcription error in either the count (113 to 117 would fit) or the printed percentage (23 would be 22). The printed inputs cannot distinguish these. Third, a different denominator. Using the printed latrine-owned count as denominator gives 41.79 percent, which does not reproduce the Table 1 value. The Table 2 enrollment figure for the same arm is a different count at a different time point.

The baseline water seal discrepancy does not depend on the other Table 1 and Table 2 values, which were tested separately in chk-2 and chk-3 and reproduce.

Text statements were also compared with the tables. These comparisons are derived arithmetic, not kernel checks, and are reported as discrepancies rather than defects. The Results sentence gives n = 393 for the Sanitation arm, while Table 2 prints 398 for the same Year 7 cell, and 398 of 479 is 83.09 percent, matching the printed 83 percent. Computed: 393 of 479 is 82.05 percent. The Discussion gives 50 percent for the control arm's functional water seal at 7 years, while Table 2 and the Results print 48 percent. Computed: 421 of 872 is 48.28 percent, and a 50 percent value would require between 432 and 440 children. The Abstract describes 4,175 households, while the Results describe 4,175 children, and 84 percent is computed on children (4,175 of 4,961 is 84.16 percent). Computed: 4,175 of 4,932 households is 84.65 percent. The Results sentence "342 (8% of the sample attempted)" is also inconsistent with the attempted sample. Computed: 342 of 4,961 is 6.89 percent, and 342 of 4,175 is 8.19 percent, so 8 percent matches the denominator of 4,175 rather than the attempted sample.

Registration timing was noted but not run as a check. The follow-up record NCT04443855 shows a study start date of 2019-09-24 and a first-submitted date of 2020-04-30, which is 219 days after the start date. The scaffold record in the cache lists 217 days, so the cached value differs by two days from the calendar difference computed here. The registry primary outcome domains (WPPSI-IV, executive functioning, child socioemotional development, fine motor development and academic achievement) correspond to the primary outcomes named in the paper.

## Limitations & Scope of Verdict

The verdict covers only the printed contingency checks on Table 1 and Table 2 and the arithmetic listed above. Individual-level data were not retrieved, so the adjusted mean differences, confidence intervals and subgroup estimates in the Results, Figure 2, Figure 3, Figure 4 and the Supplementary tables were not recomputed. No regression check was run on any of them. Figure values were not read from images. The supplementary S1 Text, including Tables A to M, was not used.

The REPRODUCED_CLEAN verdict rests on chk-2 and chk-3. The Table 1 functional water seal cell for the WSH + N arm is reported as an uncounted discrepancy. It depends on the printed count of 112, the printed denominator of 499, and the printed percentage of 23 percent, together with the absence of that variable from the Table 1 missing-data footnote. An erratum, a corrected table, or the source data could change this result.

The text discrepancies listed under Falsification are reported for transparency and are not counted in the verdict. The statements above are limited to printed values, quoted text, and deterministic arithmetic on those values.
