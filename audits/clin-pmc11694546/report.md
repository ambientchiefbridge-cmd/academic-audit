# Audit Report: Cathepsin C (dipeptidyl peptidase 1) inhibition in adults with bronchiectasis: AIRLEAF, a phase II randomised, double-blind, placebo-controlled, dose-finding study.

- Work ID: `clin-pmc11694546`
- Track: `clinical-trials`
- DOI: `10.1183/13993003.01551-2024`
- PMCID: `PMC11694546`
- Journal: The European respiratory journal

## Target Work & Canonical Source Anchors

The target is the 2025 report of the AIRLEAF phase II trial of the reversible cathepsin C inhibitor BI 1291583 in adults with bronchiectasis. The canonical anchors are the PMC JATS full text (`pmc_pmc11694546`) and the ClinicalTrials.gov record for NCT05238675 (`ctgov_nct05238675`), both listed in `source_snapshot.json` with their SHA-256 digests. Three further NCT records in the scaffold (NCT03218917, NCT04594369, NCT05601778) belong to other trials cited in the background; they were cached but no check in this bundle depends on them.

Printed in the paper: 322 participants were randomised (placebo n=109; 1 mg n=53; 2.5 mg n=53; 5 mg n=107), in a 2:1:1:2 ratio. The primary end-point is time to first pulmonary exacerbation up to week 48. Derived from the 2:1:1:2 ratio applied to N=322: expected arm sizes of 107.33 (placebo), 53.67 (1 mg), 53.67 (2.5 mg) and 107.33 (5 mg). The observed counts differ from these by at most 1.67 participants, which is consistent with the stated allocation.

## Audited Claims & Verbatim Quotes

Four claims were audited. Each quote below was extracted with `desk.py quote` and is verbatim from the cached source.

1. Baseline age in the placebo arm (Table 1): "Age years 60.1±16.5 58.1±15.5 60.9±15.1 59.8±15.5" (printed, mean and SD, years).
2. Pairwise 5 mg versus placebo: "adjusted HR 0.71, 95% CI 0.48 to 1.05; p=0.0857" (printed).
3. Pairwise 2.5 mg versus placebo: "The effects for BI 1291583 2.5 mg and 1 mg compared with placebo were 0.66 (0.40 to 1.08)" (printed).
4. Registry alignment: "but not registered on clinicaltrials.gov" (printed, methods), together with the registered primary outcome "Time to first pulmonary exacerbation up to 48 weeks after first drug administration" and enrollment count 322 (printed in the ClinicalTrials.gov record).

## Deterministic Forensic Verification

Five checks were run, all with the claimed verdict REPRODUCED_CLEAN.

- chk-1 (`grim`): n=109, printed mean 60.1. The kernel reports the value feasible. Derived: the integer sums whose mean rounds to 60.1 lie between 6546 and 6556, and sum 6551 gives 60.1009. This assumes whole-year ages, which the table's integer format suggests but the paper does not state.
- chk-2 (`grimmer`): n=109, printed mean 60.1 and SD 16.5. The kernel reports feasible. Derived witness: sum 6546 and sum of squares 422346 give a sample SD of 16.4502, which rounds to the printed 16.5.
- chk-3 (`table_ratio_and_subgroup`, log-ratio midpoint): HR 0.71, CI 0.48 to 1.05, printed p=0.0857. The kernel reports feasible with no asymmetry anomaly. Derived: the geometric mean of the printed limits is 0.7099; the Wald SE on the log scale is 0.1997; the implied two-sided p is 0.0863. Under rounding bounds on the HR and both limits the implied p ranges from 0.0743 to 0.0994, which contains the printed 0.0857.
- chk-4 (`table_ratio_and_subgroup`, log-ratio midpoint): HR 0.66, CI 0.40 to 1.08, no printed p. The kernel reports feasible. Derived: Wald SE 0.2534, implied p 0.1010 (rounding range 0.0893 to 0.1135), consistent with the text's statement that both pairwise p values exceed 0.05.
- chk-5 (`registry_diff`): the cached ClinicalTrials.gov record lists the same primary outcome, an actual enrollment of 322, and a start date of 2022-04-28 that follows the registration first-submit date of 2022-02-03, so the registration precedes the start. The kernel reports no divergence. The outcome-token overlap between the registry wording and the paper wording is 0.5 because the two phrasings differ; the kernel did not flag this.

