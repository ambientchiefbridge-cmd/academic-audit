# Audit Report: Math anxiety in second and third graders and its relation to mathematics achievement

- Work ID: `educ-pmc3369194`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2012.00162`
- PMCID: `PMC3369194`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc3369194` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3369194&retmode=xml` (SHA-256: `454c7fe56d799cd1064b523d187f24ea8870d08958c5a445e8ce0cc4e1e5794f`)

Wu et al. (2012), received February 16, 2012, accepted May 6, 2012, and published June 7, 2012 in *Frontiers in Psychology* (80-day turnaround; handling editor Steven E. Mock), introduces the 20-item Scale for Early Mathematics Anxiety (SEMA) and evaluates its relation to WIAT-II mathematics and reading achievement in elementary school children. Materials and Methods report a total sample of 162 children from the San Francisco Bay Area: 86 second graders (mean age 7.61 years, SD 0.41) and 76 third graders (mean age 8.61 years, SD 0.39), comprising 90 boys and 72 girls, with an overall mean age of 8.08 years (SD 0.64). Children completed SEMA (sum of 20 five-point items, theoretical range 20 to 100), WASI Full Scale IQ (FSIQ), and WIAT-II Math and Reading subtests, while parents or guardians completed the Child Behavior Checklist (CBCL/6-18) Anxiety Problems subscale to measure trait anxiety. No data deposit URLs, trial registrations, or code repositories appear in the canonical XML.

## Audited Claims & Verbatim Quotes

All audited claims are anchored directly to the canonical JATS XML (`pmc_pmc3369194`) via `desk.py quote`:

- Stated sample size and grade composition (`.//sec[@id='s1']`): `"Materials and Methods Participants Participants were 162 children from the greater San Francisco Bay Area. Children were recruited via flyers sent to public"` and `"disability groups. The average age of the children was 8.08 years (SD = 0.64), and the group consisted of 86 second graders ( M = 7.61 years, SD = 0.41) and 76 third graders ( M = 8.61 years, SD = 0.39). Ninety participants"`
- Regression covariates (`.//body`): `"achievement We then examined the relationship between math anxiety and math achievement by controlling for trait anxiety (CBCL) and FSIQ (WASI FSIQ). We controlled for FSIQ in order to remove the effects of differences"`
- Math Composite regression (`.//body`): `"significantly and negatively correlated with math achievement [Math Composite score; β = -0.26, t (126) = -2.62, p = 0.01, R 2 = 0.43; Figure 1 ]. Additionally, a hierarchical regression indicated"`
- Math subtest regressions and slope comparison (`.//body`): `"anxiety was significantly and negatively correlated with Mathematical Reasoning [β = -0.34, t (127) = -3.66, p < 0.001, R 2 = 0.57] but not with Numerical Operations [β = -0.18, t (127) = -1.37,"` and `"0.57] but not with Numerical Operations [β = -0.18, t (127) = -1.37, p = 0.17, R 2 = 0.23]. Comparison of slopes indicated that this interaction was not significant ( z = -1.10, p = 0.13). In order to account for"`
- Reading regressions (`.//body`): `"math anxiety was not significantly correlated with the Reading Composite score [β = -0.09, t (126) = -1.45, p = 0.16, R 2 = 0.14]. Additional analyses were conducted using the Reading Comprehension"` and `"math anxiety was not significantly correlated with either Reading Comprehension [β = -0.08, t (127) = -1.21, p = 0.23, R 2 = 0.13] or Word Reading [β = -0.11, t (127) = -1.22, p = 0.22, R 2 = 0.10]."`
- Trait anxiety correlation and SEMA grade means (`.//body`, `.//table-wrap[@id='T1']`): `"SEMA scores were not significantly correlated with trait anxiety, as measured by the Anxiety Problems subscale of the CBCL ( r = 0.08, p = 0.37, R 2 = 0.01)."` and `"graders, the mean SEMA score was 34.65 (SD = 12.74) and 33.79 (SD = 10.22) for the third graders. Mean scores and percentiles are presented in Table 2 . No significant difference was found between the SEMA scores for the second and third graders,"` plus Table 1 (`"Percentage second grade 0.51 ANXIETY SYMPTOMS Math anxiety 34.36 11.61 (19.00, 66.00)"`).

## Deterministic Forensic Verification

Eight deterministic checks were executed in `proof.json` against the canonical JATS XML:

1. `chk_df_math_composite` (`nhst`, `DF_SAMPLE_SIZE_MISMATCH`): Re-evaluating `t(126) = -2.62, p = 0.01` with `stated_total_n = 162` and `num_groups_or_params = 4` (intercept, SEMA, CBCL trait anxiety, WASI FSIQ) confirms `recomputed_p = 0.00987345` (clean p-value rounding), but flags `expected_df = 158.0` versus `df1 = 126`, yielding `implied_undeclared_df_delta = 32.0` (an implied analyzed sample of 130, 19.8% smaller than the stated 162).
2. `chk_df_math_reasoning` (`nhst`, `DF_SAMPLE_SIZE_MISMATCH`): Re-evaluating `t(127) = -3.66, p < 0.001` with `stated_total_n = 162` and `num_groups_or_params = 4` yields `recomputed_p = 0.00036849` (consistent with `p < 0.001`) and `expected_df = 158.0` versus `df1 = 127`, an undeclared deficit of 31 observations (implied N = 131, or N = 130 if one covariate was excluded). The identical `df = 126` (Composites) and `df = 127` (subtests) pattern recurs across all four remaining achievement regressions.
3. `chk_nhst_slope_comparison` (`nhst`, `MINOR_NHST_DRIFT`): For `z = -1.10, p = 0.13` (`tails = 2`), the exact normal two-tailed p-value is `0.27133212` (`abs_p_delta = 0.14133212`), exceeding two-decimal rounding without flipping the non-significant decision at `alpha = 0.05`.
4. `chk_nhst_reading_composite` (`nhst`, `MINOR_NHST_DRIFT`): For `t(126) = -1.45, p = 0.16` (`tails = 2`), the exact Student-t p-value is `0.14954317` (rounds to `0.15`), yielding `abs_p_delta = 0.01045683` outside 2-decimal rounding tolerance without flipping significance.
5. Four clean verification checks (`REPRODUCED_CLEAN`): Reading Comprehension `t(127) = -1.21, p = 0.23` recomputes to `0.22852626`; second-grade SEMA (`n = 86, M = 34.65, SD = 12.74`, sum = 2980, sum of squares = 117046) and third-grade SEMA (`n = 76, M = 33.79, SD = 10.22`, sum = 2568, sum of squares = 94598) both pass GRIMMER on `[20, 100]`; and CBCL trait anxiety vs. SEMA (`r = 0.08, R2 = 0.01`) satisfies `0.08^2 = 0.0064 -> 0.01`.

Secondary observational checks (outside the eight kernel objects) corroborate the subset shift: CBCL vs. SEMA `r = 0.08, p = 0.37` yields `p = 0.3656` at `N = 130` (`df = 128`) versus `p = 0.3116` at `N = 162`; Table 1 reports `Percentage second grade = 0.51` (versus `86 / 162 = 0.5309`) and `Math anxiety Range = (19.00, 66.00)` (below the stated 20-point minimum); and the weighted subgroup mean `(2980 + 2568) / 162 = 34.25` differs from the reported total SEMA mean (`34.35` in text, `34.36` in Tables 1 and 2), while pooled `t(160)` from the reported subgroup statistics is `0.470` rather than `0.585`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under an ordinary least squares regression with an intercept and three predictors (`k = 4`), `df = N - 4`. At `N = 162`, `df` equals `158`. Observing `df = 126` (for Math Composite and Reading Composite) and `df = 127` (for Mathematical Reasoning, Numerical Operations, Reading Comprehension, and Word Reading) places the analyzed regression sample at `N = 130` (or `N = 131` for subtests), consistent with listwise deletion of 31 to 32 participants who lacked CBCL, WASI, or WIAT-II scores. Notably, `r = 0.08, p = 0.37` for SEMA vs. CBCL matches `df = 128` (`N = 130`), pointing to missing CBCL or cognitive data as a plausible mechanism, though no missingness is reported anywhere in the text or tables.

For the NHST p-value drifts, reproducing `p = 0.13` two-tailed under a standard normal test would require `|z| = 1.514` rather than `z = -1.10`. For `t(126) = -1.45, p = 0.16`, varying unrounded `t` across the full rounding interval `[-1.455, -1.445]` constrains the two-tailed Student-t p-value to `[0.14815, 0.15095]`, which rounds to `0.15` across the entire interval; reaching `p >= 0.155` would require `|t| <= 1.4307` at `df = 126` or `df <= 31` at `t = -1.45`. Neither p-value drift alters statistical inference at `alpha = 0.05`.

## Falsification Checks & Alternative Explanations

We tested three benign explanations for the `df = 126` and `df = 127` discrepancy. First, additional model covariates: reaching `df = 126` from `N = 162` without exclusions would require 35 predictors (`162 - 36 = 126`), whereas Methods and Results specify only three predictors (SEMA, CBCL trait anxiety, and WASI FSIQ). Second, declared attrition or missing-data notes: a full-text search of Materials and Methods, Results, Tables 1 and 2, Figures 1 through 3, and the Appendix found zero mention of participant exclusions, incomplete assessments, or sub-sample Ns. Third, whether the entire study actually analyzed 130 children: the grade-level SEMA comparison explicitly reports `t(160) = 0.585` (`N = 162`), confirming that different analyses used different effective sample sizes without documentation.

For `z = -1.10, p = 0.13`, we checked whether an undeclared one-tailed test explains the reported p-value: the one-tailed normal p-value is `0.135666`, which rounds to `0.14` rather than `0.13`, and no one-tailed hypothesis is stated for slope comparisons. For `t(126) = -1.45, p = 0.16`, a one-tailed test yields `p = 0.074772` and cannot produce `0.16`.

## Limitations & Scope of Verdict

This audit evaluated only the published JATS XML full text (`pmc_pmc3369194`), reported tables, and inline test statistics. Individual-level raw data, supplementary spreadsheets, figure coordinate digitization, and external citation-metadata sweeps were not available or within scope, and no regression raw standard errors or confidence intervals were reported for CI-algebra verification. The findings establish an undisclosed 31-to-32 participant sample-size reduction between cohort enrollment (`N = 162`) and all six focal achievement regressions (`df = 126` to `127`), alongside two non-decision-flipping p-value reporting drifts (`z = -1.10, p = 0.13` and `t(126) = -1.45, p = 0.16`). This report documents only verifiable numerical and reporting discrepancies in the published record.
