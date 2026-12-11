# Audit Report: A single dose of Dengvaxia is associated with transient reduction in dengue infection risk among dengue-naïve children.

- Work ID: `clin-pmc13713805`
- Track: `clinical-trials`
- DOI: `10.3389/fimmu.2026.1959704`
- PMCID: `PMC13713805`
- Journal: Frontiers in immunology

## Target Work & Canonical Source Anchors

- `pmc_pmc13713805` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13713805&retmode=xml` (SHA-256: `fff15da863adaa26a3898200a074b396968d22120afc4c68eeb6505662cb890b`)
- `ctgov_nct03465254` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03465254` (SHA-256: `b0c4df9c779539e786a531b2865ddf32c67a7a60f163db202bb700cbf1f5a31c`)

The target study is a longitudinal cohort of 186 DENV-naïve children in the Cebu cohort (114 vaccinated with a single Dengvaxia dose, 72 unvaccinated), sampled at baseline, T1 (about 20 months) and T2 (about 40 months). The analysis reports wild-type DENV infection risk in two periods, BL to T1 and T1 to T2, as risk ratios (RR) with vaccine effectiveness (VE = (1 − RR) × 100). The article was published 14 October 2026. Registry dates for NCT03465254 were taken from the cached ClinicalTrials.gov record listed above, as extracted by the precheck step. No figure image was used for any value in this report. Every value below is either printed in the article text or in its two tables, or was derived by the author of this audit from those printed counts.

## Audited Claims & Verbatim Quotes

The article states that during the first period "unvaccinated children experienced the highest incidence of WT DENV infection, with 43% becoming infected," and that "both vaccine responders (25%) and non-responders (22%)" had lower infection rates. It then states that "vaccine responders showed reduced infection risk (risk ratio (RR)=0.57, 95% CI = 0.34-0.92)" and that "Vaccine non-responders showed a similar reduction in infection risk (RR = 0.52, 95% CI = 0.26-0.90; VE = 48%)".

Table 1 prints the sex and city comparisons with p-values. Its sex row reads "Male sex, n (%) 53 (47) 35 (49) 0.8803". Its city row reads "City Bogo, n (%) 57 (50) 30 (42) 0.3661". The table footnote states that p-values were calculated with "Fisher’s exact test for categorical variables" and that "all participants were from either Bogo or Balamban." The Methods state that "RRs were estimated using binomial regression models with a log link" and that "Confidence intervals for RR were derived from model-based standard errors."

## Deterministic Forensic Verification

Four checks were run with `desk.py check` through the seal step. The Table 1 city row was also recomputed and is reported as an uncounted discrepancy.

- chk-1 (`contingency`, sex row): table [[53, 61], [35, 37]], printed p 0.8803. Fisher's exact two-sided p (derived) is 0.8803. Chi-square uncorrected is 0.7779 and with Yates correction 0.8955. The kernel returned REPRODUCED_CLEAN.
- City row (not counted): table [[57, 57], [30, 42]], printed p 0.3661. Derived values are Fisher 0.2933, uncorrected chi-square 0.2672 and Yates chi-square 0.3377. None lies within the 0.002 tolerance of the printed value. No decision flip occurs, since all values are above 0.05.
- chk-3 (`contingency`, first-period margins and percentages): table [[31, 41], [17, 52], [10, 35]] with row totals 72, 69 and 45. The printed percentages 43, 25 and 22 match the derived 43.06%, 24.64% and 22.22%. The kernel returned REPRODUCED_CLEAN.
- chk-4 (`table_ratio_and_subgroup`, responders): RR 0.57 with bounds 0.34 and 0.92. The kernel returned REPRODUCED_CLEAN.
- chk-5 (`table_ratio_and_subgroup`, non-responders): RR 0.52 with bounds 0.26 and 0.90. The kernel returned REPRODUCED_CLEAN.

