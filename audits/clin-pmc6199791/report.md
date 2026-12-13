# Audit Report: Effect of 24-month physical activity on cognitive frailty and the role of inflammation: the LIFE randomized clinical trial.

- Work ID: `clin-pmc6199791`
- Track: `clinical-trials`
- DOI: `10.1186/s12916-018-1174-8`
- PMCID: `PMC6199791`
- Journal: BMC medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6199791` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6199791&retmode=xml` (SHA-256: `d96efab2a1fcef8c9ba57bd749344e9baa6bc50e0889a5467c867e340f8b91c3`)
- `ctgov_nct01072500` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01072500` (SHA-256: `c39a90c7ac9014bfc6bd474319979c1435ccd1d4163fb3b18aa2abfbc63233fc`)

The target is a secondary analysis, published in BMC Medicine (DOI 10.1186/s12916-018-1174-8), of the LIFE randomized trial (NCT01072500). The trial randomized 1635 sedentary adults aged 70 to 89 at eight US field centers to a structured physical activity program or to health education, with a 24-month follow-up. The registry record lists 1635 as the actual enrollment. The paper's analysis populations are stated in the text: 1298 participants with baseline data on both cognitive frailty and IL-6, and "the main analyses focused on the subset of 1164 participants (71.2%)" who also had follow-up data on cognitive frailty.

The two anchors above were recorded at retrieval on 2026-12-13 (04:24 UTC). The editorial dates printed in the XML are received 2018-03-22, accepted 2018-09-12, and published 2018-10-24; these were not recomputed. The XML contains two tables and three figures, and the precheck found two supplementary files (a constrained-model table, Table S1, and an investigator list). Table S1 was not available to this audit and was not checked. The flow diagram (Fig. 1) and the other figures were not read, and no value in this report was taken from a figure image.

Table 1 reports baseline characteristics by intervention group and by baseline IL-6 subgroup, with the IL-6 cutoff of 3.31 pg/mL. Table 2 reports ordinal logistic regression odds ratios (OR), 95% confidence intervals, and P values for three models in a primary and a secondary analysis.

## Audited Claims & Verbatim Quotes

The audit covers the physical-activity rows of Table 2 for the primary analysis and the secondary analysis, the registry comparison for the outcome and analysis population, and the baseline-table counts and percentages. Quotes below were extracted with `desk.py quote` and anchored in the JATS XML.

- Primary analysis, text: "the odds of worsening cognitive frailty was 21% (OR, 0.79; 95% CI, 0.64-0.98) lower in the physical activity group." The 21 percent is derived as 1 minus 0.79.
- Table 2, Model 1 and Model 2, primary analysis: "0.79 (0.64-0.98) 0.032" and "0.79 (0.64-0.98) 0.030" (chk-1 and chk-2).
- Table 2, Model 3, primary analysis: "0.80 (0.65-0.97) 0.026" (chk-3).
- Table 2, Model 1 and Model 3, secondary analysis: "0.77 (0.62-0.95) 0.015" and "0.77 (0.63-0.95) 0.012" (chk-4 and chk-5).
- Analysis population: "the main analyses focused on the subset of 1164 participants (71.2%)" (chk-6).
- Outcome status: "The main outcome was cognitive frailty at 24 months" (Abstract), and "cognitive frailty was neither an entry criterion nor a randomization stratum since this was a secondary analysis that was not pre-specified in the original protocol" (Discussion, limitations).

The Table 2 footnotes state the adjustment sets used for the rows checked. Model 1 is "adjusted for intervention, field center, sex, and baseline levels for cognitive frailty," and Model 3 adds inverse-probability weighting for remaining in the study.

Values in this report are of three kinds. Printed values are the OR, CI, P values, and counts as they appear in the XML. Derived values are arithmetic on printed values, such as 1164 divided by 1635 (71.2 percent) or the 21 percent reduction. Computed values come from the verifier and from the scipy normal distribution: the log-scale midpoint of each printed CI, the Wald P value implied by the CI, and the range of P values compatible with the rounding of each printed OR and CI bound (each moved by plus or minus 0.005).

## Deterministic Forensic Verification

The five ratio checks use the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode with `decimals = 2`, `ci_level = 0.95`, and the printed P value with `p_decimals = 3`. The registry check uses `registry_diff` against the cached ClinicalTrials.gov record.

| Check | Printed OR (95% CI) | Printed P | Log-midpoint of CI | Wald P at printed OR | P range under rounding | Verdict |
|---|---|---|---|---|---|---|
| chk-1 Model 1, primary | 0.79 (0.64 to 0.98) | 0.032 | 0.7920 | 0.0301 | 0.0216 to 0.0405 | REPRODUCED_CLEAN |
| chk-2 Model 2, primary | 0.79 (0.64 to 0.98) | 0.030 | 0.7920 | 0.0301 | 0.0216 to 0.0405 | REPRODUCED_CLEAN |
| chk-3 Model 3, primary | 0.80 (0.65 to 0.97) | 0.026 | 0.7940 | 0.0289 | 0.0203 to 0.0396 | REPRODUCED_CLEAN |
| chk-4 Model 1, secondary | 0.77 (0.62 to 0.95) | 0.015 | 0.7675 | 0.0164 | 0.0111 to 0.0232 | REPRODUCED_CLEAN |
| chk-5 Model 3, secondary | 0.77 (0.63 to 0.95) | 0.012 | 0.7736 | 0.0126 | 0.0083 to 0.0184 | REPRODUCED_CLEAN |

In each row the printed P value lies inside the rounding range implied by the printed OR and CI, and the log-scale midpoint of the CI is within rounding of the printed OR. No row produces a CI/P decision contradiction, because every CI excludes 1.0 and every printed P value is below 0.05 in the rows checked.

The registry check (chk-6) compares the paper's stated outcome, timeframe, and analyzed count with the registry. The registry record lists a primary outcome of major mobility disability (a 400-meter walk test), a timeframe of a median of 2.7 years, and an actual enrollment of 1635. The paper's primary analysis is cognitive frailty at 24 months, with 1164 analyzed participants. The verifier records three divergences: an outcome switch (token overlap below the 0.25 threshold), a timeframe divergence, and an analyzed-to-registered ratio of 0.712 (outside the 25 percent tolerance). The verifier returns REPRODUCED_CLEAN because the paper discloses the outcome status in its limitations and discloses the analysis subset in its Results. The retrospective-registration gap is 18 days (study start 2010-02, first submission 2010-02-19), below the 90-day threshold.

Two checks were run on Table 1 counts. The group totals sum as printed: 321 plus 323 gives 644, 331 plus 323 gives 654, and 644 plus 654 gives the 1298 stated in the text. The education percentages are consistent with the listed counts when each percentage uses the sum of its three categories as the denominator (for example, 125 of 322 is 38.8 percent). The 18 education cells agree with their printed percentages at one decimal place on that basis. The table does not state the missing-education counts, which are 1 in each of the PA-lower, HE-higher, and HE-lower subgroups. This observation was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sensitivity question for Table 2 is whether the printed P values could be produced by the printed ORs and CIs under the rounding of those values. The rounding box was tested by moving the OR and both CI bounds by plus or minus 0.005 and recomputing the Wald P value on each combination of bounds. For the primary Model 1 and Model 2 rows, the feasible P range is 0.0216 to 0.0405, which contains both printed values (0.032 and 0.030). For the primary Model 3 row the range is 0.0203 to 0.0396, which contains 0.026. For the secondary rows the ranges are 0.0111 to 0.0232 (Model 1, containing 0.015) and 0.0083 to 0.0184 (Model 3, containing 0.012). Under the rounding box, none of the printed P values is ruled out.

Models 1 and 2 print the same OR and CI (0.79, 0.64 to 0.98) with different P values (0.032 and 0.030). Both are compatible with the rounding box, so the printed values cannot be told apart from the printed numbers alone. This difference is not counted.

The primary analysis also reports the analysis population. Using the registry enrollment of 1635 as the denominator, the 1164 analyzed participants are 71.2 percent of the randomized cohort, and the 1298 participants with IL-6 and baseline data are 79.4 percent. The text states the 1164 population but does not explain in the text the reason for the difference between 1635 and 1298. The flow diagram, which might do so, was not read.

The constrained (GEE) sensitivity model quoted in the Results text as "OR, 0.80; 95% CI, 0.65-0.98" comes from Table S1, which was not available to this audit. That statement was therefore not checked, and the adjustment for weighting and the IL-6 interaction P values were not recomputed.

## Falsification Checks & Alternative Explanations

Each ratio check has its Model 1 or Model 3 footnote as the methods quote. The registry check carries the methods quote for the outcome and the disclosure quote on the secondary-analysis status in a separate field, `amendment_disclosure_quote`.

The first alternative explanation for the registry divergence is that the cognitive-frailty analysis was added after the registry record and is not a change to the registered primary outcome. The paper's limitations say that it was a secondary analysis not pre-specified in the original protocol. The registry record lists the mobility-disability outcome as the only primary outcome, consistent with that statement. This explanation is supported by the paper's own text and was used to mark the registry divergences as disclosed.

The second alternative explanation is that the analysis subset of 1164 reflects a different analysis population from the one the registry describes. The enrollment figure in the registry is 1635, the number randomized, while the analysis population is a subset that requires baseline cognitive-frailty data, IL-6, and follow-up data. The paper describes the subsets in its Results text, so the difference is disclosed in part. The exact causes of the remaining reduction are described in the flow diagram, which was not read.

The third alternative explanation is that the printed P values were calculated by a method other than the Wald approximation used here, for example a likelihood-ratio test. The rounding box tested above accepts all printed values under the Wald approximation, so no contrary evidence was found. The proportional-odds model's own P values were not reproduced from patient-level data, so this alternative cannot be excluded.

No participant-level data or analysis code were available to this audit. The precheck found no linked code repository. Its reference-retraction lookup returned an HTTP 400 error and checked zero references, so no retraction check was performed on this paper.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It means that the five printed Table 2 rows are internally consistent within rounding, and that the registry divergences are disclosed in the paper. It does not mean that the trial result is valid, that the interaction with IL-6 is supported, or that the secondary analysis was pre-specified. The audit did not reproduce the ordinal logistic model, the interaction P values (0.919 and 0.936 in the text), the subgroup estimates, or the IL-6 cutoff sensitivity analysis, because none of those values can be recomputed from the printed text.

The audit read the JATS XML text and the printed tables only. The supplementary Table S1 and the flow diagram were not read. The rounding ranges assume the printed values are rounded as printed, and they would narrow if the authors supplied unrounded estimates. The audit made no judgment on the study design or the causal interpretation of the results.

The registry comparison used the cached ClinicalTrials.gov record retrieved on 2026-12-13. The record was last updated on 2018-05-07, and no historical registry snapshot was used, so changes to the record between 2018 and retrieval would not have been seen by the post-completion check.
