# Audit Report: Association of blood biomarkers and autoimmunity with immune related adverse events in patients with cancer treated with immune checkpoint inhibitors.

- Work ID: `nutr-pmc8079370`
- Track: `nutrition-epi`
- DOI: `10.1038/s41598-021-88307-3`
- PMCID: `PMC8079370`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record, anchored as `pmc_pmc8079370` with SHA-256 `f2151e635664cd8bf75f8edf1cefebee8473fe31ea06cb497b233eae584f8c72`. The study is a single-centre retrospective cohort of 470 patients who started an immune checkpoint inhibitor between January and October 2018 at the University of Washington and Seattle Cancer Care Alliance. The Methods state that multivariable logistic regression was used for the irAE models, that odds ratios were reported with 95% confidence intervals, and that a multivariable Cox model was used for overall survival. The article has four tables and one figure. The editorial metadata record a received date of 2020-12-27, an accepted date of 2021-03-29, and a published date of 2021-04-27, a turnaround of 92 days (derived from those dates). No supplement files were found in the source package. The precheck reports 41 reference DOIs extracted, but the citation-integrity lookup returned HTTP 429 (too many requests), so no reference was checked for retraction status in this audit.

Counts printed in the text and tables were checked for internal agreement. The 156 patients with at least one irAE, the 212 recorded irAEs, and the 42 patients with more than one irAE are printed in the Results. Table 1 sex counts sum to 470 (275 male plus 195 female). Table 2 category counts for non-rheumatologic irAEs sum to the printed 181, and the seven skin subcategories sum to the printed 13, so the arithmetic for those rows agrees with the printed totals.

## Audited Claims & Verbatim Quotes

Five printed ratio estimates were selected for recomputation. Each is an adjusted odds ratio or hazard ratio with a printed 95% confidence interval and a printed p-value. They are: the continuous baseline lymphocyte count association with irAEs (OR 1.47, 95% CI 1.08 to 2.01, p = 0.02); the lymphocyte count above 2.6 association with irAEs (OR 4.30, 95% CI 1.70 to 10.89, p = 0.002); the platelet count above 145 association with irAEs (OR 2.23, 95% CI 1.06 to 4.57, p = 0.03); the neutrophil-to-lymphocyte ratio at or below 5.3 association with overall survival (HR 0.68, 95% CI 0.48 to 0.94, p = 0.02); and the continuous monocyte-to-lymphocyte ratio association with irAEs (OR 0.36, 95% CI 0.18 to 0.74, p = 0.01). The verbatim source locators for each are stored in `proof.json`, and each locator was produced by `desk.py quote` against the cached JATS XML. Four of the five estimates appear in the Results text and in Tables 3 or 4; the neutrophil-to-lymphocyte hazard ratio appears in the Results text only.

## Deterministic Forensic Verification

Each estimate was run through the `table_ratio_and_subgroup` check in `log_ratio_ci_midpoint` mode with two-decimal precision, the printed p-value, and the 95% level. The kernel result for every check is REPRODUCED_CLEAN, meaning no containment, midpoint, or interval-to-p-value contradiction was found within the kernel tolerance.

1. Lymphocyte count, continuous (OR 1.47): the geometric midpoint of the printed interval is 1.4734. The log-scale difference from the printed estimate is -0.00229, and across the rounding corners the range is -0.00924 to +0.00468, which contains zero. The interval-implied p-value is 0.0150 at the point estimate, with a corner range of 0.0131 to 0.0172. The printed 0.02 sits at the rounding boundary of that range.
2. Lymphocyte count above 2.6 (OR 4.30): the midpoint is 4.3027, the log difference is -0.00062, and the corner range is -0.00348 to +0.00224. The implied p-value is 0.0021 (corner range 0.0020 to 0.0021), which agrees with the printed 0.002.
3. Platelet count above 145 (OR 2.23): the midpoint is 2.2010. The printed point estimate is therefore 0.0131 log units above the midpoint, and the rounding-corner range of that difference (+0.00797 to +0.01826) does not contain zero. The kernel tolerance for this mode is 3 percent of the ratio, and the gap here is about 1.3 percent, so the kernel records no anomaly. The implied p-value is 0.0314 (corner range 0.0303 to 0.0326), which agrees with the printed 0.03.
4. Neutrophil-to-lymphocyte ratio at or below 5.3 with overall survival (HR 0.68): the midpoint is 0.6717, the log difference is +0.01226, and the corner range is -0.00295 to +0.02749, which contains zero. The implied p-value is 0.0245 (corner range 0.0189 to 0.0311), compatible with the printed 0.02.
5. Monocyte-to-lymphocyte ratio, continuous (OR 0.36): the midpoint is 0.3650, the log difference is -0.01370, and the corner range is -0.04475 to +0.01757, which contains zero. The implied p-value at the point estimate is 0.0046, with a corner range of 0.0033 to 0.0064. The printed 0.01 is compatible with the implied value only at the upper corners of that range.

