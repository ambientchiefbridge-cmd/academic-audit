# Audit Report: Effectiveness of an Extension for Community Health Outcomes case-based virtual community of practice model on clinician outcomes for the management of long COVID and fatiguing illnesses: a randomized control trial.

- Work ID: `clin-pmc13731242`
- Track: `clinical-trials`
- DOI: `10.3389/frhs.2026.1912262`
- PMCID: `PMC13731242`
- Journal: Frontiers in health services

## Target Work & Canonical Source Anchors

The work is a two-arm, single-blind cluster randomized trial of an ECHO case-based virtual community of practice model, with clinicians as the unit of randomization. Twenty clinicians at one federally qualified health center network were randomized 1:1 (10 per arm); two clinicians, one per arm, withdrew after baseline, leaving 18 in the analysis. The registered record is NCT05167227 (first posted 2021-12-22). The text places the study between December 2021 and October 2024.

The sources checked are the PMC JATS full text (`pmc_pmc13731242`) and the ClinicalTrials.gov record (`ctgov_nct05167227`) listed above. The registry record names one primary outcome, PROMIS-29, measured in patients, and a planned enrolment of about 856 patients. The paper assigns 590 patients, about 30 per clinician (590 / 20 = 29.5). The supplementary tables and the two companion papers were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the clinician-outcome coefficients in Table 2 (knowledge, confidence and change in practice, unadjusted and adjusted), the electronic health record coefficients in Table 3 (patient load, visit duration and referrals per patient, for all, assigned and unassigned patients), and the session-dose coefficients in Table 4. Each table row prints a coefficient, a standard error or a parenthesised statistic, a 95% confidence interval and a p value. Representative printed text: "the intervention group achieved significantly higher levels of knowledge (standardized beta coefficient: b = 0.77, 95% CI 0.20 to 1.33)"; "b = −0.44, 95% CI −0.62 to -.26" for assigned-patient referrals; and "approximately 0.013 standard deviations gained per session."

The text also states that baseline confidence was "lower by 0.6 standard deviations in the intervention group compared to the control group." Table 1 prints arm means of −0.44 and 0.44 for the same scale, a gap of 0.88.

## Deterministic Forensic Verification

21 rows were run and 21 passed; 21 checks were sealed. Table 2 contributed 6 rows, Table 3 contributed 9 and Table 4 contributed 6. For 17 rows the regression consistency kernel was run, binding the printed coefficient, standard error or statistic, the interval limits and the p value to tokens in the quoted table row, with the normal reference that the Methods describe (a Gaussian generalized estimating equation with identity link and Wald output). For Table 3 the standard error is not printed; the parenthesised values sit under the column headed "st. error" but reproduce the intervals as z statistics (for example, the all-patient load row: its interval half-width of 11.02 over 1.96 gives a standard error of 5.62, and 0.92 / 0.16 gives 5.75 before rounding of the statistic). The checks use the z reading. For four Table 3 rows (all-patient load, and all three visit-duration rows) the kernel takes the point value of the rounded z and rejects the printed interval, which is not a finding: the printed interval is reproduced at z values inside the rounding bound of the printed statistic. These four rows were therefore sealed as z-versus-p checks (normal reference, z to two decimals), which pass, and their intervals are listed as not sealed.

Arithmetic checked by hand, not sealed as separate checks: the session totals sum exactly (37.40 + 13.20 + 0.70 = 51.30 intervention; 0.00 + 15.70 + 0.90 = 16.60 control); cumulative minutes sum exactly (1,757.80 + 481.40 + 42.00 = 2,281.20; 0.00 + 598.70 + 54.00 = 652.70), which is 38.0 and 10.9 hours, a difference of 27.1 hours against the text's "approximately 27 hours"; the text's 0.013 per session times 34.7 additional sessions gives 0.451, matching "roughly 0.45".

