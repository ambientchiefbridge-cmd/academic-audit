# Audit Report: Remdesivir in adults with severe COVID-19: a randomised, double-blind, placebo-controlled, multicentre trial.

- Work ID: `clin-pmc7190303`
- Track: `clinical-trials`
- DOI: `10.1016/S0140-6736(20)31022-9`
- PMCID: `PMC7190303`
- Journal: Lancet (London, England), 2020

## Target Work & Canonical Source Anchors

The target is the 2020 Lancet randomised trial of intravenous remdesivir in adults admitted with severe COVID-19, conducted at ten hospitals in Hubei, China (Wang Y et al.; registered as NCT04257656). The primary outcome is time to clinical improvement on a six-point ordinal scale by day 28. The trial enrolled 237 patients between 6 February and 12 March 2020, randomised 2:1 to remdesivir (n = 158) or placebo (n = 79). One placebo patient withdrew consent after randomisation, leaving 158 and 78 in the intention-to-treat population. The JATS record has four tables and three figures, and it cites a supplementary appendix and a ClinicalTrials.gov registration. The canonical source is the PMC JATS XML record for PMC7190303, with the registry entry cached alongside it.

This audit used the printed tables and the running text. The figure images, including the Kaplan-Meier trial profile, were not read, and no value in this report was taken from a figure. The appendix is referenced by the article but was not part of the cached source, so no appendix value was used.

## Audited Claims & Verbatim Quotes

The checks rely on the following printed extracts, each returned by `desk.py quote`.

- Table 1, sex: "Sex Men 89 (56%) 51 (65%) Women 69 (44%) 27".
- Results text, adverse events: "Adverse events were reported in 102 (66%) of 155 remdesivir recipients versus 50 (64%) of 78 placebo recipients".
- Table 3, Day 28 mortality: "Day 28 mortality 22 (14%) 10 (13%) 1·1% (-8·1 to 10·3)".
- Table 3, Day 28 clinical improvement: "Day 28 103 (65%) 45 (58%) 7·5% (-5·7 to 20·7)".
- Table 3 and Results text, hazard ratio: "1·23 (0·87 to 1·75)" and "HR 1·52 [0·95-2·43]" (the latter for the subgroup treated within 10 days of symptom onset).

The audited claims are that the printed group percentages follow from the printed counts and denominators at whole-number precision, and that each printed hazard-ratio confidence interval is symmetric about its estimate on the log scale.

## Deterministic Forensic Verification

Six checks were run and all six returned REPRODUCED_CLEAN.

- chk-1 (contingency, Table 1 sex): the 2 by 2 counts sum to the printed group sizes 158 and 78 (subject total 236). The printed percentages 56, 44, 65 and 35 reproduce at whole-number precision.
- chk-2 (contingency, adverse events): the 102 of 155 and 50 of 78 counts reproduce the printed 66 percent and 64 percent. The safety denominators of 155 and 78 match the text.
- chk-3 (contingency, Day 28 mortality): 22 of 158 gives 13.9 percent, printed as 14. 10 of 78 gives 12.8 percent, printed as 13.
- chk-4 (contingency, Day 28 clinical improvement): 103 of 158 gives 65.2 percent, printed as 65. 45 of 78 gives 57.7 percent, printed as 58.
- chk-5 (log-ratio CI midpoint): for HR 1.23 with 95 percent CI 0.87 to 1.75, the log of the estimate is 0.207, and the midpoint of the log interval bounds is 0.210. The difference lies within the rounding of the two-decimal estimate.
- chk-6 (log-ratio CI midpoint): for HR 1.52 with 95 percent CI 0.95 to 2.43, the log estimate is 0.419 and the log-interval midpoint is 0.418. This is consistent within rounding.

Values derived outside the check kernel, and therefore not counted, are listed here. I recomputed all 163 printed whole-number percentages in Tables 1, 2, 3 and 4 and in the Results text from the printed counts and denominators. Every one matched at whole-number precision. I also recomputed the Wald rate differences and 95 percent intervals reported in Table 3 for Day 28 mortality (1.1 percent, interval -8.1 to 10.3), Day 14 and Day 28 clinical improvement (3.5 percent, -8.1 to 15.1; 7.5 percent, -5.7 to 20.7), and the early and late mortality subgroups. Each matched the printed value to one decimal place. The Discussion figure of 0.4 percent of patients on invasive ventilation or ECMO at enrolment equals 1 of 236 (0.42 percent) from the Table 1 day 1 categories. The text figure of a five-day difference in median time to improvement (18 versus 23 days) matches the printed medians.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the verification path. Printed counts and denominators are checked against their printed percentages, and the printed hazard-ratio intervals are checked on the log scale. No counterfactual value was needed, because every counted check reproduced.

For sensitivity, the adverse event row was recomputed with the randomised remdesivir denominator of 158 in place of the safety denominator of 155. Using 158 instead of 155 for that row would change the remdesivir figure from 65.8 to 64.6 percent, which would print as 65 rather than 66. The paper uses 155 for safety throughout and the Table 4 header states n = 155, so the printed 66 percent is the value consistent with the stated denominator. This sensitivity does not affect any counted check.

## Falsification Checks & Alternative Explanations

The Day 28 subgroup deaths do not sum to the total. In the remdesivir group, early (8) and late (12) deaths total 20, while Table 3 reports 22 deaths. The subgroup denominators are 71 and 84 (155 in total), and the footnote states that three remdesivir patients did not start treatment and are excluded from the timing subgroups. The two remaining deaths could belong to those three patients, which would make the table internally consistent. The paper does not say how those deaths are allocated, so the gap is recorded as an undisclosed allocation and is not counted.

The Day 28 death count also differs in denominator between sources. Table 3 reports 22 deaths as 14 percent of 158. The day 28 six-category scale in the same table reports 22 of 150 (15 percent). The denominators differ by eight patients, and the paper does not state why. Because a different plausible denominator removes the apparent mismatch, it is not counted.

The power statement in the Results says that, with 236 patients, power fell from 80 percent to 58 percent. The assumed event count and hazard ratio behind that figure are not fully printed, so it cannot be recomputed from the paper alone. It is recorded as not checked.

The Table 1 median age (66 and 64 years) and the Results median (65 years, IQR 56 to 71) are not in conflict, because the pooled median is a different quantity from the group medians. Nothing in this item is counted.

## Limitations & Scope of Verdict

The verdict covers six checks on printed values: four contingency checks on group percentages and two log-scale midpoint checks on hazard-ratio confidence intervals. The trial was not re-analysed. The Cox model, the log-rank test, the ordinal logistic model and the Hodges-Lehmann estimates were not refitted, because record-level trial records are not in the bundle. The Wald rate-difference intervals were recomputed by hand and are described above as derived, not as counted checks. The supplementary appendix was referenced but not in the cache, so appendix values, including the per-protocol and sensitivity hazard ratios cited to it, were not checked. The figure images, including the viral load and time-to-improvement plots, were not read. The verdict is REPRODUCED_CLEAN for the six counted checks and makes no finding about the subgroup death allocation, the denominator difference for Day 28 deaths, or the power figure.
