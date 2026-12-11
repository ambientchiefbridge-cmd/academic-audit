# Audit Report: Might School Performance Grow on Trees? Examining the Link Between “Greenness” and Academic Achievement in Urban, High-Poverty Schools

- Work ID: `psyc-pmc6168033`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2018.01669`
- PMCID: `PMC6168033`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc6168033` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6168033&retmode=xml` (SHA-256: `23172d770a85d932a836ab07ae10cff17e84503e14788f42129911d4b60682e6`)

Kuo, Browning, Sachdeva, Lee, and Westphal (2018) conducted a cross-sectional observational study of 318 neighborhood-serving Chicago Public Elementary Schools from the 2009–2010 academic year (395 schools with complete data, excluding 27 without a schoolyard, 10 non-neighborhood schools, 25 non-primary schools sharing a catchment, and 15 multivariate outliers). Using 1 m2 LiDAR and NAIP land-cover data across three geographic zones (School = school property plus 25 m buffer; Neighborhood = remaining attendance catchment; Catchment = union of School and Neighborhood), the authors examined bivariate correlations (Table 2) and generalized linear mixed models with 9 community-side random intercepts (Table 4) predicting third-grade ISAT reading and math pass percentages. The JATS front matter records submission on 2017-10-14, acceptance on 2018-08-20 (310-day turnaround), and publication on 2018-09-25, handled by editor Ana Lucia Pereira.

## Audited Claims & Verbatim Quotes

In Table 1 (`N = 318 for all variables`), the authors report descriptive statistics for greenness and socioeconomic covariates:

> "Catchment trees ∗ (0-100) 0-37.07 12.20 ± 6.99 School trees ∗ (0-100) 2.09-44.70 20.01 ± 7.93 Neighborhood trees ∗ (0-100) 4.33-54.03 19.36 ± 7.43" (`pmc_pmc6168033`, `.//table-wrap[@id='T1']`)

> "%Free lunch eligible (0-100) 10.04-100 88.15 ± 18.95 %Non-White (0-100) 20-100 90.44 ± 17.97" (`pmc_pmc6168033`, `.//table-wrap[@id='T1']`)

In Table 3 and the corresponding Results prose, the authors report School Trees across Disadvantage quartiles:

> "Disadvantage quartiles Range of %school tree cover Mean of %school tree cover Least (64% free lunch eligible, 65% non-White) 0-37% 16% Second (93%, 97%) 0-31% 12% Third (97%, 99%) 0-26% 11% Most Disadvantaged (99%, 100%) 0-26% 9%" (`pmc_pmc6168033`, `.//table-wrap[@id='T3']`)

> "In the most disadvantaged quartile, School Trees (the percentage of the schoolyard and surrounding 25 m buffer covered by tree canopy) ranged from 0 to 26%, with a mean of 9%;" (`pmc_pmc6168033`, `.//body`)

In Table 2 and the Results screening paragraph, the authors report bivariate Pearson correlations and exclude covariates from Table 4 models:

> "2 Math performance 0.87 0.18 0.35 0.18 -0.02 0.05 -0.03 -0.72 0.08 0.13 -0.03 0.09" (`pmc_pmc6168033`, `.//table-wrap[@id='T2']`)

> "0.113 < |x|≤ 0.149 corresponds to p < 0.05, two-tailed." (`pmc_pmc6168033`, `.//table-wrap[@id='T2']`)

> "Also, Number of Students was only marginally related to math performance and %Bilingual was only marginally related to reading performance. Subsequently, neither of these were considered in subsequent analyses. In summary, we only considered Disadvantage in future analyses since other predictors were not statistically significantly related to academic performance." (`pmc_pmc6168033`, `.//body`)

## Deterministic Forensic Verification

Six deterministic checks in `proof.json` evaluate the canonical JATS XML record:

1. `chk_table3_school_tree_conservation` (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`) tests Table 3's four Disadvantage quartile means for `%school tree cover` (`16%, 12%, 11%, 9%`) across `N = 318` (`n = 80, 79, 80, 79`) against Table 1's reported `School trees` full-sample mean (`20.01%`). The kernel computes an implied weighted mean of `12.009%` and flags a `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` with an `8.00057` percentage-point discrepancy exceeding the maximum integer-rounding tolerance (`1.0` percentage point). Every quartile minimum (`0%`) and maximum (`37%`) in Table 3 also falls outside Table 1's `School trees` range (`2.09-44.70%`), while matching Table 1's `Catchment trees` row (`0-37.07%`, mean `12.20%`).
2. `chk_nhst_math_num_students_r013` (`nhst`) tests Table 2's reported correlation `r = 0.13` (`N = 318`, `df = 316`) between Math performance and Number of students against the Results text classification as marginal and non-significant (`p > 0.05`). Exact Student-t conversion yields `t = 2.3307` and two-tailed `p = 0.020398 < 0.05`, confirming `DECISION_P_MISMATCH`.
3. Four independent control checks reproduce cleanly (`REPRODUCED_CLEAN`): `chk_table3_disadvantage_controls_clean` verifies Table 3's `%Free lunch eligible` quartile means (`64%, 93%, 97%, 99%`) yield a weighted mean of `88.201%` matching Table 1 (`88.15%`); `chk_table2_corr_matrix_psd_clean` verifies Table 2's 13x13 correlation matrix is positive semi-definite within 2-decimal rounding (`min_linf_perturbation_to_psd = 0.001329 <= 0.005`); `chk_nhst_school_trees_disadvantage_clean` verifies `r = -0.40` (`df = 316`) gives `p = 1.21e-13 < 0.001`; and `chk_editorial_timeline_clean` confirms the 310-day review chronology is valid.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk_table3_school_tree_conservation`, sensitivity across rounding bounds (`+-0.5` percentage points per integer quartile mean) limits the implied overall mean from Table 3 to `[11.51%, 12.51%]` under equal-size quartiles (`80, 79, 80, 79`). Even if tied `%Disadvantaged` scores shifted quartile counts unevenly, no convex combination of `(16, 12, 11, 9)` can exceed `16.5%`, leaving at least a `3.51` percentage-point deficit below `20.01%`. To reproduce Table 1's `School trees` mean (`20.01%`), the four quartile means in Table 3 would need to average approximately `20.0%` (around 8 percentage points higher per quartile) and contain zero observations at `0%` (since Table 1 reports minimum `2.09%`). Conversely, Table 3's values (`12.01%`, range `0-37%`) match Table 1's `Catchment trees` row (`12.20%`, range `0-37.07%`). Separately, Table 1's `Catchment` rows (`12.20%` trees, min `0%`; `17.17%` grass, min `0%`) cannot arise as the area-weighted union of `School` (`20.01%` trees, min `2.09%`; `18.25%` grass, min `2.36%`) and `Neighborhood` (`19.36%` trees, min `4.33%`; `22.19%` grass, min `5.26%`), because a convex combination cannot lie strictly below both components' minima and means.

For `chk_nhst_math_num_students_r013`, across the full 2-decimal rounding interval `r in [0.125, 0.135]` at `N = 318` (`df = 316`), two-tailed `p` spans `[0.0160, 0.0258]`, remaining strictly below `alpha = 0.05`. Reproducing `p >= 0.05` would require either `|r| <= 0.1100` at `N = 318` or an undisclosed subsample of `N <= 227` at `r = 0.13`.

## Falsification Checks & Alternative Explanations

We evaluated four benign alternative explanations:

- **Undisclosed missing data in Table 3:** Table 1 explicitly states `N = 318 for all variables`, and the Methods confirm complete data for all 318 schools. Moreover, our positive-control check on Table 3's `%Free lunch eligible` (`88.20%` vs `88.15%`) and `%Non-White` (`90.20%` vs `90.44%`) proves Table 3 partitions the same 318 schools.
- **Simple two-row label swap in Table 1:** Swapping the `Catchment` and `School` labels in Table 1 reconciles `School trees` with Table 3, yet leaves `Catchment grass` (`18.25 ± 8.49`) incompatible with `Neighborhood grass` (`22.19 ± 6.67`) given their Table 2 correlation `r = 1.0` and ~98.2% spatial overlap (`1,482,445 / 1,509,594 m2`).
- **One-tailed or multiple-testing adjustment for `r = 0.13`:** One-tailed testing halves `p` to `0.0102`, reinforcing significance, and the manuscript mentions no Bonferroni or alpha adjustment; Table 2's own footnote specifies `0.113 < |x| <= 0.149` corresponds to `p < 0.05, two-tailed`.
- **Table 2 correlation matrix instability:** Eigenvalue inspection confirms the negative raw eigenvalues (`-0.001367`, `-0.001056`) reflect rounding `r = 0.999` to `1.00` and resolve within `0.001329` (`< 0.005`).

## Limitations & Scope of Verdict

This audit relies exclusively on the canonical JATS XML full text (`pmc_pmc6168033`) and its embedded tables and prose; raw school-level geospatial or ISAT microdata and the supplemental VIF sheet (`Data_Sheet_1.docx`) were not archived in the cache and were not executed. Accordingly, the Table 4 generalized linear mixed model coefficients (`Neighborhood trees` `beta = -1.59, SE = 0.82` for math; `beta = -0.45, SE = 0.76` for reading) cannot be deterministically reconstructed without the 9-side random-effect covariance structure and interaction terms, and are left out of the confirmed defects. Within these strict bounds, the Table 1 versus Table 3 tree-cover subgroup conservation violation and the Table 2 versus Results text significance-decision contradiction for `r = 0.13` are deterministically verified from the published tables and text without implying personal intent.