Derived from the printed counts, the crude RR for responders is 17/69 divided by 31/72, which equals 0.5722. The crude RR for non-responders is 10/45 divided by 31/72, which equals 0.5161. The corresponding VE values are 42.78 and 48.39. The article's stated estimator is a binomial log-link regression with no adjustment described, and for a single binary exposure that estimator returns the crude ratio, so the printed point estimates are consistent with the stated model.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the first-period proportions derived from the printed counts: 43.1% unvaccinated (31/72), 24.6% responders (17/69) and 22.2% non-responders (10/45). These are derived, not printed as decimals.

Rounding bounds were computed for each printed value rather than asserted. A printed RR of 0.57 implies a true ratio in [0.565, 0.575). The derived ratio of 0.5722 lies inside that window. The implied VE window is (42.5, 43.5]; the derived VE of 42.78 lies inside it. A printed RR of 0.52 implies [0.515, 0.525), and the derived 0.5161 lies inside. The implied VE window is (47.5, 48.5]; the derived 48.39 lies inside.

For the city row, no test variant on the printed counts reproduces 0.3661. The three candidate values are 0.2933, 0.2672 and 0.3377. A search over neighbouring integer counts (vaccinee Bogo count 52 to 61, unvaccinated Bogo count 26 to 34, arm totals fixed at 114 and 72) found that Fisher's exact test on [[56, 58], [30, 42]] gives p = 0.36613, which rounds to the printed 0.3661 (derived). A vaccinee count of 56 is 49.1% of 114, one count and about one percentage point from the printed 57 (50).

The 95% CI bounds were computed two ways. A Wald interval on the log scale gives 0.3503 to 0.9348 for responders and 0.2811 to 0.9478 for non-responders. A profile-likelihood interval gives 0.3396 to 0.9185 and 0.2626 to 0.9043. The printed bounds (0.34 to 0.92 and 0.26 to 0.90) match the profile-likelihood values after rounding. They do not match the Wald values described in the Methods.

## Falsification Checks & Alternative Explanations

The city row was reviewed as a candidate finding and was not counted. The printed p-value is reproduced exactly by the stated test if a single vaccinee count differs by one, which is consistent with a transcription difference or a one-participant difference between the table and the analysis file. Under the audit rules that is a benign explanation. Other possibilities, such as a test run on a different denominator or a different city definition, cannot be tested from the printed counts. The footnote states that the complementary category is implied and that all participants came from Bogo or Balamban, so no missing-data exclusion is printed for this row.

The Table 2 subgroup CIs were also compared with both methods. The printed bounds for the "NAbs ≥1 ST" subgroup (0.78 to 1.76) match the Wald values. The "Breakthrough" bounds (0.36 to 1.35) match the profile-likelihood values. The "VNR (YFV-; 22)" bounds (0.77 to 1.82) match neither method after rounding. This discrepancy was observed and is not counted as a finding, because the kernel does not test the interval method and the article does not name a second method.

The article's registration is also noted. The ClinicalTrials.gov record lists a start month of 2016-11 and a first submission date of 2018-03-06. Depending on the day assigned to the start month, that gap is 461 to 490 days, derived by the author of this audit. The article states only that the study "was registered at ClinicalTrials.gov." This is a registry timing observation and was not counted as a statistical check.

## Limitations & Scope of Verdict

This audit used only the aggregate counts printed in Table 1 and Table 2 and the Methods text. Individual-level data were not available. Mann-Whitney p-values for age and serum-collection timing cannot be recomputed without raw data. The supplementary tables were not read. The kernel checks confirm internal arithmetic and printed p-values under the named tests; they do not verify the adjusted model, because no covariates are reported.

The verdict is REPRODUCED_CLEAN and rests on four counted checks: the sex-row Fisher p-value, the first-period counts and percentages, and the two risk-ratio rows. The city-row p-value, the CI-method discrepancy and the registration timing were observed but not counted. The audit does not address the central infection-risk claims beyond the arithmetic reported here.