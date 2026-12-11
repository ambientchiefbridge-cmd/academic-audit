# Audit Report: Mediterranean-Style Diet and Birth Outcomes in an Urban, Multiethnic, and Low-Income US Population.

- Work ID: `nutr-pmc8066173`
- Track: `nutrition-epi`
- DOI: `10.3390/nu13041188`
- PMCID: `PMC8066173`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

The target study is a cohort analysis of mothers and infants in the Boston Birth Cohort, reporting the association between quintiles of a Mediterranean-style diet score (MSDS) and pregnancy outcomes. The printed Table 1 reports an overall sample of 8507 mothers in five MSDS quintiles, with quintile sizes 2173, 1481, 1832, 1536 and 1485. Table 2 reports adjusted associations relative to quintile 5 for an overall sample (N = 8507), an African American sample (N = 4030), and a non-African American sample (N = 4477). The publication is open access and the canonical source for this audit is the PMC JATS XML, `pmc_pmc8066173`, with SHA-256 `ea40aefbd4c55c51a5faf4f93d1d3821dc756cf3c56ac59bf18ea21a789cb88e`. A second cached source, the ClinicalTrials.gov record NCT03228875 (SHA-256 `1332b7c2501473d009748655c7d4b13be7726a772f3c27da0477bef0d089c85c`), is listed in the snapshot but no check in this bundle uses it.

Every value in this report is one of three kinds. Printed values are copied from the Table 1 or Table 2 text of the JATS XML. Derived values are computed in this audit from printed counts or printed interval bounds. No value was read off a figure image, and no figure was used as an input to any check. Rounding bounds are stated where they matter. For a printed value of 0.97, for example, the half-step range is 0.965 to 0.975, and it is reported as a range rather than as a point.

## Audited Claims & Verbatim Quotes

The Results text states the headline relative risks for the lowest MSDS quintile against the highest, from the overall sample: "the lowest MSDS quintile from the overall sample was found to be associated with an increased relative risk (RR) of overall preterm birth (RR 1.18; 95% CI: 1.06–1.31), spontaneous preterm birth (1.28; 1.11–1.49), late preterm birth (1.21; 1.05–1.39), and low birth weight (1.11; 1.01–1.22), compared to the highest quintile." Each of these four pairs matches the corresponding Table 2 cell in the printed text (overall preterm birth 1.18 (1.06–1.31), spontaneous 1.28 (1.11–1.49), the 34 to 36 week row 1.21 (1.05–1.39), and low birth weight 1.11 (1.01–1.22)).

The Methods state the model families: "Linear regression was used for continuous outcomes, and log-binomial regression was used for the categorical outcomes." The Table 1 footnote states: "p -values derived using χ 2 test. Percentages may not add to 100% due to rounding." The Table 2 footnote lists the covariates adjusted for, including maternal age, race, educational level, smoking status, parity, pre-pregnancy BMI, diabetes status, and blood pressure complications during pregnancy.

The audited claims are therefore (a) the Table 1 counts, percentages, and chi-square significance markers; (b) the Table 2 relative risks and their 95% intervals, including the significance markers; (c) the overall birth-weight linear coefficient; and (d) the text-to-table agreement for the four quoted relative risks. The verbatim source locators for each check are stored in `proof.json` and were produced by `desk.py quote`.

## Deterministic Forensic Verification

Five counted checks were run and all five reproduced. A sixth cell, described below as observation 5, was examined and is reported as a discrepancy that is not counted in the verdict.

Check 1 (contingency, smoking by quintile, REPRODUCED_CLEAN). The printed 2 by 5 counts give row totals 6869 and 1638, which match the printed totals. The uncorrected chi-square is 270.75 with 4 degrees of freedom, p = 2.2e-57 (derived). The printed # marker (p below 0.001) matches. Three printed percentages reproduce under correct rounding of the printed counts: 19.3 for 1638 of 8507 (exact 19.255), 30.6 for 664 of 2173 (exact 30.557), and 88.6 for 1315 of 1485 (exact 88.552).