No check in this bundle recomputes the MCP-Mod model, the Cox or negative binomial models, or the adjusted p=0.0448 for the dose-response shape, because individual participant data are not in the cache.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram above shows the arm sizes and the printed pairwise hazard ratios with their confidence intervals on a log scale. All values in the figure are printed in the text or Table 1; no value was read from a figure image.

Derived sensitivity: the printed p=0.0857 is reproduced by an HR of 0.7098 with the printed CI limits, which rounds to the printed 0.71. Across the rounding bounds on the HR and the CI limits, the implied p ranges from 0.0743 to 0.0994. The lowest value in that range is above 0.05, so the decision not to call the 5 mg comparison significant at alpha 0.05 is unchanged over the rounding range. For the 2.5 mg comparison the implied p range is 0.0893 to 0.1135, also above 0.05.

Table 3 contains a difference that bears on sensitivity. For the 2.5 mg arm at week 48, the adjusted mean versus placebo is printed as 47.7 with a CI of (-59.9 to 150.4) in Table 3, while the text gives (-54.9 to 150.4). For a symmetric interval, the implied lower limit is 2 x 47.7 - 150.4 = -55.0 (derived; rounding range -55.15 to -54.85). The text value is consistent with this and the table value is not. This is reported in the falsification section and was not counted as a finding.

## Falsification Checks & Alternative Explanations

The methods quote required for every check is the Cox model sentence for the time-to-event checks, the age-range sentence for the age checks, and the registry disclosure sentence for chk-5. The disclosure "but not registered on clinicaltrials.gov" refers to the further end-points in the supplementary table, which the authors state are outside the registered set, so the registry comparison is not a silent divergence.

Discrepancy seen and not counted: the Table 3 lower limit (-59.9) for the 2.5 mg week-48 FEV1 comparison disagrees with the text (-54.9). A one-value transcription difference is a benign explanation, so this is not a confirmed defect. Table 3 also lists 37 participants for the 5 mg week-48 FEV1 row, while Table 4 lists 39 for the same arm and time point. Different availability of spirometry and FVC measurements can explain this, so it was not counted.

At n=109 with values printed to one decimal, the GRIM step size 1/109 = 0.0092 (derived) is finer than the 0.1 reporting unit, so every one-decimal mean is reachable and chk-1 cannot fail; chk-2 is similarly non-discriminating at this sample size. These two checks are recorded for completeness but do not count as substantive support; the substantive checks are chk-3, chk-4 and chk-5.

Alternative explanations for the other checks were considered. Rounding explains every mismatch that the kernel tested. GRIM and GRIMMER were run under the whole-year age assumption, and the feasibility results do not depend on the SD assumption beyond the stated sample SD form.

## Limitations & Scope of Verdict

This verdict covers five deterministic checks on the printed baseline age, the printed pairwise hazard ratios and p-value, and the cached registry record. It does not verify the trial's statistical models, the adjusted p-value of 0.0448 for the dose-response shape, the MCP-Mod predicted hazard ratios, the negative binomial rate ratios, or the safety tables, because no individual participant data were available. The supplementary tables and figure images were not used. Derived values in this report come from the printed numbers and standard Wald and GRIM arithmetic. The registry comparison used only the cached record; no historical snapshot was supplied, and the record's last-update date falls after the paper's receipt date, which was not examined further. The verdict is limited to internal arithmetic and registry alignment and makes no statement about the trial's clinical conclusions.
