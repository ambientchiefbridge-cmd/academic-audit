# Audit Report: Major cardiac events for adult survivors of childhood cancer diagnosed between 1970 and 1999

- Work ID: `clin-pmc7190022`
- Track: `clinical-trials`
- DOI: `10.1136/bmj.l6794`
- PMCID: `PMC7190022`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

The target is a cohort report from the Childhood Cancer Survivor Study. Printed Table 1 reports 23,462 five-year survivors, split into the 1970-79 (n=6,193), 1980-89 (n=9,363) and 1990-99 (n=7,906) treatment decades, plus a sibling comparison group of 5,057. Table 2 gives hazard ratios by decade, Table 3 gives multivariable hazard ratios with risk factors, and Table 4 gives hazard ratios per five-year treatment era under four adjustment sets. The canonical text is the JATS XML anchor `pmc_pmc7190022`. The registry record `ctgov_nct01120353` was cached, but no check depends on it. The two figures were not read, so nothing here is taken from a figure image. Derived values in this report were computed by the auditor from printed cells; printed values are labelled as printed.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in the 1970-79 column of Table 1, and the printed hazard ratios with 95% confidence intervals in Table 4. Each sealed check carries a `desk.py quote` source locator in `proof.json`, and each count or percentage binding points to a locator that contains the printed token. The Table 1 locators anchor on printed cells such as the 1970-79 female cell "2883 (46.6)", and the Table 4 locators anchor on printed interval strings such as "0.80 (0.71 to 0.91)". The methods statement used for the hazard ratio checks is the abstract clause that subdistribution hazard models estimated the ratios. The Table 1 footnote about sampling weights is used as the methods anchor for the count checks.

## Deterministic Forensic Verification

Table 1, 1970-79 column. Three contingency checks were sealed, covering 12 printed percentage items: sex (2 items), race/ethnicity (5 items) and top-level primary diagnosis (5 items). Each check reconciles the printed counts against the three decade totals (6,193, 9,363, 7,906) and recomputes the printed 1970-79 percentages against the printed n of 6,193 with one-decimal rounding. All 12 sealed percentages reproduce within the rounding bound.

Rows not sealed in the same column. Lymphoma is printed as 25.0 and derives to 24.9475. Primary bone cancer is printed as 9.0 and derives to 8.9456. Hodgkin lymphoma within the lymphoma block is printed as 17.7 and derives to 17.6496. Dyslipidemia is printed as 11.6 and 88.4 and derives to 11.5456 and 88.4544. The bone-subgroup "Other" row is printed as 0.1 and derives to 0.0484. Each of these misses is under 0.2 point, so they are recorded as discrepancies and not counted. Therapy type, anthracycline dose and mean heart radiation dose also reproduce from their printed counts over derived available-data totals (5,288, 5,141 and 5,251). They are not sealed because the denominators are sums that the binding format cannot carry. Education and smoking reproduce over their available-data sums (6,022 and 6,063) but are not sealed.

Table 1, 1980-89 and 1990-99 columns, and the overall column. The count sums reconcile to the printed decade n for sex, race, diagnosis, diabetes, dyslipidemia and hypertension. Many printed percentages in these columns miss the derived value by more than 0.2 point. Examples are the overall non-Hispanic white cell (printed 81.2, derived 81.9453) and the 1980-89 leukemia cell (printed 40.1, derived 35.39). Because the footnote discloses sampling weights, these rows are not counted. The 1970-79 column reproduces from unweighted counts, so the weighting appears to affect the later decades and the overall column. The footnote does not state the scope of the weights in those words.

Count-only discrepancies. Education sums to 23,175 overall, which is 287 short of 23,462. Smoking sums to 21,089 overall, which is 2,373 short. The table footnotes do not declare these missing counts. The overall "Some high school" count of 4,263 is 14 larger than the sum of its three decade cells, 4,249. No single-digit change to one cell closes that gap. This is a count-only mismatch with no reproducing percentage, so it is not substantive and is not counted.

Tables 2 to 4, hazard ratios. A log-scale midpoint check was run on all 135 printed hazard ratio cells in Tables 2, 3 and 4, and none was flagged. The 20 cells of Table 4 were sealed as individual checks. For the adjusted coronary artery disease cell, the derived midpoint is 0.8038, and its range over the rounding bounds of the printed values is 0.7988 to 0.8088, which contains the printed 0.80. The check is a symmetry test on the printed interval. It does not test the model.

Totals. Substantive checks sealed: 23 (3 contingency and 20 log-ratio midpoint). Rows run: 52 categorical rows across the Table 1 columns, and 135 hazard ratio cells in Tables 2 to 4. No printed p-value was tested, so no p-value check was sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The later-decade mismatch has a candidate mechanism. If only the acute lymphoblastic leukemia survivors were reweighted, a single weight on that group would reproduce the printed leukemia share. Using the printed leukemia and ALL counts and the decade n, the implied ALL weight is 1.255 for 1980-89 (rounding bounds 1.252 to 1.258) and 2.793 for 1990-99 (bounds 2.787 to 2.800). Both fall inside the weights of 1.21 and 3.63 stated in the footnote. This is a derived counterfactual under an assumed rule, not a verified fact, because the footnote gives the weights by age group and the printed text does not give the age split of the ALL group.

For the Table 4 coronary artery disease cell, a perturbation of each printed value by 0.005 moves the derived midpoint across a range of about 0.01. The radiation-adjusted cell, printed 0.90 with interval 0.78 to 1.05, has a derived midpoint of 0.9050 and a range of 0.8999 to 0.9100. Both printed values remain consistent with their intervals under the rounding bounds.

## Falsification Checks & Alternative Explanations

The principal alternative to a reporting error is the disclosed sampling weight. Under that reading the 1970-79 column should reproduce from unweighted counts, and it does for every sealed variable. The later decades should not reproduce, and they do not. A second alternative is an undisclosed exclusion of missing data. For education and smoking, the available-data sums in the 1970-79 column reproduce the printed percentages, which is consistent with missing responses being dropped from the percentages. The missing counts are not declared, so that exclusion is recorded but not counted.

A narrative discrepancy was noted but is not a kernel check. The results text says the risk of heart failure and of valvular heart disease decreased in the 1980s and 1990s. The printed Table 2 point estimates for the 1980-89 decade are 1.07 for heart failure and 1.08 for valvular heart disease, both above the reference. The cumulative incidence figures in the text show a rise in heart failure from 0.69% to 0.74% in the 1980s. No deterministic check tests direction, so this is recorded as inconclusive.

A single-cell text typo was also noted. The first methods-section paragraph gives 33.6% for the 1990s share. But 7,906 of 23,462 is 33.70%, and the later results paragraph prints 33.7%. This is recorded as explained.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the abstract statement about the model type. It does not cover the figures, the supplementary tables, or the raw survey data. The hazard ratio checks test only whether each printed point estimate is the geometric midpoint of its printed interval within rounding. They do not test the model, the covariate set, or the competing-risk method. The Table 1 weighting is disclosed but not parameterised in the printed text, so the later-decade percentages were not recomputed. The sealed contingency checks use printed counts and printed percentages only. The verdict is REPRODUCED_CLEAN for the sealed checks. It makes no statement about the causal interpretation of the cardiac outcomes, which this audit does not assess.
