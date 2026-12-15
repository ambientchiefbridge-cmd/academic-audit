# Audit Report: MIMIC-III, a freely accessible critical care database.

- Work ID: `ml-pmc4878278`
- Track: `ml-compbio`
- DOI: `10.1038/sdata.2016.35`
- PMCID: `PMC4878278`
- Journal: Scientific Data

## Target Work & Canonical Source Anchors

- `pmc_pmc4878278` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4878278&retmode=xml` (SHA-256: `8de8464e24a7e6a42f09ea2c06e0ee8b5f2777f9b6fb07250ad85fe2258e78f6`)

The target is a 2016 data descriptor for the MIMIC-III critical care database. It has no trial design or sample-size inference to test. Its quantitative content is descriptive: the body text and four tables. Table 1 reports patient, admission, and ICU-stay counts with medians and mortality by first critical care unit (CCU, CSRU, MICU, SICU, TSICU). Table 2 reports the distribution of primary ICD-9 categories by unit. Tables 3 and 4 list data classes and table names and contain no numbers. Precheck found two figures and one supplement. No figure value was read, and the supplement was not accessed, so no figure-derived or supplement-derived value appears in this report. The source was checked against the cached JATS XML at the SHA-256 recorded above.

## Audited Claims & Verbatim Quotes

The Table 1 caption reads: "Table 1 Details of the MIMIC-III patient population by first critical care unit on hospital admission for patients aged 16 years and above." The Table 1 footnote defines only the unit abbreviations: "CCU is Coronary Care Unit; CSRU is Cardiac Surgery Recovery Unit; MICU is Medical Intensive Care Unit; SICU is Surgical". The Table 2 caption reads: "Table 2 Distribution of primary International Classification of Diseases, 9th Edition (ICD-9) codes by care unit for patients aged 16 years and above."

The Results paragraph states: "The data covers 38,597 distinct adult patients and 49,785 hospital admissions." It also states, "55.9% patients are male." The same paragraph opens with "MIMIC-III contains data associated with 53,423 distinct hospital admissions." In Table 1, however, 53,423 is labelled "Distinct ICU stays" and 49,785 is labelled "Hospital admissions." The text and the table disagree on what 53,423 counts. This label conflict is recorded below and is not counted as a numeric finding.

A fourth check on the male share sentence was drafted and withdrawn at review, as explained below. The three sealed checks are anchored on the Table 1 and Table 2 captions.

## Deterministic Forensic Verification

Four contingency checks were run through the repository kernel and three were sealed. All three sealed checks return REPRODUCED_CLEAN and all three are substantive count and percentage reconciliations. Printed values are used as given. Derived values are my own arithmetic from printed counts.

- chk-1, Table 2 (10 categories by 5 units): all 10 row totals, the 5 column totals, and the grand total of 49,083 reproduce as sums. The 65 printed percentages (50 unit cells, 10 row totals, 5 column totals) all reproduce at one decimal. These are derived values from printed counts, checked against the printed percentages.
- chk-2, Table 1 count rows (distinct patients, hospital admissions, ICU stays): the row sums 38,597, 49,785, and 53,423 reproduce. 14 of the 15 printed percentages reproduce. The exception is recorded below.
- chk-3, Table 1 ICU mortality row: the sum of 4,565 reproduces. The 5 unit percentages and the total (8.5%) reproduce against ICU stays per unit.
- Table 1 male row (run, not sealed): the four printed unit percentages (57.9, 65.5, 51.6, 52.4) reproduce against hospital admissions per unit, not against the "% of unit stays" label. The printed total of 55.9% does not reproduce on admissions. Derived: 27,983 / 49,785 = 56.208%. The printed value 55.9 has a rounding bound of [55.85, 55.95), and the derived value sits 0.258 points above it. The text describes the same figure as "55.9% patients are male", that is, a share of the 38,597 distinct patients. The number of male patients is not printed, so that denominator cannot be tested, and the mismatch is recorded as an uncounted discrepancy.

Sibling variables of the conservation sums were all run or hand-checked. The hospital mortality row (817, 424, 2,859, 1,020, 628; total 5,748) sums correctly. Its printed percentages reproduce against hospital admissions per unit (11.3, 4.6, 14.5, 12.6, 11.4; total 11.5). They do not reproduce against ICU stays. That row is labelled "percent of unit stays," so the label is wrong. The sum is not counted as a separate check. Checks were run as 4 kernel checks, and 3 were sealed.

Discrepancies seen but not counted under the rounding and typo exclusions:

- CSRU distinct patients: 8,091 / 38,597 = 20.963%, printed 20.9. The bound is [20.85, 20.95). The miss is 0.013 points past the upper bound, under the 0.2-point exclusion. The exact-percentage kernel test flags this cell, but it is left out of chk-2 for that reason.
- TSICU male: 3,336 / 5,491 = 60.754%, printed 60.7. The bound is [60.65, 60.75). The miss is 0.004 points past the upper bound. It is not counted under the same exclusion.

Rows that sit near a threshold: CSRU distinct patients (0.013 past bound), TSICU male (0.004 past bound), and ICU mortality total 4,565 / 53,423 = 8.545%, printed 8.5, which is inside its bound.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the male total to print as 55.9% with the printed denominator 49,785, the male count would have to lie between 27,805 and 27,854 (derived from the bound). The printed count is 27,983, which is 129 to 178 above that range. Alternatively, with the printed count fixed at 27,983, the denominator would have to lie between 50,014 and 50,104 (derived). No printed total in Table 1 or Table 2 falls in that range. The Table 2 grand total is 49,083, and the male-share denominators implied by other Table 1 rows are 38,597 (patients, 72.5%) and 53,423 (ICU stays, 52.4%). Neither reproduces 55.9%.

Under the kernel tolerance, a row would be flagged only when its derived and printed values differ by more than 2 half-units. At one decimal, that is 0.10 points. The male total differs from the admission-based value by 0.308 points and would be flagged on that denominator, but the text assigns the 55.9% to patients, and a patient-level male share would need a male-patient count (between 21,557 and 21,595 for 38,597 patients, derived from the bound) that the paper does not print. The CSRU distinct-patient cell differs by 0.063 points and the TSICU male cell by 0.054 points. Neither would be flagged under that threshold, which is consistent with their exclusion.

Counts with no printed rounding issue: all Table 2 cells and totals, and the Table 1 count rows for patients, admissions, ICU stays, and ICU mortality, are internally consistent as sums. Their percentages reproduce within bounds. The hospital mortality row sums correctly and reproduces on admissions.

## Falsification Checks & Alternative Explanations

Alternative explanations for the male total were tested against the printed numbers. Rounding alone does not explain it, because the derived value is 0.26 points past the upper bound. Dividing the admission-level male count by the patient total gives 72.5%, which mixes units, and an ICU-stay denominator gives 52.4%; neither reproduces 55.9%. A true patient-level share, which is what the text describes, needs the number of distinct male patients, and that count is not printed. An undisclosed exclusion of records with missing sex would produce a denominator between 50,014 and 50,104, but no such exclusion is stated in the paper, and the printed tables do not show one. The paper's text describes the figure as "55.9% patients are male," which refers to patients. The male row is labelled "% of unit stays", yet its per-unit percentages use hospital admission denominators. The unit of the printed 27,983 count is therefore not stated, and the paper does not say which denominator the 55.9% uses.

The Table 2 category totals (49,083 in total; 7,188, 9,080, 19,391, 7,989, and 5,435 by unit) differ from the Table 1 ICU-stay totals (53,423; 7,726, 9,854, 21,087, 8,891, and 5,865) by 4,340 stays in total and by 538, 774, 1,696, 902, and 430 stays by unit. The Table 2 total also differs from the Table 1 admission total (49,785) by 702. The paper does not state the basis for Table 2's denominator. A missing primary code is one possible explanation, but the paper does not say so, and I did not assert one. These differences are recorded and not counted as a finding.

The text names three top ICD-9 codes with shares of all hospital admissions (414.01 at 7.1%, 038.9 at 4.2%, 410.71 at 3.6%). Table 2 reports categories, not individual codes, so these shares cannot be recomputed from the printed tables. They are not counted.

## Limitations & Scope of Verdict

This verdict covers the printed numbers in the body text and in Tables 1 and 2 only. The database itself, the figures, and the supplement were not accessed. The verdict does not depend on any figure value. The male total (55.9%) is not counted: it does not reproduce on admissions, but the text describes it as a share of patients, and the paper does not print the male-patient count needed to test that denominator. Three clean checks were counted as substantive. They verify that Table 1 and Table 2 counts reconcile and that their percentages reproduce within the kernel's rounding tolerance. Descriptive labelling problems (the "percent of unit stays" labels on the male and hospital-mortality rows, and the "% of total admissions" header on the patients row) are recorded in this report but do not change the verdict. The verdict is REPRODUCED_CLEAN on three substantive checks.
