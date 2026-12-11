# Audit Report: Neighborhood disadvantage and individual-level life stressors in relation to breast cancer incidence in US Black women.

- Work ID: `nutr-pmc8609879`
- Track: `nutrition-epi`
- DOI: `10.1186/s13058-021-01483-y`
- PMCID: `PMC8609879`
- Journal: Breast cancer research : BCR

## Target Work & Canonical Source Anchors

The audited work is a prospective cohort analysis of 57,442 Black women from the Black Women's Health Study, with 2,167 incident invasive breast cancer cases reported in the abstract and Table 1. Hazard ratios were estimated with Cox proportional hazards regression. The source anchor is the PubMed Central JATS XML for PMC8609879, retrieved through the NCBI efetch endpoint and cached by the desk tool; the digest is recorded in `source_snapshot.json` in this bundle. The precheck found four tables and no figures in the cached full text, and one supplement reference.

Every number in this report is one of three kinds. Printed values are numbers quoted from the paper. Derived values were computed by the audit from printed values. No values were read off figure images, because the paper has none in the cached text.

## Audited Claims & Verbatim Quotes

Four hazard ratios with 95 percent confidence intervals were selected for the log-scale midpoint test. Each is quoted verbatim from the abstract, which repeats the Results text, and was located with `python tools/desk.py quote`.

- Childhood sexual abuse, four or more assaults versus no abuse, ER-positive: "HR = 1.35, 95% CI 1.01-1.79".
- Marital status, married or living together versus single, ER-positive: "HR = 1.29, 95% CI 1.08-1.53".
- Lowest neighborhood SES quartile versus highest, ER-positive: "HR = 0.83, 95% CI 0.70-0.98".
- Highest neighborhood disadvantage quartile versus lowest, ER-negative: "HRs were 1.26 (95% CI 1.00-1.58)".

The methods statement "We used Cox proportional hazards regression to estimate hazard ratios (HR) and 95% confidence intervals (CI) adjusted for established breast cancer risk factors" is recorded as the methods reference for each check.

## Deterministic Forensic Verification

Four checks of type `table_ratio_and_subgroup` (mode `log_ratio_ci_midpoint`) were sealed. For each, the geometric midpoint of the printed interval, which is the square root of the product of the bounds, was compared with the printed hazard ratio. Because the bounds are printed to two decimals, each endpoint was allowed its own rounding interval of plus or minus 0.005, and the printed ratio was allowed its rounding interval of plus or minus 0.005.

Check 1, HR 1.35 (1.01 to 1.79). The derived geometric midpoint is 1.3446. Across the full endpoint rounding range the midpoint falls between 1.3394 and 1.3498. The printed 1.35 has a rounding range of 1.345 to 1.355. The two ranges overlap only between 1.345 and 1.3498, so the printed value is consistent with the interval but sits at the upper edge of what the rounding permits. The check is recorded as REPRODUCED_CLEAN with that caveat.

Check 2, HR 1.26 (1.00 to 1.58). The derived midpoint is 1.2570, with a range of 1.2519 to 1.2621 over the endpoint rounding. This is consistent with the printed 1.26 throughout the range.

Check 3, HR 1.29 (1.08 to 1.53). The derived midpoint is 1.2855, with a range of 1.2804 to 1.2905. This is consistent with the printed 1.29, and the printed value is inside the range of the derived midpoint.

Check 4, HR 0.83 (0.70 to 0.98). The derived midpoint is 0.8283, with a range of 0.8232 to 0.8333. This is consistent with the printed 0.83.

Additional arithmetic on Table 1 was computed but not counted as checks. The marital-status percentages (34.7, 39.8, 25.5) match the printed counts when the denominator is the sum of the three non-missing categories, 56,851, rather than the full cohort of 57,442. The education percentage 19.2 for 12 years or less matches the denominator 57,329. The institutional-racism percentage 30.4 for no spheres matches the denominator 48,289. These three checks show that percentages use the non-missing denominator and are consistent with it.

A discrepancy was seen but not counted. The text states 2,167 incident cases, 1,259 ER-positive and 687 ER-negative. The two subtype counts sum to 1,946, leaving 221 cases that are neither reported as ER-positive nor ER-negative. The paper does not state how these are classified. Triple-negative cases (310) are below the ER-negative count (687), which is consistent with a subset.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the audit path: the canonical JATS source, the four log-scale midpoint checks, and the final comparison with rounding bounds. It does not represent the biological mechanisms that the paper discusses, such as chronic stress or environmental toxins, because the audit does not test them.

The only sensitivity value computed is the rounding margin on Check 1. The printed 1.35 is reached only if the true lower bound is at or above roughly 1.0077 (within its rounding range of 1.005 to 1.015) with the upper bound near 1.795. Had the printed endpoints been 1.01 and 1.79 exactly, the midpoint would be 1.3446 and the printed ratio would be 1.34. This is a derived bound, not a correction, and no counterfactual value is asserted for the paper.

## Falsification Checks & Alternative Explanations

The REPRODUCED_CLEAN verdict requires a methods reference for each check, and the same Cox methods sentence serves that purpose for all four. The log-scale midpoint test assumes that the printed intervals are Wald intervals that are symmetric on the log scale, which is the usual construction for Cox hazard ratios. If the authors used a different interval construction, the midpoint test would not be strictly applicable, and the consistency of the four checks would be less informative.

An alternative explanation for the edge position of Check 1 is that the printed point estimate was rounded from a value at the upper end of its range, or that the interval endpoints were rounded downward. Neither can be distinguished from the printed numbers alone. The check is not treated as a finding, because all four checks pass within rounding.

The 221-case difference between total and ER-classified cases has possible explanations that include cases with unknown receptor status or cases excluded from the subtype analyses. The paper does not state which, so the discrepancy is recorded as unresolved and does not change the verdict.

## Limitations & Scope of Verdict

The verdict covers four deterministic checks on printed hazard ratios and confidence intervals, plus the arithmetic on Table 1 percentages reported above. It does not cover the Cox models, the adjustment sets, the proportional-hazards assumption, the stratified analyses in Table 4, the sensitivity analyses, or the supplementary file referenced in the record. Those require the cohort data, which were not available to the audit.

The verdict does not assess whether the associations are causal, whether the neighborhood measures are valid, or whether the conclusions follow from the design. Those are design and interpretation questions that a deterministic check cannot settle. The REPRODUCED_CLEAN verdict applies only to the four sealed checks and to the stated Table 1 arithmetic.
