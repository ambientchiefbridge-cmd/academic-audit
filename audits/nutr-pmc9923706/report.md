# Audit Report: Kidney outcomes with finerenone: an analysis from the FIGARO-DKD study.

- Work ID: `nutr-pmc9923706`
- Track: `nutrition-epi`
- DOI: `10.1093/ndt/gfac157`
- PMCID: `PMC9923706`
- Journal: Nephrology, dialysis, transplantation : official publication of the European Dialysis and Transplant Association - European Renal Association

## Target Work & Canonical Source Anchors

- `pmc_pmc9923706` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9923706&retmode=xml` (SHA-256: `02b6851bd649b724dcc14c464d6b3c1e73d81abe4910eb4f2d52a1e4a673756c`)
- `ctgov_nct02545049` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02545049` (SHA-256: `1418cbb039294b6c3c12eb9d0a4686ead836637b028d0a58e6ae247add5603a4`)

The target is an exploratory, mostly prespecified subgroup analysis of the FIGARO-DKD randomized, double-blind, placebo-controlled trial (NCT02545049) of finerenone in adults with type 2 diabetes and stage 1 to 4 chronic kidney disease. The analysis stratifies participants by baseline urine albumin-to-creatinine ratio (UACR). The printed counts are 3414 participants with moderately increased albuminuria (UACR 30 to under 300 mg/g) and 3729 with severely increased albuminuria (UACR 300 mg/g or more), with 207 normal-albuminuria patients and 2 with no UACR value. These printed values sum to 7352, the analysis set stated in the Results text (7437 randomized). The trial reported a median follow-up of 3.4 years. Every number below is either printed in the paper (labelled printed) or derived by a script run on printed values (labelled derived).

## Audited Claims & Verbatim Quotes

Three groups of printed values were audited. First, the sex, race and eGFR-category counts in Table 1 were summed and compared with the printed group sizes, with the printed percentages recomputed from the counts. Second, two hazard ratios with printed 95% confidence intervals and P values were tested for log-scale consistency: the eGFR >=57% kidney composite (abstract: "HR = 0.77; 95% CI: 0.60-0.99; P = 0.041") and end-stage kidney disease (Results: "HR: 0.64; 95% CI: 0.41-0.995; P = .046"). Third, all Table 2 adverse-event percentages were recomputed as printed counts over the printed arm sizes.

The Methods state that time-to-event effects were expressed as hazard ratios with 95% confidence intervals from a stratified Cox proportional hazards model (printed), and that efficacy analyses used the full analysis set (printed).

## Deterministic Forensic Verification

Rows run and rows sealed:

- Table 1 percentage cells recomputed: 46 run, 45 reproduce within the printed rounding bound, 1 outside (G1 insulin, see below).
- Table 2 percentage cells recomputed: 48 run, 48 reproduce within the printed rounding bound, 0 outside.
- Table 1 denominator conservation (supplement_conservation, denominator_conservation mode): 6 rows run (sex and race in both groups, eGFR category in both groups), 5 sealed. The eGFR category row for the severely increased group is not sealed; see the discrepancy list below.
- Hazard ratio confidence-interval and P-value consistency (table_ratio_and_subgroup, log_ratio_ci_midpoint mode): 2 rows run, 2 sealed.

Sealed checks, all REPRODUCED_CLEAN:
- chk-1-hr-eskd-ci-p: derived two-sided p range 0.042 to 0.056 from the printed limits with half-unit bounds, containing printed P = .046.
- chk-2-hr-egfr57-ci-p: derived two-sided p range 0.031 to 0.052, containing printed P = 0.041.
- chk-3 to chk-7: sex (both groups), race (both groups) and eGFR category (moderately increased group) sums equal the printed n, and each printed percentage reproduces to one decimal.

Sibling-variable check, required before any conservation row is counted: the same sum was run on every Table 1 category block. The only failure is the eGFR category block of the severely increased group (3292 + 336 + 98 + 2 = 3728 against printed n = 3729).

Further rows recomputed by hand and consistent, not sealed as checks: eGFR >=40% overall HR 0.87 (95% CI 0.76-1.01), printed P = .069, derived range 0.037 to 0.077; eGFR >=57% sustained decrease HR 0.76 (0.58-1.00), printed P = .053, derived range 0.038 to 0.060.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Discrepancies that were seen but not counted, with the reason for each:

