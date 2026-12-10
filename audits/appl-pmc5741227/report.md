# Audit Report: Impact of residential displacement on healthcare access and mental health among original residents of gentrifying neighborhoods in New York City.

- Work ID: `appl-pmc5741227`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0190139`
- PMCID: `PMC5741227`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target work is an article in PLoS One (DOI 10.1371/journal.pone.0190139, published 2017-12-22 per the JATS record) on the health care use of original residents of gentrifying neighborhoods in New York City who were displaced, compared with residents who remained or who lived continuously in non-gentrifying neighborhoods. The canonical source is the PMC JATS XML record `pmc_pmc5741227`, retrieved from NCBI E-utilities and identified by SHA-256 `687ba6142cf8fe82b0fa38f397a89bb3acf8d50ef8b330ed9c3a86414d67376e`, as recorded in `source_snapshot.json`.

The cached record contains two tables and one figure. The Table 1 column headers print the group sizes used in the audit: 2,937 displaced residents and 9,945 residents who remained, both before and after inverse probability of treatment weighting (IPTW). The Table 2 caption gives the study window as 2006 to 2014. The article's editorial metadata in the JATS record lists a handling editor and dates of receipt (2017-07-28), acceptance (2017-12-09), and publication (2017-12-22). The record lists no data deposit URL. The funding statement reports that the authors received no specific funding for the work.

## Audited Claims & Verbatim Quotes

The audited claims are the three rate-ratio rows in Table 2 that compare displaced residents with residents who remained in gentrifying neighborhoods. The rows report a rate ratio with a 95% confidence interval and a p-value for emergency department visits, hospitalizations, and mental health-related visits. The printed values are the rate ratio 1.1 (interval 1.0 to 1.2, p = 0.005) for emergency department visits, 1.3 (1.2 to 1.4, p below 0.001) for hospitalizations, and 1.8 (1.5 to 2.2, p below 0.001) for mental health-related visits.

The source locator for all three checks is the Table 2 row text in the JATS record, anchored at `table-wrap[@id='pone.0190139.t002']`. The methods quote for all three checks is the Regression analysis sentence describing six negative binomial regression models, located in the JATS section `sec013`, which is the sentence the proof records as `methods_quote`.

The results text reports the same printed values for the same comparisons. For the comparison with residents who remained, the text gives a rate ratio of 1.1 with interval 1.0 to 1.2 and p = 0.005 for emergency department visits, 1.3 with interval 1.2 to 1.4 for hospitalizations, and 1.8 with interval 1.5 to 2.2 for mental health-related visits. For the comparison with residents of non-gentrifying neighborhoods, the text gives 1.2, 1.1 to 1.2, 1.2, 1.1 to 1.3, and 1.7, 1.4 to 2.0. I compared these text values with the Table 2 entries and they agree on every value. This agreement is an observation about the printed text and is not a kernel check.

## Deterministic Forensic Verification

Three checks of type `table_ratio_and_subgroup` were run in the `log_ratio_ci_midpoint` mode. The kernel computes the log-scale midpoint of the printed interval, tests whether the printed ratio lies on it within half a unit of the last printed decimal, computes a Wald p-value implied by the interval, and flags a conflict only when the interval and the printed p-value disagree strictly beyond the rounding tolerance. Each check used the printed ratio, the printed interval limits, one decimal place, the printed p-value and operator, and alpha = 0.05.

The printed inputs and the kernel outputs are as follows. For emergency department visits, the printed values are 1.1, 1.0 to 1.2, and p = 0.005. The derived log-midpoint ratio is 1.095, the asymmetry z is 0.0892, the implied Wald p is 0.0404, and no anomaly was flagged. For hospitalizations, the printed values are 1.3, 1.2 to 1.4, and p below 0.001. The derived log-midpoint ratio is 1.296, the asymmetry z is 0.0755, the implied Wald p is 2.53e-11, and no anomaly was flagged. For mental health-related visits, the printed values are 1.8, 1.5 to 2.2, and p below 0.001. The derived log-midpoint ratio is 1.817, the asymmetry z is 0.0939, the implied Wald p is 1.79e-9, and no anomaly was flagged. Each check returned REPRODUCED_CLEAN.

The emergency department row needs a separate note. The implied Wald p from the printed interval endpoints is 0.0404, while the printed p is 0.005. The kernel does not flag this because its tolerance is wide. I then computed the feasible range directly. Under rounding, the unrounded ratio lies in [1.05, 1.15), the lower limit in [0.95, 1.05), and the upper limit in [1.15, 1.25). On a 21-point grid over those intervals, the implied Wald p ranged from about 5.4e-9 to 0.486, and grid points near 0.005 exist. The difference between 0.0404 and 0.005 therefore falls inside the rounding bounds. This discrepancy is not counted as a finding.

The Table 1 pre-IPTW percentages were summed for each column. Each of the six pre-IPTW distributions I summed totals 100.0, using the printed one-decimal values. I did not run GRIM on these percentages. For N = 2,937, the attainable percentage spacing is 100/2,937, which is about 0.034 points. That is finer than the 0.1-point printed rounding, so every printed value is attainable and the test would not discriminate. The IPTW columns are weighted and are not counts, so GRIM does not apply to them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed Table 2 values feed the three kernel checks and the rounding-bound computation. No counterfactual reproduction of a reported figure was needed for the clean verdict.

The rounding-bound computation is the sensitivity analysis. For the hospitalization row, the implied p-value over the rounding grid ranged from about 1.7e-51 to 1.61e-4, which is below 0.001 at every grid point. For the mental health row, the range was about 1.7e-13 to 5.95e-7, also below 0.001 everywhere. For the emergency department row, the range spans about 5.4e-9 to 0.486. The printed p = 0.005 is attainable within rounding, but the rounding box alone does not determine whether the row is below the 0.05 significance threshold. The clean verdict is therefore limited to the arithmetic agreement of the printed values, and it does not confirm the printed significance decision for the emergency department row.

The largest log-midpoint asymmetry z across the rounding grid was 1.87 for the emergency department row, 1.87 for the hospitalization row, and 0.68 for the mental health row. These values are computed from the grid and are not used as a verdict input.

## Falsification Checks & Alternative Explanations

The falsification field required for the clean verdict, `methods_quote`, is recorded for each check and points to the negative binomial regression sentence. The kernel's two anomaly tests were applied: a log-scale midpoint asymmetry test that is skipped when the article discloses an asymmetric method, and a CI-to-p decision test. Neither flagged any row. The article does not state whether the interval and p-value come from the same variance estimator. If they come from different estimators, for example a robust variance for the p-value and a model-based variance for the interval, the emergency department discrepancy above would be expected. The text does not disclose this choice, so the explanation cannot be confirmed or excluded from the printed values.

The kernel's tolerance is wide (up to 2.5 half-steps of the printed decimal for the midpoint test). It would not catch small inconsistencies. That is a limit of the test, not evidence of one. The text values for the non-gentrifying comparison, the sensitivity analysis values, and the mental health value for gentrifying versus non-gentrifying neighborhoods are not in Table 2. I did not check these values against any table, and they are not part of the verdict.

The citation-integrity lead returned HTTP 429 (Too Many Requests) during precheck, so no references were checked. No citation claim is part of this audit.

## Limitations & Scope of Verdict

The verdict covers the arithmetic consistency of three printed Table 2 rows and the agreement of those rows with the results text. It does not assess the causal design, the propensity score model, the IPTW balance, the choice of covariates, or the sensitivity analysis for unobserved confounding. The bias equation and E-value style quantities were not recomputed. No patient-level or aggregated microdata were available, because the record lists no data deposit, so the counts behind the rate ratios could not be recomputed. The GRIM test on Table 1 was not run for the reasons given above.

The overall verdict, REPRODUCED_CLEAN, rests on three clean checks. The verdict does not state that the printed significance decisions are correct for every row, because the rounding box leaves the emergency department decision undetermined. The verdict also does not state that the study's conclusions are correct. The audit is limited to internal consistency of the printed numbers under the stated rounding tolerance.
