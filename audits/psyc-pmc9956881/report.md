# Audit Report: Depression in association with neutrophil-to-lymphocyte, platelet-to-lymphocyte, and advanced lung cancer inflammation index biomarkers predicting lung cancer survival.

- Work ID: `psyc-pmc9956881`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0282206`
- PMCID: `PMC9956881`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc9956881` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9956881&retmode=xml` (SHA-256: `ad92099da8458c80536a0578677e1effe3f07b21d1b7fcf6105a87bfe658e48f`)
- `ctgov_nct03199651` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03199651` (SHA-256: `0b5ce01818780257773fee2ea95f7b5121afdadf4911f7db269205acb120b922`)

The target is a 2023 PLoS ONE observational report on newly diagnosed stage-IV non-small cell lung cancer patients. The cached JATS metadata gives a receipt date of 2022-09-21, an acceptance date of 2023-02-07, and a publication date of 2023-02-24. The analyzed sample is N = 186. Table 1 gives demographic and disease characteristics, Table 2 gives hazard ratios for overall survival for three inflammation ratios (NLR, PLR, and ALI) at stated cutoffs, and Table 3 gives regression estimates of PHQ-9 depressive symptom scores against the same ratios. The canonical anchors are the PMC full text and the ClinicalTrials.gov record NCT03199651. The registry record was retrieved and cached, but no check in this bundle depends on its contents. The paper has seven figures and three supplement files. The figures were not analyzed in this bundle.

## Audited Claims & Verbatim Quotes

The audit covered three kinds of printed value. The first is the age summary in Table 1, quoted verbatim from the table as "Age 63.25 (10.66)", with the sample stated as "N = 186". The second is the adjusted hazard ratio for the PLR cutoff in Table 2, quoted verbatim as "Adjusted model 2.08 1.34, 3.22 0.001". The third is the survival summary in the Results, quoted verbatim as "Overall 2-year mortality was 61% (113/186)". The Methods sentence used as the falsification reference is "A p-value of 0.05 was used as a cutoff for significance." Each table quote was located with the desk quote tool in the cached JATS file, and the table locators are recorded in proof.json.

## Deterministic Forensic Verification

Seven checks were run and sealed in proof.json.

- chk-1 (grimmer, Table 1 age): with n = 186, the printed mean 63.25 and SD 10.66 are jointly feasible under the assumption that ages are integers. The kernel witness uses an integer sum of 11764 and a sum of squares of 765046. These give a mean of 63.2473 and an SD of 10.6554 (both derived by the kernel), each of which rounds to the printed value. Verdict REPRODUCED_CLEAN. The paper does not state that ages were recorded in whole years, so this result is conditional on that assumption.
- chk-2 to chk-7 (table_ratio_and_subgroup, log_ratio_ci_midpoint, Table 2): for each hazard ratio, the point estimate lies inside its printed 95% CI, and the log-scale CI midpoint agrees with the point estimate. The kernel's log-scale asymmetry values range from 0.006 to 0.032 (derived). The implied Wald p-values from the printed CIs are 0.00121 (NLR unadjusted), 0.00131 (NLR adjusted), 0.00178 (PLR unadjusted), 0.00106 (PLR adjusted), 0.00085 (ALI unadjusted), and 0.0047 (ALI adjusted), all derived. Each printed p-value (0.001, 0.001, 0.002, 0.001, 0.001, and 0.005) is consistent with these values. Verdict REPRODUCED_CLEAN for all six rows.
- Table 1 percentages: every printed count and percentage was recomputed from the count and the printed denominator (186, or 170 for income). Category counts sum to N for race, education, BMI, ECOG, and cell type, and the income categories sum to 170. Every printed percentage agrees at one-decimal precision except one. ECOG grade 1 is printed as 94 (50.4%), but 94/186 computes to 50.5% (derived). This is a discrepancy seen but not counted.
- Survival summary: 113/186 computes to 60.75%, which is printed as 61%. This is consistent at integer precision (derived).

Table 3 was not sealed as a kernel check. Its estimates are exponentiated geometric-mean ratios from a log-linear model, and the kernel's ratio taxonomy covers OR, HR, RR, and IRR only. The Table 3 values were bounded by hand, as described in the next section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the test applied to each ratio. The printed point estimate, interval bounds, and p-value are read from the table, and the log-scale midpoint, the implied standard error, and the Wald p-value are derived from the bounds. Each printed value is treated as exact to within half a unit in its last printed place. Under that rounding box, the Table 2 implied p-values span 0.00106 to 0.00138 for the unadjusted NLR row, 0.00115 to 0.00148 for the adjusted NLR row, 0.00158 to 0.00199 for the unadjusted PLR row, 0.00095 to 0.00118 for the adjusted PLR row, 0.00051 to 0.00136 for the unadjusted ALI row, and 0.00330 to 0.00652 for the adjusted ALI row (all derived). Every printed p-value falls within these ranges, and no rounding case moves any Table 2 result across the 0.05 threshold.

For Table 3, the same grid on the two-decimal values gives p-value ranges of 0.0006 to 0.098 for NLR (printed 0.02), 0.0010 to 0.23 for PLR (printed 0.02), and 0.0008 to 0.11 for ALI (printed 0.009) (derived). These ranges are wide and do not refute the printed values. At the printed point estimates, the Wald p-values are 0.0176 (NLR), 0.0478 (PLR), and 0.0212 (ALI) (derived). The ALI row is recorded as a discrepancy and not counted. A printed p of 0.009 at the estimate 0.97 would require a CI of about 0.948 to 0.992 (derived), compared with the printed 0.94 to 0.99. Within the rounding box, p values at or below 0.0095 occur only at corner combinations, for example an estimate of 0.965 with bounds 0.935 and 0.985 (derived p of 0.0073). The value of the PLR text claim "p<0.001" was also compared with the Table 2 adjusted PLR range, 0.00095 to 0.00118 (derived). The text claim is possible within rounding but is not confirmed by it, and it is not counted.

## Falsification Checks & Alternative Explanations

For the Table 1 ECOG discrepancy, the alternatives are a single mistyped cell or a percentage computed with a different denominator. The paper does not give the source of the printed value, so neither can be distinguished from the other here.

A clean result for the Table 2 checks means that the printed estimate, CI, and p-value agree under symmetric Wald-type intervals on the log scale. It does not test model specification, covariate choice, or the proportional-hazards assumption. The Methods state a 0.05 significance cutoff, which is the alpha used in the checks. They do not state whether intervals were computed on the log scale, so the kernel's asymmetric_method_disclosed flag was set to false, which is the stricter setting.

The GRIMMER result assumes integer ages. If ages were recorded as fractional years, the feasibility result would need to be recomputed, so the Table 1 result is conditional. The feasibility of the printed SD does not show that the data came from integer ages. The Table 1 income categories sum to 170, which matches the n = 170 stated in the table note, so the income percentages use the complete-case denominator that the note describes.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to the arithmetic consistency of the printed Table 1 counts and percentages and of the six Table 2 hazard ratios, together with the feasibility of the Table 1 age summary. No individual-level data are publicly available, so the survival models and the Table 3 regressions could not be refitted. The Table 3 bounds in this report are derived for transparency and were not sealed as checks. The seven figures and three supplement files were not analyzed. The verdict makes no statement about the study's conclusions, its causal interpretation, or its clinical relevance. The ECOG rounding discrepancy and the Table 3 ALI p-value observation are recorded as discrepancies that were seen and not counted, and they do not change the verdict.
