# Audit Report: A deep learning algorithm to predict risk of pancreatic cancer from disease trajectories.

- Work ID: `ml-pmc10202814`
- Track: `ml-compbio`
- DOI: `10.1038/s41591-023-02332-5`
- PMCID: `PMC10202814`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc10202814` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10202814&retmode=xml` (SHA-256: `b6b6f9a6129beda37c4bc882333622f404b8da654e1a26d53139ffbcd13ed70e`)

The paper trains machine learning models (recurrent, Transformer, multilayer perceptron and bag-of-codes models) on sequences of ICD diagnosis codes from two cohorts: the Danish National Patient Registry (DNPR) and the US Veterans Affairs Corporate Data Warehouse (US-VA CDW). The outcome is pancreatic cancer (PC) occurrence within prediction windows of 3, 6, 12, 36 or 60 months. Patient records are split randomly 80/10/10 into training, development and test sets. The only table in the JATS source is Table 1, which gives cohort characteristics: total patients, sex split, median disease codes per patient, median trajectory length, median age at PC diagnosis, and disease-code counts in four windows before diagnosis.

The counts that the text states are: 8,110,706 DNPR patients, of whom 23,601 carried the ICD-10 code C25 and 14,720 the ICD-8 code 157, with 23,985 positive patients after the length filter; 6.2 million DNPR patients after standard filtering; a US-VA sample of 2,975,110 drawn from 15,933,326 patients; a final US-VA dataset of 1,948,209 patients including 3,418 with pancreatic cancer; and, in Results, 3.0 million US-VA training patients including 3,864 PC cases. The publication timeline and editorial metadata are recorded in `proof.json`. No retraction, expression of concern or PubPeer notice was flagged by precheck.

## Audited Claims & Verbatim Quotes

The Table 1 block for the Danish and US-VA general cohorts reads, in the JATS source: "Total n patients 8,110,706 2,962,383 Male (%) 4,030,504 (49.7%) 2,538,762 (85.7%) Female (%) 4,080,202 (50.3%) 423,621 (14.3%)". The PC cohort block reads: "Total n patients 23,985 3,869 Male (%) 11,880 (49.5%) 3,741 (96.7%) Female (%) 12,105 (50.5%) 128 (3.3%)". These four printed sex splits are the audited claims. Each is an exhaustive two-part split of a printed total, and each carries printed percentages.

The Methods give the Danish filter in these words: "The DNPR dataset comprised a total of 8,110,706 patients, of whom 23,601 had the ICD-10 pancreatic cancer code C25 and 14,720 had the ICD-8 pancreatic cancer code 157." They give the post-filter positive count as "23,985 (82% ICD-10 and 18% ICD-8)". For the US-VA cohort they state "we randomly sampled a subset of approximately 3 million patients (2,975,110)" and "This resulted in a final VA dataset of 1,948,209 patients total, including 3,418 patients with pancreatic cancer". Those last two Methods statements are not the same population as Table 1's US-VA column, and that difference is treated in the falsification section below.

## Deterministic Forensic Verification

Rows run: 4. Rows sealed as substantive checks: 4, each a `claim_consistency` flow check (exhaustive disjoint counts in a shared unit, with the printed total as the reported total). The kernel tests exact equality, so every count-sum check has zero tolerance. Results:

- C01, Danish all patients: 4,030,504 + 4,080,202 = 8,110,706. Matches printed total exactly.
- C02, US-VA all patients: 2,538,762 + 423,621 = 2,962,383. Matches exactly.
- C03, Danish PC cohort: 11,880 + 12,105 = 23,985. Matches exactly.
- C04, US-VA PC cohort: 3,741 + 128 = 3,869. Matches exactly.

The printed percentages were recomputed by hand from the counts, not by the kernel. Derived values (printed in parentheses), in order of the four rows: Danish male 49.6936 (49.7), Danish female 50.3064 (50.3); US-VA male 85.7000 (85.7), US-VA female 14.3000 (14.3); Danish PC male 49.5310 (49.5), Danish PC female 50.4690 (50.5); US-VA PC male 96.6917 (96.7), US-VA PC female 3.3083 (3.3). Every printed percentage reproduces at one decimal place. No row misses its rounding bound. The closest derived value differs from its printed value by 0.031 points, and no row sits within 0.2 points of a rounding boundary in a way that would need a note.

Sibling rows of Table 1 were checked for applicability. The four pre-PC disease-code windows have no printed total, so no conservation check is possible; their sums are 641,428 (Danish) and 1,467,613 (US-VA), reported for reference only. The median rows cannot be summed. No sibling conservation check failed.

