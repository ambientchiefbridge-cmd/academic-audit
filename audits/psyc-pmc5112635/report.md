# Audit Report: Changes in health care inequity in Brazil between 2008 and 2013.

- Work ID: `psyc-pmc5112635`
- Track: `psych-behavior`
- DOI: `10.1186/s12939-016-0431-8`
- PMCID: `PMC5112635`
- Journal: International journal for equity in health

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC5112635, recorded in `source_snapshot.json` with its SHA-256. The paper uses two national household surveys, PNAD 2008 and PNS 2013. It fits Poisson regression models for adjusted prevalence ratios and computes a Horizontal Equity Index (HEI) for four outcomes. Table 1 prints unweighted sample sizes of 271,677 (PNAD 2008, aged 18 and older) and 60,202 (PNS 2013, selected individuals). Table 2 prints N = 317,462 for each of its four outcome models. No supplementary file, registry record or figure value was used. Figures 1 and 2 were not read for numbers.

## Audited Claims & Verbatim Quotes

The quotes below were extracted with `desk.py quote` and anchored in the JATS XML:

- Methods: the 271,677 count (Sec2), the 60,202 count (Sec2), and the statement that household members not selected for the second questionnaire part "were dropped from the PNS 2013 sample used in this study" (Sec2).
- Results text (Sec10): "Utilization of doctor visits in the past year (70 % v. 75 %)".
- Table 1, doctor visit row: 69.81 [69.44,70.18] for 2008 and 74.20** [73.43,74.96] for 2013.
- Table 2: the N row ("N 317462 317462 317462 317462") and its note that results "are prevalence ratios and 95 % CIs from multivariable Poisson regression models".
- Table 2 rows for hospital admission: moderate need 3.15*** [2.69, 3.69]; high need 5.97*** [5.18, 6.87]; age 65 and older 1.42*** [1.24, 1.63].
- Results text (Sec10) repeats the moderate-need and high-need hospital ratios as "PR = 3.15" and "PR = 5.97".

## Deterministic Forensic Verification

Four kernel checks are sealed. One is a text-to-table comparison that failed. Three are log-ratio interval checks on Table 2 rows with wide intervals, and they passed.

The Results text says doctor visits in the past year were "70 % v. 75 %" in 2008 and 2013. Table 1 prints 69.81 and 74.20. The first value rounds to 70. The second rounds to 74, not 75. The gap of 0.80 points exceeds the 0.505 points that rounding of the two values can produce (chk-5). The other values in the same sentence match Table 1 after rounding: 39 and 44 for dentist visits, and 73 and 77 for a usual source of care.

The three ratio checks used decimals = 2, ratio kind PR, and asymmetric method not disclosed. The kernel returned no anomalies. The implied geometric midpoints are 3.151, 5.965 and 1.422, against printed values of 3.15, 5.97 and 1.42. These midpoints are derived. The printed values and intervals are printed. The z values derived from each interval (14.2, 24.8 and 5.0) are consistent with the printed three-star marks.

All printed ratio and interval pairs in Table 2 were also tested by hand for rounding feasibility under a log-symmetric interval. None is infeasible. Only the three rows above were sealed.

Table 1 percentages in the 2008 age, education and region blocks, and in the 2013 education and race blocks, sum to 100.00. The 2013 region block sums to 99.99, which is within the five-row rounding tolerance. These percentages are survey-weighted and no printed count reproduces them, so no kernel check was run and none is counted.

Table 3 HEI intervals were checked by hand for symmetry. All point and interval pairs fall within rounding windows except one boundary case, described below. No kernel mode for additive HEI intervals was run. The prevalence-adjusted HEI is defined as the HEI divided by one minus the prevalence. All eight printed values reproduce from Table 1 prevalence, for example 0.0537 / (1 - 0.6981) = 0.178 and 0.0586 / (1 - 0.7420) = 0.227. The second example confirms 74.20, since a prevalence of 75% would give 0.234.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The table value of 74.20 is supported twice: its interval (73.43 to 74.96) is centred on it, and it reproduces the prevalence-adjusted index in Table 3. The text value of 75 is the one that differs. With 74 in the text, the sentence would match Table 1 throughout.

The regression sample was examined separately. The two surveys contribute 271,677 + 60,202 = 331,879 adults, and every model in Table 2 prints N = 317,462. The difference is 14,417, or 4.34% of the combined total. A model that uses only records with complete covariates would have a smaller N. The paper does not state such a rule and does not give a reason for the difference. It also does not state that the two numbers should be equal. The difference is therefore reported as a gap in the description of the sample, with no sealed verdict.

Rounding windows for the three sealed rows are derived from the printed two-decimal values. For moderate need, the feasible true ratio is 3.1455 to 3.1556, which overlaps the printed window 3.145 to 3.155. For high need, it is 5.9604 to 5.9705 against 5.965 to 5.975. For age 65 and older, it is 1.4166 to 1.4267 against 1.415 to 1.425.

Four rows sit near the edge of their rounding window. Each is consistent, and none is sealed. For private plan hospital admission, the printed 2.07 requires a true ratio between 2.065 and 2.068, of a feasible range of 2.0579 to 2.0680. For college hospital admission, the printed 0.95 requires 0.945 to 0.9474, of 0.9373 to 0.9474. For FHS against UBS, moderate-need hospital admission, the printed 0.81 requires 0.805 to 0.8073, of 0.7971 to 0.8073. For age 35 to 44 hospital admission, the printed 1.2 requires 1.1950 to 1.2000, of 1.1899 to 1.2000. A boundary case in Table 3 is the prevalence-adjusted HEI for 2008 doctor visits, 0.178 with interval 0.169 to 0.185. Its interval midpoint can reach 0.1775 only at the closed rounding edge, so it is feasible only there and is not sealed.

## Falsification Checks & Alternative Explanations

For the doctor-visit percentage, three alternatives were tested. First, rounding cannot turn 74.20 into 75. Second, the upper confidence bound of 74.96 would round to 75, but every other number in the sentence follows a point estimate. Third, a different weighting could give a different percentage, but the Table 1 note says its percentages are already adjusted for the survey design, and no second estimate is printed in the paper.

For the regression sample, the Table 1 and Table 2 notes and the Methods were read for a missing-data rule. The only stated reduction is the removal of 2013 household members who were not selected for the second part of the questionnaire. That reduction is already reflected in the 60,202 count.

The three sealed ratio checks rest on Poisson models whose interval method the paper does not describe in detail. Within the rows tested, the printed star marks agree with the z values derived from the printed intervals.

## Limitations & Scope of Verdict

This verdict covers the printed values in the JATS tables and the Results text only. Additional files 1 to 3, which the paper cites for sample comparisons and interaction probabilities, were not available for audit and were not used. The paper does not state the scale on which Poisson confidence intervals were computed. The ratio checks assume log-symmetric intervals, which is an assumption and not a printed fact. HEI standard errors come from ADePT as stated in the Methods, but the HEI intervals were not recomputed. The verdict does not address the substantive conclusions of the paper, and the one confirmed discrepancy is a descriptive percentage in the text that does not enter any model.