1. Insulin, moderately increased albuminuria group (printed 1791, 52.2%). The derived value is 1791 / 3414 = 52.46%, which misses the printed rounding bound (52.15 to 52.25) by 0.21 points. A percentage of 52.2% over 3414 implies a count of 1781, 1782 or 1783. The printed column and row totals do not cover this row (insulin is not a mutually exclusive category), so no other printed cell points to one count. With the count 1791, a printed 52.2% would need a denominator of 3428 to 3434, which is larger than the group n of 3414, so missing insulin data (a smaller denominator) would move the percentage further from 52.2%, not closer. The count and its own percentage cannot both be correct as printed; which of the two differs cannot be determined from the paper. The row could be tested with the contingency kernel's reported-percentage input and would fail; it is recorded here as a transcription-level discrepancy in one count-percentage pair and is not sealed as a check.
2. eGFR category, severely increased albuminuria group. The four printed counts sum to 3728 against printed n = 3729. The printed percentages reproduce against either denominator (3292 / 3729 = 88.3% and 3292 / 3728 = 88.3%). Under an assumed single undisclosed missing eGFR value the sum reconciles, so the mismatch depends on an exclusion the paper does not state and is not counted.
3. Subgroup interaction P value. From the printed subgroup hazard ratios and confidence intervals for the eGFR >=40% endpoint (0.74 with 0.62-0.90 in the severely increased group; 1.16 with 0.91-1.47 in the moderately increased group), a Wald interaction test gives an approximate P of 0.004. The printed P interaction is .02. Both values fall below 0.05, so the significance decision does not change. The subgroup models are separate fits and the approximation is rough, so this is not counted.
4. Arm sizes in Table 2 (1724 + 1682 = 3406 and 1850 + 1877 = 3727) are smaller than the Table 1 group sizes (3414 and 3729) by 8 and 2. The Methods define the safety set as full-analysis-set patients who took at least one dose, which accounts for the difference qualitatively; the exact dose-exposure counts are not printed.

The derived p ranges above show that the printed hazard ratios and P values are compatible with the printed intervals. The derived 0.6% absolute ESKD difference and the number needed to treat of 175 were not recomputed, because the analysis-set arm sizes and Kaplan-Meier event estimates are not printed. The printed values 0.6% and 175 are mutually compatible (1 / 175 = 0.57%, which rounds to 0.6%).

## Falsification Checks & Alternative Explanations

- Baseline distribution (precheck lead, baseline_carlisle, BASELINE_DISTRIBUTION_ANOMALY). Not counted. The Table 1 columns are baseline albuminuria strata, not randomized treatment arms, so the randomization-based expectation of the Carlisle method does not apply. The lead was therefore not treated as evidence of a randomization problem.
- Registration timing (precheck flag, retrospective registration). Not counted. The registry record for NCT02545049 shows a study first submission of 2015-09-02, first posting of 2015-09-09, and a start date of 2015-09-17, so the registration preceded the start date. The record was last updated 437 days after its primary completion date of 2021-02-02. A later record update does not by itself change the registered outcomes, and no registered-outcome comparison was run in this audit.
- Benign alternative for the eGFR category sum: one undisclosed missing eGFR value in the severely increased group. This reconciles the sum but is not stated in the paper, so it is recorded as a discrepancy rather than as a passed check.
- Benign alternative for the insulin percentage: a denominator of 3428 to 3434 would reproduce 52.2% from 1791, but it exceeds the printed group n of 3414 and is not a plausible missing-data denominator. A count of 1781 to 1783 would reproduce it over 3414. The discrepancy remains open.
- Correlation or sign-flip and cloned-row tests were not applicable: no correlation matrix or repeated whole-row values were found in the printed tables.

## Limitations & Scope of Verdict

This verdict covers only the printed values in the main text and the two tables in the JATS XML, and the registry record in the precheck cache. The supplementary data (Figures S1 to S5 and the cumulative incidence figures) were not available to the audit, and no figure values were read. Subgroup and interaction results were checked only for consistency between printed intervals and P values, not against patient-level data. The verdict is REPRODUCED_CLEAN on seven substantive checks. Two printed discrepancies are documented above and are not counted, which limits the scope of that verdict. This is a deterministic consistency audit of printed numbers, not a judgement on the trial, its conduct or its conclusions.
