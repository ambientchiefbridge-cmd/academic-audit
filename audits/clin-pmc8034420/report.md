# Audit Report: Electronic health record alerts for acute kidney injury: multicenter, randomized clinical trial

- Work ID: `clin-pmc8034420`
- Track: `clinical-trials`
- PMCID: `PMC8034420`
- Journal: BMJ (Clinical research ed.), 2021
- Registration: `NCT02753751`

## Target Work & Canonical Source Anchors

- `pmc_pmc8034420` (`jats_xml`): cached PMC JATS XML for PMC8034420 (SHA-256 recorded in `source_snapshot.json`)
- `ctgov_nct02753751` (`ClinicalTrials.gov` record, cached JSON): used for the enrollment and primary-outcome comparison in check chk-12

The trial is a double-blinded, multicenter, parallel randomized controlled trial of a pop-up electronic health record alert for acute kidney injury (AKI) against usual care, at six hospitals of one health system. The text reports 6,030 randomized patients: 2,971 in usual care and 3,059 in the alert arm. The primary outcome is a composite of AKI progression, dialysis or death within 14 days. The text reports the primary outcome in 653 of 3,059 alert patients (21.3%) and 622 of 2,971 usual-care patients (20.9%), with a pooled relative risk of 1.02 (95% CI 0.93 to 1.13, P=0.67) by Mantel-Haenszel stratification across hospitals.

The three tables used are Table 1 (baseline characteristics), Table 2 (process outcomes) and Table 3 (primary and secondary outcomes). The supplementary tables and the stratified per-hospital counts are not in the cached source, so no stratum-level value is used. The figures were not used for any value.

## Audited Claims & Verbatim Quotes

Quotes below were extracted with `desk.py quote` from the cached JATS XML. Numbers quoted in this section are printed values from the paper.

1. Hospital distribution, Table 1: usual care hospitals 1 to 6 printed as 1238, 599, 456, 292, 278 and 108; alert hospitals as 1277, 649, 479, 275, 276 and 103.
2. Duration of AKI, Table 3: usual care 2108 (71.0), 722 (24.3) and 141 (4.7); alert 2239 (73.2), 700 (22.9) and 120 (3.9). The table footnote on the duration row states "odds ratios (95% confidence..." and the row is reported as "0.9 (0.8 to 1)".
3. Maximum AKI stage, Table 3: usual care stage 0 to 3 printed as 5 (0.2), 2302 (77.5), 403 (13.6) and 261 (8.8); alert as 6 (0.2), 2376 (77.7), 412 (13.5) and 265 (8.7). The Table 3 footnote says "Eleven individuals who were randomized never developed AKI."
4. Primary relative risks, Results and Abstract: "relative risk 1.02, 95% confidence interval 0.93 to 1.13, P=0.67" (all hospitals); "relative risk 1.49, 95% confidence interval 1.12 to 1.98, P=0.006" (two non-teaching hospitals); "The relative risk of death was 1.82 (1.22 to 2.72, P=0.003)" (non-teaching hospitals); "0.97, 0.87 to 1.07, P=0.54" (four teaching hospitals); "relative risk 0.80, 0.62 to 1.04, P=0.09" (hospital 3).
5. Registry, Methods: the trial "was registered with clinicaltrials.gov under registration number NCT02753751 on 25 April 2016, before study initiation and patient enrolment."

## Deterministic Forensic Verification

Twelve checks were sealed in `proof.json`. All are REPRODUCED_CLEAN.

- chk-1 and chk-2 (`supplement_conservation`, denominators of the hospital counts in Table 1): the six usual-care hospital counts sum to 2,971, and the six alert counts sum to 3,059. The printed hospital percentages reproduce. Derived usual-care percentages are 41.67, 20.16, 15.35, 9.83, 9.36 and 3.64, printed as 41.7, 20.2, 15.3, 9.8, 9.4 and 3.6. Derived alert percentages are 41.75, 21.22, 15.66, 8.99, 9.02 and 3.37, printed as 41.7, 21.2, 15.7, 9.0, 9.0 and 3.4.
- chk-3 and chk-4 (`supplement_conservation`, AKI duration in Table 3): usual-care counts sum to 2,971 and alert counts sum to 3,059. Printed percentages reproduce (derived 70.95, 24.30, 4.75 and 73.19, 22.88, 3.92; printed 71.0, 24.3, 4.7 and 73.2, 22.9, 3.9).
- chk-5 and chk-6 (`supplement_conservation`, maximum AKI stage in Table 3): usual-care counts sum to 2,971 and alert counts sum to 3,059. Printed percentages reproduce (derived 0.17, 77.48, 13.56 and 8.78; alert 0.20, 77.67, 13.47 and 8.66). The stage-0 counts of 5 and 6 sum to 11, which matches the Table 3 footnote.
- chk-7 to chk-11 (`table_ratio_and_subgroup`, log-scale midpoint of each printed ratio and CI, with the printed P compared to the Wald P implied by the printed CI): each printed ratio equals the geometric midpoint of its printed interval within rounding. For the primary ratio the CI-implied Wald P is 0.69, and the printed P of 0.67 lies inside the range the rounding of the printed values allows (about 0.60 to 0.78). For the non-teaching ratio the CI-implied P is 0.0061 (printed 0.006). For the non-teaching death ratio it is 0.0034 (printed 0.003). For the teaching ratio it is 0.56, and the rounding range allows 0.48 to 0.65 (printed 0.54). For hospital 3 it is 0.091 (printed 0.09).
- chk-12 (`registry_diff`): the registered enrollment of 6,030 (ACTUAL) matches the analyzed N of 6,030. The registered primary outcome, a composite of AKI progression, inpatient dialysis and inpatient death within 14 days, matches the published primary outcome.

