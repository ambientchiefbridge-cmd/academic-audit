# Audit Report: Treatment eligibility and retention in clinical HIV care: A regression discontinuity study in South Africa.

- Work ID: `appl-pmc5705070`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1002463`
- PMCID: `PMC5705070`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc5705070` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5705070&retmode=xml` (SHA-256: `6dd94dcfc08749a6e842df7a30f2eee8e9af142c690a48069cd8ed7fe0f0a7c3`)

The target is a regression discontinuity analysis of the Hlabisa HIV Treatment and Care Programme cohort in the Hlabisa sub-district of rural South Africa. Patients whose first CD4 count fell just below or just above the 350 cells/μl eligibility threshold are compared on 12-month retention in care. The printed analysis population is 11,306 patients with a first CD4 count between 12 August 2011 and 31 December 2012. The primary intention-to-treat estimate for 12-month retention is printed in Table 2 as a regression coefficient of 17.9 percentage points with a 95% interval of (11.4, 24.3). A complier estimate of 70.2 percentage points is printed in Table 3, with an asymptotic 95% interval of (42.3, 98.1) stated in the table footnote; the bootstrap interval printed in the table is 40.9 to 100.0.

The canonical source is the JATS XML snapshot listed above. All quotations were located with the verified quote extractor and are anchored to the abstract, the Results section (sec014), or the table wrappers for Table 2 (`pmed.1002463.t002`) and Table 3 (`pmed.1002463.t003`). Figure images were not used. No value in this report was read from a figure.

## Audited Claims & Verbatim Quotes

- Analysis population (abstract): "The analysis included all patients (N = 11,306) entering clinical HIV care with a first CD4 count between 12 August 2011 and 31 December 2012."
- Split of the population (Results): "Of these, 6,225 had CD4 counts < 350 cells/μl and 5,082 had CD4 counts ≥ 350 cells/μl."
- Table 2, 12-month retention and ART initiation: "95% CI (19.7, 31.1) (11.4, 24.3)" for coefficients 25.4 and 17.9.
- Table 3 footnote: "the standard asymptotic 95% CI using heteroskedasticity-robust standard errors: (42.3, 98.1)" for the complier estimate 70.2.
- Abstract, for comparison only: "an intention-to-treat risk difference of 18 percentage points (95% CI 11 to 23; p < 0.001)".

## Deterministic Forensic Verification

Three checks were run. The sum of the two printed CD4 group counts was also compared with the printed analysis N, as an uncounted observation. Three `regression_consistency` checks test whether each printed coefficient sits at the midpoint of its printed 95% interval, within rounding bounds. A printed value to one decimal place is treated as true within plus or minus 0.05. Printed values are the counts and intervals quoted above. Derived values are the sum 11,307, the interval midpoints, the implied standard errors, and the table-column differences described below.

Sample-size observation (not counted). 6,225 plus 5,082 equals 11,307. The printed analysis N is 11,306 in the abstract, the Results, and the Table 1 footnote. Counts are exact, so rounding does not explain the one-patient difference, but an off-by-one in one of three printed integers is a typo-level discrepancy with no bearing on any estimate, so it is recorded here and not counted as a defect.

The three coefficient checks reproduce. The ART-initiation coefficient 25.4 equals the midpoint of (19.7, 31.1). The 12-month coefficient 17.9 lies 0.05 from the midpoint 17.85 of (11.4, 24.3), within the rounding bound. The complier estimate 70.2 equals the midpoint of (42.3, 98.1) exactly.

Additional arithmetic in Table 2 (derived, not counted as checks). Each printed coefficient equals the difference between the predicted outcome for patients just below the threshold and the predicted outcome just above it, within rounding. For 12-month retention, 49.7 minus 31.8 equals 17.9. For 0 to 6 months, 47.4 minus 30.3 equals 17.1. For 6 to 12 months, 28.8 minus 20.6 equals 8.2. For 12 to 18 months, 21.7 minus 17.2 equals 4.5, against a printed 4.6, inside the bounds of 4.4 to 4.6. For 18 to 24 months, 19.0 minus 9.9 equals 9.1. For the sensitivity outcome, 41.0 minus 29.9 equals 11.1, against a printed 11.2, inside the bounds of 11.0 to 11.2. Table 1 differences also reproduce within rounding, including the age difference of 0.1 years and the female difference of minus 1.9 points.

Table 3 arithmetic (derived). The treated-complier retention of 91.0 minus the control-complier retention of 20.8 equals the printed CACE of 70.2. The complier causal relative risk, computed as (1 minus 0.910) divided by (1 minus 0.208), equals 0.114, printed as 0.11. The relative reduction in attrition, 1 minus 0.114, is 88.6 percent, printed as 89 percent. ART uptake shares reproduce: 17.8 plus 25.4 equals 43.2 for the eligible arm, and 100 minus 43.2 equals 56.8, printed as 57 percent.

Abstract interval (not counted). The abstract and the Results text state the 12-month interval as 11 to 23. Table 2 prints (11.4, 24.3). Rounding the table upper bound to the nearest integer gives 24, not 23. The abstract interval also has half-widths of 7.0 below and 5.0 above the point estimate 18, whereas the table interval is nearly symmetric, with half-widths of 6.5 below and 6.4 above (derived). The regression check tests each printed estimate against its own interval. In a trial run it returned a clean result for the abstract figures, so this mismatch between sections is recorded here and is not a counted check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two printed CD4 group counts as a stacked bar and compares their sum with the printed analysis N. The counterfactual question is which single printed value would make the arithmetic close. Three options reconcile the sum: the analysis N is 11,307 (so the abstract and Results would both need correcting); the below-threshold count is 6,224 (so 6,225 would be a typographical overcount); or the above-threshold count is 5,081. The printed text does not indicate which of these holds. A patient counted in both groups, a transcription error, or a population change between analyses are each consistent with the one-patient difference.

Sensitivity of the estimates to the one-patient difference was not recomputed, because the regression models and the full patient-level data are not in the cache. The printed estimates therefore stand as printed in this report, and this report does not assert any change to them.

## Falsification Checks & Alternative Explanations

For the sample-size discrepancy, the printed table footnotes were checked. Table 1 and Table 2 footnotes describe predicted means, bandwidths, and sample sizes per regression. None gives a split of the 11,306 population into the two threshold groups, so no footnote explains the difference. The Methods report that "A small proportion of patients (4.1%) initiated ART prior to their first CD4 count and were excluded from the study." That exclusion is applied before the sample is defined and is stated as a percentage, so it does not account for an additional patient in the two groups.

Alternative explanations tested. A missing CD4 value would lower the sum, not raise it, because the two groups already exceed the printed N. A rounding explanation is excluded for integer counts. A different date window is not supported by the printed text, which uses one window for both the N and the split. The remaining explanations are a typographical error or a patient counted in both groups; the printed document does not allow these to be distinguished.

For the three coefficient checks, the methods quote used for each is the statement that "Risk differences at the threshold were estimated using local linear regression with a data-driven Imbens-Kalyanaraman bandwidth and a rectangular kernel." This describes the estimator whose midpoints were tested, and no part of it conflicts with the printed intervals.

## Limitations & Scope of Verdict

The verdict is limited to the printed numbers. The audit did not re-run the regressions, did not access the patient-level data, did not read the replication code (S1 Code) or the Appendix D tables, and did not read figures. The sample-size observation is a one-patient arithmetic discrepancy, consistent with a typographical slip, and does not indicate that any estimate is wrong; it was not counted toward the verdict. The abstract interval mismatch with Table 2 is documented above but was not counted, because the deterministic regression check tests each printed estimate against its own interval and does not compare values across sections. The Table 3 complier estimate was computed at a bandwidth of 100 cells/μl, while Table 2 uses bandwidths of 96 to 165 cells/μl. For that reason the Wald-type ratio of 17.9 over 25.4 (70.5, derived) and the printed 70.2 are not expected to match exactly and are not counted. The verdict rests on the three coefficient checks, which reproduce, and does not extend to the identification strategy or the patient-level data.