Discrepancies seen and not counted (kept out of `checks`):

- US-VA cohort counts. Table 1 gives 2,962,383 US-VA patients and 3,869 PC cases. The Methods give a final dataset of 1,948,209 patients with 3,418 PC cases. The Results give "3.0 million patients, including 3,864 pancreatic cancer cases" for training, and the abstract gives "3 million patients (3,900 cases)". The differences are 451 cases (3,869 minus 3,418), 5 cases (3,869 minus 3,864), and 1,014,174 patients (2,962,383 minus 1,948,209).
- Danish population. The Results and abstract give 6.2 million and 6 million patients after filtering; Table 1 and the Methods give 8,110,706.
- Not recomputable: the AUROC values (0.879 with interval 0.877 to 0.880; test-set 0.775 with interval 0.772 to 0.778), the relative-risk values (104.7 for the 36-month window at N1000; 80.4 at N1000 on the test set), and the bootstrap intervals (200 resamples). The paper does not print the test-set positive counts, window counts, or predictions these need.
- ICD split. The stated 82% and 18% split of 23,985 implies ICD-10 between 19,548 and 19,787 and ICD-8 between 4,198 and 4,437, given rounding. Both ranges sit below the pre-filter counts (23,601 and 14,720). Consistent, so no check was run.

Counts: 4 rows run, 4 sealed as substantive. The Table 1 US-VA discrepancy above is the only row that does not reconcile across sections, and it is not scored (see the falsification section).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The diagram shows the three-stage path: printed counts, the four sum reconciliations, and the discrepancy that was reported but not scored. The sensitivity of each check follows from its tolerance. For a count-sum flow check the kernel flags a row whenever the sum differs from the printed total at all, so a single-patient change in any part would be detected. For the percentages, which are one-decimal printed values with a half-unit of 0.05 points, a row would be flagged only when the derived and printed values differ by more than two half-units, that is, by more than 0.10 points. The largest derived-minus-printed gap is 0.031 points, so no percentage row is near that threshold.

A one-patient change in the Danish male count would move the printed percentage by 0.0000123 points (100 divided by 8,110,706). The change would not alter the printed one-decimal percentage. It would still break the exact count sum. This is why the sum check, not the percentage check, carries the reconciliation.

For the US-VA case count, the counterfactual that would reconcile Table 1 with the Methods is a Table 1 denominator equal to the pre-exclusion sample rather than the final dataset. That reading would need 451 PC cases and 1,014,174 patients excluded between the sample and the final dataset. The Methods name the exclusions (short trajectories and unclear cancer status) but do not print their counts, so the reading cannot be verified from the paper. The Results figure of 3.0 million training patients, by contrast, cannot be the 80% training share of the final dataset, which would be about 1,558,567 patients.

## Falsification Checks & Alternative Explanations

Each sealed check carries the `methods_quote` required for REPRODUCED_CLEAN. For C01 the quoted Methods text states the Danish total of 8,110,706 patients. For C02 the quoted text gives the US-VA sample of 2,975,110. For C03 the quoted text gives the 23,985 post-filter positives. For C04 the quoted text gives the final US-VA dataset of 1,948,209 patients with 3,418 PC cases; this quote is the basis for the discrepancy noted above, not for a passing check.

Alternative explanations checked for the four sum checks:

- Sex categories not exhaustive. The paper prints only male and female. The sums match the printed totals exactly, so no unexplained category is indicated by the table.
- A different percentage denominator. The printed percentages match the printed totals, so the same denominator is used throughout each block.
- Denominator for the general block. Table 1 does not say whether its general block is pre- or post-filter. This does not affect the four sum checks, which test internal arithmetic only.

The US-VA discrepancy has one plausible benign reading: Table 1 describes the pre-exclusion sample. That reading is not ruled out, so the discrepancy is not scored. The same applies to the Danish 6.2 million versus 8,110,706 difference, which the Methods explain in part through the phrase "after standard filtering".

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to the arithmetic of the four printed sex splits in Table 1. It is not a judgment on the model's validity, its discrimination, or its clinical utility. The audit did not recompute AUROC, bootstrap intervals, or relative-risk values, because the paper does not print the test-set counts they depend on. The supplementary tables, the Extended Data figures and the code repository were not examined. The Danish and US-VA cohort definitions, the flow chart in Extended Data Fig. 3, and the exclusion counts were read only from the Methods text. The verdict does not extend to any claim that the Table 1 US-VA column describes the training or test population. That claim is open because the paper's own counts differ across sections, and those differences are reported above without scoring.
