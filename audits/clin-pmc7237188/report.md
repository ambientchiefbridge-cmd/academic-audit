# Audit Report: Epidemiology, clinical course, and outcomes of critically ill adults with COVID-19 in New York City: a prospective cohort study.

- Work ID: `clin-pmc7237188`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31189-2`
- PMCID: `PMC7237188`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

This audit covers a prospective observational cohort of 257 critically ill adults with laboratory-confirmed COVID-19 admitted to two New York-Presbyterian hospitals in northern Manhattan between March 2 and April 1, 2020. The article reports in-hospital mortality as its primary outcome and uses a Cox proportional hazards model for risk factors. The canonical text used for every quotation and every extracted number is the PMC JATS full text listed first below. Four ClinicalTrials.gov registry records were cached alongside it, and their posting and completion dates were screened for timing anomalies. The registry records are not the object of any numerical check in this bundle.

- `pmc_pmc7237188` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7237188&retmode=xml` (SHA-256: `f097842907cf99820175673d7f0bfd836ea95d6cb9d202176d0c58438d2885d4`)
- `ctgov_nct04280705` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04280705` (SHA-256: `3ae5221e745fbe3db2310bb7749102f556f6b8388e85ad6654f7aa0c2afa86b1`)
- `ctgov_nct04292899` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04292899` (SHA-256: `7d44f83fbb8e3501f2518bfe4d5377aa97ff51d1968e0d3fd79e6063d92a453d`)
- `ctgov_nct04315298` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04315298` (SHA-256: `09b53106880d0c7dc9dc4d0bf7691a71d649bd5ed3912010be767272f15e76fd`)
- `ctgov_nct04332991` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04332991` (SHA-256: `22698da1137da3ca6dea100036403fe924553b4d5f1e3c03cc2d0586da12c274`)

## Audited Claims & Verbatim Quotes

Three hazard-ratio entries from Table 4 were selected for recomputation. They are the univariable hypertension hazard ratio (printed 2.24, 95% CI 1.40 to 3.59), the multivariable chronic obstructive pulmonary disease or interstitial lung disease hazard ratio (printed 2.94, 95% CI 1.48 to 5.84), and the multivariable chronic cardiac disease hazard ratio (printed 1.76, 95% CI 1.08 to 2.86). Each was located with the verified quote tool, and the source locator for each check points to the Table 4 XML node.

The Methods section describes the estimation approach in one sentence, which is used as the methods quotation for every check: "We estimated hazard ratios (HRs) for death using the Cox proportional hazards model." The Results text restates the same adjusted estimates as Table 4, and its values agree with the table for the three selected entries. The Results prose contains one typesetting omission, an opening parenthesis missing before the chronic pulmonary disease estimate; the numbers themselves agree with the table.

## Deterministic Forensic Verification

Three checks of type `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint` were run. Each check takes the printed hazard ratio and its 95% confidence limits and tests whether the printed ratio equals the geometric midpoint of the limits, rounded to the printed precision. For a Wald-type interval on the log scale, the geometric midpoint is the expected point estimate, so a printed ratio far from that midpoint would indicate an arithmetic inconsistency. All three checks returned the clean verdict.

For chk-1 the geometric midpoint is 2.2419, which rounds to the printed 2.24. For chk-2 the midpoint is 2.9399, which rounds to the printed 2.94. For chk-3 the midpoint is 1.7575, which rounds to the printed 1.76. These midpoints were computed in the audit process from the printed limits and are derived values, not printed values. Each printed ratio also lies inside the range produced by the printed-rounding bounds on the two limits.

Count arithmetic in the printed tables was also recomputed. The age-band counts in Table 1 sum to 257, which matches the stated cohort size. The outcome counts in Table 3 (101 died, 94 remained hospitalised, 4 transferred, 58 discharged) also sum to 257. The printed percentages for these rows match their counts over 257 to the printed integer precision, for example 86 of 257 is 33.46 percent and 203 of 257 is 78.99 percent. The race and ethnicity counts in Table 1 sum to 253 rather than 257, and the table does not state how the remaining four records are classified. This is a printed-count observation, not a counted discrepancy, because no footnote on that row was quoted in this bundle.

The precheck screen reported no spin-language tells, no fabrication-pattern leads, no correlation-matrix leads, and no random-number-stream hits. The registry screen recorded that the last update posting for three of the four cached records came more than 30 days after the listed completion date. This is a registry-metadata observation and was not counted as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path of each check. The printed ratio and its limits are taken from the Table 4 XML, the geometric midpoint of the limits is computed, and that midpoint is compared with the printed ratio under the printed rounding precision. No printed value in this set was altered to produce any result. The counterfactual is therefore stated in terms of what a different printed value would have produced.

For chk-1, a printed ratio of 2.25 would fall outside the computed rounding range of 2.2363 to 2.2474, so it would have been flagged as inconsistent with the printed limits. The printed 2.24 falls inside the range. For chk-2 and chk-3 the same reasoning gives ranges of 2.9337 to 2.9462 and 1.7519 to 1.7631 respectively, and the printed values sit inside both ranges. These ranges are derived from the printed two-decimal limits and are not values printed in the paper.

Derived standard errors on the log scale are 0.2402, 0.3502 and 0.2484 for the three checks. Two-sided p-values derived from a Wald statistic are 0.0008, 0.0021 and 0.0229. The paper does not print p-values for these hazard ratios, so the derived values were not compared with any printed p-value and no CI-p decision check was run. The derived standard errors and p-values are reported only to show the scale of the intervals, and they are labelled as derived throughout.

## Falsification Checks & Alternative Explanations

Each check recorded the methods quotation shown above as its required falsification field. The main alternative explanation for a midpoint mismatch is an asymmetric interval, for example from a profile-likelihood or other non-Wald method. The Methods section names only the Cox model and does not describe a profile-likelihood or other asymmetric interval method, so the symmetric Wald-type test was applied. If the authors had used a different method, the three midpoints would be expected to differ from the printed ratios in a systematic direction, and none did.

A second alternative is that the printed CIs were transcribed from software output with a different rounding convention. The rounding-bound analysis above shows that the printed ratios are consistent with the limits under the printed precision, so a transcription difference of one unit in the last printed digit would not change any verdict. A third alternative is that the table limits belong to a model different from the one the text describes. The Results text states that the multivariable estimates agree with the Table 4 values, and the three selected entries agree in both places.

Several falsification checks cannot be run from the materials available. Individual-level data were not available, so the adjusted model could not be refitted and the nine-covariate specification could not be tested against the printed estimates. The proportional-hazards assumption was not tested because no time-varying data were provided. These limits are stated here so that the verdict is not read as a test of model specification.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers three hazard-ratio midpoint checks on Table 4 and the printed count and percentage arithmetic in Tables 1 and 3. It does not evaluate the causal interpretation of the risk factors, the choice of covariates, the handling of missing data, or the sample definition. The Methods state that missing data were not imputed, and the printed race counts sum to 253 rather than 257, which is recorded above as an observation only.

A supplement listed in the cached index was not analysed in this bundle, so no supplementary table was checked. The precheck registry timing observation concerns registry metadata and does not bear on the printed numbers. The verdict is neutral: it reports that the selected printed values agree with their own arithmetic within rounding, and it makes no statement about the quality of the study design.
