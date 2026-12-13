# Audit Report: All That Glitters Is Not Grit: Three Studies of Grit in University Students

- Work ID: `educ-pmc6123604`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2018.01539`
- PMCID: `PMC6123604`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc6123604` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6123604&retmode=xml` (SHA-256: `6e358775749c3f187c59edd57f47f43138805f4bb9c9a8e718a1d561098fb05c`)

Kannangara et al. (2018) investigate the construct validity, demographic correlates, and psychological correlates of the 12-item Grit Scale across three studies of university students at the University of Bolton (United Kingdom). Study 1 is a cross-sectional survey of 440 foundation, undergraduate, and postgraduate students completing the 12-item Grit Scale, Perceived Stress Scale (PSS), short Warwick-Edinburgh Mental Well-being Scale (sWEMWBS), Office for National Statistics well-being items, and 10-item Self-Control Scale (SCS). Study 2 surveys 340 students using the Grit Scale, SCS, sWEMWBS, the 10-item Connor-Davidson Resilience Scale (CD-RISC10), and a 20-item mindset quiz, comparing low-grit (scores 1 to 35, `N = 76`), average-grit (`36 to 45`, `N = 183`), and high-grit (`46 to 60`, `N = 73`) subgroups alongside a multiple linear regression on grit scores. Study 3 reports a qualitative thematic analysis of semi-structured interviews with 10 first-class honors graduates scoring above 4 on the 5-point grit mean scale. Canonical JATS XML metadata record manuscript receipt on 2018-02-13, acceptance on 2018-08-02, and publication on 2018-08-29 (170-day review turnaround) under handling editor Jesus de la Fuente, with no clinical trial registry identifiers or deposited raw microdata.

## Audited Claims & Verbatim Quotes

Ten quantitative claims spanning Studies 1 and 2 were anchored directly to the canonical JATS XML via `desk.py quote`:

1. Study 1 gender comparison (`.//body`): `"females ( M = 41.54, SD = 7.17) were significantly grittier than males ( M = 39.26, SD = 6.74), t (281) = 2.748, p < 0.01. However, the effect size for this analysis ( d = 0.33) was found to exceed Cohen’s (1988)"` (Table 2 reports `0.006*`).
2. Study 1 age-bracket comparison (`.//body`): `"score high on grit than participants between the age of 18 and 21 ( M = 38.63, SD = 6.89), t (268) = 6.376, p < 0.001. The effect size for this analysis ( d = 0.78) was found to reach Cohen’s (1988) convention"`.
3. Study 1 study-level comparison (`.//body`): `"participants who were currently studying at an undergraduate level ( M = 40.10, SD = 6.98), t (375) = 3.457, p < 0.001. The effect size for this analysis ( d = 0.62) was found to exceed Cohen’s (1988) convention"`.
4. Study 1 bivariate correlation matrix (`.//table-wrap[@id='T3']`): `"1. Grit - 2. Self-control 0.523 ∗∗ - 3. Well-being 0.384 ∗∗ 0.279 ∗∗ - 4. Perceived stress -0.105 ∗ -0.148 ∗∗ -0.308 ∗∗ -"`.
5. Study 2 low-grit vs. high-grit subgroup tables (`.//table-wrap[@id='T6']`): `"Self-control Low grit 74 26.73 7.445 <0.001 ∗∗ 0.65 High grit 72 38.10 5.647"` and `"Mental Well-being Low grit 73 20.66 7.146 <0.001 ∗∗ 0.53 High grit 71 28.08 4.471"`.
6. Study 2 multiple linear regression omnibus and parameter estimates (`.//body` and `.//table-wrap[@id='T7']`): `"The multiple regression model with all four predictors produced R 2 = 0.494, F (5, 255) = 48.74, p < 0.001."` and Table 7 rows `"Resilience 0.218 0.056 0.227 3.858 <0.001 [0.107, 0.329]"` and `"Self-control 0.420 0.042 0.466 9.906 <0.001 [0.336, 0.503]"`.

