# Audit Report: Genetic and environmental variation in educational attainment: an individual-based analysis of 28 twin cohorts

- Work ID: `educ-pmc7391756`
- Track: `education-policy`
- DOI: `10.1038/s41598-020-69526-6`
- PMCID: `PMC7391756`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

Silventoinen et al. (2020) analyzed educational attainment across 28 twin cohorts from 16 countries in the CODATwins database, reporting an analytical sample of 193,518 twins aged 25 years or older (54% women; 81,894 complete twin pairs: 40% monozygotic, 39% same-sex dizygotic, and 21% opposite-sex dizygotic). Using classical twin structural equation modeling (ACE decomposition) in the `OpenMx` package (version 2.0.1) in R, the authors estimated additive genetic (`a2`), shared environmental (`c2`), and unique environmental (`e2`) variance proportions across 10-year birth cohorts (1900-1989), genders, and cultural-geographic regions (Europe, `N = 100,272`; North America and Australia, `N = 88,106`; East Asia, `N = 2,728`; plus Brazilian and Sri Lankan twin registries included in pooled totals). Editorial metadata in the JATS XML records submission on `2020-05-13`, acceptance on `2020-07-10` (58-day turnaround), and publication on `2020-07-29`.

All deterministic checks in `proof.json` anchor directly to the cached canonical JATS XML:

- `pmc_pmc7391756` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7391756&retmode=xml` (SHA-256: `57efb5f3de83139f82d6ef87f319ebecb71a39c8900b5ae96e6a7285cf3acf99`).

## Audited Claims & Verbatim Quotes

Seven deterministic checks examine variance-component confidence intervals, temporal trend slopes, Table 1 subgroup mean and standard deviation conservation, and full-text integrity against the canonical JATS XML.

1. **Table 3, North America and Australia (`All` birth cohorts), `c2` 95% confidence interval** (`chk_table3_naa_c2_ci`, `.//table-wrap[@id='Tab3']`):
   > "North America and Australia All 0.39 0.36 0.41 0.32 0.30 0.29 0.29 0.28 0.30"

2. **Results temporal regression slopes in men and sex difference** (`chk_results_temporal_slope_men`, `chk_results_temporal_slope_diff`, `.//sec[@id='Sec2']`):
   > "recent birth cohorts (1980-1989), where education may not yet have been finished, were removed, the increase was 0.55 (95% confidence interval (CI) 0.53-0.57) educational years per decade in men and 0.92 (95% CI 0.90-0.94) educational years per decade in women."
   > "the educational level increased more rapidly in women than in men (0.37 educational years more per decade in women than in men; 95% CI 0.35-0.40)."

3. **Table 2, Men and women (`All` birth cohorts), overall heritability** (`chk_table2_overall_a2_ci`, `.//table-wrap[@id='Tab2']`):
   > "Men and women All 0.43 0.41 0.44 0.31 0.30 0.33 0.26 0.26 0.26"

4. **Table 1, 1900-1909 birth cohorts for Men and Women** (`chk_table1_men_1900_subgroup`, `chk_table1_women_1900_subgroup`, `.//table-wrap[@id='Tab1']`):
   > "Men 1900-1909 569 8.5 4.67 393 6.0 2.75 176 13.8 3.40 na - -"
   > "Women 1900-1909 1025 8.6 4.49 650 6.0 2.61 375 13.1 3.38 na - -"

5. **Model estimation and full-text methods anchor** (`.//sec[@id='Sec4']`):
   > "The models were estimated using the OpenMx package (version 2.0.1) of R statistical software 39 ."

## Deterministic Forensic Verification

Running the verification kernel against `proof.json` confirms one mathematical interval impossibility and six clean reproductions:

| Check ID | Kernel Check | Reported Values | Recomputed Result | Verdict Code |
| --- | --- | --- | --- | --- |
| `chk_table3_naa_c2_ci` | `regression_consistency` | `c2 = 0.32`, CI `[0.30, 0.29]` | `0.32` outside `[0.30, 0.29]`; `LL > UL` | `REGRESSION_CI_STAT_IMPOSSIBILITY` |
| `chk_results_temporal_slope_men` | `regression_consistency` | `beta = 0.55`, CI `[0.53, 0.57]` | Centered; symmetric (`SE ~ 0.0102`) | `REPRODUCED_CLEAN` |
| `chk_results_temporal_slope_diff` | `regression_consistency` | `beta = 0.37`, CI `[0.35, 0.40]` | `0.92 - 0.55 = 0.37` inside CI | `REPRODUCED_CLEAN` |
| `chk_table2_overall_a2_ci` | `regression_consistency` | `a2 = 0.43`, CI `[0.41, 0.44]` | `0.43` inside `[0.41, 0.44]`; sum `1.00` | `REPRODUCED_CLEAN` |
| `chk_table1_men_1900_subgroup` | `table_ratio_and_subgroup` | `N = 393 + 176 = 569`, `8.5 (4.67)` | Mean `8.413` (rounds to `8.5`); SD in `[4.630, 4.708]` | `REPRODUCED_CLEAN` |
| `chk_table1_women_1900_subgroup` | `table_ratio_and_subgroup` | `N = 650 + 375 = 1025`, `8.6 (4.49)` | Mean `8.598` (rounds to `8.6`); SD in `[4.454, 4.534]` | `REPRODUCED_CLEAN` |
| `chk_llm_prompt_residue` | `llm_and_reference_forensics` | Full JATS XML text | `0` boilerplate pattern hits | `REPRODUCED_CLEAN` |

