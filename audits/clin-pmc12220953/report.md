# Audit Report: The distal nephron biomarkers associate with diabetic kidney disease progression.

- Work ID: `clin-pmc12220953`
- Track: `clinical-trials`
- DOI: `10.1172/jci.insight.186836`
- PMCID: `PMC12220953`
- Journal: JCI insight

## Target Work & Canonical Source Anchors

The target is a 2025 JCI Insight report of urinary epidermal growth factor (EGF) and uromodulin (UMOD) and diabetic kidney disease (DKD) progression in participants of the Veterans Affairs Diabetes in Nephropathy (VA NEPHRON-D) trial, registered as NCT00555217. The canonical sources are the PMC JATS XML record `pmc_pmc12220953`, SHA-256 `6fc363a086f02b551341c9f85ae4ff5a5b2cba10d16bd9e1135b1e97702a9c8e`, and the ClinicalTrials.gov record `ctgov_nct00555217`, SHA-256 `c27fe3236bc1bf68a77470c7824790fd73f0fa23e76d45f0780a763b1338900c`. The complete-case analysis population is stated as 1,116 participants, with 144 DKD progression events (13%) over a median follow-up of 2.2 years.

The JATS record contains four table-wrap elements, but each one holds only a graphic reference and no cell text. Tables 1 to 4 were therefore not audited. Two figures are also embedded as images and were not used. The four checks below use only the hazard ratios, confidence intervals, and correlation printed in the Results and Methods text.

Each value is classed as printed (it appears verbatim in the text), derived (computed in this audit from printed values by the arithmetic stated), or read off a figure image. No value in this report was read off a figure image.

## Audited Claims & Verbatim Quotes

- Fully adjusted hazard ratio for baseline EGF: `adjusted HR 0.68, [0.47, 0.99] for EGF`. Printed.
- Fully adjusted hazard ratio for baseline UMOD: `0.85, [0.75, 0.98] for UMOD`. Printed.
- Highest-tertile hazard ratio for the 12-month change in EGF: `adjusted HR 0.57 [0.34, 0.94]`. Printed.
- Baseline correlation between the two biomarkers: `r = 0.24, P < 0.001`. Printed.
- Participant flow: `At baseline, 1,135 participants had EGF levels, and 1,127 had UMOD levels. Twelve participants were missing covariate data, leaving 1,116 participants for the complete case analysis.` Printed.
- Methods enrolment statement: `Of the 1,448 participants included in VA NEPHRON-D, 1,135 (78.4%) met these criteria.` Printed. The criteria named there include UMOD measurement.

## Deterministic Forensic Verification

Four checks were run. All four returned REPRODUCED_CLEAN.

1. Log-scale interval midpoint, baseline EGF (table_ratio_and_subgroup, log_ratio_ci_midpoint, HR). Printed HR 0.68 with interval 0.47 to 0.99. The implied log-scale midpoint is 0.682 (tool output), and the asymmetry z is 0.0164. The tool recorded no anomaly.
2. Log-scale interval midpoint, baseline UMOD (same mode). Printed HR 0.85 with interval 0.75 to 0.98. The implied midpoint is 0.857 (tool output), and the asymmetry z is 0.1257. No anomaly was recorded.
3. Log-scale interval midpoint, highest-tertile EGF change (same mode). Printed HR 0.57 with interval 0.34 to 0.94. The implied midpoint is 0.565 (tool output), and the asymmetry z is 0.0317. No anomaly was recorded.
4. Pearson correlation significance (nhst, test type r). Printed r 0.24 with reported p below 0.001, two-sided, df1 = 1,114. The tool recorded p_consistent true and no decision flip. The degrees of freedom were set from the stated complete-case n of 1,116 because the correlation sample size is not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each hazard ratio, the printed value and the midpoint of the printed interval are compatible under two-decimal rounding. The printed HR 0.68 has rounding range [0.675, 0.685), and the derived midpoint range from half-unit rounding of the three printed bounds is 0.6768 to 0.6875, which overlaps. The printed HR 0.85 has range [0.845, 0.855) against a derived midpoint range of 0.8523 to 0.8624, which overlaps in [0.8523, 0.855). The printed HR 0.57 has range [0.565, 0.575) against a derived midpoint range of 0.5597 to 0.5710, which overlaps.

Derived Wald two-sided p values from the printed intervals are 0.042 for EGF (HR 0.68), 0.017 for UMOD (HR 0.85), and 0.030 for the EGF tertile (HR 0.57). These are not printed in the paper. They are consistent with the statements that the intervals exclude 1.0. For the correlation, the derived t statistic is 8.25 and the derived two-sided p is 4.4e-16 at df 1,114. Across the plausible correlation sample sizes of 1,116 to 1,135, the derived p stays between 2.5e-16 and 4.4e-16, so the printed bound p below 0.001 is not sensitive to the unstated n.

The participant counts are the main sensitivity concern. If the twelve covariate exclusions described in the Results were removed from the 1,135 EGF-measured participants, the result would be 1,123 (derived), not 1,116. If they were removed from the 1,127 UMOD-measured participants, the result would be 1,115 (derived). Under the Methods enrolment statement, the 1,135 figure is said to require UMOD measurement, which conflicts with the Results count of 1,127 UMOD measurements. Reproducing 1,116 from the stated exclusion of twelve would require a base of 1,128, which exceeds the 1,127 UMOD count. These differences are recorded and are not counted as checks.

Several other printed arithmetic statements are consistent with the printed denominators. The 144 events over 1,116 participants give 12.9 percent (derived), printed as 13 percent. The treatment arms of 555 and 561 give 49.7 and 50.3 percent (derived), as printed. The 1,135 of 1,448 give 78.4 percent (derived), as printed. The EGF eGFR-decline interval of 10.2 to 12.1 percent has a derived midpoint of 11.15, which sits on the rounding boundary of the printed 11.1 value. These arithmetic confirmations were not counted as checks.

## Falsification Checks & Alternative Explanations

The hazard-ratio checks record the Methods sentence `Cox regression models were used to evaluate the association between each biomarker and DKD progression` as the methods quote. The correlation check records `using Pearson’s correlation coefficients` from the Statistics section.

Alternative explanations for the participant-count mismatch were considered. The exclusion list in the Methods (ethnicity n = 1, BMI n = 1, hemoglobin A1c n = 10, a total of 12) may have been applied to a different starting set than the Results describe, or the analysis may have used an additional unlisted exclusion. The source does not state which applies, and no individual-level data are available for a recount. A derived log-scale symmetry test cannot detect a hazard ratio that is wrong while its interval remains symmetric on that scale, so the four checks do not test whether the printed hazard ratios correspond to the analysis described in the Methods.

## Limitations & Scope of Verdict

The verdict covers four deterministic consistency checks on the printed hazard ratios, one printed interval-based significance statement, and one correlation. It does not audit Tables 1 to 4, which are images, and it does not audit the figures or the supplementary material. It does not assess the Cox model specifications, the covariate adjustment, the assay methods, or the trial data, which are restricted and were not available. The participant-count mismatch between 1,135, 1,127, 1,116, and the stated exclusions is unresolved and is recorded as an observation. The REPRODUCED_CLEAN verdict is limited to the four checks above and does not state that the analyses as a whole are correct.
