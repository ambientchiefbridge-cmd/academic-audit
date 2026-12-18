# Audit Report: Differential associations between social determinants of health and the initiation of medications for opioid use disorder across care settings.

- Work ID: `nutr-pmc13493884`
- Track: `nutrition-epi`
- DOI: `10.1038/s44401-026-00147-3`
- PMCID: `PMC13493884`
- Journal: npj health systems

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC13493884, retrieved through the NCBI efetch endpoint and cached as `PMC13493884_fullText.xml` (SHA-256 `2d23575ee1ad47a1dcdebd57ff9f6f7aa5c5ba8f90faad45af367c0833d5a83e`, see `source_snapshot.json`). The full text was read in full. The study is a retrospective EHR cohort from one integrated Midwestern health system. It includes 51,521 patients newly diagnosed with opioid use disorder (OUD) from 2000 to 2024, of whom 14,858 (28.8%) initiated medication for opioid use disorder (MOUD). The primary model is an inverse-probability-of-censoring-weighted (IPCW) Cox proportional hazards model for time to first MOUD initiation within 365 days, stratified by care setting (outpatient, inpatient, emergency). The primary analysis table is Table 1, which prints hazard ratios (HRs) with 95% confidence intervals and a robust Wald heterogeneity p-value for each covariate. The precheck found one table, four figures, one supplement, no retracted references, and no prior scrutiny notice. The supplementary tables and supplementary figures were not in the cache, so they were not examined.

## Audited Claims & Verbatim Quotes

The methods quote used for every check is: "our primary analysis fit a single inverse-probability-of-censoring-weighted (IPCW) Cox proportional hazards model to the full cohort that allowed each care setting (emergency department, inpatient, and outpatient)". It was extracted with `desk.py quote`.

The ten sealed checks use these printed Table 1 cells, each extracted with `desk.py quote`: all settings age 50-64 0.521 (0.463-0.586); all settings Black or African American 0.631 (0.555-0.717); all settings HCV 1.399 (1.134-1.725); all settings cannabis use disorder 0.642 (0.501-0.823); outpatient age 65+ 0.173 (0.108-0.276); outpatient HCV 1.978 (1.313-2.979); inpatient bipolar disorder 0.583 (0.429-0.793); inpatient Medicaid 1.458 (1.023-2.078); emergency bipolar disorder 1.352 (1.025-1.782); and emergency schizophrenia 0.536 (0.352-0.817).

The Results text makes several numerical statements that were reconciled against Table 1 or against counts in the text: the 1-SD conversions for neighborhood minority share (0.991, about 35 percentage points) and for neighborhood non-high-school share (1.040, about 7 percentage points); the Het. p values quoted for education (P = 0.002), minority share (P = 0.009), housing cost burden (P = 0.044), and poverty (P = 0.039); and the counts for MOUD initiation by setting (405, 1276, 928 with 22.2%, 32.5%, 27.8%).

## Deterministic Forensic Verification

