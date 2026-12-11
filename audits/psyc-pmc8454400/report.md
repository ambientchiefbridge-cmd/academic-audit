# Audit Report: Does greenery experienced indoors and outdoors provide an escape and support mental health during the COVID-19 quarantine?

- Work ID: `psyc-pmc8454400`
- Track: `psych-behavior`
- DOI: `10.1016/j.envres.2020.110420`
- PMCID: `PMC8454400`
- Journal: Environmental Research

## Target Work & Canonical Source Anchors

- `pmc_pmc8454400` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8454400&retmode=xml` (SHA-256: `1801e81b9c229bd9653f5f476eed41004f7e8783c6273388bf72d5a3da9fc120`)

This cross-sectional online survey by Dzhambov et al. (2020), published in *Environmental Research* (received 28 July 2020, accepted 28 October 2020, published 4 November 2020), examined associations between indoor and outdoor greenery, restorative perceptions, social support, and depressive and anxiety symptoms during COVID-19 confinement among university students in Plovdiv, Bulgaria. Out of 328 survey respondents recruited between 17 May and 10 June 2020, 5 incomplete responses were excluded, leaving an analysis sample of `N = 323` students aged 18 to 35 years (mean age 21.99, SD 3.10; 31.0% male). Outcomes were Patient Health Questionnaire-9 (PHQ-9) depressive symptoms and Generalized Anxiety Disorder-7 (GAD-7) anxiety symptoms, modeled continuously after square-root transformation via generalized linear regression and structural equation modeling (SEM) in SPSS and Amos v. 23, and dichotomized at `>= 10` via logistic regression. All forensic checks in this audit anchor directly to the canonical PMC JATS XML (`pmc_pmc8454400`).

## Audited Claims & Verbatim Quotes

Primary regression finding in Table 2 (`.//table-wrap[@id='tbl2']`):
> "(GAD-7 ≥ 10) B (95% CI) p-value B (95% CI) p-value OR (95% CI) p-value OR (95% CI) p-value Houseplants -0.02 (-0.04, -0.01) <0.001 -0.04 (-0.03, 0.00) 0.054 0.97 (0.94, 0.99) 0.037 1.00 (0.96, 1.03)"

Table 2 comparator row and footnote (`.//table-wrap[@id='tbl2']`):
> "Green view -0.06 (-0.11, -0.02) 0.002 -0.05 (-0.10, -0.003) 0.038 0.88 (0.80, 0.98) 0.014 0.83 (0.74, 0.92) 0.001 Garden -0.27 (-0.61, 0.08) 0.132 -0.47 (-0.89, -0.06) 0.025 0.44 (0.17,1.13) 0.088 0.51"
> "0.89) <0.001 Note: GAD-7 = General Anxiety Disorder-7; PHQ-9 = Patient Health Questionnaire-9. Separate models are fitted for each of the greenery metrics/mediators. Models are adjusted for age, gender, ethnicity,"

Statistical methods and sample size anchors (`.//sec[@id='sec2']`, `.//sec[@id='sec3']`, `.//table-wrap[@id='tbl1']`):
> "Associations between greenery and mental health were tested using generalized linear regression and logistic regression for the continuous and dichotomized PHQ-9 and GAD-7 scores, respectively."
> "five because they did not finish the questionnaire. This left us with an analysis sample of 323 unique respondents."
> "Mental health Depressive symptoms 9.01 (5.78) 8.00 (8.00) 0.00-25.00 Anxiety symptoms 5.00 (5.21) 5.00 (8.00) 0.00-21.00"

## Deterministic Forensic Verification

Six deterministic forensic kernel checks were executed against `pmc_pmc8454400`:

1. `chk_table2_houseplants_anxiety_ci` (`regression_consistency` -> `REGRESSION_CI_STAT_IMPOSSIBILITY`): For Table 2's generalized linear regression of square-root-transformed GAD-7 anxiety symptoms on `Houseplants` (`beta = -0.04`, `ci_low = -0.03`, `ci_high = 0.0`, `df_resid = 314`, `reported_p = 0.054`), the kernel detects `point_estimate_outside_ci` because the reported slope `-0.04` lies strictly below the lower 95% confidence bound `-0.03` (`-0.04 < -0.03`).
2. `chk_table2_greenview_anxiety_ci` (`regression_consistency` -> `REPRODUCED_CLEAN`): For `Green view` predicting anxiety symptoms (`beta = -0.05`, `ci_low = -0.10`, `ci_high = -0.003`, `df_resid = 314`, `reported_p = 0.038`), the slope sits within the interval (midpoint `-0.0515`, implied `SE = 0.0247`).
3. `chk_table2_greenview_anxiety_or` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint` -> `REPRODUCED_CLEAN`): For `Green view` predicting dichotomized anxiety (`OR = 0.83`, 95% CI `0.74` to `0.92`, `p = 0.001`), the log-scale CI geometric midpoint is `0.825` (`asymmetry_z = 0.1065`) and the implied Wald p-value is `0.0008`.
4. `chk_table1_grim_depression` (`grim` -> `REPRODUCED_CLEAN`): Table 1 mean depressive symptom score (`9.01` at `N = 323`, 0 to 27 integer scale) reproduces with integer sum `2910` (`2910 / 323 = 9.0093`).
5. `chk_table1_cloned_tuples` (`synthetic_data_forensics`, `cloned_summary_tuples` -> `REPRODUCED_CLEAN`): All 16 `Mean (SD)` pairs in Table 1 (`N = 323`) are distinct (`excess_duplicates = 0`, `p_collision_upper = 1.0`).
6. `chk_llm_prompt_residue` (`llm_and_reference_forensics`, `llm_prompt_residue` -> `REPRODUCED_CLEAN`): Zero conversational LLM prompt or refusal patterns appear in the full text (`total_pattern_hits = 0`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under standard parametric generalized linear regression (`B +/- t_crit * SE`, where `t_crit = 1.9675` at `df_resid = 314`, or `1.960` under normal Wald approximation), the reported 95% CI `(-0.03, 0.00)` has midpoint `-0.015` and half-width `0.015`, corresponding to `SE = 0.015 / 1.96 = 0.00765`. At `SE = 0.00765`, a true unrounded slope near `-0.0148` yields `t = -1.935`, `p = 0.0539` (rounding to `0.054`), and a 95% CI of `(-0.0299, 0.0003)` (rounding to `(-0.03, 0.00)`). This counterfactual value (`B ~ -0.015`) also aligns closely with the Table 3 SEM total effect of `Houseplants` on anxiety symptoms (`beta = -0.01`, 95% CI `-0.03` to `0.001`, `p = 0.071`).

Conversely, if the true slope were `B = -0.04` (any unrounded value in `[-0.045, -0.035)`), then using `SE = 0.00765` gives `t = -5.23` and `p = 3.1e-7` rather than `0.054`. Holding the upper CI bound fixed at `0.00` around `B = -0.04` would instead require `SE = 0.0204` and a symmetric lower bound of `-0.08`. Even at the extreme rounding boundary (`B = -0.0351`, `ci_low = -0.0349`), the point estimate remains below the lower confidence bound and cannot produce a valid interval around `B`.

## Falsification Checks & Alternative Explanations

Adversarial falsification for `REGRESSION_CI_STAT_IMPOSSIBILITY` checked Table 2 footnotes and Section 2.6 (`Analysis`). Table 2 reports unstandardized linear regression slopes `B` and odds ratios `OR` from generalized linear and logistic regression models fitted in SPSS without bootstrap or asymmetric interval procedures (10,000-sample bootstrapping is described only for SEM in Table 3). Moreover, all other 17 linear regression rows in Table 2 contain their point estimates within 2-decimal rounding of the CI midpoint, and even asymmetric CIs must enclose the point estimate. Rounding boundaries cannot place `B <= ci_low` under any consistent rounding convention.

Separately, the automated precheck raised one `terminal_digit_anomaly` lead (`62` tokens, `35` trailing zeros, `chi2 = 156.06`, `p < 0.0001`). Disaggregating Table 1's `Mean (SD)` column from its `Median (IQR)` column falsifies this lead as a benign formatting artifact: all 31 qualifying `Median (IQR)` tokens represent integer-valued scale scores formatted with `.00` (`[31, 0, 0, 0, 0, 0, 0, 0, 0, 0]`), whereas the 31 qualifying `Mean (SD)` tokens show only 4 trailing zeros (`chi2 = 15.13`, `p = 0.0875`), below both the anomaly threshold and the 40-token minimum sample size.

## Limitations & Scope of Verdict

This audit inspected the canonical JATS XML full text, all three main tables, and reported statistical summaries without access to participant-level survey microdata or the external Word supplement (`mmc1.docx`). In addition, a secondary numerical discrepancy was noted in Section 3.3 for the initial poorly fitting SEM (`M0`, reported `chi2(99) = 353.60`, `RMSEA = 0.07`, 90% CI `0.06, 0.08`, whereas `sqrt((353.60 - 99) / (99 * 322)) = 0.0894`), while the final Main model (`M1`, `chi2(135) = 204.93`) matches `RMSEA = 0.0401` (`90% CI: 0.0285, 0.0509`). No raw dataset re-execution was possible, and the verified Table 2 discrepancy establishes an arithmetic impossibility in the published parameter tuple without characterizing how the transcription or typesetting error arose.
