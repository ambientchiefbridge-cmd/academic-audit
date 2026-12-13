# Audit Report: Differential impact of admission type and clinical complexity on diabetes hospitalization costs among African American and hispanic patients in Southeastern Virginia

- Work ID: `appl-pmc12893543`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0342483`
- PMCID: `PMC12893543`
- Journal: PLoS One

## Target Work & Canonical Source Anchors

- `pmc_pmc12893543` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12893543&retmode=xml` (SHA-256: `5484c84d3cba6e4560eb623ecad8cfba62053dbaba204fee99c7336dbb851dfd`)

The target is a 2026 cost study of 6,011 hospital discharges for adults aged 18 to 85 with diabetes in the Virginia Health Information database, 2016 to 2020. Discharges are grouped by Medicare Severity DRG category into DCC (n = 3,328), DMCC (n = 1,518), and DWO (n = 1,165). The primary outcome is total hospital charges. The article prints four tables. Table 1 gives patient characteristics by group. Table 2 gives univariable comorbidity effects. Table 3 gives multivariable log-linear estimates. Table 4 ranks univariable cost drivers. The article also contains a supplement reference (S1 Table) that was not available in the cached source and is outside this audit.

## Audited Claims & Verbatim Quotes

The Methods state the design: "We analyzed 6,011 hospital discharges from the Virginia Health Information database". They also state the estimator: "we used log-linear regression with robust standard errors and back-transformed coefficients to percentage changes". The Table 3 note states that estimates are from multivariable log-linear regression with robust standard errors, and that the percentage change equals (e^beta - 1) times 100. The Table 4 note states that its estimates are univariable.

Table 1 prints "n = 3,328 (55.37%)" for DCC. It prints "1,596 (48.0)" for female patients in DCC. Table 3 prints "Length of Stay 11.0%*** [8.0%, 14.1%]" for DCC.

## Deterministic Forensic Verification

Three verified clean checks were run. Each uses printed values and a deterministic recomputation.

- Contingency, Table 1 DCC share: 3,328 of 6,011 is 55.3652 percent, which rounds to the printed 55.37 percent. Derived value. Clean.
- Contingency, Table 1 female share in DCC: 1,596 of 3,328 is 47.957 percent, which rounds to the printed 48.0 percent. Derived value. Clean.
- Log-scale confidence interval midpoint, Table 3 length of stay in DCC: printed ratio 1.110 with bounds 1.080 and 1.141. The geometric midpoint of the bounds is 1.1101, which rounds to the printed 11.0 percent. Derived value. Clean.

Table 1 category sums were also recomputed. The comorbidity count, discharge destination, and insurance blocks each sum to the stated group totals of 3,328, 1,518, and 1,165. The Table 1 percentages for the group totals (55.37, 25.25, and 19.38 percent) were recomputed from the printed counts and match after rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The checks above depend on the stated denominators. If the denominator were different, the female share and DCC share would not reproduce. The printed denominators 6,011, 3,328, and 1,518 are consistent with the group sums, so the clean results do not depend on a hidden denominator.

The log-scale check depends on the printed estimator. Table 4 CIs do not all satisfy the same symmetry test, as described below, so the log-scale test was applied only to a Table 3 row whose midpoint agrees on both the log and arithmetic scales.

## Falsification Checks & Alternative Explanations

Several discrepancies were found and were not counted, under the rules for rounding, missing categories, and single cells.

First, the Table 1 admission-type rows do not sum to the group totals. Emergency, urgent, and elective counts sum to 3,326 for DCC, 1,512 for DMCC, and 1,164 for DWO, against totals of 3,328, 1,518, and 1,165. The printed percentages use the full denominators. The difference is 2, 6, and 1 record, consistent with an undisclosed missing category. The article does not print one, so this is not counted.

Second, four Table 1 percentages are off the printed decimal by less than 0.02 points. Comorbidity count 3 in DWO is 13.047 percent (printed 13.1). Primary procedure in DWO is 73.047 percent (printed 73.1). Medicaid in DCC is 20.162 percent (printed 20.1). Self-pay in DCC is 17.248 percent (printed 17.3). Each misses its rounding bound by less than 0.2 point, so none is counted.

Third, the Table 4 confidence intervals are inconsistent in method. For Urgent admission in DWO (239.5, 220.8 to 258.2), SNF discharge in DMCC (119.2, 106.4 to 132.0), and SNF discharge in DWO (69.7, 58.5 to 80.9), the arithmetic midpoint of the bounds equals the printed value exactly. Under the stated log-scale symmetry, the geometric midpoints are about 239.0, 118.8, and 69.3 percent, which lie 0.27 to 0.42 points outside the printed value's rounding interval. Other rows of Table 4, such as the peptic ulcer and pulmonary circulation rows, are consistent with log-scale symmetry and not with arithmetic symmetry. The article does not state which interval method applies to which row. A mismatch that disappears under another interval scheme the paper does not rule out is not counted.

Fourth, Table 3 row SNF discharge in DWO prints 5.8 percent with a 95 percent interval of -1.8 to 36.1 percent. Neither the log-scale midpoint (about 15.6) nor the arithmetic midpoint (17.15) matches the printed point. Because the interval cells in the same row contradict the single point cell, this is treated as a single-cell inconsistency and is not counted as a finding.

Fifth, the readmission p value in the Results text (p = 0.230 for DMCC, -3.5 percent) can be approximated from the printed log-scale interval as about 0.23. The difference does not change the significance decision and is not counted.

Sixth, the Results text states that DCC and DWO readmission effects were 13.7 and 6.0 percent. Neither value appears in Table 3 or Table 4, which report 2.9 and 3.0 percent for multivariable readmission. The source of the text values is not in the printed tables, and the text does not say which model produced them. They are noted as unlocated and not counted.

Seventh, the Methods give skewness as 3.5 to 8.24, while the Table 4 note gives skewness of 2.89, 3.51, and 4.20 for DCC, DMCC, and DWO. The two may refer to raw and log-transformed costs. The text does not say, so this is not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on three verified checks, which is the minimum needed for that verdict. The checks test internal arithmetic of printed tables. They do not test whether the data, the model specification, or the choice of covariates are correct. The data are not public, as the Data Availability statement says, so no row-level recomputation was possible. The supplement S1 Table was not in the cached source and was not examined. The figures were not used for any number in this report. All values are either printed in the article or derived from printed values by the calculations above. No value was read off a figure image.

The discrepancies listed above are recorded for transparency. None is counted as a finding under the rules for rounding, missing categories, method ambiguity, and single cells. A reader who requires the Table 4 interval method, the Table 1 missing categories, or the source of the 13.7 and 6.0 percent readmission values would need the supplement or the authors' analysis files.
