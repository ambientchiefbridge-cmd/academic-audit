# Audit Report: The Home Literacy Environment as a Predictor of the Early Literacy Development of Children at Family-Risk of Dyslexia

- Work ID: `educ-pmc5308453`
- Track: `education-policy`
- DOI: `10.1080/10888438.2016.1213266`
- PMCID: `PMC5308453`
- Journal: Scientific studies of reading : the official journal of the Society for the Scientific Study of Reading

## Target Work & Canonical Source Anchors

- `pmc_pmc5308453` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5308453&retmode=xml` (SHA-256: `39597511b37c7e8704be9aefb40775aa761e5c48f6abba0bace5cdc64381e5b0`)

Hamilton, Hayiou-Thomas, Hulme, and Snowling (2016) examined longitudinal associations between family socioeconomic status (SES), the home literacy environment (HLE) at age 4 (T2), precursor language and emergent literacy skills at age 5 (T3), and word-level literacy and reading comprehension at age 6 (T4) in the Wellcome Language and Reading Project (`N = 188`; `n = 72` control, `n = 116` family-risk of dyslexia). Two children in the family-risk group left between T2 and T3 (1.1% attrition), and missing item values (at most 5% per variable) were imputed via expectation-maximization in SPSS v20 to construct group-standardized composite scores for a two-group structural equation path model estimated in Mplus. All audited passages, tables, and test statistics trace directly to the canonical JATS XML record `pmc_pmc5308453` published in September 2016 (`pub_year = 2016`).

## Audited Claims & Verbatim Quotes

Three quantitative claims exhibited deterministic inconsistencies, alongside seven verified clean controls:

1. **Table 5 indirect-effect confidence interval (`REGRESSION_CI_STAT_IMPOSSIBILITY`)**:
   > "Storybook exposure → phoneme awareness → word-level literacy → reading comprehension .02 (.02) [.03, .07] .359 .04 (.02) [.02, .08] .013" (`.//table-wrap[@id='T0005']`)
2. **Results ANCOVA on caregiver reading status (`MINOR_NHST_DRIFT`)**:
   > "status on children’s storybook exposure was attenuated but still statistically significant, F (3, 184) = 3.61, p < .001, ω 2 = .02." (`.//sec[@id='S0003']`)
3. **Table 4 control-group correlation (`MINOR_NHST_DRIFT`)**:
   > "Table 4. Zero-order correlations between composite SES, HLE, and child skill variables. 1. 2. 3. 4. 5. 6. 7. 8. 1. SES .38*** -.17 .31*** -.14 .05" (`.//table-wrap[@id='T0004']`)
4. **Clean control anchors verified in the same canonical record**:
   - Caregiver-status ANOVA (`.//sec[@id='S0003']`): `F (2, 185) = 17.84, p < .001, ω 2 = .15`.
   - Child-language-status ANOVA (`.//sec[@id='S0003']`): `F (2, 185) = 12.68, p < .001, ω 2 = .11`.
   - Two-group path model fit (`.//sec[@id='S0003']`): `χ 2 (38) = 48.24, p = .123`.
   - Table 1 gender split (`.//table-wrap[@id='T0001']`): `N = 188 (72, 116)`, `Gender (% boys) 56% 50% 60% χ 2 (1) = 1.93`.
   - Table 3 control Expressive Vocabulary (`.//table-wrap[@id='T0003']`): `M = 31.88 (SD = 5.95)`, range `20–47`.

## Deterministic Forensic Verification