All values above are derived from the printed numbers by the kernel and by a separate script that computed the 27 rounding corners of each estimate. No value was read from a figure. The same five estimates are not independently reanalysed from patient-level data, which are not available.

Arithmetic items in the tables that were not counted as checks: the Table 2 rheumatologic total of 31 is not matched by the listed rheumatologic subcategories, which sum to 20 (inflammatory arthritis 11, gout 3, arthralgias 3, mixed connective tissue disease 1, spondylitis 1, leukocytoclastic vasculitis 1). The Results state that 390 of 470 patients had complete counts for NLR, MLR and PLR, while Table 1 lists 391 patients with ALC and AMC available. The check for the continuous ANC estimate (OR 1.02, 95% CI 0.95 to 1.08, p = 0.59) gives an interval-implied p-value of 0.545 at the printed point estimate, with a rounding-corner range of 0.41 to 0.67 that includes the printed 0.59. This estimate was not counted as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism being tested is the internal consistency of a reported ratio with its interval. A ratio estimated on the log scale should sit at the log-scale midpoint of its confidence interval, and the Wald p-value follows from the same log standard error. The sensitivity analysis varies each printed value by plus or minus 0.005 (the half-unit of the second decimal place), recomputes the midpoint difference and the implied p-value for all 27 combinations, and reports the range. A check passes when the range is compatible with the printed value. Under this procedure, four of the five estimates are compatible with the printed point estimate and p-value, and the platelet estimate sits outside the rounding corners by a small margin that the kernel does not treat as a contradiction. The counterfactual question for the platelet estimate is what printed point value would sit exactly at the midpoint, which is 2.20, and the paper prints 2.23. For the monocyte-to-lymphocyte estimate, the printed p-value of 0.01 would require the upper rounding corner of the interval bounds.

## Falsification Checks & Alternative Explanations

The methods quote required by the check is the statement that logistic regression was used for the irAE models, with adjustment for age, sex, smoking history, cancer type, ECOG performance status, concomitant systemic therapy, personal or family history of autoimmune disease, personal history of chronic infection, and pre-ICI steroid use. The overall survival estimates use multivariable Cox regression. These statements are consistent with the adjustment footnotes on Tables 3 and 4.

Alternative explanations for a rounded-value mismatch include reporting of the point estimate from one model and the interval from another, rounding of an interval to two decimals after a log-scale calculation, and an asymmetric interval produced by a profile-likelihood or exact method. The Methods do not state which interval method was used, so the asymmetric-method path of the kernel was not enabled. The platelet estimate is the one place where a method difference would be the most natural explanation, and the paper does not disclose it.

A separate, non-arithmetic alternative explanation applies to the cut-off estimates in Table 4. The cut-offs were derived with recursive partitioning on the same cohort and then tested in models fitted to that cohort. Data-driven cut-point selection tends to inflate the estimated association at the selected point. The paper does not present a validation sample or an adjustment for the selection step, so the cut-off ratios in Table 4 are best read as hypothesis-generating. This audit does not quantify that optimism because no resampled or held-out data are printed.

No retraction flag was found for the target article. The reference-level citation check could not be completed because the lookup service returned HTTP 429, so the falsification set for references is empty for this audit and is not evidence of a clean reference list.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It means that five printed ratio estimates were checked for interval-midpoint symmetry and interval-to-p-value agreement, and the kernel found no contradiction within its tolerance. It does not evaluate the causal interpretation, the choice of adjustment set, the cut-off method, the survival analysis beyond the printed values, or the clinical claims in the Discussion.

The audit used the printed values in the JATS XML and the printed table cells. Patient-level data, the figure images (including the Kaplan-Meier panels), and any supplement were not available or were not read, so no number was taken from a figure. The rounding bounds are derived from two-decimal printing and are stated as ranges. The reference list was not checked for retraction status because the lookup returned an error. The methods do not disclose the interval method, which limits the kernel's ability to test asymmetric intervals; the platelet estimate is noted above for that reason. The arithmetic discrepancies listed under the deterministic section are described and were not counted toward the verdict.
