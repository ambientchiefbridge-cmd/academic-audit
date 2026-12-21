# Audit Report: Race and ethnicity, gender, and age on perceived threats and fear of COVID-19: Evidence from two national data sources

- Work ID: `appl-pmc7733547`
- Track: `applied-econ`
- DOI: `10.1016/j.ssmph.2020.100717`
- PMCID: `PMC7733547`
- Journal: SSM - population health

## Target Work & Canonical Source Anchors

- `pmc_pmc7733547` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7733547&retmode=xml` (SHA-256: `2371ff59026297459cc77bae98a168b1642a3e582ae4ed2e611b8d260c052597`)

The paper reports weighted logistic regressions of COVID-19 threat and fear outcomes on race and ethnicity, gender, and age. Two samples are used: two waves of the American Trends Panel (analytic n = 7,441, printed in Table 1 and in the abstract) and an opt-in Diffusion of Fear (DoF) survey (n = 10,368). Results are printed as odds ratios with standard errors and 95% confidence intervals in Table 2 (ATP) and Table 3 (DoF). Table 1 gives weighted descriptives. The cached JATS source contains three tables and no figures. Precheck flag counts were zero for the NHST, fabrication, fragility, correlation-matrix and retraction screens. The two supplementary files (Tables S1 and S2, sensitivity models) are cited in the text but are not in the cached source, so the sensitivity claims were not checked.

## Audited Claims & Verbatim Quotes

The audited printed values are the odds ratios, standard errors and intervals in Tables 2 and 3. Verbatim source text used in this report:

- Table 2, Black row, Threat to Population Health, Wave 63.5: "Race/ethnicity Black 2.17(.33)*** [1.60, 2.93]".
- Table 2 sample sizes: "N 7,455 7,455 7,464 7,464".
- Table 1 sample sizes: "N= 7,441 N= 10,368".
- Analytic sample rule: "For inclusion in the analytic sample, respondents must have had valid responses for all measures from Waves 63.5 and 64 and valid sampling weights."
- Text claim on fear by age: "the odds of reporting high fear of coronavirus progressively increase with each age group."
- Methods: "Weighted logistic regression models were used to evaluate the likelihood of all of our perceived threat and fear of COVID-19 measures included in this study."

## Deterministic Forensic Verification

Rows run: 137 odds-ratio cells (74 in Table 2, 63 in Table 3). Each printed OR and 95% CI was run through `table_ratio_and_subgroup` in `log_ratio_ci_midpoint` mode at two-decimal precision (ratio_kind OR, ci_level 0.95). The kernel tests whether the OR is the geometric midpoint of its interval within the printed rounding. Log-scale interval widths in the sealed rows run from 0.22 to 0.64, well above the 0.05 narrow-interval threshold, so the check is substantive rather than containment-only. As a secondary test on the same printed values, each printed SE was compared with the SE implied by the interval, assuming a delta-method log scale (SE divided by OR). The paper does not state its SE method, so that is an assumption. These rounding-window results are reported below and are not sealed, because they re-express the same printed interval.

Rows sealed: 6 (one per distinct printed statistic, all in the Table 2 ATP block or the Table 3 DoF block):

- chk-t2-black-threat-pop-w635: REPRODUCED_CLEAN.
- chk-t2-age65plus-threat-personal-w64: REPRODUCED_CLEAN.
- chk-t2-democrat-threat-pop-w64: REPRODUCED_CLEAN.
- chk-t3-black-immune-threat: REPRODUCED_CLEAN.
- chk-t3-age65plus-immune-threat: REPRODUCED_CLEAN.
- chk-t3-democrat-fear: REPRODUCED_CLEAN.

Results across all 137 rows: 136 pass the kernel. One row fails and is not sealed (see the counterfactual section): Table 2, Midwest, Threat to Individual Health, Wave 63.5 (OR 0.96, SE 0.14, CI [0.80, 1.35]).

Rounding-window tests (each printed two-decimal value taken at its half-unit window of 0.005): the geometric midpoint of the printed CI and the CI-implied SE were tested against the printed OR and SE. Four rows miss or sit at the edge:

- Table 2 Asian American, Threat to Population Health, Wave 63.5: OR 1.61, SE 0.34, CI [1.05, 2.47]. The midpoint is consistent. The CI-implied SE lies between 0.3475 and 0.3552, above the printed window of 0.335 to 0.345. Not counted.
- Table 2 Midwest, Threat to Individual Health, Wave 63.5: fails both tests (see below).
- Table 3 South, Perceived fear: midpoint range 1.1350 to 1.1452 against a printed OR 1.13 window of 1.125 to 1.135. Touches the edge only. Not counted.
- Table 3 Some college, Perceived fear: OR 1.00, SE 0.06, CI [0.87, 1.14]. CI-implied SE 0.066 to 0.072 against a window of 0.055 to 0.065. Not counted.

Significance markers: two markers do not match the p-values implied by the printed interval and SE. Table 2 Asian American, Threat to Population Health, Wave 63.5 is marked "+" (p below 0.10), but its CI excludes 1 and implies p of about 0.029. Table 3 Asian American, Perceived fear is marked "***" but implies p of about 0.0015. Neither changes the decision at the 0.10 level. Not counted.

Sibling conservation checks: none were run. Table 1 proportions sum to 0.99 to 1.01 in the ATP blocks and 0.97 to 1.00 in the DoF blocks. The DoF race block sums to 0.97, but its categories overlap (Latina/o is an ethnicity, not a race), so it is not a partition and cannot be a conservation check. No count-sum or subgroup-mean check was counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values and derived values are kept apart here. Printed: every OR, SE, CI and N in the two tables. Derived: the log-scale beta and SE, the geometric midpoints, and the CI-implied SE.

Single-cell interval discrepancy (Table 2, Midwest, Threat to Individual Health, Wave 63.5). Printed OR 0.96 and SE 0.14 imply a symmetric 95% interval of [0.72, 1.28] on the OR scale (log-scale SE 0.1458, z = 1.96). The printed interval [0.80, 1.35] is asymmetric on the log scale. Matching the lower bound alone would need an OR-scale SE of 0.089; matching the upper bound alone would need 0.167. No single SE reproduces both printed bounds around the printed OR, and the rounding windows do not close the gap. The other 73 Table 2 rows and all 63 Table 3 rows reproduce within rounding, so this reads as a single-cell discrepancy in the interval, not a systematic issue. It is reported here and not sealed, per the single-cell rule.

Typesetting discrepancies in the same tables (not counted): Table 2, age 65+, Threat to Individual Health, Wave 63.5 prints the interval "[ 2.19, 430]" for a 2.19 to 4.30 interval; the computed midpoint of 2.19 and 4.30 is 3.07, matching the printed OR, so 430 reads as 4.30. Several cells contain merged or garbled text, such as "1.281393 .1387309" and "1.106378 .0811789", and several brackets are mistyped (for example "[0.82, 1.35)" and "0.81. 1.22]").

Sample-size sensitivity. Table 1 and the abstract give the ATP analytic sample as 7,441. Table 2 prints N = 7,455 for the population-threat models and N = 7,464 for the individual-threat models, so the regression samples are 14 and 23 larger. The text says the analytic sample requires valid responses on all measures, which implies the same N for every ATP outcome; the printed N differs by 9 cases between the two outcome families. No single analytic N reproduces all printed Ns. This is not a kernel check (no claim_consistency mode expresses "regression N at most the analytic N"), so it is reported and not sealed.

Text-to-table direction. The text says the odds of high fear "progressively increase with each age group." Table 3 prints 1.53 (30-49), 1.62 (50-64), and 1.55 (65+). The 65+ point estimate is lower than the 50-64 point estimate, with overlapping intervals. Reported as a discrepancy, not counted.

## Falsification Checks & Alternative Explanations

Alternative scale. If the printed SEs were on the log scale rather than the OR scale, the sealed checks would reproduce less cleanly; the printed SE divided by the OR agrees with the CI-implied log-scale SE within the rounding windows in all six sealed rows, which supports the delta-method reading.

Alternative distribution. The midpoint test uses the normal critical value at 95%; a t critical value with the residual degrees of freedom of these samples differs negligibly at n above 7,000, so the verdict does not depend on this choice.

Alternative denominators. The paper does not disclose any exclusion that would explain the 7,455 and 7,464 counts. Weighting does not change an odds-ratio interval's internal arithmetic, so weighting does not account for the Midwest discrepancy.

Alternative explanation for the Midwest row. The paper does not describe a different interval method for this cell, and the other 73 Table 2 rows pass the same log-scale check, so a method difference does not explain the single row.

## Limitations & Scope of Verdict

The verdict covers only the internal arithmetic of the printed odds ratios, standard errors and intervals in Tables 2 and 3, plus the printed sample sizes. It does not assess model specification, weighting, the choice of covariates, or whether the DoF sample is representative. The two supplementary sensitivity tables were not available in the cached source, so the sensitivity claims were not checked. The descriptive SDs in Table 1 are not counted: for weighted binary indicators the SD should equal the square root of p(1 - p), but the paper does not say whether its SDs are weighted or unweighted, and the printed proportions do not reproduce under either reading. Verdict: REPRODUCED_CLEAN on six sealed substantive checks; the discrepancies above are reported for the reader and are not findings under this audit's rules.