- `chk_reg_table5_ci_containment` (`regression_consistency` -> `REGRESSION_CI_STAT_IMPOSSIBILITY`): In Table 5, the control-group indirect path from storybook exposure through phoneme awareness and word-level literacy to reading comprehension reports `beta = 0.02`, `SE = 0.02`, `95% CI = [0.03, 0.07]`, and `p = 0.359`. The point estimate `0.02` falls strictly below its own lower CI bound `0.03` (`point_estimate_outside_ci`), and the printed CI excludes zero despite `p = 0.359`. Normal-theory bounds at `df = 70` (`t_crit = 1.9944`) give `[-0.0199, 0.0599]`, differing from `[0.03, 0.07]` by `0.0499 > 0.03`.
- `chk_nhst_ancova_storybook` (`nhst` -> `MINOR_NHST_DRIFT`): For `F(3, 184) = 3.61`, the exact upper-tail F-distribution probability is `p = 0.01441456` (`abs_p_delta = 0.01341456`), exceeding the reported `p < .001` by a factor of 14.4 while remaining below `alpha = 0.05` (no significance reversal at `0.05`).
- `chk_nhst_table4_corr_ses_ol` (`nhst` -> `MINOR_NHST_DRIFT`): In Table 4 above the diagonal (control group, `n = 72`, `df = 70`), `r = 0.31` is starred `***` (`p < .001`). Recomputing the exact two-tailed correlation test yields `t(70) = 2.728` and `p = 0.008051` (`abs_p_delta = 0.007051`), which corresponds to `**` (`p < .01`) rather than `***`.
- Clean corroborating checks (`REPRODUCED_CLEAN`): Both unadjusted one-way ANOVAs (`F(2, 185) = 17.84`, exact `p = 8.2e-08`; `F(2, 185) = 12.68`, exact `p = 6.91e-06`), the Mplus path-model chi-square (`χ2(38) = 48.24`, exact `p = 0.123414`), Table 1 gender counts (`36/72 = 50.0%` vs. `70/116 = 60.3%`, total `106/188 = 56.4%`, `χ2(1) = 1.9332`), Table 3 control Expressive Vocabulary GRIM (`31.88 * 72 -> 2295 / 72 = 31.875`), and positive-definiteness of both Table 4 8x8 correlation matrices (`min_eig = 0.1747` control; `0.0752` family-risk) all verified cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 5, a missing minus sign before `.03` in `[.03, .07]` accounts for both the containment violation and the `p = .359` discrepancy: under `[-.03, .07]`, the point estimate `.02` lies centrally inside the interval and zero is included, matching the immediately preceding Table 5 control path (`Storybook exposure → phoneme awareness → word-level literacy`: `.03 (.03), [−.03, .09], p = .353`) and the paper's substantive interpretation that this pathway is nonsignificant in the control group.

For the SES-adjusted ANCOVA (`F(3, 184) = 3.61`), sweeping rounded `F` across `[3.605, 3.615]` bounds exact `p` to `[0.01432, 0.01451]`. Achieving `p <= 0.001` at `df = (3, 184)` requires `F >= 5.6531` (partial `ω2 >= 0.075`), whereas the printed `ω2 = .02` aligns with `F = 3.61` rather than a larger `F`. In Table 4, varying control `r` across `[0.305, 0.315]` bounds two-tailed `p` to `[0.00706, 0.00916]` at `n = 72`; reaching `p < .001` at `n = 72` requires `r >= 0.3797`, whereas `r = 0.31` crosses `p < .001` only for `n >= 109` (comparable to the family-risk group `n = 116`, where Table 4 prints `.31**` despite exact `p = 0.00071`).

## Falsification Checks & Alternative Explanations

- **Bootstrap asymmetry (`Table 5`)**: Although Table 5 reports bias-corrected bootstrapped 95% confidence intervals (Preacher & Hayes, 2004), which can be asymmetric and occasionally diverge slightly from normal-theory delta-method p-values (e.g., `p = .051` alongside `[.01, .15]`), a valid confidence interval around a sample estimate cannot exclude the estimate itself (`0.02 < 0.03`). No table footnote indicates a different scale or metric for the interval bounds.
- **ANCOVA numerator degrees of freedom and tailedness (`F(3, 184) = 3.61`)**: F-tests are inherently one-sided upper-tail (`tailedness_verified = true`). Because the analysis compares three caregiver groups while controlling for one covariate (family SES), `df1 = 3` reflects the omnibus model (2 group degrees of freedom plus 1 covariate) while the group-only factor has `df1 = 2`. Under `df1 = 2, df2 = 184`, `F(2, 184) = 3.61` yields `p = 0.028985`, which moves even further from `p < .001`.
- **Missingness and subsample size (`Table 4`)**: Methods state at most 5% missingness and EM imputation for composites (`n = 72` control). Even under listwise deletion using Table 2's smallest control sample (`n = 70` for paternal SES), `r = 0.31` yields `p = 0.0090`, still well above `p < .001`.

## Limitations & Scope of Verdict

This audit verified published summary statistics, test ratios, correlation matrices, and indirect-effect bounds directly from the canonical JATS XML full text (`pmc_pmc5308453`). Individual-level participant microdata, Mplus input/output scripts, and raw covariance matrices were not deposited in the PMC record (`data_deposit_urls = []`, `linked_code_repos = []`), so model estimation residuals and bootstrap draws could not be re-executed. Within the audited published record, the three verified numerical inconsistencies reflect localized reporting or typesetting errors (an omitted negative sign in Table 5, an overstated `p < .001` threshold on a `p = .014` ANCOVA, and a star-level mismatch on a Table 4 correlation) rather than reversals of the study's primary `alpha = 0.05` substantive conclusions.
