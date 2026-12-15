# Audit Report: Changes in rapid HIV treatment initiation after national "treat all" policy adoption in 6 sub-Saharan African countries: Regression discontinuity analysis.

- Work ID: `appl-pmc6557472`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1002822`
- PMCID: `PMC6557472`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC6557472, retrieved from NCBI eutils and recorded in `source_snapshot.json` with SHA-256 `bb7d52096041dfe44d81617d5a9ad43562d416de02383bccaf5f34d29aeb71f9`. The paper, published in PLoS Medicine in 2019, reports 814,603 patients enrolling in HIV care across six sub-Saharan African countries (Burundi, Kenya, Malawi, Rwanda, Uganda and Zambia) in four ART eligibility periods between 2004 and 2018. Of these, 38,533 enrolled under the treat-all policy between May 2016 and July 2018.

The paper contains four tables. Table 1 gives baseline characteristics by country and period. Table 2 gives the proportion of enrollees initiating ART on the day of enrollment, within 7 days, and within 30 days. Table 3 gives regression discontinuity estimates by country. Table 4 gives adjusted risk ratios for failure to initiate ART rapidly. The audit covered the arithmetic of Tables 1 and 2. Table 3 and Table 4 were read, and their printed values were inspected, but no check from them was counted. Each number in this report is labelled as printed (taken from the paper), derived (computed here), or bounded (computed from the printed rounding).

## Audited Claims & Verbatim Quotes

The first audited claim is the partition of the Table 1 cohort into the four enrollment periods. The printed row reads "Total N 814,603 389,416 216,832 169,822 38,533". The second claim is that the Table 2 overall proportions are patient-weighted averages of the six country rows. The printed overall row reads "59.2% 67.1% 81.6%", and the country rows sit in the same table. The third claim is that each Table 1 "Overall" percent female equals the period-weighted average of that country's four period values. Six rows were checked, for example the Burundi row "Percent female 63.8 65.7 61.6 63.3 59.7".

The methods sentence used as the falsification anchor for every check is: "The proportion of patients initiating ART rapidly in each of the 4 ART eligibility periods (at CD4 ≤ 200 or CD4 ≤ 250 cells/μl [period 1]; at CD4 ≤ 350 cells/μl [period 2]; at CD4 ≤ 500 cells/μl [period 3]; and treat all [period 4]) was calculated and stratified by country, sex, and age group". This sentence states that the reported proportions are stratified by country and period, which is the structure the checks rely on.

## Deterministic Forensic Verification

Ten checks were run through the deterministic kernels in `tools/forensics`. All ten returned REPRODUCED_CLEAN.

Check chk-1 used the `supplement_conservation` kernel in denominator mode. The printed main-text total is 814,603 (printed). The four period totals are 389,416, 216,832, 169,822 and 38,533 (all printed). Their derived sum is 814,603, which gives a gap of 0. No declared exclusions were involved.

Checks chk-2, chk-3 and chk-4 used the `table_ratio_and_subgroup` kernel in weighted-mean mode for Table 2. The six country subgroups use the period-4 enrollee counts (1,029; 10,236; 3,659; 1,290; 4,393; 17,926; all printed) as weights. The derived weighted means are 59.164 for enrollment on the day of enrollment (derived; printed 59.2), 67.077 within 7 days (derived; printed 67.1), and 81.562 within 30 days (derived; printed 81.6). The absolute gaps to the printed overall values are 0.036, 0.023 and 0.038 percentage points. The kernel tolerance for one-decimal inputs is 2 x 0.05 = 0.10 points.

Checks chk-5 through chk-10 used the same kernel mode for Table 1, with the four enrollment periods of each country as subgroups. The derived period-weighted percent female values are: Burundi 63.771 (printed 63.8), Kenya 66.481 (printed 66.5), Malawi 63.490 (printed 63.5), Rwanda 61.535 (printed 61.5), Uganda 62.835 (printed 62.8), and Zambia 62.023 (printed 62.0). The absolute gaps are 0.029, 0.019, 0.010, 0.035, 0.035 and 0.023 points, all inside the 0.10 tolerance.

Rounding bounds. Each printed percentage is known only to within 0.05 points. Carrying that interval through the weights gives a bounded range for each derived weighted mean. For Table 2 enrollment on the day of enrollment the bounded range is 59.114 to 59.214, which overlaps the printed-value interval 59.15 to 59.25. The Table 2 7-day and 30-day ranges are 67.027 to 67.127 and 81.512 to 81.612, which also overlap their printed-value intervals. The Table 1 ranges overlap their printed-value intervals in all six countries.

Derived arithmetic recorded but not counted. In each country column of Table 3, the predicted proportions just after minus just before treat-all adoption reproduce the printed risk difference. For example, Rwanda gives 78.9 minus 44.4 = 34.5 (printed 34.5), and Uganda gives 66.4 minus 70.6 = -4.2 (printed -4.2). The printed relative changes also reproduce, for example Rwanda 78.9 / 44.4 - 1 = 77.7 percent (printed 77.7). Table 4 subgroup counts sum to 38,533 in each block (age 7,259 + 31,274; sex 15,220 + 23,313; time since treat-all 14,075 + 12,035 + 8,737 + 3,686). These reconciliations are not entered as checks because Table 3 gives no standard errors, and Table 4 gives no printed percentages to reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation chain used for the checks. Table 1 and Table 2 enrollee counts form the weights. Those weights are applied to the printed subgroup percentages, and the result is compared with the printed overall value.

Sensitivity thresholds. Under the kernel rule, a row flags only when the derived value and the printed value differ by more than 2 x half-unit. For one-decimal values the half-unit is 0.05, so the flag band is the derived value plus or minus 0.10 points. For Table 2 enrollment on the day of enrollment (derived 59.164), a printed one-decimal overall value of 59.0 or lower, or 59.3 or higher, would have flagged. For the 7-day value (derived 67.077), a printed value of 66.9 or lower, or 67.2 or higher, would have flagged. For the 30-day value (derived 81.562), a printed value of 81.4 or lower, or 81.7 or higher, would have flagged. The printed values of 59.2, 67.1 and 81.6 sit inside these bands.

As a counterfactual, a printed day-of overall value of 59.3 would have produced a gap of 0.136 points (derived from 59.3 minus 59.164) and would have flagged. The printed value of 59.2 produces a gap of 0.036 points, which is inside the band.

## Falsification Checks & Alternative Explanations

The first alternative explanation is unweighted averaging. A simple unweighted mean of the six country day-of-enrollment proportions is 52.417 (derived), which is 6.8 points below the printed overall value of 59.2. The same unweighted approach gives 64.475 (derived) for Kenya percent female, against a printed overall value of 66.5. The printed overall values follow the enrollee-weighted averages, not the unweighted averages.

The second alternative explanation is a different denominator. The Table 2 country weights sum to 38,533, equal to the printed overall count and to the Table 1 period-4 totals. No exclusion was needed to reproduce the printed values, so the check does not depend on an undisclosed subset.

The third alternative explanation is rounding. The bounded ranges above contain the printed values in every check, so the agreement does not depend on a single rounding direction.

Printed values that were not counted. The Table 1 Malawi date for the treat-all period carries a footnote that the date was adjusted for documented policy rollout delays. This footnote concerns the date of guideline expansion and does not alter any count or percentage in the tables, so it was not treated as a discrepancy. The Table 3 p-values for differences in slopes, and the Table 4 ratio confidence intervals, were not counted as checks.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers only the ten recomputed checks on Tables 1 and 2. It does not assess the regression discontinuity estimates in Table 3, because the paper prints confidence intervals and p-values without the standard errors or the bandwidth-selection output needed to recompute them. It does not assess the adjusted risk ratios in Table 4, which were not counted as substantive checks. The precheck counted seven supplementary items for this paper, and none were read for this audit. No values were read from figure images, and the mechanism diagram is schematic. All percentages used in the checks are one-decimal values as printed, so the rounding bounds stated above are the limit of precision for every derived result.
