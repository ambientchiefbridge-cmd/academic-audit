# Audit Report: The Mediating Role of Learning Engagement Between Self-Efficacy and Academic Achievement Among Chinese College Students

- Work ID: `educ-pmc10153452`
- Track: `education-policy`
- DOI: `10.2147/prbm.s401145`
- PMCID: `PMC10153452`
- Journal: Psychology research and behavior management (2023; 16:1533-1543)

## Target Work & Canonical Source Anchors

- `pmc_pmc10153452` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10153452&retmode=xml` (SHA-256: `2061ff252a7f02119f1c3e6a69e5de71871f5f2ac94075546258fcd7ae1fefcb`)

Luo et al. (2023) report a cross-sectional questionnaire survey of Chinese college students recruited from Southwest University and China West Normal University between March 18 and April 28, 2020. Of 1,400 distributed questionnaires, 1,257 were returned (89.79%, reported as 90%) and 99 incomplete forms were excluded, leaving `N = 1,158` valid respondents (544 men, 614 women; age `M = 19.37`, `SD = 1.16`, range 17-30 years; 641 freshmen, 302 sophomores, 197 juniors, and 18 seniors). Participants completed Chinese versions of the 22-item Academic Self-Efficacy Scale (1-5 scale, alpha = 0.892), the 17-item Learning Engagement Scale (1-7 scale, alpha = 0.951), and the 19-item Academic Achievement Scale (1-6 scale, alpha = 0.925). Publisher JATS metadata record submission on 2022-12-31, acceptance on 2023-03-24 (83-day turnaround), and publication on 2023-04-28. All quotes and numeric extractions below are anchored to the canonical JATS XML snapshot (`pmc_pmc10153452`) and the accompanying PMC Open Access figure files (`PRBM-16-1533-g0001.jpg` through `g0004.jpg`).

## Audited Claims & Verbatim Quotes

We audited six quantitative claims spanning the structural equation mediation parameters, the Table 2 correlation matrix, SEM model fit indices, gender and academic-year group comparisons, and subgroup-to-total arithmetic conservation:

1. **Structural path estimates labeled as standardized coefficients (Table 3, Figure 2, Results)**:
   - Table 3 (`.//table-wrap[@id='t0003']`): `"P value AS→AA 0.453 <0.001 AS→LE 0.918 <0.001 LE→AA 0.284 <0.001 Gender → AS -0.100 <0.001 Age → AS 0.034 <0.01 Age → LE 0.077 <0.001 Abbreviations : AS, academic self-efficacy; AA, academic"`
   - Results text (`.//sec[@id='s0003']`): `"β =0.284, P <0.001), academic self-efficacy and learning engagement ( β =0.918, P <0.001), gender and academic self-efficacy ( β =-0.100, P <0.001), age and academic self-efficacy ( β =0.034, P <0.01), and age and learning"`
   - Figure 1 and Results text (`.//sec[@id='s0003']`): `"coefficient for academic self-efficacy having a direct effect on achievement was significant ( β =0.706, P <0.001), as shown in Figure 1 ."` Figure 1 and Figure 2 captions both specify `(standardized coefficients)`, and Table 3 labels its column `Standard Path Effect Value`.

2. **Table 2 zero-order correlations, means, and standard deviations (`.//table-wrap[@id='t0002']`)**:
   - `"1158) Variables 1 2 3 4 5 1. Gender - 2. Age -0.20*** - 3. Academic self-efficacy -0.11*** 0.10*** - 4. Learning engagement -0.03 0.14*** 0.51*** - 5. Academic achievement 0.05 0.04 0.54***"`
   - `"engagement -0.03 0.14*** 0.51*** - 5. Academic achievement 0.05 0.04 0.54*** 0.58*** - M 1.53 19.37 3.38 4.22 4.19 SD 0.49 1.16 0.51 0.92 0.67 Notes : ***Indicates P < 0.001, Statistically significant."`

3. **SEM goodness-of-fit indices (`.//sec[@id='s0003']`)**:
   - `"academic environment were then investigated. This generated the following fitness results: χ2/ df=1.875, RMSEA=0.028, GFI=0.996, TLI=0.996, CFI=0.998, and SRMR=0.017 ( Figure 2 and Table 3 ). Significant"`