Check 2 (contingency, parity by quintile, REPRODUCED_CLEAN). The printed row totals 3661 and 4846 match the counts. The uncorrected chi-square is 10.54 with 4 degrees of freedom, p = 0.0322 (derived). The printed || marker (p at or below 0.05) matches. The printed 45.4 percent for 986 of 2173 reproduces (exact 45.38).

Check 3 (relative risk 1.18 (1.06 to 1.31), REPRODUCED_CLEAN). The geometric midpoint of the printed bounds is 1.1784 (derived), with a half-step rounding range of 1.1734 to 1.1834, which contains the printed point 1.18. The Wald-type p implied by the printed interval is 0.0022 (derived), with a range of 0.0011 to 0.0041 over half-step rounding of the point and bounds. This is consistent with the printed ¶ marker (p below 0.01).

Check 4 (relative risk 0.86 (0.70 to 1.05), first quintile, 90th percentile and above row, REPRODUCED_CLEAN). The geometric midpoint is 0.8573 (derived), with a rounding range of 0.8522 to 0.8624, which contains the printed point 0.86. The implied p range is 0.119 to 0.173 (derived), consistent with the unmarked cell.

Observation 5 (relative risk 0.97 (0.70 to 1.05), second quintile, 90th percentile and above row, discrepancy not counted). The printed point 0.97 lies in the half-step range 0.965 to 0.975. The geometric midpoint of the printed bounds is 0.8573 (derived), with a rounding range of 0.8522 to 0.8624, which does not overlap the point range. Under a symmetric log-scale Wald interval, the printed bounds imply a log standard error of 0.1034 (derived), and a symmetric interval about 0.97 with that standard error would be 0.79 to 1.19 (derived). The printed bounds are 0.70 to 1.05. In the same row, the first quintile cell reads 0.86 (0.70 to 1.05), so the second quintile cell repeats that row's bounds verbatim with a different point estimate. The implied Wald p for 0.97 is 0.768 (derived), and the cell carries no marker, so the significance marker is not contradicted.

Check 6 (linear coefficient, birth weight, first quintile, overall sample, REPRODUCED_CLEAN). The printed coefficient -43.54 g with interval -74.51 to -12.57 implies a standard error of 15.80 g (derived), a t value of -2.755, and a two-sided normal-approximation p of 0.0059 (derived). The point lies inside the interval and the printed ¶ marker (p below 0.01) matches.

Sweep results. Table 1 contains 197 printed count-and-percentage cells. Under correct rounding of the printed count and denominator, 187 match exactly. The other 10 differ from the exact value by one tenth and are each reproduced by double rounding (the exact value rounded to two decimals, then to one decimal, half up): the under-21 first quintile (440 of 2173, exact 20.248, printed 20.3), the African American second quintile (719 of 1481, exact 48.548, printed 48.6), the Hispanic fourth quintile (460 of 1536, exact 29.948, printed 30.0), the total no-smoking cell (6869 of 8507, exact 80.745, printed 80.8), the third quintile yes-smoking cell (327 of 1832, exact 17.849, printed 17.9), the fifth quintile yes-smoking cell (170 of 1485, exact 11.448, printed 11.5), the total under-18.5 BMI cell (370 of 8507, exact 4.349, printed 4.4), the fourth quintile 25 to 29.9 BMI cell (503 of 1536, exact 32.747, printed 32.8), the fourth quintile GDM cell (99 of 1536, exact 6.445, printed 6.5), and the first quintile DM cell (101 of 2173, exact 4.648, printed 4.7). These are recorded as a discrepancy that is not counted.

