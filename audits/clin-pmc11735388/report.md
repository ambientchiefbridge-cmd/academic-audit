# Audit Report: Intravenous and intracranial GD2-CAR T cells for H3K27M+ diffuse midline gliomas.

- Work ID: `clin-pmc11735388`
- Track: `clinical-trials`
- DOI: `10.1038/s41586-024-08171-9`
- PMCID: `PMC11735388`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc11735388` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11735388&retmode=xml` (SHA-256: `bad367004e8170e07bed035fa85be4b77ce350ab11079cd67fc652fb59a24008`)
- `ctgov_nct04196413` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04196413` (SHA-256: `a8376975e45958fb37839ecc62056673dc8ce84c0e57bbb9811b7cabe1c3ed29`)

The article reports final results of Arm A of phase 1 trial NCT04196413. Thirteen patients enrolled. Eleven received one intravenous (IV) GD2-CAR T cell infusion on study: three at dose level 1 (DL1) and eight at dose level 2 (DL2). Nine patients received intracerebroventricular (ICV) infusions, 62 ICV infusions in total. The two audited tables are Table 1 (patient demographics and infusion counts, 11 rows shown) and Table 2 (maximum toxicity grade by infusion group and toxicity class). The JATS record gives received 2024-06-19, accepted 2024-10-08 and published 2024-11-13. Crossref lists a correction dated 2024-11-29 and a PubPeer thread with two comments, last updated 2025-10-12. Those notices were recorded but not examined beyond their existence.

## Audited Claims & Verbatim Quotes

- Results, treatment and toxicity: "Among 62 ICV infusions, no DLTs occurred. Forty-one ICV infusions (66%) were associated with no CRS. Among 19 ICV infusions associated". Used for check chk-1 (the ICV dose-count total).
- Table 2, CRS and ICANS rows, DL2 and ICV columns: "(100%) n = 21 (33.9%) Grade 1 2 (66.7%) 2 (25%) 16 (76.2%) Grade 2 1 (33.3%) 2 (25%) 4 (19%) Grade 3 0 (0%) 1 (12.5%) 1 (4.8%) Grade 4 0 (0%) 3 (37.5%) 0 (0%)". Used for check chk-2 (CRS, IV DL2).
- Table 2 footnote: "Data in the table represent number of infusions associated with a given toxicity at the indicated grade." The footnote also states that "the infusions associated with toxicity are distributed by grade," so the grade rows are treated as a partition of each stated n.
- Results, TIAN: "Forty-four ICV infusions (71%) were associated with TIAN." Table 2 prints the same class total as n = 44 (71%).
- Results, TIAN by diagnosis: "n = 29 of 43 infusions with TIAN: grade 4, n = 1; grade 3, n = 3; grade 2, n = 9; grade 1, n = 16". These are DIPG-only counts.
- Results, demographics: "Median time from diagnosis to enrolment was 5.0 months (range 3.9-11.6 months)."
- Methods, statistics: "Descriptive statistics were used to summarize baseline patient and disease characteristics, toxicity data and correlative and clinical outcomes." Used as the methods quote for both sealed checks.

## Deterministic Forensic Verification

Rows run and sealed. Nine Table 2 grade-sum rows were run, one for each toxicity class (CRS, ICANS, TIAN) by infusion group (IV DL1, IV DL2, ICV). Eight reconcile exactly. One misses: TIAN, ICV, where the four grade counts sum to 27 against a printed n of 44. One Table 1 count reconciliation was run: the per-patient "No. of doses" column sums to 62, matching the printed ICV n of 62. The IV dose-level counts in Table 1 (three rows at DL1, eight at DL2) match the printed n of 3 and 8. In total, 11 rows were run and two were sealed as substantive checks: chk-1 (ICV total) and chk-2 (CRS, IV DL2). Both are REPRODUCED_CLEAN.

| Row (Table 2) | Printed n | Grade counts (1, 2, 3, 4) | Sum | Printed percentages |
|---|---|---|---|---|
| CRS, IV DL1 | 3 | 2, 1, 0, 0 | 3 | reproduce (66.7, 33.3) |
| CRS, IV DL2 | 8 | 2, 2, 1, 3 | 8 | reproduce (25, 25, 12.5, 37.5) |
| CRS, ICV | 21 (of 62) | 16, 4, 1, 0 | 21 | reproduce (76.2, 19, 4.8 of 21; 33.9 of 62) |
| ICANS, IV DL1 | 1 | 0, 1, 0, 0 | 1 | reproduce (100) |
| ICANS, IV DL2 | 4 | 3, 0, 1, 0 | 4 | reproduce (75, 25) |
| ICANS, ICV | 0 | 0, 0, 0, 0 | 0 | n = 0 |
| TIAN, IV DL1 | 3 | 0, 2, 0, 1 | 3 | reproduce (66.7, 33.3) |
| TIAN, IV DL2 | 7 (of 8) | 1, 2, 3, 1 | 7 | reproduce (14.3, 28.6, 42.9, 14.3 of 7) |
| TIAN, ICV | 44 (of 62) | 7, 12, 7, 1 | 27 | 16, 27, 16, 2.3 reproduce under 44; sum misses by 17 |

Derived values: every sum above and the ICV total of 62 were computed from the printed cells. The percentages were recomputed from the printed counts and denominators. No value was read from a figure image. Printed values are the table cells and the text counts quoted above. Derived values are the sums, the 62 total, the 33.9% and 70.97% checks, and the implied counts in the next section.

Discrepancy not counted. The TIAN, ICV row (grade counts sum to 27; printed n is 44) is recorded here and not sealed as a finding. The reasons are set out under Counterfactual Mechanism and Falsification Checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the TIAN, ICV row, the printed grade 2, 3 and 4 counts (12, 7 and 1) together with the grade 1 count give 27. The printed total is 44. Holding the other three cells fixed, the grade 1 cell would have to read 24 (derived: 44 minus 12, 7 and 1). Under that single-cell reconstruction the grade 1 percentage would read 54.5% rather than the printed 16%. The paper's own DIPG-only text counts give grade 1 = 16, which is greater than the printed all-patient grade 1 value of 7. The DIPG-only counts (16, 9, 3, 1, total 29) subtracted from the reconstructed row leave an implied sDMG residual of 8, 3, 4 and 0, which totals 15, the same as 44 minus 29 (derived). The reconstruction is therefore internally consistent, but it is a derived count and is not asserted as the correct value. The grade 1 cell is the only cell the text contradicts, so the row is treated under the single-cell exemption and reported here without being counted.

Sensitivity thresholds. Percentages in this table print to integer or one-decimal precision. A percentage would flag only if derived and printed values differ by more than 2 times the half-unit, which is 1.0 point at integer printing. The printed 16% differs from the derived 7/44 = 15.91% by 0.09 point, which is inside tolerance. The 54.5% from the reconstruction differs from 16% by 38.5 points and would flag if the printed value were 16%.

Other discrepancies noted, not counted. The text gives the range of time from diagnosis to enrolment as 3.9 to 11.6 months, while Table 1 prints 15.5 months for UPN 003 and 13.3 months for UPN 004. Both cells lie above the printed upper bound of 11.6. The text states that 67% of patients with DIPG developed TIAN after ICV infusions; the reported figure is 29 of 43 infusions (67.4%), so the percentage refers to infusions rather than patients. The median age (text: 15 years) and median time to enrolment (text: 5.0 months) describe 13 patients. Table 1 shows 11 patients (UPN 002 and 011 are not shown), so these medians cannot be recomputed. The 11 shown give a median time to enrolment of 4.9 months and a median age of 14 years (derived).

## Falsification Checks & Alternative Explanations

Alternative denominators for the TIAN, ICV row. Using 62 (all ICV infusions) gives 11.3%, 19.4%, 11.3% and 1.6%, none of which match the printed percentages. Using 43 (DIPG ICV infusions) gives a grade sum of 27 against 43, so the row still misses. The paper does not disclose any ungraded, excluded or missing TIAN infusion, and the declared missing count is therefore set to 0. It is not inferred from the sum. The table prints no grade 0 category. No plausible benign alternative reproduces the printed total of 44 with the printed percentages.

Supplement. Supplementary Tables 2 and 3, which the text cites for grade-level TIAN and CRS data, were not available in the local cache and were not inspected. The supplement was therefore not used to resolve the TIAN, ICV row. The table footnote was checked, and it is the basis for the partition statement.

Passing checks. The two sealed checks reconcile exactly under the printed denominators. Neither depends on an alternative denominator. Other conservation rows in Table 2 reconcile as well (see the table above). Non-finding listing follows the brief: the grade 1 cell, the time-since-diagnosis range, and the DIPG patient versus infusion wording are recorded as discrepancies not counted.

Prior scrutiny. The Crossref correction (2024-11-29) and PubPeer thread were noted in the precheck record. Their content was not evaluated and does not affect any number in this report.

## Limitations & Scope of Verdict

This audit covers the JATS full text and the cached ClinicalTrials.gov record. The thirteen figures were not read for numbers. The Extended Data figures, which include the volumetric tumour changes and the Shapiro-Wilk statement, were not examined. Supplementary Tables 1 to 5 were not inspected. The verdict is REPRODUCED_CLEAN for two substantive count reconciliations. It does not state that every table cell is correct. The TIAN, ICV row discrepancy and the time-since-diagnosis range discrepancy (two Table 1 cells above the stated range) are recorded in this report and remain open for a reader who can inspect the full supplement. Survival, response, clinical improvement score and correlative assay results were not verified, because the text gives no test statistics for them beyond the descriptive medians noted above. Neutral scope: the verdict applies only to the two sealed checks and the rows listed in the Deterministic Forensic Verification table.
