# Audit Report: Omitting Regional Nodal Irradiation in Responders to Neoadjuvant Chemotherapy

- Work ID: `clin-pmc12269788`
- Track: `clinical-trials`
- PMCID: `PMC12269788`
- Trial: NSABP B-51/RTOG 1304

## Target Work & Canonical Source Anchors

- Source: PMC JATS XML for PMC12269788, cached as `.desk/cache/clin-pmc12269788/PMC12269788_fullText.xml` and recorded in `source_snapshot.json`.

This audit covers the printed statistics in the Results of the NSABP B-51/RTOG 1304 report (hazard ratios with 95% confidence intervals for the primary, locoregional recurrence-free and disease-related endpoints), Table 1 (patient characteristics, counts and whole-number percentages), and Table 2 (event counts with one-decimal percentages). The trial enrolled 1,641 patients as printed in the Results. The printed analysis sizes are 784 (no regional nodal irradiation) and 772 (regional nodal irradiation) for disease-related events, and 802 and 800 for survival. The printed table counts for the age categories are 119, 207, 266 and 229 (no regional nodal irradiation, total 821) and 120, 215, 274 and 211 (regional nodal irradiation, total 820).

Three printed hazard ratios were used. For each, the audit tests whether the ratio is the geometric midpoint of its printed confidence interval, within the rounding of the printed values. The p-value of 0.51 printed with the primary hazard ratio was tested for consistency with an interval that contains 1. The primary and survival p-values derived from stratified log-rank tests were not recomputed, because the event times needed for that test are not printed.

## Audited Claims & Verbatim Quotes

The primary result is quoted from the Results: "hazard ratio 0.88; 95% confidence interval [CI], 0.60 to 1.28; P = 0.51". The locoregional recurrence-free result is quoted as "hazard ratio, 0.57; 95% CI, 0.21 to 1.54". The disease-related endpoint result is quoted as "HR=1.00, 95%CI 0.67-1.51".

The Table 2 row is quoted as "Primary endpoint: IBCRFI 59 (7.5) 50 (6.5)". The Table 1 age row is quoted as "119 14 120 15" (the ≤39 category for each arm, with the printed whole-number percentages).

The Results also state: "A total of 94 patients died of 1,802 evaluated for the overall survival endpoint". The survival analysis sizes printed beside the same table are 802 and 800, which sum to 1,602. This discrepancy is reported below and is not treated as a kernel finding.

## Deterministic Forensic Verification

Five checks were run. Printed values are the hazard ratios, intervals, p-value, counts, percentages and analysis sizes as they appear in the text and tables. Derived values are the geometric midpoints of the intervals, their rounding bounds, the complements of the counts, and the percentages recomputed from counts.

Check 1 (primary hazard ratio). The printed interval is 0.60 to 1.28. The geometric midpoint is 0.8764. Allowing for rounding of each printed interval bound to two decimals, the midpoint lies between 0.8710 and 0.8817. The printed ratio 0.88 has rounding bounds of [0.875, 0.885), and these overlap the midpoint bounds. The printed interval contains 1 and the printed p-value is 0.51, which are consistent with each other.

Check 2 (locoregional recurrence-free hazard ratio). The printed interval is 0.21 to 1.54. The derived midpoint is 0.5687, with bounds of 0.5610 to 0.5763. The printed 0.57 has bounds [0.565, 0.575), which overlap the midpoint bounds.

Check 3 (disease-related hazard ratio). The printed interval is 0.67 to 1.51. The derived midpoint is 1.0058, with bounds of 1.0004 to 1.0112. The printed 1.00 has bounds [0.995, 1.005). The overlap is narrow, from 1.0004 to 1.005, and the check passed within that overlap.

Check 4 (Table 2, primary endpoint). The derived percentages are 59/784 = 7.526 (printed 7.5, bounds [7.45, 7.55)) and 50/772 = 6.477 (printed 6.5, bounds [6.45, 6.55)). The row totals 784 and 772 sum to the printed analysis size 1,556. The counts 59 and 50 were entered with their complements 725 and 722.

Check 5 (Table 1, age 39 or younger). The row totals 821 and 820 match the printed totals. The four printed age counts sum to 821 for no regional nodal irradiation (119 + 207 + 266 + 229) and to 820 for regional nodal irradiation (120 + 215 + 274 + 211), which are derived sums. The whole-number percentages are 119/821 = 14.494 (printed 14, bounds [13.5, 14.5)) and 120/820 = 14.634 (printed 15, bounds [14.5, 15.5)). The first percentage lies close to the upper rounding bound.

Kernel results: all five checks returned the claimed verdict.

![Recomputation flow](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For the primary hazard ratio, the printed midpoint of the confidence interval (0.8764) is inside the rounding bounds of the printed 0.88 under the interval rounding, but a midpoint at the low end of its bounds (0.8710) would round to 0.87. The printed value 0.88 is therefore consistent with the interval only over part of the bounds. For the disease-related ratio, the printed 1.00 is consistent with the interval only where the midpoint is at or below 1.005. The derived midpoint 1.0058 lies just outside that range at its central value, and it is inside the range only through the lower end of the rounding bounds. This is noted as sensitivity to rounding, not as a finding.

For Table 1, the printed percentage 14 for 119 of 821 is consistent only because 119/821 is 14.494, which sits just below the 14.5 rounding boundary. A count of 120 or more in that cell would have printed as 15. No value was altered for this sensitivity; the printed counts are used as printed.

For the survival endpoint, the printed death counts 45 (of 802) and 49 (of 800) give 5.61 and 6.125 percent, which print as 5.6 and 6.1. Using the stated denominators of 802 and 800, the printed death percentages are consistent. The text denominator of 1,802 would give 94 divided by 1,802, which is 5.22 percent. That derived value is shown only to illustrate how the two denominators differ.

## Falsification Checks & Alternative Explanations

The falsification field for every check is the Methods sentence "The stratified Cox proportional hazards model was used to estimate the hazard ratios and confidence intervals." It states that the reported ratios come from a stratified Cox model, which is the model whose midpoints were tested. Two alternative explanations were considered for the 1,802 figure. First, it may be a typographical transposition of 1,602, which is the sum of 802 and 800. Second, it may count patients enrolled rather than patients analyzed for survival, but the enrollment figure printed in the Results is 1,641, so this explanation does not match the printed totals. The printed death count of 94 equals 49 plus 45, which is consistent with a survival denominator of 1,602.

The rounding-based consistency of the hazard ratios does not rule out that the intervals were produced with asymmetric methods, which the midpoint test does not detect. The check is therefore a consistency test, not a test of the underlying model.

## Limitations & Scope of Verdict

The verdict covers five checks on printed hazard ratios, intervals, counts and percentages. It does not recompute the stratified log-rank or Cox p-values, because event times are not printed. It does not reproduce the subgroup analyses in Figure 3, the radiation quality assurance percentages, or the toxicity counts in Table S5, since those supplementary tables were not part of the cached text. No value was read from a figure image.

The cached text contains the discrepancy between 1,802 and 1,602 noted above. It was not counted as a kernel finding because the kernel tests the printed table and interval arithmetic, and the text statement is a single printed number with no check type that tests it directly. The verdict stated in proof.json is REPRODUCED_CLEAN, reflecting that all five kernel checks reproduced their printed values within rounding.
