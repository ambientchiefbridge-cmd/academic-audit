# Audit Report: Did a quality improvement intervention improve quality of maternal health care? Implementation evaluation from a cluster-randomized controlled study.

- Work ID: `appl-pmc7172021`
- Track: `applied-econ`
- Journal: International journal for quality in health care (2020)

## Target Work & Canonical Source Anchors

The audited object is the quality-of-care table of a cluster-randomized implementation evaluation of the MNH+ intervention in government-managed primary health facilities in Pwani region, Tanzania. The cached canonical source is the JATS XML record for PMC7172021 (SHA-256 `517e811580f85eb0fa5287d99a50d0757962dcca7833ef15c461eccae3a2cfb2`). Precheck counted six tables and no figures in the cached text, and four supplement files. This report covers only Table 3, which reports difference-in-differences results for process, outcome, and patient-experience measures from 2012 to 2016. Table 3 notes state that the estimates come from generalized estimating equations with an exchangeable correlation structure and a robust sandwich variance clustered at the facility level, with a district fixed effect.

## Audited Claims & Verbatim Quotes

The methods sentence that governs the three rows checked here reads: "all models used generalized estimating equations with an exchangeable correlation structure. For binary quality measures, we used a log link to estimate risk ratios; for continuous measures we used the identity link." This is located in the Table 3 table-wrap.

The three printed risk-ratio rows checked are these verbatim strings from the same table-wrap:

- "Receipt of IV antibiotic 23.1% 22.9% -0.2% 18.8% 16.1% -2.7% 0.86 (0.45, 1.65)"
- "Patient satisfaction with delivery care 47.9% 64.9% 17.0% 47.6% 60.9% 13.3% 0.95 (0.69, 1.30)"
- "Patient perceived quality of delivery care 14.5% 19.1% 4.6% 13.0% 21.2% 8.2% 1.22 (0.58, 2.59)"

Each printed ratio is a printed value. The table notes say the ratios are difference-in-differences estimates from the adjusted model. The percentages in the same rows are also printed values.

## Deterministic Forensic Verification

The check type is `table_ratio_and_subgroup` in the `log_ratio_ci_midpoint` mode, with decimals set to 2, ratio kind RR, and the asymmetric-method flag false because the methods state a log link. For each row the kernel reported no anomalies, and each row is recorded with the claimed verdict REPRODUCED_CLEAN. The three checks are the three rows listed above.

The derived midpoints are 0.8617 for the IV antibiotic row, 0.9471 for the satisfaction row, and 1.2256 for the patient perceived quality row. Rounding each printed endpoint by half of its last printed digit gives midpoint ranges of 0.8556 to 0.8678, 0.9418 to 0.9524, and 1.2192 to 1.2321. Each range contains the printed point estimate after rounding. The kernel ran once per row with these inputs, and the output is recorded in `proof.json`.

Two more derived checks were run by hand from the printed percentages. The crude ratio of follow-up to baseline percentages in the satisfaction row is 0.9443, and in the patient perceived quality row it is 1.2380. Both are derived from printed values only. The table notes state that the printed ratios come from an adjusted model with a district fixed effect, so these crude ratios are not expected to equal the printed ratios and are not counted as verification.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a log-scale midpoint. If the printed ratio and its CI are consistent with a Wald interval on the log link, the exponential of the mean of the log endpoints reproduces the printed ratio. For the IV antibiotic row this gives 0.8617, which reproduces the printed 0.86 within rounding. A printed ratio that fell outside the rounding range of this midpoint would be flagged. None did.

The sensitivity to rounding is small in this table because the printed endpoints carry two decimals. The widest rounding range among the three checked rows is the patient perceived quality row, 1.2192 to 1.2321, which is about 0.013 wide. The printed 1.22 falls inside it.

The table also contains rows whose printed estimates differ from the crude calculation by more than rounding. Derived from printed values only, the newborn counseling row gives a crude difference-in-differences of 0.930 against a printed 0.74. The knowledge test row in Table 4 gives a crude 0.026 against a printed 0.02. These gaps are consistent with the adjustment for district and the clustering described in the notes. They are reported for transparency and are not counted as checks.

No figure images were used. Every number in this section is either printed in the table or derived from printed values by the arithmetic described above.

## Falsification Checks & Alternative Explanations

The methods quote required for a clean verdict is recorded on each check. The main alternative explanation for an asymmetric printed interval would be a different variance method, such as a bootstrap or a profile interval. The methods do not describe one, and the kernel was not told that an asymmetric method was disclosed. Under that assumption, the kernel reports no log-scale asymmetry for any of the three rows.

A second alternative explanation is a transcription error in the printed endpoints. The rounding analysis above rules out a single-digit transcription error for these three rows, because each row would need an endpoint error larger than the rounding half-step to produce the anomaly the kernel tests for.

One row sits at the edge of tolerance. For the uterotonic row (printed 0.98 with CI 0.84 to 1.12), the exponential of the log-scale midpoint is 0.9699 and its rounding range reaches 0.9750, which equals the lower rounding bound of the printed 0.98. This row was not one of the three checks and is not counted. It is noted because it touches the boundary of the rounding tolerance.

## Limitations & Scope of Verdict

The verdict covers only the internal arithmetic of three printed RR rows in Table 3, checked for consistency between each printed ratio and its own printed CI on the log scale. It does not re-estimate any model, and it does not use the trial data, which are not in the cached source. The check does not confirm the adjusted estimates, the district effect, or the clustering assumption.

Tables 1, 2, 4, and 5, the four supplement files, and the appendix were not checked. The uterotonic row, the newborn counseling row, and the Table 4 rows are reported as observations only. Nothing here alleges anything about the authors or the study conduct. The REPRODUCED_CLEAN verdict is limited to the arithmetic consistency of the three named rows and should not be read as validation of the trial's conclusions.
