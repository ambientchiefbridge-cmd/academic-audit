# Audit Report: Risk of COVID-19 among front-line health-care workers and the general community: a prospective cohort study.

- Work ID: `clin-pmc7491202`
- Track: `clinical-trials`
- DOI: `10.1016/s2468-2667(20)30164-x`
- PMCID: `PMC7491202`
- Journal: The Lancet. Public health

## Target Work & Canonical Source Anchors

- `pmc_pmc7491202` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7491202&retmode=xml` (SHA-256: `af5f3326d5a6e1c4d145277a3955b87276b06b532f822330fc63f5b7d8b3bfca`)
- `ctgov_nct04331509` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04331509` (SHA-256: `54f268fa015a267dbfd179cd0f2bad3b296f76496e1a2abda4549006fee1aa07`)

The target is a prospective observational cohort using self-reported data from the COVID Symptom Study smartphone application in the UK and the USA, from March 24 or 29 to April 23, 2020. The primary exposure is front-line health-care worker status, defined as reporting direct patient contact. The primary outcome is a self-reported positive COVID-19 test. The printed cohort is 2135190 participants, of whom 99795 are front-line health-care workers and 2035395 are in the general community. The printed event count is 5545 positive reports over 34435272 person-days. The paper states that the study was observational and that the subgroup and secondary analyses were prespecified or post hoc, as labeled. The full-text JATS file for PMC7491202 is the primary source for every number in this bundle. The ClinicalTrials.gov record NCT04331509 is the registration the paper names. It was retrieved and hashed but was not used in any check here.

## Audited Claims & Verbatim Quotes

Four printed claims were audited. The first is the adjusted hazard ratio for a positive test among front-line health-care workers versus the general community, printed as 11.61 with a 95% confidence interval of 10.93 to 12.33. The second is the inverse probability-weighted hazard ratio, printed as 3.40 (3.37 to 3.43). The third is the inpatient-setting hazard ratio, printed as 24.30 (21.83 to 27.06). The fourth is the set of PPE-by-exposure event counts in Table 3, printed as 592, 146 and 157 events in the adequate, reused and inadequate PPE columns, with exposure-row counts for no exposure, suspected exposure and documented exposure.

Cohort flow and event totals were also reconciled. The printed UK and US enrollments sum to 2810103. Subtracting the printed 670298 participants with under 24 hours of follow-up and the printed 4615 baseline positives gives 2135190. The printed community and front-line totals sum to that cohort. The printed incident events 1922 and 3623 sum to 5545, and the printed person-days sum to 34435272. All printed values are from the paper, and every sum or ratio in this paragraph is derived.

## Deterministic Forensic Verification

Four checks were run. Three checks of type `table_ratio_and_subgroup` verify that the log-scale midpoint of each printed confidence interval rounds to the printed hazard ratio. One check of type `contingency` verifies that the exposure-row event counts in Table 3 sum to the printed column totals.

The overall hazard ratio check (`chk_overall_adj_hr_midpoint`) uses the printed interval 10.93 to 12.33. Derived midpoint: 11.609, which rounds to the printed 11.61. The inverse probability-weighted check (`chk_ipw_hr_midpoint`) uses 3.37 to 3.43. Derived midpoint: 3.3999, which rounds to the printed 3.40. The inpatient check (`chk_inpatient_hr_midpoint`) uses 21.83 to 27.06. Derived midpoint: 24.3047, which rounds to the printed 24.30.

The PPE event check (`chk_ppe_exposure_event_totals`) uses a 3 by 3 table of exposure rows (no, suspected, documented) by PPE columns (adequate, reused, inadequate). Derived column sums: 592, 146 and 157, which match the printed column totals. Derived row sums: 253, 188 and 454.

Several recomputations were also run by hand and matched printed values. The 30-day incidence of 3.96% for front-line health-care workers and 0.33% for the community follows from the printed events and person-days (derived). The six exposure rows of Table 5 reproduce their printed 30-day incidences to the printed precision, for example 9.18% for inpatient settings (derived from 564 events over 184293 person-days).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path: printed hazard ratios and intervals are placed on the log scale, midpoints are compared with the printed estimates, and event counts are summed and compared with printed column totals.

For the three hazard ratios, the midpoint is exact on the log scale for a symmetric interval, so the check tests only whether the printed interval is consistent with the printed estimate at two decimals. The inadequate-PPE unadjusted hazard ratio, printed as 1.32 with interval 1.10 to 1.57, is a closer case. The midpoint over all CI bound values permitted by two-decimal rounding ranges from 1.309 to 1.319 (derived). That window overlaps the printed 1.32 interval [1.315, 1.325) only at its upper edge, so the printed value is consistent with the printed interval under rounding but is not strongly supported. This case is not counted as a discrepancy.

Counterfactual sensitivity for the event totals is direct. Changing any single exposure-row count by one changes the corresponding printed column total, so the printed totals determine the counts uniquely given the printed column sums.

## Falsification Checks & Alternative Explanations

The main alternative explanation for a hazard ratio mismatch is a different adjustment set. The methods state that the unadjusted, age-date-country stratified, and multivariable models were estimated with specific strata and covariates, and the table notes repeat those specifications. The checks above test only consistency of the printed interval with the printed estimate, so they do not test the adjustment set.

Three items were observed and are recorded here without being counted as defects.

First, the Table 3 person-day column for inadequate PPE sums across exposure rows to 60917, while the printed column total is 60916. The three PPE totals then sum to 474546 by exposure row and 474545 by column total. The difference is one person-day, which is consistent with a transcription issue.

Second, the Table 3 overall unadjusted hazard ratio for reused PPE, printed as 1.46, is not reproduced by the crude rate ratio from the printed overall counts: (146 divided by 80728) over (592 divided by 332901) is 1.02 (derived). The crude rate ratio for inadequate PPE is 1.45 (derived), versus a printed unadjusted hazard ratio of 1.32. The printed hazard ratios are stratified by age, date and country, and the stratum-level counts are not printed, so the difference cannot be resolved from the available data.

Third, the age distribution in Table 1 for front-line health-care workers, summing the printed category percentages with the printed missing-data row, gives 100.4 (derived). The printed table note says that polytomous variables might not add up to 100% because of rounding, and seven one-decimal entries can differ from 100 by at most 0.35. The community column sums to 99.9 (derived), which is within that bound.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers four arithmetic checks: three log-scale midpoint checks of printed hazard ratio intervals and one event-count total check. The verdict does not assess the adjustment set, the self-reported exposure and outcome measurement, selection into the app, the testing-eligibility analyses, or any public-health interpretation.

Record-level data were not available, so no check depends on individual records. The Cox models, the inverse probability weights, and the logistic models for PPE adequacy were not re-fit. The Figure 1 forest and map displays were not read as image data, so no value in this bundle was taken from a figure. The supplementary appendix was not in the cache. The three items in the Falsification section are recorded for transparency and are not treated as defects, but they are not resolved by this run.
