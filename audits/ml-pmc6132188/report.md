# Audit Report: The eICU Collaborative Research Database, a freely available multi-center database for critical care research.

- Work ID: `ml-pmc6132188`
- Track: `ml-compbio`
- DOI: `10.1038/sdata.2018.178`
- PMCID: `PMC6132188`
- Journal: Scientific data

## Target Work & Canonical Source Anchors

- `pmc_pmc6132188` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6132188&retmode=xml` (SHA-256: `a153746780c9cded79310573c84d602cf30673bdbcad64dcf219649603c87117`)

The target is a data-resource paper describing the eICU Collaborative Research Database, published in Scientific Data in 2018. It reports no inferential outcome. Its counts are the audited content: 200,859 patient unit encounters for 139,367 unique patients admitted in 2014 and 2015, drawn from 208 hospitals and 335 units (Data Records paragraph). The paper has eight tables and two figures. Figures were not used in any check. The supplementary file listed by the source was not downloaded, and no check depends on it. Crossref and citation lookups returned HTTP 429 during source retrieval, so no retraction or citation-integrity result is reported for this paper.

## Audited Claims & Verbatim Quotes

Denominator quotes used in the checks:

- "The database comprises 200,859 patient unit encounters for 139,367 unique patients admitted between 2014 and 2015." (Data Records)
- "Patients were admitted to one of 335 units at 208 hospitals located throughout the US." (Data Records)
- "Percentages are calculated for the subset of 136,236 unit stays" (Table 2 caption)
- "More than one problem can be documented for a single patient, and therefore the percentages will add up to greater than 100%." (Table 6 footnote)

Text claim compared with a table:

- "12.5% have unknown region and 20.1% have unknown bed capacity." (Results, Hospital level information). Table 5 prints 42 (20.19%) for the unknown bed-capacity row.

## Deterministic Forensic Verification

Rows run: 92 percentage cells across Table 1 (25 cells in six blocks), Table 2 (10 cells), Table 5 (24 cells in six blocks), Table 6 (17 cells) and Table 7 (16 cells), plus one text-against-table comparison. Checks sealed: 32, one per block, per table row for Table 6, and one for the text claim. Of these, 14 are REPRODUCED_CLEAN contingency checks covering 75 cells; 17 are CONTINGENCY_MARGIN_IMPOSSIBILITY checks on the Table 6 rows; one is a CLAIM_CONSISTENCY_MISMATCH on the text claim.

Passing checks. Every Table 1 block is a partition of 200,859: gender (108,379 + 92,303 + 177), ethnicity, unit type, hospital discharge year, status at unit discharge and status at hospital discharge. Each printed percentage equals its count divided by 200,859 at the printed decimals. Each printed value lies within a half-unit of its exact value at the printed decimals. The Table 5 hospital blocks sum to 208 hospitals and the patient blocks to 200,859. Table 2 reproduces on the printed 136,236 subset, and the Table 7 counts reproduce against 200,859. The Table 1 partitions also rule out the 139,367 patient count as the denominator for unit-level counts: 108,379 / 139,367 would be 77.77 percent, not 53.96 percent.

Failing checks, Table 6. The printed percentages cannot be reproduced from the printed counts with the stated population. Against 139,367 unique patients, the 17 rows give 74.81, 46.08, 37.03 and so on, where the paper prints 11.15, 8.15 and 7.28. The table is below.

| Organ system | Printed count | Printed % | Count / 139,367 (%) | Count / 200,859 (%) | Implied denominator (printed precision) |
|---|---|---|---|---|---|
| Cardiovascular | 104,264 | 11.15 | 74.81 | 51.91 | 934,684 to 935,523 |
| Pulmonary | 64,222 | 8.15 | 46.08 | 31.97 | 787,517 to 788,484 |
| Neurologic | 51,609 | 7.28 | 37.03 | 25.69 | 708,428 to 709,402 |
| Renal | 43,009 | 6.38 | 30.86 | 21.41 | 673,594 to 674,651 |
| Endocrine | 35,519 | 6.15 | 25.49 | 17.68 | 577,076 to 578,015 |
| Gastrointestinal | 35,223 | 6.10 | 25.27 | 17.54 | 576,953 to 577,900 |
| Infectious diseases | 20,316 | 6.01 | 14.58 | 10.11 | 337,756 to 338,318 |
| Hematology | 19,611 | 5.32 | 14.07 | 9.76 | 368,282 to 368,975 |
| Burns/trauma | 9,208 | 5.13 | 6.61 | 4.58 | 179,318 to 179,668 |
| Oncology | 7,954 | 4.72 | 5.71 | 3.96 | 168,339 to 168,696 |
| Toxicology | 7,185 | 4.47 | 5.16 | 3.58 | 160,559 to 160,918 |
| Surgery | 5,723 | 3.97 | 4.11 | 2.85 | 143,975 to 144,338 |
| General | 1,698 | 3.91 | 1.22 | 0.85 | 43,372 to 43,483 |
| Transplant | 770 | 3.75 | 0.55 | 0.38 | 20,506 to 20,561 |
| Obstetrics/gynecology | 46 | 3.52 | 0.03 | 0.02 | 1,305 to 1,309 |
| Genitourinary | 26 | 3.18 | 0.02 | 0.01 | 816 to 819 |
| Musculoskeletal | 19 | 2.98 | 0.01 | 0.01 | 637 to 639 |

The values are printed (counts, percentages, stated populations) or derived (recomputed percentages, implied denominators). None were read from a figure.

Text-against-table, one difference. The Results text prints 20.1 percent for unknown bed capacity. Table 5 prints 42 of 208 hospitals as 20.19 percent, and 42/208 = 20.192 percent. The one-decimal text value differs from the two-decimal table value by 0.09 points, against a matched tolerance of 0.055 (0.05 plus 0.005). The gap is a rounding-level discrepancy, tier 3.

Not sealed. Table 3 (19 printed rows) reproduces exactly when the denominator is the sum of its own printed rows, 110,268. The stated 136,236 gives 13.28 percent for sepsis, not 16.40, so the table's denominator is not printed and the two omitted categories of the 21 groups are not shown. These rows are listed as explained, not as findings. Table 8 has 29 rows of five percentages (145 values); every value is a whole number of the 208 hospitals, but no kernel check is sealed for it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Table 6, no single population reproduces the column. The implied denominators run from 934,684 to 935,523 for the cardiovascular row, 1,305 to 1,309 for the obstetrics row and 637 to 639 for the musculoskeletal row. The percentages therefore do not share a denominator, which a count-based percentage column would. Three benign alternatives were tested. First, the 200,859 unit encounters: the values fall to 51.91 percent for cardiovascular and still fail. Second, the 86 percent of patients described as having a documented problem in the first 24 hours, which is 0.86 x 139,367 = 119,856 patients or 0.86 x 200,859 = 172,739 stays; the cardiovascular count is then 86.99 or 60.36 percent, not 11.15. Third, a different denominator for each row, which would have to be different for every row and is not stated anywhere in the paper. None of the three explains the column.

For the text claim, half-up rounding of 42/208 = 20.192 gives 20.2 percent. Under that rule the text value would differ from Table 5 by 0.01 and fall inside tolerance. The printed 20.1 is the value obtained if 20.19 is truncated rather than rounded. The paper states no truncation rule, and its other one-decimal values round normally (12.5 percent for unknown region is 26/208 = 12.50 percent). The discrepancy is therefore a single rounding-level difference, and it does not affect any headline statement.

## Falsification Checks & Alternative Explanations

- The Table 1 partitions were tested against the stated unit-encounter population and reproduce. Against the patient population the same counts fail, so the unit-encounter reading is the one the table supports.
- Table 3: the printed percentages equal count / 110,268 (the sum of the printed rows) at printed precision for all 19 rows. This is an alternative denominator that the paper does not state. It was not sealed as a finding because the table's denominator is not printed; the rows are listed as explained.
- Table 7 is captioned as patients. Its counts (for example 192,277 for heart rate) exceed the 139,367 unique patients and reproduce only against 200,859 unit encounters. The label is inconsistent with the printed totals and is recorded as inconclusive.
- The text attributes 11.15, 8.15 and 7.28 percent to acute respiratory failure, acute renal failure and diabetes. Table 6 prints the same values for the cardiovascular, pulmonary and neurologic organ-system rows. The endpoints differ, so no matched check applies. The text's 86 percent of patients with a documented problem has no printed count to test.
- The footnote on Table 6 states that the percentages add to more than 100 percent. That explains the column total but not the values in any row, because each row fails on its own.

## Limitations & Scope of Verdict

The verdict covers the 17 Table 6 percentages and one one-decimal text value. It does not cover the medians, interquartile ranges or standard deviations in Table 1, which cannot be recomputed from printed summaries, the figures, the supplement, the external MIMIC-III comparison, or the Crossref and citation lookups, which were not completed. The headline of the paper is the database's scope and structure. The sealed findings are table arithmetic (tier 2) and a rounding-level text difference (tier 3), and both are marked as not affecting the headline. Table 6 should be read as a finding about its percentage column, not about the patient counts in its rows, which were not contradicted by any other printed value.
