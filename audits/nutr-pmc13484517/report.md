# Audit Report: Cross-national mortality among older Mexican-origin adults with diabetes and dementia

- Work ID: `nutr-pmc13484517`
- Track: `nutrition-epi`
- DOI: `10.1093/geronb/gbag130`
- PMCID: `PMC13484517`
- Journal: The journals of gerontology. Series B, Psychological sciences and social sciences

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text for PMC13484517 (source_id `pmc_pmc13484517`), cached locally. Every quote in this bundle was obtained with `desk.py quote` against that XML. The paper is an observational cross-national analysis of five-year all-cause mortality among Mexican-origin adults aged 74 and older. It uses the Hispanic Established Populations for the Epidemiologic Study of the Elderly (H-EPESE, United States, Wave 5, linked to Medicare claims) and the Mexican Health and Aging Study (MHAS, Mexico, 2003 wave). Models are flexible parametric survival models fit separately by country, with standardized survival obtained by g-computation.

Printed analytic samples are 995 respondents (United States) and 2,890 respondents (Mexico). The US sample text gives 2,069 respondents less 554 (no linkage consent), 501 (no continuous Medicare enrollment in the three prior years), 10 (no enrollment afterward) and 9 (missing condition variables). Those exclusions total 1,074 (derived), which leaves 995 and matches the printed N. The Mexico text gives 2,916 less 26 missing-variable exclusions, which is 2,890 (derived, matches). The sample-flow figure (Figure 1) was not read, and no value in this report was taken from a figure image.

Value provenance. Printed values are those in Tables 1 to 4 of the XML and the Results text. Derived values are computed by me from printed values: exponentials or logs of printed coefficients, printed percentages multiplied by printed n, differences and ratios of printed survival probabilities, and weighted or midpoint arithmetic. Supplementary Tables 1 and 2 and Supplementary Figures 1 and 2 are referenced but are not in the cached XML, and they were not checked.

## Audited Claims & Verbatim Quotes

The audited claims are the printed hazard ratios and confidence intervals (Tables 2 and 3), the five-year standardized survival, risk difference and risk ratio rows (Table 4), and the sample counts (Table 1). Each is anchored in the bundle's `proof.json` with the exact XML table text. The Table 2 US row reads "Diabetes only 0.608 0.131 1.836 [1.421, 2.372] ***". The Table 2 US dual row reads "Dual conditions 0.976 0.203 2.653 [1.781, 3.952] ***". The Table 2 Mexico dual row reads "Dual conditions 1.319 0.123 3.740 [2.937, 4.763] ***". The Table 3 Mexico men with dual conditions row reads "1.292 0.153 3.639 2.695 4.913 ***".

Table 4 rows audited: "Dementia only 0.492 0.241 0.672 [0.415, 0.583] [0.148, 0.333] [0.561, 0.803]" (US); "0.409 0.366 0.528 [0.341, 0.491] [0.289, 0.443] [0.439, 0.635]" (Mexico); and "0.366 0.367 0.500 [0.363, 0.599] [0.143, 0.389] [0.493, 0.822]" (US dual conditions, reported below as an uncounted discrepancy).

Table 1 count rows: "Panel A: United States (N = 995) 555 256 121 63" and "Panel B: Mexico (N = 2,890) 1,820 507 411 152".

Narrative claim audited. The Discussion states that absolute five-year survival is lower in the United States across condition groups, "with the widest gap observed among individuals with dual conditions." That sentence is compared against Table 4 below. It is reported as a discrepancy and not counted as a finding.

## Deterministic Forensic Verification

Regression consistency (regression_consistency kernel, five checks). For Table 2 (US diabetes only, US dual conditions, US women versus men, Mexico dual conditions) and Table 3 (Mexico men with dual conditions), I used the printed beta and SE on the log-hazard scale and the log of the printed hazard-ratio interval. The kernel recomputed the interval as beta plus or minus t times SE, using 1,000 degrees of freedom because df is not printed. The largest difference between that recomputed interval and the printed-log bounds is 0.0013 log units, inside the kernel tolerance of 0.03. All five checks returned REPRODUCED_CLEAN. Significance stars also reproduce from the printed coefficients: the US women coefficient gives z = -2.909 and two-sided p = 0.0036 (printed **), the Mexico women coefficient gives p = 0.0013 (printed **), and the Table 3 Mexico women coefficient gives p = 0.0444 (printed *). The Table 3 US women coefficient gives p = 0.0552 and is printed without a star, which agrees.

Ratio arithmetic (table_ratio_and_subgroup kernel, log-ratio midpoint, two counted checks). The US dementia-only risk ratio 0.672 with interval [0.561, 0.803] has a log-scale midpoint of 0.6712 (derived), inside rounding. The Mexico dual-condition risk ratio 0.528 with interval [0.439, 0.635] has a log-scale midpoint of 0.528 (derived). Both returned REPRODUCED_CLEAN. The US dual-condition row was evaluated as well and is described under the uncounted discrepancies below; it is not one of the counted checks.

