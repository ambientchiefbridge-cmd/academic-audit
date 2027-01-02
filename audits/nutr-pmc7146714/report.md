# Audit Report: Incidence of thrombotic complications in critically ill ICU patients with COVID-19.

- Work ID: `nutr-pmc7146714`
- Track: `nutrition-epi`
- DOI: `10.1016/j.thromres.2020.04.013`
- PMCID: `PMC7146714`
- Journal: Thrombosis Research

![Audit mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full-text XML for PMC7146714 (`pmc_pmc7146714`), retrieved from the NCBI efetch endpoint and hashed as recorded in `source_snapshot.json`. The article is an observational multicentre cohort of 184 adults admitted to intensive care units at three Dutch hospitals between March 7th and April 5th 2020 with proven COVID-19 pneumonia. The primary outcome is a cumulative incidence of a composite of symptomatic pulmonary embolism, deep-vein thrombosis, ischemic stroke, myocardial infarction or systemic arterial embolism. The article reports a cumulative incidence with censoring at ICU discharge, death or April 5th 2020. No supplementary file is deposited (PMC metadata lists none). Figure 1, the cumulative incidence curves, has no printed numerical values in the XML and the figure image was not read.

The audit used the abstract, the Results text, Table 1 (baseline characteristics), Table 2 (thromboprophylaxis protocols, no statistics) and Table 3 (description of thrombotic events). The Methods section states that backward conditional regression was used to identify determinants; the covariate sets, model terms and the interval method are not printed.

## Audited Claims & Verbatim Quotes

1. Age adjusted hazard ratio: the abstract prints "Age (adjusted hazard ratio (aHR) 1.05/per year, 95%CI 1.004-1.01)". The Results text carries the same statement.
2. Coagulopathy adjusted hazard ratio: the abstract prints "(aHR 4.1, 95%CI 1.9-9.1)".
3. Cohort status: the abstract prints "23 died (13%), 22 were discharged alive (12%) and 139 (76%)". The body prints "Of those, 23 died (13%)".
4. Table 1 rows: "Male sex (number, %) 139 (76)", "Active cancer (number, %) 5 (2.7)", "Coagulopathy during admission a (n, %) 70 (38)", "Therapeutic anticoagulation at admission (n, %) 17 (9.2)", "Renal replacement therapy during admission (n, %) 23 (13%)".
5. Table 3 rows: "Pulmonary embolism 25" (18 segmental, 7 subsegmental), "Other venous thromboembolic events 3" (1 proximal deep-vein thrombosis, 2 catheter-related upper extremity thromboses), "Arterial thrombotic events 3" (all ischemic strokes).
6. Event share: "the most frequent thrombotic complication ( n = 25, 81%)".
7. Composite and subtype incidences: "cumulative incidence of the composite outcome was 31% (95%CI 20-41", VTE 27% (95%CI 17-37%), arterial 3.7% (95%CI 0-8.2%).

## Deterministic Forensic Verification

Six checks were sealed. Five pass and one records a discrepancy.

- `chk-age-hr-outside-ci` (table_ratio_and_subgroup, log_ratio_ci_midpoint): discrepancy. The printed estimate 1.05 lies outside the printed interval 1.004 to 1.01. The log-scale geometric midpoint of the printed limits is 1.007, and the printed estimate is 0.043 above it. Rounding bounds do not close the gap: the estimate lies between 1.045 and 1.055, the upper limit between 1.005 and 1.015.
- `chk-table1-count-percent` (contingency, one row, N = 184): five percentages run and all five pass. 139/184 = 75.54 gives 76; 5/184 = 2.72 gives 2.7; 70/184 = 38.04 gives 38; 17/184 = 9.24 gives 9.2; 23/184 = 12.50 gives 13 under half-up rounding.
- `chk-status-partition-184` (supplement_conservation, denominator): 23 + 22 + 139 = 184, the printed cohort size. Passes. The percentages 13, 12 and 76 reproduce from 12.50, 11.96 and 75.54.
- `chk-table3-pe-subtypes` (supplement_conservation): 18 segmental + 7 subsegmental = 25. Passes.
- `chk-table3-other-vte` (supplement_conservation): 1 + 2 = 3. Passes.
- Event share (not sealed): 25 of 31 events. The denominator 31 is the sum of three Table 3 counts (25 + 3 + 3), which a two-operand binding cannot express. Recomputed by hand, 25/31 = 80.65, which rounds to 81; consistent with the printed figure.
- `chk-coag-hr-midpoint` (log_ratio_ci_midpoint, HR 4.1, CI 1.9 to 9.1): the geometric midpoint is 4.16. Across the rounding bounds of both limits it runs from 4.09 to 4.22, which overlaps the half-unit range 4.05 to 4.15 of the printed 4.1. Passes.

Rows run: 5 Table 1 percentage rows, all pass; the event share was recomputed by hand and not sealed. Count-sum checks: 3 (covering 3, 2 and 2 rows), all pass. Ratio-interval checks: 2, of which 1 passes and 1 is sealed as a discrepancy. Total sealed checks: 6.

Rows near a threshold: the renal replacement figure 23 (13%) sits on the half-unit boundary (12.50 under exact arithmetic). It passes under half-up rounding; under half-even it would print 12.

## Counterfactual Mechanism & Sensitivity Analysis

For the age hazard ratio, no benign alternative rescues the printed values. Printed values are used as given; the interval method is not named. Under rounding bounds the log-scale midpoint lies between 1.0043 and 1.0097 (lower limit 1.0035 to 1.0045, upper limit 1.005 to 1.015). The printed estimate, 1.05, is outside that range in every case. A different denominator or degrees of freedom does not alter a ratio interval that excludes its own estimate. The printed interval implies a standard error of about 0.0015 on the log scale (computed from (ln 1.01 - ln 1.004) / 3.92). The source gives no event count, model size or covariate list for this coefficient, so that width cannot be checked against the model. If the printed upper limit were a mistyped value, the midpoint check would be satisfied by an upper limit of about 1.098 (1.05 squared over 1.004); the source does not print that value and this audit does not assume it.

The printed composite incidence of 31% (95%CI 20-41) is a cumulative incidence with censoring. Under a crude proportion, 31 events among 184 patients would be 16.8%, and if each event were one patient this would be the unadjusted figure; the paper does not state which is meant. Event times and the number at risk at each time are not printed, so the 31% figure cannot be reproduced from the printed counts. The VTE and arterial intervals imply a Wald denominator near 75 (VTE 75.7, arterial 81.4 at the printed percentages), not 184. The composite interval implies 74.5. The interval method is not stated, so this is not treated as a finding.

## Falsification Checks & Alternative Explanations

The age discrepancy was not explained by rounding, subgroup denominators or a footnote. The paper contains no table for this coefficient, so the text is the only source. The same sentence appears in the Results text of the source with the same printed values, so the two places repeat one figure rather than giving independent evidence.

The coagulopathy ratio passes. Its interval is wide (width 7.2), and the midpoint range across the rounding bounds of both limits overlaps the printed estimate's half-unit range. The check was run on the printed values and on the rounding bounds.

The mean age 64 (SD 12) and mean body weight 87 (SD 16) in Table 1 were not tested. With n = 184 and whole-unit rounding, any integer sum yields a consistent mean, so a GRIM test at this precision passes without testing the printed value.

Table 2 prints dose regimens only and has no counts to test. The statements "all patients received at least standard doses thromboprophylaxis" and "none of our patients actually developed DIC" are text claims with no printed count and were not recomputed.

The number 139 appears twice, as male sex in Table 1 and as patients still on the ICU in the text. These are different quantities; the shared value is a coincidence and is not a finding.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on one sealed discrepancy. It concerns the printed age hazard ratio and its interval, which appear in both the abstract and the Results text. It does not concern the headline composite incidence, which is a cumulative incidence that cannot be recomputed from the printed counts. The headline impact of the age discrepancy is recorded as does_not_affect_headline: the interval still excludes 1, so the statement that age is an independent predictor is not contradicted by the printed interval, but the printed magnitude is not reliable.

Checks run on printed values only. Figure 1 and the cumulative incidence curves were not read. The survival-model inputs (covariates, event times, censoring and the number at risk) are not printed, so no check depends on them. No supplement was available. The interval methods for the cumulative incidence and the hazard ratios are not stated. Every statement about the source is limited to the PMC full-text XML as retrieved.