Additional non-kernel-modeled text passages inspected for consistency include Table 5 (`"Age 16-21 38.33 6.58 0.001 ∗∗ 0.21 31 and above 43.74 5.99"`), the Study 2 prose regression equation (`"12.149 (constant) + resilience (0.204) + mental well-being (0.154) + mindsets score (0.142) + self-control (0.394) + age group (0.588)"`), and Study 3 (`"dedicated specific times to University tasks (HOW MANY?)"`).

## Deterministic Forensic Verification

All ten deterministic kernel checks in `proof.json` reproduced cleanly within standard rounding tolerances:

- **NHST p-value recalculations (`nhst`)**: All four anchored test statistics matched their reported significance thresholds. Study 1 gender `t(281) = 2.748` (two-tailed) gives exact `p = 0.006384`, consistent with `p < 0.01` in prose and `0.006` in Table 2. Study 1 age `t(268) = 6.376` gives exact `p = 7.92e-10` (`< 0.001`), and study level `t(375) = 3.457` gives exact `p = 0.000609` (`< 0.001`). Study 2's regression omnibus test `F(5, 255) = 48.74` gives exact `p = 3.31e-35` (`< 0.001`).
- **Correlation matrix feasibility (`correlation_matrix_forensics`, `psd_feasibility`)**: The 4x4 Pearson correlation matrix in Table 3 (`Grit`, `Self-control`, `Well-being`, `Perceived stress`) is strictly positive definite with minimum eigenvalue `0.444657`, zero perturbation required, and zero impossible 3x3 correlation triples. Furthermore, the smallest significant correlation (`r = -0.105`, reported `p = 0.033`) corresponds to `N = 412` (`df = 410`, `p = 0.0331`).
- **GRIMMER and bounded-scale MILP checks (`grimmer`, `sprite_milp`)**: All eight subgroup cells in Table 6 (`N = 65` to `74`) have integer-feasible totals under GRIM and parity-feasible sums of squares under GRIMMER and SPRITE. Specifically, Low-grit Self-control (`N = 74, M = 26.73, SD = 7.445`, integer scale `10..50`) is realized by integer sum `1978` (`26.7297`) with a valid parity-matched variance, and High-grit Mental Well-being (`N = 71, M = 28.08, SD = 4.471`, sWEMWBS integer scale `7..35`) lies well inside Bhatia-Davis bounds and passes exact MILP reconstruction.
- **Regression parameter and CI consistency (`regression_consistency`)**: Every row of Table 7 reproduces its reported 95% confidence interval (`df_resid = 255`, `t_crit = 1.9693`) from `B` and `SE` within 3-decimal rounding: Self-control (`B = 0.420, SE = 0.042, t = 9.906`) implies `[0.3373, 0.5027]` versus reported `[0.336, 0.503]`, and Resilience (`B = 0.218, SE = 0.056, t = 3.858`) implies `[0.1077, 0.3283]` versus reported `[0.107, 0.329]`. All remaining Table 7 rows (`Constant`, `Mental well-being`, `Mindsets`, `Age`) likewise pass `B/SE` and CI checks.
- **Evidential fragility (`evidential_fragility`, `p_curve`)**: Across the four anchored focal NHST tests (`k = 4`), Simonsohn p-curve analysis yields right-skew `p < 0.0001`, left-skew `p = 0.999982`, and 33%-power adequacy `p = 0.998135`, showing no clustering of marginally significant p-values below `0.05`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Although all ten kernel checks reproduce cleanly, sensitivity and cross-table inspections highlight three localized reporting discrepancies outside the deterministic impossibility kernels:

1. **Table 5 age effect size (`0.21` vs. implied `d = 0.84`)**: In Study 2 Table 5, students aged `16-21` (`M = 38.33, SD = 6.58`, Table 4 `N = 153`) compared with `31 and above` (`M = 43.74, SD = 5.99`, Table 4 `N = 63`) have a mean difference of `5.41` points. Across all plausible subgroup sample sizes (`10 <= n1 <= 153`, `10 <= n2 <= 63`), Cohen's `d` must lie in `[0.826, 0.892]` (`0.843` at full Table 4 counts), point-biserial `r` is `0.359` at `(153, 63)`, and `eta^2` is `0.129`. Neither `d`, `r`, nor `eta^2` matches the printed value `0.21`, which the text nonetheless interprets as a "small effect on grit by age." Conversely, Foundation vs. Postgraduate (`39.38, SD = 4.28` vs. `43.39, SD = 7.55`, `N = 30` vs. `24`) implies `d = 0.674` (`t(52) = 2.460, p = 0.0173`), compared with reported `p = 0.043*` and effect size `0.83`.
2. **Study 2 prose regression formula vs. Table 7**: Five of six unstandardized coefficients in the prose equation (`12.149` constant, `0.204` resilience, `0.154` mental well-being, `0.142` mindsets, `0.394` self-control, `0.588` age) differ slightly from Table 7 (`12.232`, `0.218`, `0.144`, `0.146`, `0.420`, `0.588`), and `F(5, 255) = 48.74` implies `R^2 = 0.4887` (`48.9%`) rather than the reported `R^2 = 0.494` (`49.4%`). The prose also refers to "all four predictors" despite `df1 = 5` and five predictors in Table 7.
3. **Table 6 effect-size metric**: In contrast to Table 2 (`d`), all four Table 6 effect sizes (`0.65`, `0.52`, `0.53`, `0.38`) match `r = sqrt(t^2 / (t^2 + df))` (`0.654`, `0.516`, `0.530`, `0.384`) to two decimal places.

## Falsification Checks & Alternative Explanations

Before classifying any numerical difference as an error, benign methodological explanations were tested:

- **Reduced degrees of freedom in Study 1 Table 2**: Observed `df` (`281` vs. `298` for `150 + 150` gender; `268` vs. `283` for `161 + 124` age; `375` vs. `394` for `357 + 39` level) are lower than demographic counts by 15 to 19 observations. However, Table 1 already exhibits item missingness (`415` gender, `437` age, and `396` study level out of `440`), and Study 2 explicitly discloses incomplete questionnaire data (`8` missing grit scores of `340`, plus varying `N` across Table 6 scales). Recomputing `t` and `d` from Table 2 means and SDs with `N1 = 149, N2 = 134` (`df = 281`) yields `t = 2.7477` and `d = 0.327`, matching the published `t = 2.748` and `d = 0.33`. Pairwise deletion of incomplete grit questionnaires therefore explains the reduced `df`.
- **Regression `df2 = 255` (`N = 261` vs. `340`)**: Listwise deletion across six variables (`Grit`, `Resilience`, `Mental well-being`, `Mindsets`, `Self-control`, `Age`) routinely reduces `340` survey packets to `261` complete cases.
- **Unmodeled discrepancies**: Table 5 omits `t`, `df`, and exact subgroup `N`, so neither `p = 0.043` (potentially a post-hoc ANOVA contrast) nor the `0.21` age entry can be reconstructed without raw data. Similarly, Study 3's minor prose/table discrepancies (`"nine of the 10"` vs. `N = 10` for goals; `"Half"` vs. `N = 8` for strengths/weaknesses; and the unedited `(HOW MANY?)` note) affect only qualitative summary text.

## Limitations & Scope of Verdict

This audit verifies internal mathematical consistency across the published tables and test statistics in `PMC6123604` using deterministic kernels (`nhst`, `correlation_matrix_forensics`, `grimmer`, `sprite_milp`, `regression_consistency`, and `evidential_fragility`). Because individual-level raw data, SPSS syntax files, and Study 3 interview transcripts are not publicly deposited, raw-data re-execution (`reexecution_sandbox`) and reconstruction of Table 5's unadjusted vs. post-hoc subgroup tests were outside scope. Within the audited statistical evidence, all ten deterministic kernel checks pass within rounding tolerance, while the unmodeled Table 5 effect size (`0.21` vs. `d = 0.84`), Study 2 prose-vs-table regression coefficient drift (`12.149` vs. `12.232`; `R^2 = 0.494` vs. `0.489`), and Study 3 editorial note (`(HOW MANY?)`) are recorded as transparent reporting discrepancies rather than mathematical impossibilities.