Risk differences and risk ratios (derived, Table 4). Every printed risk difference equals the reference survival (0.733 for the US, 0.775 for Mexico) minus the row survival, to three decimals. Every printed risk ratio equals the row survival divided by the reference, within printed-rounding bounds. For example, the US dementia-only risk ratio is 0.6712 against printed 0.672, with bounds [0.6701, 0.6724]. The US dual-condition risk ratio is 0.4993 against printed 0.500, with bounds [0.4983, 0.5003]. The point estimates in Table 4 are internally consistent. The problem is confined to the interval.

Denominator conservation (supplement_conservation kernel, two checks). For the US, subgroup counts 555, 256, 121 and 63 sum to 995, the printed N, with zero declared exclusions. For Mexico, 1,820, 507, 411 and 152 sum to 2,890, the printed N. Both returned REPRODUCED_CLEAN. Derived death counts also reproduce: multiplying each printed mortality percentage by its subgroup n gives whole numbers (US 142, 102, 69, 40; Mexico 397, 148, 214, 90) that return the printed percentages to three decimals. The printed standard deviations match the sample (n minus 1) standard deviation of a binary outcome computed from those counts to within 0.001.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the US dual-condition row of Table 4, which is the one place where the printed values look unusual. The printed point estimates are internally consistent: 0.733 minus 0.366 is 0.367, the printed risk difference, and 0.366 divided by 0.733 is 0.4993 (derived), inside the rounding bounds [0.4983, 0.5003] of the printed risk ratio 0.500. The printed intervals are also consistent with one another: dividing the survival interval [0.363, 0.599] by the reference survival 0.733 gives [0.495, 0.817] (derived), close to the printed risk-ratio interval [0.493, 0.822], and 0.733 minus the same bounds gives [0.134, 0.370] (derived), close to the printed risk-difference interval [0.143, 0.389]. What does not match is the position of the points inside their intervals. The log-scale midpoint of the risk-ratio interval is 0.6366 (derived) against the printed 0.500, and the survival interval midpoint is 0.481 (derived) against the printed 0.366. In the other five non-reference rows the survival-midpoint offset is 0.001 to 0.007 (derived).

Sensitivity. Printed ratios carry three decimals, so the half-step is 0.0005, and rounding cannot account for an offset of 0.1366. The question is therefore not rounding but which interval method the authors used. Every printed point lies inside its printed interval, so the row is not an arithmetic impossibility. A resampling interval, such as a percentile bootstrap over the g-computation, can place a point estimate near one end of its interval when the sampling distribution is skewed, and the US dual-condition group is the smallest cell in the study (63 respondents, printed). The paper states the g-computation method but not how its intervals were obtained, so the row cannot be reproduced deterministically from the printed values.

For the counted checks, using 300 degrees of freedom instead of 1,000 changes the t multiplier from about 1.9623 to 1.9679, which moves each recomputed bound by at most about 0.0011 log units (derived), so the conclusions do not change.

## Falsification Checks & Alternative Explanations

The counted checks were tested against the main alternatives. For the regression intervals, the df assumption was varied as described above and did not change any result. For the Table 1 counts, the printed exclusion steps were summed and reproduce the analytic samples, so no undisclosed exclusion is needed. For the two counted risk-ratio rows, the printed intervals are log-symmetric within rounding, so the method question does not arise for them.

An earlier draft of this bundle counted the US dual-condition interval as a defect. On review it was not counted, for three reasons. First, the points lie inside their intervals, so the row does not violate any arithmetic identity. Second, the paper does not state its interval method, and a resampling interval could in principle produce a skewed interval in a 63-person group; the printed values cannot exclude that. Third, the three intervals in the row agree with one another, which fits a single shared source for the intervals (for example, a resampling run or a transcription from a different output) rather than an independent arithmetic error. A deterministic verdict on this row would need the authors' interval method.

Discrepancies seen but not counted. (a) The US dual-condition intervals in Table 4, described above. (b) The Discussion's sentence that the widest survival gap is among dual-condition respondents conflicts with Table 4. The absolute US-minus-Mexico gaps in five-year survival are 4.2 points for no condition, 10.0 for diabetes only, 7.6 for dementia only, and 4.3 for dual conditions (derived). The widest gap is diabetes only. This is a narrative statement rather than a printed statistic. (c) The Methods restrict the MHAS sample to ages 74 and older, but the H-EPESE flow gives no age step, while Table 1 and the study aim describe both samples as aged 74 and older. Figure 1A was not read. (d) The Mexican mean education is described as "3 years", while the printed Table 1 means weighted by subgroup n give about 3.4 years (derived). (e) Cox model estimates are described as available on request and were not checked.

## Limitations & Scope of Verdict

The overall verdict is REPRODUCED_CLEAN on nine counted checks: five regression-interval checks from Tables 2 and 3, two risk-ratio midpoint checks from Table 4, and two sample-count reconciliations from Table 1 whose mortality percentages reproduce as whole death counts. The verdict covers those checks only. It does not certify the US dual-condition intervals in Table 4, which could not be reproduced without the unstated interval method and are listed above as an uncounted discrepancy.

The analysis rests on the XML tables as rendered in the cached source. Figure 1, Supplementary Figures 1 and 2, Supplementary Tables 1 and 2, the Cox model estimates, and the raw H-EPESE and MHAS data were not available or not checked. No value in this report was read from a figure image. Degrees of freedom are not printed for the regression intervals, so the normal-approximation sensitivity described above applies.
