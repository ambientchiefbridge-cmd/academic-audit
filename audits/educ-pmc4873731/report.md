# Audit Report: The Trans-Contextual Model of Autonomous Motivation in Education: Conceptual and Empirical Issues and Meta-Analysis

- Work ID: `educ-pmc4873731`
- Track: `education-policy`
- DOI: `10.3102/0034654315585005`
- PMCID: `PMC4873731`
- Journal: Review of educational research

## Target Work & Canonical Source Anchors

- `pmc_pmc4873731` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4873731&retmode=xml` (SHA-256: `e42c7b4fb03aab2181227ca157aff443894e3438a98e9ac0af5901082e28916e`)

Hagger and Chatzisarantis (2016; published online May 13, 2015, issue date June 1, 2016) synthesized 19 studies (up to 24 samples, with bivariate total sample sizes ranging from `n = 2,483` across `k = 12` effect sizes to `n = 8,578` across `k = 22` effect sizes) testing the trans-contextual model of autonomous motivation across educational and out-of-school settings. Using Hunter and Schmidt (1994) random-effects artifact-correction meta-analysis, the authors computed sampling-error-corrected (`r+`) and sampling- and measurement-error-corrected (`r++`) correlation matrices across nine constructs: perceived autonomy support (`PAS`), autonomous motivation in education (`AME`), autonomous motivation out of school (`AMO`), attitude (`ATT`), subjective norm (`SN`), perceived behavioral control (`PBC`), intention (`INT`), behavior (`BEH`), and past behavior (`PB`). They then fitted a maximum-likelihood path analytic model in EQS 6.1 (`df = 8`) to the corrected correlation matrix (`Table 3`, `Figure 2`) and tested parameter invariance across matrices built from the upper and lower 95% confidence interval bounds (`CI95`). All claims and tables in this audit were anchored directly to the canonical JATS XML record `pmc_pmc4873731`.

## Audited Claims & Verbatim Quotes

Five deterministic checks in `proof.json` and full-table cross-checks on `Table 2`, `Table 3`, and `Figure 2` anchor the audit to the following verbatim passages extracted via `desk.py quote`:

- `Table 2`, `Attitude–PBC` row (`chk-1`): `"Attitude-Subjective norm 16 4,487 .29 .38 .24 .52 -.08 .84 .28 .07 1,736 7.97** 94.99 93.18 96.31 Attitude-PBC 18 5,022 .47 .57 .54 .69 .16 .98 .25 .06 5,447 5.84** 94.63 92.78 96.00 Attitude-Intention"`
- `Table 2`, footnote definitions: `"studies contributing to correlation; CI 95 = 95% confidence intervals for averaged correlation corrected for sampling error only; CrI 90 = 90% credibility interval for averaged correlation corrected for measurement error;"`
- `Table 2`, first correlation row (`chk-2`): `"Perceived autonomy support (educational context)-Autonomous motivation (educational context) 22 6,503 .36 .42 .37 .47 .25 .59 .10 .03 4,320 27.88** 75.14 62.40 83.56 Perceived autonomy support (educational"`
- `Table 2`, `Perceived autonomy support–PBC` row: `"context)-Subjective norm 15 3,834 .15 .19 .08 .30 -.14 .52 .20 .06 402 13.91** 92.90 89.89 95.01 Perceived autonomy support (educational context)-PBC 17 4,369 .15 .17 .09 .25 -.09 .43 .16 .04 382 17.18** 84.05 80.80 91.28 Perceived autonomy"`
- `Figure 2` note, `R2` values (`chk-3`) and correlated errors: `"intention, ε = .62, R 2 = .62; attitude, ε = .77, R 2 = .41; subjective norms, ε = .93, R 2 = .14; perceived behavioral control, ε = .85, R 2 = .28; autonomous motivation (out-of-school), ε = .79, R 2 = .38; autonomous motivation"` and `"Correlated errors among predictor variables in the model (φ) freely estimated but not included in diagram: attitude-subjective norms,"`
- `Table 3`, goodness-of-fit and invariance tests (`chk-4`, `chk-5`): `"Model based on mean corrected correlations 14.01 .081 8 .99 .98 .050 .025 — — —"` and `"Constrained model 57.24 .047 41 .99 .98 .064 .064 25 14.84 .945"`

## Deterministic Forensic Verification

- `chk-1` (`regression_consistency`, `REGRESSION_CI_STAT_IMPOSSIBILITY`): In `Table 2`, the `Attitude–PBC` correlation (`k = 18`, `n = 5,022`) reports `r++ = 0.57`, `SE = 0.06`, and `CI95 = [0.54, 0.69]`. Recomputing the 95% confidence interval (`df_resid = 300`, `t_crit = 1.9679`; or normal `z = 1.96`) yields `[0.4519, 0.6881]` (`[0.4524, 0.6876]` under `z = 1.96`), rounding to `[.45, .69]`. The reported lower bound `.54` exceeds the expected lower bound by `0.088` (`1.47` standard errors) and produces a `4:1` asymmetry around `0.57` (`0.57 - 0.54 = 0.03` vs `0.69 - 0.57 = 0.12`), whereas the implied standard error from the interval width `(0.69 - 0.54) / (2 * 1.96) = 0.0383` contradicts the reported `SE = 0.06`.
- `chk-2` (`correlation_matrix_forensics`, `mode = psd_feasibility`, `REPRODUCED_CLEAN`): Assembling all 36 `r++` correlations from `Table 2` into the `9 × 9` correlation matrix yields strictly positive eigenvalues (minimum eigenvalue `0.26291`), confirming positive semi-definiteness (`min_linf_perturbation_to_psd = 0.0`). The `r+`, `CI95` lower-bound, and `CI95` upper-bound matrices are also positive semi-definite (`λ_min = 0.37921`, `0.32352`, and `0.17787`).
- `chk-3` (`correlation_matrix_forensics`, `mode = ols_reconstruction`, `REPRODUCED_CLEAN`): Closed-form OLS reconstruction of `PBC` on `AMO` and `PB` (`r(AMO, PB) = 0.40`, `r(AMO, PBC) = 0.51`, `r(PB, PBC) = 0.33`, `n = 2,483`) reproduces `R2 = 0.2790` (matching the reported `R2 = .28` in `Figure 2` note) and `PB` standardized slope `β = 0.150` (matching `β = .15`, `p = .005`).
- `chk-4` and `chk-5` (`nhst`, `REPRODUCED_CLEAN`): Recomputing exact chi-square p-values for `Table 3` confirms `χ2(8) = 14.01 -> p = 0.0815` (reported `.081`) and `χ2(41) = 57.24 -> p = 0.0473` (reported `.047`). Across all nine chi-square tests in `Table 3`, exact p-values match reported values within `0.001`.
- Auxiliary tabular checks outside the five kernel primitives identified two further reporting defects: in `Table 2` row 5 (`Perceived autonomy support–PBC`, `k = 17`), reported `I2 = 84.05%` with `I2 CI95 = [80.80, 91.28]` deviates from the Higgins and Thompson (2002) interval `[75.76, 89.50]` by `+5.04` and `+1.78` percentage points, whereas all 35 other rows in `Table 2` match Higgins and Thompson within `0.02` percentage points; and in the `Figure 2` note, `"attitude–subjective norms"` is listed twice (`φ = .23` and `φ = .37`), omitting `"subjective norms–perceived behavioral control"` (`φ = .368` in SEM reproduction).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `Attitude–PBC` (`r++ = .57`, `SE = .06`), the upper confidence bound `.69` (`0.57 + 1.96 * 0.06 = 0.6876`) and the 90% credibility interval `[.16, .98]` (`0.57 ± 1.645 * 0.25 = [0.159, 0.981]`) both confirm `r++ = 0.57` as the underlying center. Setting `CI95` lower bound to `.45` (`0.4524`) restores exact symmetry around `0.57` and matches the `SE = 0.06` width (`0.235`). Printing `.54` instead of `.45` matches a two-digit transposition (`45` to `54`). Because `Table 3` estimates its `"Model based on lower CI95 limit"` (`χ2 = 7.12`, `df = 8`, `p = .523`) directly from the reported `CI95` lower-bound correlation matrix, the `.54` entry substitutes for `.45` in the `(Attitude, PBC)` cell of that sensitivity matrix. For `Perceived autonomy support–PBC` (`k = 17`), inverting the Higgins and Thompson (2002) test-based formula shows that `I2 = 87.06%` (`Q = 123.65`) uniquely reproduces `[80.80, 91.28]`, indicating a `+3.01` percentage-point mismatch against the printed `I2 = 84.05%` (`Q = 100.31`).

## Falsification Checks & Alternative Explanations

All required falsification fields for `REGRESSION_CI_STAT_IMPOSSIBILITY` (`table_footnotes_checked`, `methods_quote`) and `REPRODUCED_CLEAN` (`methods_quote`) were tested against alternative benign explanations:

- **Footnote definition vs. actual centering (`table_footnotes_checked`)**: `Table 2`'s footnote defines `CI95` as `"95% confidence intervals for averaged correlation corrected for sampling error only"` (which would denote `r+`). However, checking all 36 rows shows `CI95` is centered on `r++` (within `0.005` on 34 of 36 rows), and for `Attitude–PBC` specifically, `r+ = 0.47` lies completely outside `[0.54, 0.69]`. Thus, the footnote label is misstated, and under either `r+` or `r++` the reported `CI95` fails containment or SE-symmetry bounds.
- **Fisher-z transformation**: Transforming `r++ = 0.57` via `atanh(0.57) = 0.6475` maps `[0.54, 0.69]` to `[0.604, 0.848]`, leaving an even larger asymmetry (`-0.043` vs `+0.200`), ruling out nonlinear back-transformation as an explanation.
- **Small-sample t critical value or rounding**: Using `df = k - 1 = 17` (`t_crit = 2.1098`) widens the expected interval to `[0.443, 0.697]`, increasing the lower-bound discrepancy to `0.097`. Across all 36 rows, only `Attitude–PBC` exceeds the `0.03` tolerance (`Past behavior–Perceived autonomy support` deviates by `0.028` at the lower bound, within rounding bounds).

## Limitations & Scope of Verdict

This audit verified the published JATS XML tables, reported path-analysis fit statistics, and internal consistency of the `9 × 9` meta-analytic correlation matrices. Online supplemental files referenced in the text (`Figure S1`, `Appendix A`, `Table S1`, `Table S2`, available in `Supplemental_Materials_Online_Only.pdf`) and raw study-level correlation inputs from the 19 primary articles were not parsed from the PDF supplement, so primary-study extraction accuracy and moderator heterogeneity remain unverified. The confirmed discrepancy in `Attitude–PBC` `CI95` (`.54` vs `.45`) and the secondary `I2` interval mismatch in `Perceived autonomy support–PBC` reflect localized reporting/transposition errors within `Table 2` rather than failure of the core `r++` correlation matrix or the `Table 3` chi-square calculations, which reproduce cleanly.