Rows run: ten kernel checks (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`, decimals 3, ratio kind HR, CI level 0.95). Rows sealed: ten, one per check listed above. Each check tests whether the printed HR is the geometric midpoint of its printed confidence limits, within the half-unit rounding of the three printed values. Each of the ten intervals has width above 0.05 (from 0.123 to 1.666 on the ratio scale), so none is containment-only.

Outcome of the ten kernel checks: all ten pass. The largest absolute gap between the printed HR and the geometric midpoint among these ten is 0.00050 (emergency bipolar disorder). Every feasible interval contains the printed HR.

Scripted extension (not sealed as checks): the same midpoint test was computed for all 93 Table 1 cells with interval width above 0.05, using the printed values with plus or minus 0.0005 on each. All 93 are feasible. The largest absolute gap is 0.00156 (HBV, all settings, 1.756 with 0.282-10.954). Of the 125 ratio cells parsed from Table 1, 32 have interval width of 0.05 or less. For those 32 cells the midpoint test is containment-only, so they were not sealed.

Asterisk versus interval. For each cell, a two-sided p-value was computed from the printed HR and interval on the log scale. Each printed asterisk level was compared against that value. One of 125 cells does not match: outpatient housing burden, 0.983 (0.967-1.000), carries no asterisk while its printed-value p is 0.045 (range 0.043 to 0.057 when the printed interval limits move by half a unit). This row is listed under near-threshold items below.

Derived per-SD conversions (computed, not sealed): 0.991 raised to 35 gives 0.7287, a change of minus 27.1% (range minus 25.8% to minus 28.4% across plus or minus 0.0005). 1.040 raised to 7 gives 1.3159, a change of plus 31.6% (range plus 31.2% to plus 32.0%). The paper prints 27% and 31%. The standard deviations of 35 and 7 percentage points are the paper's approximations and are not printed in the main text.

Text counts reproduced (computed, not sealed as checks): 14,858 over 51,521 is 28.84%, printed as 28.8%. 2,609 over 9,093 is 28.69%, printed as 28.7%. The three setting counts sum to 2,609 exactly (405 + 1,276 + 928). The denominators implied by the three printed percentages are 1,820 to 1,828, 3,920 to 3,932, and 3,332 to 3,344, which sum to 9,072 to 9,105 and contain 9,093. The decline from 3,787 in 2017 to 2,191 in 2024 is 42.14%, printed as 42.1%.

Near-threshold items reviewed outside the sealed checks. None of the five items below fails a kernel test once the half-unit rounding of the printed values is applied, or its inputs are not printed, so none is sealed as a check:

1. Outpatient housing burden, 0.983 (0.967-1.000): no asterisk; printed-value p 0.045; range 0.043 to 0.057 under half-unit rounding. The row sits at the 0.05 threshold, and the rounding range spans it, so no decision mismatch is established.
2. Outpatient poverty below 150% of the poverty level, 1.016 (1.000-1.033): no asterisk; printed-value p 0.055 (range 0.043 to 0.058); the unstarred printing is consistent with the printed value.
3. All settings depression, 0.868 (0.751-1.004): no asterisk; printed-value p 0.056 (range 0.056 to 0.058); consistent with no asterisk.
4. Per-SD statement for minority share: the printed sentence reads 27% lower, which matches (computed change minus 27.1%). Per-SD statement for non-high-school share: the printed 31% sits at the low edge of the computed range (plus 31.2% to plus 32.0%); 31.2% to 31.4% rounds to 31%, so the printed value is reachable, and the stated SD of about 7 points is itself an approximation.
5. Geocoding: 552 patients (5.7%) failed geocoding. The text does not state the base. Over the 9,093 newly diagnosed patients from 2020 to 2024, 552 is 6.07%. The printed 5.7% implies a base of about 9,600 to 9,770. The base population is not stated in the text, so no check was sealed. Over 9,093 the figure would not reproduce; whether 9,093 is the right base cannot be settled from the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism the checks test is the log-scale symmetry of a Wald confidence interval. A Wald interval for a hazard ratio is built as exp(ln HR plus or minus 1.96 times SE), so its geometric midpoint equals the HR. Any printed HR that sits off that midpoint by more than rounding would indicate an arithmetic change to the HR or to one of the limits. Under the rounding assumption, each printed value carries plus or minus 0.0005, and the feasible geometric midpoint for each sealed row is a narrow band around the printed HR. The feasible bands are: all settings age 50-64, 0.52038 to 0.52139 around 0.521; all settings Black or African American, 0.63032 to 0.63132 around 0.631; all settings HCV, 1.39811 to 1.39914 around 1.399; all settings cannabis use disorder, 0.64161 to 0.64264 around 0.642; outpatient age 65+, 0.17209 to 0.17321 around 0.173; outpatient HCV, 1.97719 to 1.97828 around 1.978; inpatient bipolar disorder, 0.58274 to 0.58379 around 0.583; inpatient Medicaid, 1.45748 to 1.45854 around 1.458; emergency bipolar disorder, 1.35098 to 1.35202 around 1.352; and emergency schizophrenia, 0.53572 to 0.53681 around 0.536. The printed HR falls inside each band.

The sensitivity of the verdict to the test's assumptions is limited. If the paper had used profile-likelihood or another asymmetric interval, the midpoint would drift off the HR by more than rounding in some rows. That did not occur in the sealed rows or in the 93 wide cells, which is consistent with Wald-type intervals, but the methods do not state the interval method, so this remains an inference.

The per-SD sensitivity was computed as the HR raised to the stated SD in percentage points, with the rounding band applied to the HR. Under the printed HR for minority share, the change is minus 27.1%, and under the printed HR for non-high-school share, the change is plus 31.6%. The stated SDs are the paper's approximations, so these sensitivity figures move with any different SD in the supplement.

No figure image was read. All numbers in this report are either printed in the source text (the HRs, intervals, p-value thresholds, counts, and percentages) or derived from them by the computations described above. The per-SD values, the midpoint bands, the implied denominators, and the p-value ranges are derived.

## Falsification Checks & Alternative Explanations

Each sealed check carries the methods quote above as its falsification field, as required for REPRODUCED_CLEAN. The methods quote establishes that the primary model is an IPCW Cox model with setting-specific baseline hazards. It does not establish the interval method.

Alternative explanations considered. First, rounding: the printed three-decimal values can produce a midpoint offset of up to about 0.0016 on the largest intervals. All sealed rows and all 93 wide cells are inside that tolerance, so rounding is sufficient to explain every gap observed. Second, a self-consistent error: a Wald interval built from a wrong standard error would still have a correct midpoint, so the midpoint test cannot detect it. The sealed checks therefore establish internal arithmetic consistency of the printed HR and interval pairs, and they do not establish that the model was estimated correctly. Third, a different interval method (profile likelihood or bootstrap) would produce asymmetric intervals; the sealed rows show no asymmetry beyond rounding, so this alternative is not supported by the printed values.

Benign explanations for the listed items. The outpatient housing burden row (asterisk absent, printed-value p 0.045) is consistent with a p-value above 0.05 under the rounding of its printed limits, so it is not a verified decision mismatch. The poverty and depression rows are unstarred and their printed-value p is above 0.05 under every rounding combination computed. The geocoding denominator is not stated, so a different base population than 9,093 would explain the 5.7% printed figure without an arithmetic error.

Checks not run and why. The Het. p (Wald) column cannot be recomputed from the printed table, since it needs the covariance of the interaction terms. The 180-day and unweighted sensitivity models are in the supplement, which was not available. The SD-scaled HRs are also in the supplement.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN in this bundle means only that ten printed hazard-ratio and confidence-interval pairs from Table 1 are arithmetically consistent under the log-scale midpoint test. It does not mean that the Cox model was refit or that the headline associations were reproduced. The patient-level EHR data are not public, so re-estimation was not possible from the cache. The supplementary tables were not available. No figure image was examined.

Of the 125 ratio cells in Table 1, the ten sealed checks cover ten wide-interval cells. The remaining 83 wide-interval cells passed the same test in a script but were not sealed as kernel checks. The 32 narrow-interval cells were not checked for midpoint symmetry as substantive evidence. The Het. p values were not checked.

The per-SD statements depend on standard deviations that are not printed in the main text. The geocoding denominator is not stated. Neither point can be tested deterministically from the main text, so neither is sealed as a check; both remain open for readers with the supplement.

Rows run: ten kernel checks. Rows sealed: ten, provided seal and verify pass. Near-threshold or untestable items reviewed outside the sealed checks: five, listed under the deterministic verification section; none fails a kernel test on the printed values.
