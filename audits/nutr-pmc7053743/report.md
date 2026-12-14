# Audit Report: Predicting Intensive Care Unit admission among patients presenting to the emergency department using machine learning and natural language processing.

- Work ID: `nutr-pmc7053743`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0229331`
- PMCID: `PMC7053743`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2020 PLOS ONE article (DOI 10.1371/journal.pone.0229331) that trains machine-learning and natural-language models to predict intensive care unit (ICU) admission among patients presenting to two emergency departments: Beth Israel Deaconess Medical Center (BIDMC) and Hospital Beatriz Ângelo (HBA). The canonical source is the PMC JATS XML record for PMC7053743, cached from the NCBI efetch endpoint and identified by the SHA-256 digest in the anchor list above. Every quotation in this report was confirmed against that record with the desk quote tool.

The audit covers Table 1 only. Table 1 reports patient counts and column percentages for each hospital, split into ICU admission and no ICU admission, across sex, triage priority (ESI and MTS categories 1 to 3), vital signs, and an outcome row. The Results text gives the BIDMC cohort size and triage distribution, and those sentences are used as a cross-reference. Table 2 reports model performance with 100-iteration bootstrap intervals. It was not used for any kernel check and is described under limitations.

## Audited Claims & Verbatim Quotes

Four claims were audited. First, the sex and triage counts in each hospital and admission column should sum to the printed outcome denominator. The outcome row reads: "Outcome 3426 (2.8) 117223 (97.2) 1784 (0.8) 234048 (99.2) The table shows number of patients." Second, the parenthesised values should be column percentages, as the table footnote states: "The figures in parentheses are the column percentages within each categorical variable for the respective outcome of admission." Third, the BIDMC cohort size stated in the Results is "leaving a cohort of 120649 triaged patients." Fourth, the Results give shares for that cohort and for the ICU subset: "This cohort was comprised of 7.0% ESI-1, 34.2% ESI-2 and 58.8% ESI-3 patients," and "(3426-2.8%), there were 35.9% ESI-1, 51.5% ESI-2 and 12.5% ESI-3."

The sex rows used were "Female gender 1594 (47) 62502 (53) 757 (42) 130145 (56) Male gender 1832 (53) 54721 (47) 1027 (58) 103903 (44)." The triage rows used were "Emergent (ESI-1, MTS-1) 1231 (36) 7173 (6) 174 (10) 1189 (1) Very urgent (ESI-2, MTS-2) 1766 (52) 39540 (34) 950 (53) 40266 (17) Urgent (ESI-3, MTS-3) 429 (12) 70510 (60) 660 (37) 192593 (82)." Printed values are the integers and one-decimal figures in these quotations. Derived values are the sums, recomputed percentages, and tolerance bands described below. No value was read from a figure image.

## Deterministic Forensic Verification

Eight `supplement_conservation` checks in `denominator_conservation` mode were run through the kernel. Each check tests one mutually exclusive partition against the printed outcome N for one hospital and admission column. There are two partitions per column, sex (two categories) and triage (three categories), across four columns. All eight returned REPRODUCED_CLEAN with zero gap, with declared exclusions set to 0.

For the BIDMC ICU column, the sex counts sum to 1594 + 1832 = 3426 and the triage counts to 1231 + 1766 + 429 = 3426. For the BIDMC no-ICU column the sums are 117223 in both partitions. For HBA ICU they are 1784 and for HBA no-ICU 234048. Each sum equals the printed N, and the outcome row percentages reproduce: 3426 / 120649 = 2.84 percent (printed 2.8), 117223 / 120649 = 97.16 percent (printed 97.2), 1784 / 235832 = 0.757 percent (printed 0.8), and 234048 / 235832 = 99.24 percent (printed 99.2).

Recomputing each printed column percentage from its count and column total gives 19 of 20 integer values that match the printed integer under nearest-integer rounding. The exception is the BIDMC ICU urgent triage cell. The count 429 over 3426 is 12.522 percent, printed as 12. The distance above the rounding interval [11.5, 12.5) is 0.022 points, which is under the 0.2-point threshold, so this is recorded as a discrepancy and not counted. The kernel tolerance for an integer row is 2 x 0.5 = 1.0 point, and 0.522 is inside it. The same column's one-decimal text values reproduce (35.9, 51.5 and 12.5 percent).

The Results cross-reference also reproduces. The BIDMC triage totals across both admission columns are ESI-1 1231 + 7173 = 8404, ESI-2 1766 + 39540 = 41306, and ESI-3 429 + 70510 = 70939. These sum to 120649, the cohort size stated in the Results. Their shares are 6.97, 34.24 and 58.80 percent, which round to the printed 7.0, 34.2 and 58.8.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The partition check reports a gap equal to the sum of the subgroup counts minus the outcome N. Under the kernel, with declared exclusions of zero, every partition has a gap of zero. A one-count change to any cell produces a gap of 1 and the kernel returns an anomaly verdict. This was computed for the first cell of each partition in both directions, for all eight checks. The printed counts therefore reproduce the printed denominators exactly, and no alternative value is needed to reconcile them.

For the printed integer percentages, the kernel flags a row only when the derived and printed values differ by more than 1.0 point. For the BIDMC ICU female cell, printed 47 percent of 3426, a count must lie outside the open interval (1575.96, 1644.48) to be flagged. Counts of 1575 (45.97 percent) or 1645 (48.02 percent) would be flagged, while 1576 (46.00 percent) and 1644 (47.99 percent) would not. The printed count of 1594 (46.53 percent) lies inside the band.

## Falsification Checks & Alternative Explanations

Alternative denominator: the kernel also tests the outcome N minus and plus the declared exclusions. With declared exclusions set to zero, the three denominators coincide. The Results text describes exclusions that occur before the 120649-patient BIDMC cohort, so Table 1 is the post-exclusion data. No missingness category appears in Table 1 for these columns, so no additional exclusion is assumed.

Rounding: the 12 versus 12.522 discrepancy is within the rounding and kernel tolerances described above. A truncation pattern would produce 12 from 12.522, but other cells in the same column round upward (35.931 to 36 and 51.547 to 52), so truncation does not describe the column as printed. The three printed integers sum to 100, and the exact shares also sum to 100.000. This is one possible explanation for the printed value, but the paper does not state a rounding procedure, so it is recorded as an observation only.

Whole-row duplication: none of the five category rows (female, male, and the three triage categories) repeats the values of another row, and the four columns differ in every row, so no cloned-tuple or copy-paste pattern was found.

Table 2: its entries are model metrics (AUROC, AUPRC, AP, specificity, recall, SMR) with bootstrap intervals. The only available check type on those values is interval containment, which is not substantive under the desk rules, and the metrics cannot be recomputed from printed quantities. No Table 2 check was counted.

## Limitations & Scope of Verdict

The verdict covers Table 1 denominator reconciliation, printed-percentage reproduction, and the Results cross-reference to Table 1. It does not evaluate the predictive models, their calibration, the sample-selection logic, the feature set, or the Table 2 performance figures, which require the underlying predictions or data and were not in the cache. The supplementary files were not used. The verdict does not establish whether the study's design is appropriate for its aim.

Printed values are the Table 1 counts, the printed percentages, the outcome-row denominators, the 120649 cohort size, and the Results percentages. Derived values are the partition sums, the recomputed percentages, the rounding intervals, the tolerance bands, the cohort shares, and the one-count counterfactuals. No value was read from a figure image.
