# Audit Report: Supplementary Private Health Insurance and Household Debt, Health Care Utilization, and Medical Spending Following A Health Shock.

- Work ID: `appl-pmc11977816`
- Track: `applied-econ`
- PMCID: `PMC11977816`
- Journal: International journal of social determinants of health and health services (2025)

## Target Work & Canonical Source Anchors

The audited article uses Korean Welfare Panel Study data for 2009 through 2017 to compare households with and without supplementary private health insurance (PHI) after a health shock. The analysis sample is 842 households: 321 subscribers and 521 nonsubscribers. The text states the sample explicitly: "After these exclusions, our sample included 842 households that experienced a health shock during our sample period, 321 of which had private supplemental health insurance coverage and 521 of which did not." The canonical source is the PubMed Central JATS XML for PMC11977816, cached locally with its full-text file, media manifest and S3 manifest.

Precheck found three tables, three figures, one supplementary file and no code repository. No retraction, expression of concern or prior-scrutiny notice was flagged. The JATS was the only source used. The figure images were not digitized, and the single supplementary file was not parsed.

Table 1 reports means or percentages with SDs for the two groups. Table 2 reports difference-in-differences (DD) estimates on household debt, in linear probability model (LPM) and ordinary least squares (OLS) form, with standard errors and significance stars across five debt categories and four specifications. Table 3 reports the same design for medical cost, outpatient visits, inpatient visits and hospitalized days. Tables 2 and 3 print standard errors but no confidence intervals or p-values.

## Audited Claims & Verbatim Quotes

The abstract states that the analysis "found no significant differences in household debt or the financial burden of a health shock between those with and without supplemental health insurance coverage following a shock," and that households with supplemental coverage "used more medical services ... and incurred additional medical expenses." The sample sentence quoted above fixes the denominators at 521 nonsubscriber households and 321 subscriber households.

The Table 1 rows that carry percentages with SDs are quoted from the JATS table, for example "family type, single 35.51% 0.479 7.17% 0.258" and "employment type, unemployed or economically inactive 65.83% 0.475 30.84% 0.463". Eleven Table 1 rows are percentage rows: family type single, Medical Aid coverage, head male, head unemployed or economically inactive, three household-member share rows, and the four health-shock-type rows (cancer, coronary heart disease, cerebrovascular disease, rare and incurable disease). Eight of these rows were sealed, giving sixteen group-specific cells, and the three share rows were not tested. The health-shock-type quotes read "cancer 24.95% 0.433 37.69% 0.485 coronary heart disease 31.67% 0.466 23.36% 0.424 cerebrovascular disease (stroke) 31.48% 0.465 22.74% 0.420" and "rare and incurable disease 11.90% 0.324 16.20% 0.369". The health-shock rows are treated as household-level proportions, because each household experienced a health shock; the printed subscriber and nonsubscriber columns sum to 100.00 and 99.99, which is consistent with one shock type per household, although the paper does not say so.

## Deterministic Forensic Verification

Sixteen GRIMMER checks were run, one per group-specific percentage cell. Each check takes the group size n (521 or 321), the printed proportion (the printed percentage divided by 100, at four decimals), the printed SD at three decimals, a 0 to 1 scale, and the sample-SD convention. The kernel reports whether some integer count of ones gives a mean that rounds to the printed value and an SD that rounds to the printed SD.

All sixteen cells are feasible, and each has one witness count. Binary rows: nonsubscriber family type single, 185 of 521 (exact SD 0.478999, printed 0.479); subscriber family type single, 23 of 321 (SD 0.258312, printed 0.258); nonsubscriber Medical Aid, 84 of 521 (SD 0.368095, printed 0.368); subscriber Medical Aid, 13 of 321 (SD 0.197433, printed 0.197); nonsubscriber head male, 389 of 521 (SD 0.435353, printed 0.435); subscriber head male, 279 of 321 (SD 0.337753, printed 0.338); nonsubscriber head unemployed or economically inactive, 343 of 521 (SD 0.474719, printed 0.475); subscriber head unemployed or economically inactive, 99 of 321 (SD 0.462558, printed 0.463). Health-shock rows: nonsubscriber cancer 130 of 521 (SD 0.433151); subscriber cancer 121 of 321 (SD 0.485378); nonsubscriber coronary heart disease 165 of 521 (SD 0.465636); subscriber coronary heart disease 75 of 321 (SD 0.423809); nonsubscriber stroke 164 of 521 (SD 0.464874); subscriber stroke 73 of 321 (SD 0.419817); nonsubscriber rare disease 62 of 521 (SD 0.324102); subscriber rare disease 52 of 321 (SD 0.369020). Each printed SD equals the sample-SD value rounded to three decimals.

