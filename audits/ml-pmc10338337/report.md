# Audit Report: Health system-scale language models are all-purpose prediction engines.

- Work ID: `ml-pmc10338337`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-023-06160-y`
- PMCID: `PMC10338337`
- Journal: Nature (2023)

## Target Work & Canonical Source Anchors

The audited paper introduces NYUTron, a BERT-style language model pretrained on clinical notes from the NYU Langone Health System and fine-tuned for readmission, in-hospital mortality, length-of-stay, insurance denial and comorbidity-index tasks. It also reports a single-arm prospective trial of the readmission model run from January to April 2022.

The canonical source is the PMC JATS XML for PMC10338337, retrieved from NCBI E-utilities (`pmc_pmc10338337`, `jats_xml`, SHA-256 `6f5aea09d2cd97e9f3ec3b57e00e1a2741b8a2dd9b07c8774618076675b4e095`). Every quoted passage below was matched against that cached XML. The two extended-data tables in the XML contain captions only; no table cells are printed in the cached source, so every number checked here comes from running text. The Supplementary Information and the source data were not retrieved, so the supplement's definitions of cohorts and labels are unavailable.

## Audited Claims & Verbatim Quotes

The prospective trial paragraph states: "In this period, there were 29,286 discharged encounters, with 3,271 patients (11.17%) returning within 30 days. NYUTron predicted 2,692 of the 3,271 readmissions (82.30% recall) with 20.58% precision."

The mortality and length-of-stay comparison states: "To assess the condition of the readmitted patients who were correctly predicted ( n = 3,298 ), we compared their in-hospital mortality rate and length of hospitalization with that of patients" and, in the same section, "the readmitted patients caught by NYUTron from January to April 2022."

The deployment dataset description states: "From January to April 2022, every time a discharge note was signed by a physician, the note was sent to our custom inference engine for NYUTron's prediction."

The temporal-split paragraph states: "the random test AUC was 84.13%, whereas the temporal test AUC was 80.2%," and the model comparison paragraph gives a "median AUC of 79.87% +/- 0.17%" for NYUTron on the temporal split.

The dataset overview states that each fine-tuning set "contains 1–10 years of inpatient clinical notes (55,791–413,845 patients, 51–87 million words)". The Methods state that the insurance denial dataset "contains 54,563 patients, 55,791 notes and 51,270,256 words".

## Deterministic Forensic Verification

Four checks were sealed. Two are contingency checks that reproduce printed percentages from printed counts and both pass. Two are matched-claim checks, one on the number of correctly predicted readmitted patients in the same window and one on the patient count of the smallest fine-tuning dataset. Both fail.

- `chk-1` (contingency, REPRODUCED_CLEAN): 3,271 / 29,286 = 11.169%, printed 11.17%. Within the half-unit of the printed two decimals.
- `chk-2` (contingency, REPRODUCED_CLEAN): 2,692 / 3,271 = 82.299%, printed 82.30%. Within the half-unit of the printed two decimals.
- `chk-3` (claim_consistency, matched, CLAIM_CONSISTENCY_MISMATCH): 2,692 (trial paragraph) against 3,298 (mortality and length-of-stay paragraph). Both are described as readmitted patients correctly predicted by NYUTron in January to April 2022. The gap is 606. The kernel tolerance for integer counts is one unit, so the mismatch is detected.
- `chk-4` (claim_consistency, matched, CLAIM_CONSISTENCY_MISMATCH): 55,791 patients (Results overview and Fig. 1 caption) against 54,563 patients (Methods) for the insurance denial dataset. The Methods print 55,791 as the note count of that dataset.

Printed values that were not sealed, with reasons:

- Precision of 20.58% (prospective trial). The number of positive predictions is not printed, so the denominator cannot be bound. The implied figure is derived, not checked: 2,692 / 0.2058 is about 13,081 predicted positives, with a range of about 13,077 to 13,084 across the printed rounding.
- Temporal-split AUC of 80.2% (`Results, temporal split paragraph`) against the median of 79.87% +/- 0.17% for the same split. The gap is 0.33 percentage points, which is larger than the 0.055 combined half-unit tolerance. The 80.2% value is not labelled as a median across runs or as a single run, so the two values cannot be treated as the same quantity. Not sealed because the aggregation is not stated.
- Improvements of 5.36%, 7.43% and 12.3% over structured baselines. The baseline AUC values are not printed in the text, so the relative gains cannot be recomputed.
- Welch t-test results for mortality and length of stay. No statistic, mean or p-value is printed in the text.
- The 29,286 encounters in the trial paragraph and the 29,287 notes in the deployment dataset description differ by one. A gap of one unit is inside the integer tolerance, so it is recorded here and not sealed.
- The dataset overview gives an upper bound of 87 million words. The Methods give the readmission dataset 487,395,462 words and the mortality and length-of-stay datasets 484,467,141 words. The two passages disagree by about 400 million words. The range is printed in millions and the counts in full, so the values could not be bound to one unit and this is recorded without a sealed check.
- The Methods say the comorbidity dataset is smaller because 22% of encounters had no ICD codes. The printed note counts, 403,579 against 469,162, give a 14.0% reduction. The paper does not say these counts are the basis of the 22%.
- The physician-panel figures (61%, 50%, 27% of 100) are integer percentages of n = 100 and reproduce by construction, so they were not counted as checks.

Near-threshold rows: `chk-1` and `chk-2` both reproduce within the half-unit of the printed precision; `chk-1` lies 0.0042 percentage points from the lower rounding edge and 0.0058 from the upper edge. The 606 gap in `chk-3` is far from the threshold, so the finding does not depend on rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in `chk-3` is a count reported for the same population and window in two places. Taking the trial count of 2,692 as correct, the comparison paragraph's 3,298 is 606 higher and also exceeds the 3,271 total readmissions printed for the window by 27. If the 3,298 count is correct, the trial paragraph's 2,692 and recall of 82.30% would require a different denominator or definition, which the main text does not state. Neither printed value is adjusted in the text.

For the two passing checks, the printed values reproduce from the printed counts under the printed denominators, with no alternative denominator needed. Recall is 2,692 / 3,271 = 82.2990%, which rounds to 82.30 at two decimals. The readmission rate is 3,271 / 29,286 = 11.1692%, which rounds to 11.17.

For `chk-4`, the note count appears where a patient count is stated. The other end of the range, 413,845, is the patient count of the readmission dataset. The model results do not use this range.

The headline impact is marked unclear. The recall and readmission rate reproduce, but the 3,298 count feeds a mortality and length-of-stay comparison whose test results are not printed, so its effect on that comparison cannot be assessed from the main text.

## Falsification Checks & Alternative Explanations

For `chk-3`, the alternatives considered were these. First, the two passages describe different cohorts. Both say January to April 2022 and both describe NYUTron's correctly predicted readmitted patients, so the text does not separate them. Second, the counts use different units, such as encounters rather than patients. The paper labels both counts as patients, and the trial paragraph ties its counts to encounters, so this reading is not supported by the paper's own labels. Third, the 3,298 count reflects a definition in the Supplementary Information. That supplement was not retrieved, so this possibility is recorded and not cleared. The check therefore remains a sealed finding, provisional on the supplement.

For the two passing checks, the deployment passage confirms that every discharge note in January to April 2022 was scored, which is the population the printed denominators describe. The denominators were not altered to fit the percentages.

The precision and temporal-AUC discrepancies in the list above are not sealed because a claim-level comparison needs the unstated quantity. Each is reported with the reason it could not be bound.

A physician-review passage describes 100 readmissions as "successfully identified by NYUTron," while the sampling method draws 10 cases per department with the lowest predicted probabilities. The two statements are not reconciled in the text. No printed quantity tests this, so it is listed and not sealed.

## Limitations & Scope of Verdict

The verdict covers only the numerical statements in the cached main text and the two extended-data table captions. The extended-data tables print no cells in the cached XML, so no table values were tested. The Supplementary Information, the source data and the Welch test outputs were not retrieved. Results that depend on those are reported as unsealed.

The findings in `chk-3` and `chk-4` are count inconsistencies between passages of the text. They do not test whether the model's performance is valid, and they do not test the clinical or operational conclusions of the paper. The headline impact is recorded as unclear for that reason.

The checks use only printed numbers and the printed denominators. No re-training, re-scoring or access to the NYU Langone data was possible, and no such analysis was attempted.
