# Audit Report: Addressing Information Biases Within Electronic Health Record Data to Improve the Examination of Epidemiologic Associations With Diabetes Prevalence Among Young Adults: Cross-Sectional Study.

- Work ID: `nutr-pmc11460830`
- Track: `nutrition-epi`
- DOI: `10.2196/58085`
- PMCID: `PMC11460830`
- Journal: JMIR medical informatics

## Target Work & Canonical Source Anchors

- `pmc_pmc11460830` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11460830&retmode=xml` (SHA-256: `6d8a6f106a67693bfbb48eceef6ab54d238168103b9d91c3abe6561575faf20a`)

The paper is a 2024 cross-sectional EHR study of adults aged 18 to 44 years seen at one New York University health system from 2017 to 2019. The printed total sample is 454,612 patients. Table 1 splits the sample into an insufficient-data group (273,576) and a sufficient-data group (181,036). Table 2 splits the naive sample and the sufficient sample into nondiabetic (440,568 naive; 166,992 sufficient) and diabetic (14,044) groups. The audit reads only the printed text and the two tables in the JATS XML. The Multimedia Appendix 1 supplement was not in the cache and was not audited. All figures in the paper were treated as unread, so no value was taken from a figure image.

## Audited Claims & Verbatim Quotes

Table 2 prints, for the naive nondiabetic column, a Duration mean of 14.29 with SD 21.16. The same column's Encounters mean is also 14.29 with SD 21.16. Table 1 prints the total Duration mean as 1.84. The Results text states that "Within the total naïve EHR sample, those who were classified as nondiabetic consistently had lower health care use than those". The audit tested this claim against the printed cells. Table 1 also prints the sample size as 454,612 and states that 39.8% (n=181,036) of patients had sufficient data, which the sample-size checks use as the denominator.

## Deterministic Forensic Verification

Kernel rows run: 12. Kernel rows sealed: 12. Result: 1 `FINDING_CONFIRMED` (`chk-t2-naive-duration-nondiabetic-cell`) and 11 `REPRODUCED_CLEAN`. The 11 clean rows are six count-weighted mean conservation checks (`table_ratio_and_subgroup`, raw means) and five partition checks (`claim_consistency`, mode `flow`).

Arithmetic rows not sealed as kernel checks: every printed percentage in Table 1 (22 count rows, 66 values) and Table 2 (23 count rows, 92 values) was recomputed from its printed count and denominator. All 158 reproduce to the printed decimal. Every Table 2 count row that has a Table 1 counterpart (22 rows) reconciles to the Table 1 total and to the Table 1 sufficient-sample column. The insufficient and sufficient columns sum exactly to the total (273,576 + 181,036 = 454,612), and the race categories sum to the total in both the recorded and the imputed blocks.

Sibling rule for weighted-mean checks. Each conservation check was run on every sibling mean of its table before any was counted. Table 1 Age (32.02 and 32.31, total 32.13), Table 1 Encounters (9.41 and 24.03, total 15.23), and Table 1 Duration (1.53 and 2.31, total 1.84) all pass. Table 2 naive Encounters (14.29 and 44.90, total 15.23) passes. Table 2 sufficient Encounters (22.27 and 44.90, total 24.03) and sufficient Duration (2.26 and 2.87, total 2.31) pass. Table 2 naive Duration (14.29 and 2.87, total 1.84) fails and is the sealed finding. The failure is listed here and is not omitted from the counts.

Rows near a threshold. Table 1 Age: the derived total is 32.1355, with rounding bounds 32.1305 to 32.1405. The printed 32.13 covers 32.125 to 32.135, so the two intervals overlap but the derived value sits 0.0055 above the printed value. The tolerance is 0.01 (twice the half-unit). Table 2 naive Encounters: the derived total is 15.2356, bounds 15.2306 to 15.2406, against a printed 15.23. Both pass, and their gaps (0.0055 and 0.0056) are each a little over half of the 0.01 tolerance. The sufficient-sample Duration check is 0.0027 from its printed value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed total of 1.84 is the count-weighted mean of the naive sample. It is also a weighted mean of the printed subgroup means only if the nondiabetic cell is close to 1.81. Under the printed diabetic cell (2.87, n=14,044) and total (n=454,612), the nondiabetic mean that reproduces 1.84 is 1.8072, with bounds 1.8018 to 1.8125. The printed nondiabetic cell is 14.29, which is about eight times that value.

The printed cell cannot be reconciled by any weighting. Both printed subgroup means (14.29 and 2.87) exceed the printed total 1.84, so any nonnegative weighting of the two values gives a mean of at least 2.87. The lowest allowed value after rounding is 2.865, and the highest allowed printed total is 1.845. The gap between those bounds is 1.02.

The count-weighted mean of the printed cells is 13.94 (bounds 13.93 to 13.94), a gap of 12.10 from the printed total. The tolerance is 0.01, so the gap is about 1,200 times the allowance.

Sensitivity. Two alternative weightings were run through the same kernel. Using the sufficient-sample nondiabetic count (166,992) with total 181,036 gives 13.40, which also fails. The unweighted mean of the two cells is 8.58, which also fails. No single-digit substitution of the digits in 14.29 produces a value in the interval that reproduces 1.84.

## Falsification Checks & Alternative Explanations

Whole-row duplication was checked first. The Table 2 Duration row is not a copy of the Encounters row. Only the naive nondiabetic cell repeats the Encounters tuple (14.29 with SD 21.16). The other cells in the Duration row (2.87 with SD 2.06, 2.26 with SD 1.97, 2.87 with SD 2.06) differ from the Encounters row. Because the row is not duplicated as a whole, the cell is treated as a conservation failure and not as a clone-only finding.

Alternative explanations tested: (a) a different denominator for the nondiabetic cell. Any positive weighting fails, as shown above. (b) A different unit. The sufficient-sample nondiabetic Duration in the same row (2.26) is on the same scale as the total and reconciles. (c) A different population. The naive total in Table 1 uses the same 454,612 patients as the naive columns of Table 2. (d) An averaging scheme. The unweighted mean gives 8.58, which fails. The finding survives each alternative.

Discrepancies recorded but not counted. (1) The Results sentence "consistently had lower health care use" is contradicted by the printed naive nondiabetic Duration cell only. The other Duration and Encounters comparisons in the same paragraph are consistent with the text. (2) The naive nondiabetic Duration SD (21.16) is inconsistent with the total Duration SD of 1.93 in Table 1. This is the same cell as the finding and is not counted separately. (3) Table 1 labels the neighborhood block "Neighborhood coverage" with bands 10%-<20% and 30%-<40%, while the Methods text describes "neighborhood poverty level" with bands ≥30%. The counts sum to the total, so the label difference is recorded and not scored. (4) The text reports 3.1% diabetic (n=14,044) of the total sample. The printed count divided by the total gives 3.09%, which rounds to 3.1%, so this claim reproduces. (5) Table 2's naive nondiabetic Encounters cell (14.29) is consistent with the Table 1 total (15.23), so the Encounters row is not part of this finding.

## Limitations & Scope of Verdict

This verdict covers only the printed Table 1 and Table 2 values and the sentences that cite them. No regression odds ratios were recomputed, because the paper does not print the model inputs or coefficient tables in the main text, and the Multimedia Appendix 1 supplement was not available. No individual-level data were available. The finding is a conservation failure in the printed table, not an assessment of any model, and it does not establish why the cell differs from the other values. Under the rules applied, the finding is provisional: the alternatives listed above were rerun and none removed it. Any correction the authors publish would need to be checked against the revised table. The headline impact is assessed as not affecting the headline, because the odds ratio analyses do not use these descriptive means.