Counts: sixteen cells run and sixteen sealed, all REPRODUCED_CLEAN. The fifteen non-percent rows of Table 1 were not run, because their means have no integer structure at the printed precision. The three household-member share rows were not run, because their denominator is the number of members, which is not printed. The DD estimates in Tables 2 and 3 were not run, because they print no confidence intervals or p-values. One single-star level in Table 2 is recorded below as an uncounted discrepancy.

Under the population-SD convention (dividing by n instead of n minus 1), eight of the sixteen cells fail to reproduce their printed SD at three decimals: the subscriber head-male cell (0.337227, printed 0.338), the nonsubscriber head-unemployed cell (0.474263, printed 0.475), the subscriber head-unemployed cell (0.461837, printed 0.463), the nonsubscriber and subscriber coronary-heart-disease cells (0.465189 and 0.423149, printed 0.466 and 0.424), the nonsubscriber and subscriber stroke cells (0.464428 and 0.419162, printed 0.465 and 0.420), and the subscriber rare-disease cell (0.368445, printed 0.369). In each of these eight cells the population value rounds one unit below the printed value. The paper does not state its SD convention. The sample-SD convention reproduces all sixteen printed values, so the sealed checks use it. This convention difference is recorded here and is not a finding.

The checks assume that the Table 1 percentages are unweighted. The paper states that "all models were weighted using the weights generated through the entropy balancing technique," but it does not say whether Table 1 is weighted. A weighted proportion does not sit on the integer-count grid used here, so the passes are evidence that Table 1 is consistent with unweighted counts over the stated group sizes.

## Counterfactual Mechanism & Sensitivity Analysis

The diagram shows the path each cell takes through the kernel: the group size and printed proportion give a candidate integer count, the count gives an exact sample SD, and the SD is compared with the printed value at its last digit.

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity to rounding is low for these cells. The printed percentage has a rounding band of half a unit of its last printed digit (0.005 percentage points), and for each cell there is one feasible integer count within that band. The SD comparison is made at three decimals, so the sample-SD values fall within half a unit of print for all sixteen cells. Under the population-SD convention the same counts give SDs one unit lower for the cells listed above, which is the only sensitivity of the verdict to convention.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted. None of the items below changes the verdict in this bundle.

1. Table 2, Exclude 2015 row, Other debt, LPM: 0.071* with SE 0.034. The implied two-sided normal p is 0.037, which the table legend would mark **. Across the printed rounding bands the implied p ranges from 0.033 to 0.041, so the single star is inconsistent with the legend at every rounding combination. The p<0.1 decision is unchanged, so this is recorded and not counted.
2. Table 2, Exclude 2015 row, Card debt, LPM: -0.028* with SE 0.017. The implied p is 0.0995. Within the printed rounding band the implied p runs from about 0.084 to 0.116, so the single star is compatible with some rounding and not with others. Not counted.
3. Table 1, Private health insurance block: the value 3.117 appears as the SD of the number of subscribed plans and as the mean of the monthly premium. This is one repeated printed value in two rows, not a whole-row duplication, and no deterministic test in this bundle links the two rows. Not counted.
4. The abstract's statement of no significant difference in household debt is read against Table 2's Other debt column, which carries single stars in the full-sample LPM (0.055*) and OLS (914.174*). The abstract's statement of additional medical expense is read against Table 3's medical-cost column, where the DD estimates carry no stars (LPM 0.012, OLS -1.057). These are comparisons of wording with printed stars. No deterministic test in this bundle decides them, and they are recorded without a verdict.

Alternative explanations for the convention result: the paper may use a population SD for some tables and a sample SD for others, or may print SDs computed on a weighted or trimmed sample. Any of these would move the feasible set. The sealed checks were run on the one convention that matches all sixteen cells.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on sixteen GRIMMER checks of group-specific Table 1 percentage cells. It does not evaluate the entropy-balancing weights, the household fixed-effects DD design, the parallel-trend assumption, the event-study figure, the choice of LPM or OLS, the medical-cost or utilization results, the policy interpretation, or the causal reading of the estimates. The DD estimates in Tables 2 and 3 were not recomputed, because the printed values include no confidence intervals or p-values, and the Korean Welfare Panel Study microdata were not available in this audit. The household-level reading of the health-shock rows is an inference from the design, not a printed statement. The figure images were not digitized. The single supplementary file was not parsed. The sealed checks support only the claim that the sixteen Table 1 percentage cells are arithmetically consistent with integer counts over the stated group sizes under the sample-SD convention.