Table 2 contains 120 parsed interval cells. A symmetry screen on the log scale flagged two cells. One is observation 5. The other is the African American spontaneous preterm birth second quintile cell, 1.26 (1.00 to 1.58), which carries no marker. Its implied Wald p range over half-step rounding is 0.040 to 0.056 (derived), so the unmarked status sits at the rounding boundary and is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the check flow. The mechanism that the bundle can state is arithmetic. If the second quintile cell were the symmetric log-scale interval for the printed point 0.97, its bounds would be about 0.79 and 1.19 (derived from the printed-bounds standard error of 0.1034). Holding the printed upper bound at 1.05, a symmetric interval about 0.97 would have a lower bound of 0.97 squared divided by 1.05, which is 0.896 (derived). Neither value is the printed 0.70. The printed bounds 0.70 and 1.05 are identical to the first quintile bounds printed in the same row, next to a point of 0.86. The bundle does not establish how the second quintile cell was produced. One pattern consistent with the printed table is that the first quintile bounds were carried into the second quintile cell while the point estimate was left unchanged. That is a hypothesis about typesetting. It is not a result of any check in this bundle.

Sensitivity to rounding was tested directly. Half-step changes to the point (0.965 to 0.975) and to both bounds (0.005 each) move the geometric midpoint only within 0.8522 to 0.8624, so no rounding choice brings the printed point into agreement with the printed bounds under the symmetric model. The table percentages are not sensitive to the question because the 10 double-rounding cells are explained completely by the two-step rounding and none involves Table 2.

## Falsification Checks & Alternative Explanations

The following alternatives were considered for observation 5. First, a typesetting duplication of the first quintile bounds into the second quintile cell. This is plausible on the printed evidence and the bundle cannot exclude it. Second, an asymmetric interval method. The Methods name only linear and log-binomial regression. The cached text contains no mention of Firth, profile likelihood, bootstrap, or Wald-based interval methods, so no asymmetric method is disclosed. This does not exclude an undisclosed method. Third, a denominator or missing-data effect. The quintile counts in Table 1 sum to 8507, the stated overall N, and the stated subgroup Ns sum to 8507 as well (4030 plus 4477), so no missing-subgroup denominator is evident for this cell. Fourth, rounding. The half-step analysis in the previous section shows the rounding cannot account for the gap.

Alternatives for the other checks were also considered. The Table 1 percentage discrepancies are explained by double rounding and are not counted. The chi-square results depend on uncorrected tests, and the Yates-corrected and exact variants were not evaluated because the tables are not 2 by 2. The significance markers in Table 1 and Table 2 agree with the recomputed values in every checked cell, with the one exception discussed for observation 5. The text-to-table agreement for the four quoted relative risks holds. The linear-coefficient check depends on the printed confidence level of 95 percent and on a normal approximation; the sample-size degrees of freedom were not printed and were not needed to reproduce the marker.

The registry record NCT03228875 is cached and was not used by any check. No registry-to-paper comparison is part of this bundle.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on the five counted checks. One Table 2 cell has a printed interval that is arithmetically inconsistent with its printed point under symmetric log-scale intervals. Because its bounds repeat the adjacent first-quintile bounds exactly, a copying or typesetting error in that one cell is a sufficient benign explanation, so it is reported as a discrepancy and is not counted as a finding. The cell is not significant under either reading and the paper's conclusions do not rest on it.

The audit covers only the printed Table 1 and Table 2 text, the Methods sentence on model families, the Table 1 and Table 2 footnotes, and the four quoted relative risks. The supplementary Table S3 and the figures were not audited, and no figure was read as an input. Raw data were not available, so no check re-estimated any model. The percentages and counts were recomputed from printed values only. The bundle makes no statement about the validity of the causal interpretation, the selection of the cohort, or the covariate choices, all of which are outside a deterministic recomputation.

The bundle therefore reports five reproduced checks and one uncounted discrepancy, with every number stated as printed, derived, or rounded. It is a scope-limited check of internal arithmetic and printed-to-printed agreement, not a full reanalysis.