4. **Demographic group comparisons and subgroup statistics (`.//sec[@id='s0003']`)**:
   - Gender t-test: `"students ( M =3.44, SD =0.547) compared with female college students ( M =3.32, SD =0.469) (t=3.803, P <0.001)."`
   - Academic-year ANOVA on learning engagement: `"were also significant differences in learning engagement across the four different years ( F =7.356, p <0.001; ie, senior > freshman, junior > freshman, junior > sophomore)."`

## Deterministic Forensic Verification

All deterministic kernel checks were executed against the canonical XML parameters:

1. **`chk-1-ols-as-standardized-mismatch` (`correlation_matrix_forensics`, mode `ols_reconstruction`) — `CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY`**:
   In Figure 2, `Gender`, `Age`, and `Academic self-efficacy` (`AS`) are all represented as observed variables (rectangles, unlike the latent oval for `Learning engagement`), and `AS` has no incoming paths other than `Gender → AS` and `Age → AS`. Closed-form standardized OLS reconstruction from the Table 2 correlation submatrix (`r(Gender, Age) = -0.20`, `r(Gender, AS) = -0.11`, `r(Age, AS) = 0.10`, `N = 1,158`) yields point estimates `beta_Gender = -0.09375` and `beta_Age = 0.08125` (`R^2 = 0.018438`, `F(2, 1155) = 10.8477`, `p = 2.151e-05`). Across all feasible perturbations inside the `±0.005` 2-decimal rounding box, standardized `beta_Gender` must lie in `[-0.100288, -0.087137]` and standardized `beta_Age` must lie in `[0.074558, 0.087866]`. The reported standardized estimate `beta_Age = 0.034` lies `0.04725` below the point estimate and `0.04056` below the feasible lower bound, producing a confirmed `beta_mismatch`.

2. **`chk-2-table2-correlation-psd` (`correlation_matrix_forensics`, mode `psd_feasibility`) — `REPRODUCED_CLEAN`**:
   The full 5x5 Pearson correlation matrix in Table 2 (`N = 1,158`, 2 decimals) is strictly positive definite with minimum raw eigenvalue `0.400863`, zero infeasible 3x3 principal minors, and zero required perturbation (`min_linf_perturbation_to_psd = 0.0`).

3. **`chk-3-sem-rmsea-consistency` (`clinical_psych_algebra`, mode `sem_cfa_fit_consistency`) — `REPRODUCED_CLEAN`**:
   Using the reported `chi2/df = 1.875` and `N = 1,158`, the closed-form formula `sqrt((1.875 - 1) / (1158 - 1))` yields `0.02750` (and `0.02749` under `N`), rounding to the reported `RMSEA = 0.028`. In addition, the three CFA models (`2.729 -> 0.03866` vs `0.039`; `2.535 -> 0.03642` vs `0.036`; `2.403 -> 0.03482` vs `0.035`) and both sex-stratified SEMs (`N = 544`, `2.068 -> 0.04435` vs `0.044`; `N = 614`, `1.455 -> 0.02724` vs `0.027`) all match to three decimal places.

4. **`chk-4-gender-t-test-nhst` (`nhst`) — `REPRODUCED_CLEAN`**:
   For `t(1156) = 3.803` (`544 + 614 - 2 = 1,156`), the exact two-tailed p-value is `0.000150`, consistent with `P < 0.001`.

