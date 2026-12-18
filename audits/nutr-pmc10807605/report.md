# Audit Report: County-level colorectal cancer screening rates and survival in Georgia

- Work ID: `nutr-pmc10807605`
- Track: `nutrition-epi`
- DOI: `10.1002/cam4.6830`
- PMCID: `PMC10807605`
- Journal: Cancer Medicine (2024)

## Target Work & Canonical Source Anchors

The paper reports a retrospective cohort of 22,160 Georgia patients diagnosed with colorectal cancer during 2004 to 2010 in the SEER registries, linked to county-level screening rates from NCI small-area estimates and rurality from the 2013 USDA rural-urban continuum codes. The canonical source is the PMC JATS XML for PMC10807605 (`pmc_pmc10807605`). The paper has no trial registration. Figure values, including the Kaplan-Meier survival percentages, were not read, and the supplement (Figure S1) was not available in the cached source.

## Audited Claims & Verbatim Quotes

The audited printed items are the Table 1 counts and percentages by county screening tertile (low, intermediate, high), the chi-square p-values in the Table 1 rows for rurality, gender and age, and two Table 3 hazard ratios with their 95 percent intervals and p-values. The Table 1 rurality row reads "Rurality <0.001 No 17,072 (77.0%) 2033 (67.2%) 9496 (74.2%) 5543 (87.5%)" and "Yes 5088 (23.0%) 991 (32.8%) 3308 (25.8%) 789 (15.5%)". The Table 3 non-rural intermediate cell reads "0.91 (0.83,0.99)/0.028", and the rural high cell reads "1.18 (1.03,1.34)/0.018". Each quoted cell is carried into proof.json with its verbatim locator.

## Deterministic Forensic Verification

Rows run: 11 candidate kernel rows; 5 sealed, all REPRODUCED_CLEAN. On review, the six percentage-margin rows originally sealed as findings were removed from the checks under the never-finding rules and are listed below as uncounted discrepancies.

Sealed checks (all substantive):
- chk-7, rurality by screening tertile (2 x 3): uncorrected chi-square p = 3.76e-135, printed p < 0.001.
- chk-8, gender by screening tertile: p = 0.4254, printed 0.425.
- chk-9, age group by screening tertile: p = 0.4974, printed 0.497.
- chk-10, Table 3 non-rural intermediate HR 0.91 (0.83 to 0.99), printed p = 0.028. The log-scale midpoint is 0.906; the p range implied by the rounded interval is 0.0179 to 0.0631, which contains 0.028 (point value 0.036).
- chk-11, Table 3 rural high-screening HR 1.18 (1.03 to 1.34), printed p = 0.018. Midpoint 1.175; implied p range 0.0089 to 0.0200 contains 0.018 (point value 0.0137).

Table 1 counts reconcile to the printed column totals of 22,160, 3,024, 12,804 and 6,332 in every block.

Discrepancies noted but not counted:
1. Rural high-screening cell: 789 of the column total 6,332 is 12.46 percent, printed 15.5, and the column then sums to 103.0 percent. 789 of the rural row total 5,088 is 15.51 percent, which rounds to 15.5, so the printed value matches a row-denominator calculation for this one cell. A mismatch that disappears under another plausible denominator is not a finding under the audit rules.
2. Seven cells miss their half-unit rounding bound by less than 0.1 point: female high (3,017 of 6,332 = 47.65, printed 47.7), White low (1,831 of 3,024 = 60.55, printed 60.6), single high (706 of 6,332 = 11.15, printed 11.2), grade 1 high (630 of 6,332 = 9.95, printed 10.0), unknown-grade total (3,445 of 22,160 = 15.55, printed 15.6), unknown-grade low (452 of 3,024 = 14.95, printed 15.0), and left-sided high (3,610 of 6,332 = 57.01, printed 57.1). Each is under the 0.2-point threshold.

Not run: the Table 2 layout is ambiguous in the flattened source, so its p-value column could not be assigned to models, and the crude two-degree-of-freedom "CRC screening" p of 0.036 needs a covariance that is not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The chi-square p-values were recomputed from the printed counts without continuity correction (the tables are 2 by 3, where a Yates correction does not apply). The hazard-ratio p ranges come from varying the printed ratio and limits across their two-decimal rounding intervals, which is why the ranges are wide; both printed p values sit inside them.

For the rural high-screening cell, the printed 15.5 percent over 6,332 would need a count of about 981 to 982, but the count 789 is fixed by the rural row total (5,088 minus 991 and 3,308) and by the column total (6,332 minus 5,543). Dividing 789 by 5,088 gives 15.51 percent, so the printed value is reproduced by the row denominator. The Table 1 percentages are descriptive and do not enter the hazard-ratio models.

## Falsification Checks & Alternative Explanations

For the chi-square checks, the Methods state chi-square tests; the uncorrected statistic was used and the recomputed p values match the printed precision. For the hazard ratios, the printed p values lie within the ranges implied by the rounded intervals, so the result does not depend on one Wald point estimate.

For the uncounted Table 1 cells, the benign alternatives are a row denominator for the rural cell (which reproduces it exactly) and rounding-edge behaviour for the seven small misses. Neither is ruled out by the paper.

## Limitations & Scope of Verdict

The verdict is limited to the printed numbers in the JATS text. The Kaplan-Meier survival percentages are read from figures and were not checked. The SEER extract, the county screening estimates and the exclusion counts were not available, so cohort construction was not recomputed. The supplement was not available. Table 2 was not used because its columns are misaligned in the flattened source. The overall verdict is REPRODUCED_CLEAN on five sealed checks. The audit makes no statement about the authors' intentions.