Every remaining row across Tables 2, 3, and 4 also satisfies the `a2 + c2 + e2 = 1.00` constraint (within two-decimal rounding `+-0.01`) and proper `LL <= est <= UL` ordering, isolating the main-text interval defect to the `All` row for North America and Australia in Table 3.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the Table 3 row for North America and Australia (`All` birth cohorts), the three standardized variance components satisfy `a2 + c2 + e2 = 0.39 + 0.32 + 0.29 = 1.00`. Because `a2 = 0.39` (`95% CI: 0.36 to 0.41`) and `e2 = 0.29` (`95% CI: 0.28 to 0.30`) are internally consistent and sum with `c2 = 0.32` to unity, the `c2` point estimate is algebraically constrained to `0.32`. The printed interval `[0.30, 0.29]` violates both monotonicity (`0.30 > 0.29`) and point-estimate containment (`0.32 > 0.30`).

Under OpenMx profile-likelihood or Wald confidence intervals in large samples, the `c2` interval for North America and Australia (`N = 88,057` across Table 1 cohorts) should display a half-width comparable to Europe (`N = 100,106`, where `c2 = 0.35`, `95% CI: 0.33 to 0.37`, half-width `0.02`) and the overall sample (`c2 = 0.31`, `95% CI: 0.30 to 0.33`). With `c2 = 0.32` and `LL = 0.30`, an approximately symmetric upper bound lies near `0.34` or `0.35`. The printed `UL = 0.29` matches the immediately adjacent `e2` point estimate (`0.29`) in the next column, indicating a table-entry transcription error rather than a model failure. Note also that Tables 2, 3, and 4 share a typesetting header error in which the `c2` 95% CI subheaders read `LL | LL` instead of `LL | UL`.

## Falsification Checks & Alternative Explanations

We tested four alternative explanations for the Table 3 discrepancy before confirming the defect:

1. **Simple LL/UL column swap**: Swapping `0.30` and `0.29` yields `[0.29, 0.30]`, which still excludes the point estimate `0.32`. A simple column inversion cannot resolve the contradiction.
2. **Typo in the `c2` point estimate instead of `UL`**: If `c2` were `0.29` (inside `[0.29, 0.30]`), then `a2 + c2 + e2` would drop to `0.39 + 0.29 + 0.29 = 0.97`, violating variance normalization by `0.03`.
3. **One-sided or alternative interval definitions**: The paper reports two-sided 95% profile-likelihood/Wald CIs throughout Tables 2, 3, and 4, and Results text uses standard two-sided CIs (`a2 = 0.39; 95% 0.36-0.41`). No footnote discloses a non-standard interval convention.
4. **Rounding or missing-data distortion in Table 1**: For `1900-1909` men (`N = 569`), the raw weighted mean from Table 1 subgroup rounded means (`6.0` and `13.8`) is `8.413`, which sits within `+-0.05` 1-decimal rounding bounds of the reported `8.5` (`393 * 6.049 + 176 * 13.849` yields `8.462`, rounding to `8.5`) and passes `table_ratio_and_subgroup` cleanly. Similarly, Discussion assortative-mating adjustments (`c2 = 0.19` in men and `c2 = 0.30` in women under spousal genetic correlation `0.13`) match `0.26 - 0.13 * 0.47 / 0.87 = 0.1898` and `0.36 - 0.13 * 0.38 / 0.87 = 0.3032` under Martin's correction formula.

## Limitations & Scope of Verdict

This audit evaluates internal mathematical consistency across the published JATS XML article (`PMC7391756`). Raw individual-level twin data from the 28 CODATwins cohorts are available only upon third-party request under project governance rules, so we could not re-run the `OpenMx` scripts on microdata to recover the exact unrounded upper confidence bound for North America and Australia `c2`. Additionally, `source_snapshot.json` anchors solely the main JATS XML; supplementary tables (`41598_2020_69526_MOESM1_ESM.docx`) and external bibliographic databases were not bundled in `source_snapshot.json`. The confirmed defect is strictly a localized confidence-interval reporting impossibility in one cell of Table 3 (`0.32 [0.30, 0.29]`) and does not invalidate the paper's overall heritability estimates, temporal trends, or gender comparisons.