5. **`chk-5-subgroup-as-conservation` (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`) — `REPRODUCED_CLEAN`**:
   Pooling male (`n = 544`, `M = 3.44`, `SD = 0.547`) and female (`n = 614`, `M = 3.32`, `SD = 0.469`) academic self-efficacy gives weighted mean `3.3764` (reported `3.38`) and feasible pooled SD range `[0.5049, 0.5160]` (reported `0.51`).

6. **`chk-6-anova-le-nhst` (`nhst`) — `REPRODUCED_CLEAN`**:
   For the four-year ANOVA (`N = 1,158`, `df1 = 3`, `df2 = 1,154`), `F = 7.356` yields exact `p = 0.0000695 < 0.001`. Similarly, `F(3, 1154) = 4.109` gives `p = 0.00652 < 0.01`, `F(3, 1154) = 1.336` gives `p = 0.26116 > 0.05`, and all 10 correlation significance annotations in Table 2 agree with exact two-tailed t-tests at `df = 1,156`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rescaling the standardized OLS slopes of `AS ~ Gender + Age` by the Table 2 standard deviations (`B_j = beta_j * SD_AS / SD_j`, using `SD_Gender = 0.49`, `SD_Age = 1.16`, `SD_AS = 0.51`) yields unstandardized slopes `B_Gender = -0.097577` (feasible rounding box `[-0.104382, -0.090694]`) and `B_Age = 0.035722` (feasible rounding box `[0.032780, 0.038631]`). Both reported values (`-0.100` and `0.034`) fall inside these unstandardized intervals.

Independent cross-checks across the remaining paths confirm that Figures 1-4 and Table 3 display unstandardized AMOS estimates while labeling them as standardized. In Figure 1, the bivariate `AS → AA` direct effect is reported as `β = 0.706` under the caption `(standardized coefficients)`, whereas in a bivariate model of two observed variables the standardized coefficient equals `r(AS, AA) = 0.54` (`0.535` to `0.545`), while the unstandardized slope is `0.54 * (0.67 / 0.51) = 0.7094` (rounding box `[0.6908, 0.7285]`). Likewise, Table 3 reports `AS → LE = 0.918` despite `r(AS, LE) = 0.51`, matching `r * (SD_LE / SD_AS) = 0.51 * (0.92 / 0.51) = 0.920`, and reports `AS → AA = 0.453` compared with unstandardized OLS `0.3433 * (0.67 / 0.51) = 0.451`.

## Falsification Checks & Alternative Explanations

We tested four alternative explanations for the `Age → AS` discrepancy (`0.034` vs. `[0.0746, 0.0879]`):

1. **Pairwise missingness**: The Methods section reports that 99 incomplete questionnaires were removed prior to analysis, leaving `N = 1,158` valid questionnaires (`544 + 614 = 1,158`, `641 + 302 + 197 + 18 = 1,158`), and Table 2 specifies `(N = 1158)` with no missing-data footnotes.
2. **Rounding of Table 2 correlations**: L-BFGS-B optimization across the entire `±0.005` rounding box of the 3x3 correlation matrix bounds standardized `beta_Age` strictly to `[0.074558, 0.087866]`, leaving a gap of `0.04056` above `0.034`.
3. **Omitted predictors or uncorrelated exogenous variables in AMOS**: Figure 2 shows only two incoming arrows to `AS` (`Age` and `Gender`). Setting `cov(Gender, Age) = 0` would yield standardized `beta_Age = r(Age, AS) = 0.10`, moving farther from `0.034`.
4. **Latent variable modeling of `AS`**: Figure 2 draws `Learning engagement` as an oval (latent construct) and `Gender`, `Age`, `AS`, and `AA` as rectangles (observed scores). Disattenuating `AS` for measurement error (`alpha = 0.892`) would increase, rather than halve, standardized path weights.

Two auxiliary observations outside the six registered checks are noted without altering the verdict. First, Table 2 lists `Gender` as `M = 1.53`, `SD = 0.49` for 544 men and 614 women (`N = 1,158`); under `1/2` coding, exact `M = 1.5302` and sample `SD = 0.4993` (`0.50` rounded, `0.49` truncated), which is not elevated to a formal check because explicit numeric coding bounds are not stated in prose. Second, Reference 46 (`Zhou H, Long L. Statistical remedies for common method biases. Adv Psychol Sci. 2004;12:942-950`) carries `doi:10.1007/BF02911031`, which resolves in Crossref and OpenAlex to an unrelated 2004 *Journal of Forestry Research* article on plant cell cycles (`Tang, Harris, & Newton`); this bibliographic DOI error is documented as metadata only.

## Limitations & Scope of Verdict

This audit relies exclusively on the published JATS XML full text (`PMC10153452`) and the four published figure images (`PRBM-16-1533-g0001.jpg` to `g0004.jpg`), because no raw survey microdata or AMOS syntax files were deposited. Consequently, we cannot independently re-estimate the bootstrap confidence intervals or the latent measurement loadings for `Learning engagement` (`LE`). Within those bounds, all descriptive, reliability, ANOVA, t-test, correlation-matrix PSD, and RMSEA checks reproduce cleanly, while the mislabeling of unstandardized path coefficients as standardized in Figures 1-4, Table 3, and the Results text is mathematically confirmed via closed-form OLS reconstruction on the observed `AS ~ Gender + Age` subgraph.