The Table 1 proportions (sex, degree, experience bands) are multiples of 0.10 at n = 10 and reproduce. Their counts are not printed, so no count-based check was sealed. The age comparison (means 40.8 and 38.7, standard errors 3.77 and 2.22) gives t = 0.48 and a p of 0.64 on 18 degrees of freedom, agreeing with the printed 0.64; the test behind the printed p values is not stated, so they are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the baseline confidence gap, the printed arm means (standard errors 0.20 and 0.36, n = 10 each) give a difference of 0.88 and a standard error of 0.41. A Welch test gives t = 2.14 on about 14 degrees of freedom and p = 0.051, which matches the printed 0.05. A difference of 0.60 gives t = 1.46 and p = 0.17. The printed p therefore fits the 0.88 gap. The text does not say which clinicians or model give 0.60, and no kernel mode tests a derived between-arm difference against a printed text value, so the statement is listed as unsealed rather than counted as a failure.

For Table 4, the standardized and unstandardized coefficients should differ by the pooled session standard deviation of 28 when the outcome has standard deviation 1. The ratios are 26.7 (confidence, intervention plus control), 28.2 (practice) and 24.1 (knowledge). The practice ratio agrees with 28 within rounding of the printed coefficients. The confidence ratio agrees only if the session standard deviation lies between 27.5 and 27.8, which rounds to 28. The knowledge ratio is outside the range for any session standard deviation that rounds to 28; it would require an outcome standard deviation of about 1.16 in the model sample. The standardizing sample is not stated, so this is not sealed. For the intervention-only rows the ratio depends on a session standard deviation that is not printed.

For the power statement, a two-sample t test with 9 clinicians per arm and a standardized effect of 0.5 gives power of 0.17. A two-sample z test on 46 observations per arm gives 0.67. Neither reproduces "approximately 66%" exactly, and the test used is not stated.

## Falsification Checks & Alternative Explanations

Alternative reference distributions were considered. The Methods name a Gaussian model with identity link and exchangeable correlation, so the normal reference was used. A t reference would widen the intervals slightly, but the printed intervals were reproduced with the normal reference within rounding for every row, so no alternative was needed to explain a printed value.

For the text statement of a 0.6 baseline gap, benign explanations include a subset without the two withdrawn clinicians or an adjusted quantity. Neither is printed, so neither was tested. For the dose statement, the Results describe 97 as the maximum number of sessions and the Discussion calls 97 "weekly sessions", while the Results give a weekly maximum of 67. This is a labelling difference in the text, so the 65 and 74 session thresholds cannot be checked against a single consistent count. The registry primary outcome (patient PROMIS-29) differs from the primary outcome named in the Methods (referrals) and the primary analysis (self-reported clinician outcomes). The companion patient-outcome paper (reference 35) addresses patient outcomes; it was not retrieved, so no conclusion is drawn about registration.

The authors report contamination between arms through shared clinics and webinar content. That design limitation is not a recomputation and was not tested.

## Limitations & Scope of Verdict

The verdict covers the 21 printed regression statistics in Tables 2, 3 and 4 and nothing else. The checks test whether each printed coefficient, standard error or statistic, interval and p value agree with one another under the normal reference. They do not test whether the estimates are valid for the population, and the verdict does not extend to the Table 1 tests, the standardized coefficients, the power statement, the implied optimal session numbers or Figure 1.

The supplementary tables (S1 to S3 and ST4) were not retrieved. The figure was not read for values. The registry record is the cached version last updated 2025-08-06. Unsealed items: the 0.6 baseline gap in the text against the 0.88 gap implied by Table 1; the standardized-to-unstandardized ratio for the knowledge index; the 95% intervals of the four Table 3 rows named above, which are within rounding of their printed statistics; and the statements listed in the inventory. Each is listed above with the reason it could not be tested deterministically. The sample is small (18 clinicians), and the paper itself states that its power is limited. Those limits bear on interpretation and are not part of the recomputation.
