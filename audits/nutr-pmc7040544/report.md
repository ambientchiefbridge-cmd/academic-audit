# Audit Report: Resting heart rate and incidence of venous thromboembolism.

- Work ID: `nutr-pmc7040544`
- Track: `nutrition-epi`
- DOI: `10.1002/rth2.12288`
- PMCID: `PMC7040544`
- Journal: Research and practice in thrombosis and haemostasis

## Target Work & Canonical Source Anchors

- `pmc_pmc7040544` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7040544&retmode=xml` (SHA-256: `77284ee34993fd3f03c342c6907d6b8016fada45ce63b2a5c421582e2c7382b1`)

The paper reports a prospective analysis of the Atherosclerosis Risk in Communities (ARIC) cohort. Hospitalized venous thromboembolism (VTE) was ascertained through 2015. Cox proportional hazards models relate resting heart rate to incident VTE, measured at Visit 1 (1987 to 1989) and again at Visit 4 (1996 to 1998). The printed Table 2 covers the Visit 1 cohort, with group sizes of 3,694, 5,872, 3,713 and 1,635, 882 incident VTE events, and printed person-years. The printed Table 3 covers the Visit 4 cohort, with group sizes of 4,124, 3,950, 1,613 and 613, 557 incident VTE events, and printed person-years. Table 5 reports the Visit 4 analysis with heart rate variability indices added, on 9,260 participants and 492 events. The canonical source is the PMC JATS XML. The supplementary tables (Tables S1 and S2) were not fetched and are outside this audit.

## Audited Claims & Verbatim Quotes

The Visit 4 Model 2 hazard ratios are printed in Table 3 as "1.22 (1.01‐1.49) 1.39 (1.09‐1.78) 1.44 (1.01‐2.06) 1.11 (1.02‐1.21)", with the 60 to 69, 70 to 79, 80 and above, and per 10 bpm columns in that order. The Results text repeats these values. The methods section states the model: "Using Cox proportional hazards models, we estimated the hazard ratios of VTE by resting heart rate categories and per 10 bpm of continuous heart rate."

Five printed hazard ratios with 95% confidence intervals were checked: Table 3 Model 2 at 70 to 79 bpm (1.39, 1.09 to 1.78), at 80 bpm and above (1.44, 1.01 to 2.06), and per 10 bpm (1.11, 1.02 to 1.21); Table 2 Model 2 per 10 bpm at Visit 1 (0.96, 0.90 to 1.03); and the Table 5 estimate at 80 bpm and above (1.50, 1.02 to 2.21). All values are printed values.

## Deterministic Forensic Verification

Each printed estimate was tested with the `table_ratio_and_subgroup` check in mode `log_ratio_ci_midpoint`, using ratio kind HR, a 0.95 interval and two decimals. The test compares the printed ratio with the exponential of the midpoint of the log-scale interval, allowing 0.005 of rounding on each printed value. All five checks returned consistent results. For the 80 bpm and above estimate in Table 3, the midpoint band is 1.4371 to 1.4477, the printed ratio band is 1.435 to 1.445, and the overlap is 1.4371 to 1.4450. The other four overlaps are 1.3878 to 1.3950 (Table 3, 70 to 79 bpm), 1.1059 to 1.1150 (Table 3, per 10 bpm), 0.9578 to 0.9650 (Table 2, per 10 bpm), and 1.4960 to 1.5050 (Table 5, 80 bpm and above).

Values I computed from printed counts (derived, not checks). Crude incidence rates per 1,000 person-years in Table 2 are 2.87, 2.66, 2.50 and 2.83 by group and 2.69 overall, matching the printed 2.9, 2.7, 2.5, 2.8 and 2.7. Table 3 rates are 2.87, 3.62, 4.43 and 4.70, and 3.49 overall, matching the printed 2.9, 3.6, 4.4, 4.7 and 3.5. Group counts sum to the printed totals (14,914 and 10,300 participants; 882 and 557 events). Table 3 PE plus DVT-only events equal total VTE in each column, as do provoked plus unprovoked events. Table 4 and Table 5 counts sum to 9,260 participants and 492 events.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for each check is the printed interval itself. A printed hazard ratio would fail the test only if its rounding band did not overlap the midpoint band of its interval. Because each band overlap is non-empty, no printed value in the five checks would have to change to match its interval. For the Table 2 per 10 bpm estimate, the point midpoint is 0.9628 against a printed 0.96, and the rounding band still contains it.

The crude rate ratio between the highest and lowest Visit 4 heart rate groups is 1.64 (4.70 divided by 2.87), derived from printed rates. The adjusted hazard ratio at 80 bpm and above is 1.44. The gap between these two values reflects the covariate adjustment in Model 2 and is not tested here.

## Falsification Checks & Alternative Explanations

The arithmetic test cannot evaluate model specification. A printed ratio and interval can be internally consistent even if the covariates, the proportional hazards assumption or the cohort definition were chosen differently. The paper states that it tested the proportional hazards assumption with Schoenfeld residuals and an interaction with time. I did not re-run those diagnostics.

The Table 2 person-years are printed by group, and the groups sum to 327,921 against a printed total of 327,922. A one-unit difference is consistent with rounding of the printed group values, and I did not count it as a defect. Table 2 and Table 3 use different cohorts and visit years, so the crude rates should not be compared as a trend without the adjusted analysis.

## Limitations & Scope of Verdict

This audit covers the arithmetic consistency of five printed hazard ratios with their 95% intervals, the crude incidence rates, and the printed counts and sums in Tables 2 through 5. It does not cover the supplementary tables, the raw ARIC data, the HRV models beyond the printed Table 4 and Table 5 entries, or the proportional hazards diagnostics. No figure was read, and no value was taken from a figure image. The REPRODUCED_CLEAN verdict rests on five verified checks, which meets the two-check minimum. The verdict describes arithmetic consistency only and makes no claim about the study's conclusions.