Crude recomputation from the printed counts. The primary ratio is a Mantel-Haenszel pooled estimate across hospital strata, and the per-hospital outcome counts are not printed. The crude unstratified values were therefore computed only as a reference. The crude relative risk is 1.020 (Wald 95% CI 0.925 to 1.124, p = 0.70). The crude non-teaching death relative risk is 1.821 (95% CI 1.218 to 2.721, p = 0.0035), which agrees with the printed interval and P.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows which printed counts feed each sealed check. Table 1 and Table 3 supply the denominators for the count checks. The printed ratios and intervals from the Results and Abstract supply the ratio checks. The registry record supplies the registry check.

Sensitivity thresholds. The kernel flags a printed value only when the derived and printed values differ by more than twice the half-unit of the printed last digit. For a percentage printed to one decimal, the flag threshold is 0.1 percentage point. Applying that rule:

- Non-teaching usual-care deaths. 33 of 386 is 8.549%, against the printed 8.6%. The gap to the rounding bound of 8.55 is 0.0008 percentage point, which is well under the threshold. The value is recorded in D5 and not counted.
- Primary crude upper bound. The crude upper bound of 1.124 against the printed 1.13 misses the rounding bound by 0.001, also well under the threshold. A crude estimate is not the analysed estimate, so this is recorded in D3 and not counted.

Counterfactual values. A stratified estimate would be needed to reproduce the printed primary ratio, interval and P exactly. Per-hospital outcome counts would supply that, and they are not in the cached source.

## Falsification Checks & Alternative Explanations

Methods agreement. The Mantel-Haenszel method is named for the primary and for the pooled ratios, and each ratio check cites that sentence. The descriptive-statistics sentence is cited for the count checks. The registry sentence is cited for the registry check.

Discrepancies seen and not counted. Each item below is a printed value that differs from a derived value, but falls within the exclusions in the audit rules, or depends on an analysis the cached source does not allow to be recomputed.

- D1. Table 1, malignancy, usual care. The printed count is "4712 (15.9)". A count of 4,712 is impossible in an arm of 2,971, while 472 divided by 2,971 is 15.9%. This is a single-cell typo contradicted by its own percentage and the arm total. Not counted and not used in any check.
- D2. Table 2 and Table 3 absolute differences. Several printed absolute differences differ from the difference of the printed percentages. Examples are intravenous fluid drip (printed 3.8, crude 3.6), serum creatinine measurement (printed 1.8, crude 1.9), ACEi/ARB exposure (printed -0.1, crude -0.4), and death at 14 days (printed -0.3, crude -0.03). The paper names the Mantel-Haenszel approach for categorical comparisons and does not state how the absolute differences were estimated. Stratum-level counts are not printed, so these values cannot be recomputed. Not counted.
- D3. Primary ratio. The crude value (1.020, Wald 95% CI 0.925 to 1.124, p = 0.70) differs from the printed pooled estimate (P = 0.67). The printed interval and P are consistent with each other within rounding, so the difference is attributed to the stratified method. Not counted.
- D4. Table 3 ordinal rows. The printed odds ratios for duration of AKI (0.9, 0.8 to 1) and for maximum AKI stage (1, 0.9 to 1.1) come from models that cannot be recomputed from the printed counts. Not counted.
- D5. Non-teaching usual-care deaths. The printed 33 (8.6%) corresponds to 8.549% of 386, which rounds to 8.5. The gap to the bound is 0.0008 percentage point. Not counted.

Alternative explanations. The heterogeneity across hospitals (P = 0.05 in the text) and the non-teaching subgroup finding are post hoc, as the text states. The checks here do not test whether the subgroup finding is real, and they do not test the interaction P values.

## Limitations & Scope of Verdict

The audit covers the printed values in the cached JATS XML and the cached ClinicalTrials.gov record for NCT02753751. The supplementary web appendix, the supplementary tables 1 to 18, and the figures were not used as sources, so no check depends on them.

The primary and secondary inferential results are stratified by hospital or model-based. Per-hospital outcome counts and model outputs are not printed in the cached source, so those results are not recomputed. The checks confirm the internal arithmetic of the printed denominators, the printed ratio and interval geometry, and the agreement between the registry and the paper.

The verdict REPRODUCED_CLEAN means that the twelve sealed checks reproduce within the printed rounding and that the five discrepancies above are not counted. It does not assess the clinical conclusions, the trial conduct, or the interpretation of the subgroup findings.
