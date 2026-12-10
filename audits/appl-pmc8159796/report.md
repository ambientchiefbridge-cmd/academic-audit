# Audit Report: appl-pmc8159796

## Target Work & Canonical Source Anchors

This audit examines Alice R. Carter, Eleanor Sanderson, Gemma Hammerton, Rebecca C. Richmond, George Davey Smith, Jon Heron, Amy E. Taylor, Neil M. Davies, and Laura D. Howe, Mendelian randomisation for mediation analysis: current methods and challenges for implementation, European Journal of Epidemiology 2021;36(5):465-478 (`DOI: 10.1007/s10654-021-00757-1`, `PMCID: PMC8159796`, received `2020-05-13`, accepted `2021-04-22`, turnaround 344 days, published `2021-05-07`, cited 1,304 times in OpenAlex). Priority ranking placed this work at rank 10 (`priority_score = 58.98`, `impact_score = 16.91`, `detection_score = 8.0`, `association_score = 34.07`) because co-authors Neil M. Davies, Rebecca Claire Richmond, and George Davey Smith and the University of Bristol overlap with previously confirmed finding bundle `appl-pmc8546498`.

The main article contains zero main-text statistical tables and directs readers to Online Resource 2 (`10654_2021_757_MOESM2_ESM.docx`) for the full worked UK Biobank (`N = 184,778`) mediation example and to two public GitHub repositories (`https://github.com/eleanorsanderson/MediationMR` and `https://github.com/alicerosecarter/MediationMR`) for simulation and applied Stata code. Two canonical CC-BY-4.0 sources are SHA-256-pinned in `source_snapshot.json`:

- Target JATS XML (`pmc_pmc8159796`, `PMC8159796`): SHA-256 `81e9fa602de4a5da78da0514a2826348c96aa9542f84fe8dbcad5d7757fef430`.
- Official Electronic Supplementary Material 2 OOXML (`moesm2_ooxml`, verbatim `word/document.xml` extracted from `10654_2021_757_MOESM2_ESM.docx`, upstream `.docx` SHA-256 `75bfe802b1cf4cb34c8f7829946105fe161256151511f2b7ef12bfdcf580b215`, published under CC-BY-4.0 alongside `PMC8159796`): bundled at `sources/moesm2_document.xml`, SHA-256 `cab34a6555a4f564c6fb2355849c54b6abac051ab993f2d868c93bd30ec1b16c`.

No handling editor is listed in the JATS XML, so `work_meta.editors` is recorded as empty. All declared funders (UK Medical Research Council, UK Economic and Social Research Council, Wellcome Trust, Norwegian Research Council, and NIHR) are public or charitable bodies consistent with the article's conflict-of-interest statement.

## Audited Claims & Verbatim Quotes

Eight deterministic arithmetic and interval containment contradictions were anchored verbatim in `sources/moesm2_document.xml` across five supplementary tables of the worked UK Biobank mediation example:

- Check 1 (`c1_stable4_edu10_pct_impossibility`, sTable 4 row 6, XPath `//*[local-name()='tbl'][4]/*[local-name()='tr'][6]`): `"10 52 816 (29%) 132 087 (11%)"` within All UK Biobank Educational attainment (`N = 492 393`), where the six education counts (`85,275 + 132,087 + 55,325 + 25,805 + 32,730 + 161,171`) sum exactly to `492,393` yet `132,087` is printed as `11%`.
- Check 2 (`c2_stable5_cvd_or_direct_ci_impossibility`, sTable 5 row 9, BMI mediation, CVD, Odds ratio, Non-IV, XPath `//*[local-name()='tbl'][5]/*[local-name()='tr'][9]`): `"Odds ratio Non-IV 0.85 (0.84, 0.86) -0.13 (0.87, 0.89)"`.
- Check 3 (`c3_stable5_hyp_or_direct_ci_impossibility`, sTable 5 row 15, BMI mediation, Hypertension, Odds ratio, Non-IV, XPath `//*[local-name()='tbl'][5]/*[local-name()='tr'][15]`): `"Odds ratio Non-IV 0.89 (0.88, 0.90) -0.09 (0.91, 0.93)"`.
- Check 4 (`c4_stable6_cvd_or_direct_ci_impossibility`, sTable 6 row 9, LDL-C mediation, CVD, Odds ratio, Non-IV, XPath `//*[local-name()='tbl'][6]/*[local-name()='tr'][9]`): `"Odds ratio Non-IV 0.85 (0.84, 0.86) -0.16 (0.84, 0.86)"`.
- Check 5 (`c5_stable6_hyp_or_direct_ci_impossibility`, sTable 6 row 15, LDL-C mediation, Hypertension, Odds ratio, Non-IV, XPath `//*[local-name()='tbl'][6]/*[local-name()='tr'][15]`): `"Odds ratio Non-IV 0.89 (0.88, 0.90) -0.09 (0.91, 0.93)"`.
- Check 6 (`c6_stable9_hyp_prod_indirect_ci_impossibility`, sTable 9 row 6, Hypertension, Education low vs high, Continuous BMI, Product of coefficients, XPath `//*[local-name()='tbl'][9]/*[local-name()='tr'][6]`): `"0.05 (-0.05,-0.04)"`.
- Check 7 (`c7_stable11_bmi_mvmr_egger_cvd_ci_impossibility`, sTable 11 rows 8-9 column 5, BMI, CVD, Multivariable MR-Egger, XPath `//*[local-name()='tbl'][11]/*[local-name()='tr'][position()=8 or position()=9]/*[local-name()='tc'][5]`): `"-2.84x10 -8 -1.76x10 -7 to -2.32x10 -7"` (`P = 0.784`).
- Check 8 (`c8_stable11_ldl_mvmr_egger_cvd_ci_impossibility`, sTable 11 rows 12-13 column 5, LDL-C, CVD, Multivariable MR-Egger, XPath `//*[local-name()='tbl'][11]/*[local-name()='tr'][position()=12 or position()=13]/*[local-name()='tc'][5]`): `"-2.13x10 -8 -2.08x10 -7 to -2.51x10 -7"` (`P = 0.855`).

## Deterministic Forensic Verification

Running `tools/forensics/stat_consistency.py` (`verify_contingency`) and `tools/forensics/regression_consistency.py` (`verify_regression_parameter`) against SHA-256-verified `sources/moesm2_document.xml` confirms eight deterministic impossibilities under two taxonomy codes:

- Check 1 (`c1_stable4_edu10_pct_impossibility`): `verify_contingency` confirms column sum `492,393` exact, five percentages clean (`17%`, `11%`, `5%`, `7%`, `33%`), and anomaly `percentage_mismatch` on row 2 (`count = 132,087`, `denominator = 492,393`, `reported_pct = 11.0`, `exact_pct = 26.83`, `verdict_code = CONTINGENCY_MARGIN_IMPOSSIBILITY`).
- Checks 2 through 5 (`c2` to `c5`): `verify_regression_parameter` confirms `point_estimate_outside_ci` (`verdict_code = REGRESSION_CI_STAT_IMPOSSIBILITY`) for `-0.13` vs `[0.87, 0.89]`, `-0.09` vs `[0.91, 0.93]`, `-0.16` vs `[0.84, 0.86]`, and `-0.09` vs `[0.91, 0.93]`.
- Check 6 (`c6_stable9_hyp_prod_indirect_ci_impossibility`): `verify_regression_parameter` confirms `point_estimate_outside_ci` (`beta = 0.05 > ci_high = -0.04`, `verdict_code = REGRESSION_CI_STAT_IMPOSSIBILITY`).
- Checks 7 and 8 (`c7` and `c8`): `verify_regression_parameter` confirms `point_estimate_outside_ci` (`verdict_code = REGRESSION_CI_STAT_IMPOSSIBILITY`) for `-2.84e-8` vs `[-2.32e-7, -1.76e-7]` and `-2.13e-8` vs `[-2.51e-7, -2.08e-7]`.

All eight XPath quote anchors verify verbatim against `sources/moesm2_document.xml`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Inspecting the authors' deposited Stata scripts in `https://github.com/alicerosecarter/MediationMR` identifies the exact code mechanism responsible for Checks 2 through 5. In both `Total effects and BMI mediation.do` (lines 242-255) and `LDL mediation.do` (lines 244-257), the script runs `logistic` and extracts exponentiated odds ratios and OR 95% confidence bounds from `r(table)` into `local direct = results[1,1]`, `local ll_2sls1 = results[5,1]`, and `local ul_2sls1 = results[6,1]`, then leaves `direct` unused and exports the un-exponentiated log-odds-ratio `_b[eduyears_scaled]` alongside the exponentiated CI bounds:

```stata
local direct = results[1,1]
local ll_2sls1 = results[5,1]
local ul_2sls1 = results[6,1]
putexcel H`x'=_b[eduyears_scaled] I`x'=`ll_2sls1' J`x'= `ul_2sls1'
```

Exponentiating the printed log-odds-ratios places every direct effect inside its reported OR 95% CI: `exp(-0.13) = 0.878` (rounds to `0.88` inside `[0.87, 0.89]`), `exp(-0.09) = 0.914` (rounds to `0.91` inside `[0.91, 0.93]`), and `exp(-0.16) = 0.852` (rounds to `0.85` inside `[0.84, 0.86]`). For Check 5, all six cells of sTable 6 row 15 (`0.89`, `-0.09`, `-0.02`, `-2.56`, `-0.13`, `-15.09`) also duplicate sTable 5 row 15 (BMI mediation) verbatim, contradicting sTable 6 row 13 where the LDL-C log-OR direct effect is `-0.11` (`exp(-0.11) = 0.90`) and the proportion mediated is `-1.67%`.

The remaining checks trace to three transcription defects. In sTable 4 (Check 1), `132,087 / 492,393 = 26.83%` rounds to `27%`; duplicating `11%` from the adjacent 13-year row (`55,325 / 492,393 = 11.24%`) drops the column percentage sum to `84%`. In sTable 9 (Check 6), total effect `-0.19` and proportion mediated `24.62%` require an indirect effect of `-0.0468` (rounding to `-0.05`), showing a dropped leading minus sign. In sTable 11 (Checks 7 and 8), converting `P = 0.784` (`|z| = 0.274`) and `P = 0.855` (`|z| = 0.183`) with constants `-2.84e-8` and `-2.13e-8` gives standard errors `1.036e-7` and `1.166e-7`, yielding expected 95% CIs `[-2.31e-7, +1.75e-7]` and `[-2.50e-7, +2.07e-7]`.

Additional non-kernel narrative-to-table mismatches appear in Online Resource 2: the Results prose reports bidirectional BMI-LDL-C effects of `+0.51` and `+1.91` SD whereas sTable 7 prints `-0.07 (-0.10, -0.04)` and `0.26 (-0.38, 0.90)`, and sTable 8 swaps the Non-IV Log-OR and MR Risk-Difference rows for CVD and Hypertension relative to sTable 5.

## Falsification Checks & Alternative Explanations

Rounding, alternative denominators, and table footnotes were tested for every check. In sTable 4, the Eligible Sample column (`N = 184,778`) reproduces cleanly across all six education rows (`15%`, `29%`, `12%`, `5%`, `6%`, `33%`), and in All UK Biobank the non-missing denominator `492,393` equals the exact sum of the six counts while reproducing all five other rows; using the full cohort ceiling `502,527` gives `26.28%`, still over 15 percentage points from `11%`. No footnote in sTable 5, sTable 6, sTable 9, or sTable 11 explains negative odds ratios, a point estimate outside its 95% CI, or inverted negative MR-Egger CIs when `P > 0.78`. In the authors' multiple-mediator R simulation (`eleanorsanderson/MediationMR`, `multiple_mediators.R`), the related-mediator parameters yield an exact analytical two-step over-estimation of `0.03 / 0.45 = 6.67%` (reported as `6%` in the main text), which is consistent within rounding and not flagged. Precheck screening found zero spinbot tortured phrases and no undisclosed industry funders.

## Limitations & Scope of Verdict

This audit establishes one deterministic contingency percentage impossibility (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) and seven deterministic point-estimate CI containment impossibilities (`REGRESSION_CI_STAT_IMPOSSIBILITY`) in Online Resource 2 of `PMC8159796`. Because individual-level UK Biobank participant records require restricted access (`application 10953`), we did not re-estimate regressions on raw UK Biobank data; instead, every verified finding rests on internal algebraic contradictions in the published CC-BY-4.0 supplementary tables corroborated by the authors' public Stata code. These defects affect the published worked-example tables in Online Resource 2 rather than the theoretical validity of multivariable or two-step Mendelian randomisation mediation estimators.

## License & AI-Assistance Disclosure

Audit narrative, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification code in `tools/` is licensed under `Apache-2.0`. Bundled supplementary source `sources/moesm2_document.xml` is reproduced verbatim from Electronic Supplementary Material 2 of Carter et al. (2021) under its original `CC-BY-4.0` license. This audit bundle was prepared with AI assistance (`antigravity-hourly`) and verified deterministically against SHA-256-pinned NCBI PMC XML and Springer Nature CC-BY-4.0 supplementary records.
