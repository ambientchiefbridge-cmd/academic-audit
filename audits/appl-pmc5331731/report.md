# Audit Report: Incentives to change: effects of performance-based financing on health workers in Zambia.

- Work ID: `appl-pmc5331731`
- Track: `applied-econ`
- DOI: `10.1186/s12960-017-0179-2`
- PMCID: `PMC5331731`
- Journal: Human resources for health

## Target Work & Canonical Source Anchors

- `pmc_pmc5331731` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5331731&retmode=xml` (SHA-256: `2f97fc7034927b770c125e021a4eb5828a6c86fc6f28262d80d652ba57ae06d5`)

The target paper studies whether performance-based financing (PBF) for health facilities in Zambia changed job satisfaction, motivation, and attrition among health workers. Districts were randomized to three arms: intervention (PBF), control 1 (enhanced financing not conditioned on outputs), and control 2 (business as usual). The quantitative part is a baseline and endline survey of 683 staff personnel, with a total of 147 + 87 + 92 = 326 at baseline and 166 + 92 + 99 = 357 at endline by arm. A qualitative sample of interviewees is reported in Table 3, with 76 interviewees at baseline and 54 at endline.

The JATS XML cached from the anchor above contains six tables and two figures. The audit used the table cells and running text only, and no number in this report is read from a figure. The cache also lists seven supplementary files (additional files), which were not opened because the four checks below need only the main-text tables. The editorial metadata in the XML gives a received date of 2016-02-04, an accepted date of 2017-01-05, and a published date of 2017-02-28, for a 336-day turnaround.

Table 1 is a hypothesis table without statistics. Table 2 reports baseline and endline means and proportions by arm, Table 3 reports qualitative sample counts, Table 4 to Table 6 report difference-in-difference coefficients with standard errors, and significance is marked with stars rather than printed p-values.

## Audited Claims & Verbatim Quotes

Four printed results were checked. Each quote was located with `desk.py quote` and is reproduced from the cached XML.

1. Table 3, gender of the baseline interviewees: "Gender Male 42 (55%) 27 (50%) Female 34 (45%) 27 (50%)." This is the source for check chk-1.
2. Table 3, highest qualification at baseline: "Degree 3 (4%) 3 (6%) Diploma 29 (38%) 18 (33%) Certificate 32 (42%) 17 (31%)." This is the source for check chk-2.
3. Table 3, facility assignment at endline: "RBF 23 (30%) 32 (59%) Control 1 23 (30%) 13 (24%) Control 2 30 (40%) 9 (17%)." This is the source for check chk-3.
4. Table 2, female share: "Female 0.42 0.38 0.42 0.41 0.36 0.49," with endline control 2 at n = 99. This is the source for check chk-4.

The Methods state that "Up to two health workers providing MCH services on the day of visit were interviewed for the survey in every facility, for a total of 683 staff personnel interviewed in two rounds." The qualitative Methods state that "The second objective of our study is to understand the possible channels through which financial incentives affect health care providers."

## Deterministic Forensic Verification

Printed values are the counts, percentages, proportions, and sample sizes in the XML. Derived values were computed by the audit from the printed values. No value was read off a figure.

Check chk-1 is a contingency check of the baseline gender counts. Counts are 42 male and 34 female, totalling 76, the printed interviewee total for baseline. The percentages are 42/76 = 55.26%, printed 55%, and 34/76 = 44.74%, printed 45%. Both agree with the printed values at zero decimals. This check is consistent.

Check chk-2 is a contingency check of the baseline highest-qualification counts. The counts are 3, 29, 32, 2, and 10, which sum to 76. The percentages are 3.95 (printed 4), 38.16 (printed 38), 42.11 (printed 42), 2.63 (printed 3), and 13.16 (printed 13). All five agree at zero decimals. This check is consistent.

Check chk-3 is a contingency check of the endline facility counts. The counts are 32 (RBF), 13 (Control 1), and 9 (Control 2), which sum to 54, the printed endline total. The percentages are 59.26 (printed 59), 24.07 (printed 24), and 16.67 (printed 17). All three agree at zero decimals. This check is consistent.

Check chk-4 is a GRIM check on a binary proportion. The printed value is 0.49 for female share in endline control 2, where n = 99. An integer count k gives k/99 that rounds to 0.49 at two decimals when k = 49, since 49/99 = 0.4949. The printed proportion is arithmetically possible at n = 99. The check does not establish that n = 99 was the denominator for every row of Table 2.

Across the four checks there is no decision flip and no statistic outside its rounding band. The verdict rests on these four checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the flow from printed counts and proportions to derived percentages and feasibility bounds, and then to the four checks. The sensitivity question is how much of a printed percentage can move before it fails to round to the printed value. For the facility table, the control 2 baseline cell reads 30 (40%). Its exact share is 30/76 = 39.47%. The rounding bound for a printed 40 is 39.5%, so the printed value misses the bound by 0.03 points, which the audit treats as within the tolerance described in the verification rules.

For the Table 2 female share at endline control 2, the denominator is the only free parameter. At n = 99 the printed 0.49 corresponds to a count of 49 (49/99 = 0.4949). The same printed value is also feasible at n = 98 (48/98 = 0.4898) and at n = 100 (49/100 = 0.49), so the printed value does not identify the denominator, and the check does not confirm n = 99 for that cell.

Counterfactual summary, computed by the audit: with a denominator of 76, no integer count rounds to 40% at zero decimals, because 30 gives 39.47% and 31 gives 40.79%. The printed count of 30 is the nearest integer to the printed share. The audit did not change any printed value in its checks.

## Falsification Checks & Alternative Explanations

Several single-cell mismatches were found. Each is contradicted by the other cells of its own row or column, or is smaller than the rounding tolerance, so each is recorded here and not counted as a finding.

- Table 3, facility assignment at baseline, control 2: printed 30 (40%); 30/76 = 39.47%, which misses the rounding bound by 0.03 points.
- Table 3, endline health centre staff: lab technician printed as 16 (28%). The other six health-centre categories sum to 26, the endline health-centre total is 42, and 16/42 = 38.1%, with the other shares summing to 100 when 38 is used. The printed 28 contradicts the count and the other cells.
- Table 3, endline district community medical office: others printed as 5 (40%). The endline DCMO subtotal is 12 (2 + 2 + 3 + 5), and 5/12 = 41.7%. The count and subtotal contradict the printed percentage.
- Table 2, other staff at baseline, control 2: printed 0.69 with n = 92. No integer count over 92 rounds to 0.69, since 63/92 = 0.68 and 64/92 = 0.70. In the other five columns, other staff equals 1 minus the classified daily employee share exactly, and here 0.32 + 0.69 = 1.01, while 1 minus 0.32 is 0.68.

A second alternative explanation concerns the sample sizes in the regression tables. Table 4 to Table 6 report N = 448 for intervention versus control 1, N = 462 for intervention versus control 2, and N = 345 for control 1 versus control 2. The arm totals in Table 2 give 313 intervention, 179 control 1, and 191 control 2 when both rounds are added, so the pairwise totals would be 492, 504, and 370. The regression samples are presumably panels of workers with complete records, but the text does not state this, so the gap cannot be explained from the paper. Because the gap depends on an exclusion the paper does not disclose, it is not counted.

Two further items were not counted. In Table 5, work conditions carries one star at p below 0.1 with coefficient 4.37 and standard error 2.18. Its normal-approximation p is about 0.045, which would read as two stars at 0.05 if the degrees of freedom were large. The standard errors are clustered at the district level, and the degrees of freedom are not printed, so the star level cannot be recomputed. In Table 6, the administrator coefficient of -0.10 with standard error 0.05 is marked two stars, and its t-value lies between roughly 1.7 and 2.3 across the rounding band. The same degrees-of-freedom issue applies.

Finally, the education shares at baseline control 1 (0.08, 0.40, and 0.49) sum to 0.97, which lies outside the rounding range for a partition that sums to one. The table does not state that the three education categories are exhaustive, so this is recorded as unresolved and not counted.

## Limitations & Scope of Verdict

The verdict applies only to the four checks described above. It does not cover the difference-in-difference coefficients in Tables 4 to 6, the significance stars in those tables, the Table 2 proportions other than the one tested, the qualitative findings, the supplementary additional files, or the figures. The audit did not run GRIM or GRIMMER on the means of count variables such as age, work days, and work hours, because the per-person integer structure of those variables is not stated. No raw survey data were available in the cache, so no regression was re-estimated. The clustered standard errors mean that p-values for the coefficients could not be recomputed without the cluster count. The verdict describes printed and derived numbers only and makes no statement about the authors' data collection.
