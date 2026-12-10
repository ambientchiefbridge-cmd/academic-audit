# Audit Report: The Importance of Students' Motivation for Their Academic Achievement - Replicating and Extending Previous Findings

- Work ID: `educ-pmc6685139`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2019.01730`
- PMCID: `PMC6685139`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc6685139` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6685139&retmode=xml` (SHA-256: `bfa79210e435b0c9a6764503bc0852c1aa01c4f760cd78729ca45c9c1cbc4bff`)

Steinmayr et al. (2019) examined how domain-specific motivational constructs (ability self-concept, task values, learning goals, performance-approach goals, performance-avoidance goals, work avoidance, hope for success, and fear of failure), domain-matched intelligence scores, and prior grades predict subsequent academic grades across three domains: school in general (GPA), math, and German. The sample comprised `N = 345` 11th and 12th grade students (200 girls, 145 boys; mean age 17.48 years, SD = 1.06) from two German Gymnasium schools tested in 2013, with report-card grades collected 3 months before (`t0`) and 4 months after (`t2`) testing. The article was received on 2019-04-05, accepted on 2019-07-11, and published on 2019-07-31 in *Frontiers in Psychology* (handling editor: Daniel Danner; 97-day editorial turnaround). All verification checks in this audit anchor directly to the canonical PMC JATS XML record `pmc_pmc6685139`.

## Audited Claims & Verbatim Quotes

In Materials and Methods (`sec[@id='S2']`), the authors specify the sample, multi-item scales, and relative weight analysis framework:

> "A sample of 345 students was recruited from two German schools attending the highest academic track (Gymnasium)."

> "We conducted relative weight analyses to predict students' academic achievement separately in math, German, and school in general. ... The rescaled relative weight of a predictor can easily be transformed into the percentage of variance that is uniquely explained by this predictor when dividing the relative weight of the specific predictor by the total variance explained by all predictors in the regression model (R2)."

Table 1 reports means, standard deviations, and Cronbach alphas for `N = 345` students (e.g., School ASC: `M = 3.53`, `SD = 0.54`, `alpha = 0.82` across 4 items on a 1 to 5 scale). Tables 2, 3, and 4 report the 11x11 Pearson intercorrelation matrices for School, Math, and German (`N = 345`), with footnote thresholds `r >= |0.11|, p < 0.05`, `r >= |0.14|, p < 0.01`, and `r >= |0.17|, p < 0.001`. Key excerpted rows from Tables 2, 3, 4, and 5 include:

> Table 2 (`table-wrap[@id='T2']`): "Motivation in school Task values LG P-AgG P-AvG WA ... ASC 0.45 0.41 0.00 0.29 -0.27 ... Task Values 0.57 0.10 0.36 -0.41 ... LG 0.09 0.36 -0.42 ... P-ApG 0.59 0.00 0.29 0.14 -0.05 0.15 0.11 P-AvG 0.33 0.03 0.42 -0.02 -0.03 -0.04"

> Table 3 (`table-wrap[@id='T3']`): "Numerical -0.27 0.22 Math Gt0 0.72 Math Gt2 — N = 345."

> Table 4 (`table-wrap[@id='T4']`): "Motivation in German Task values LG P-AgG P-AvG WA ... ASC 0.68 0.58 -0.01 0.38 -0.36 ... Task Values 0.70 0.08 0.45 -0.37 ... LG 0.06 0.47 -0.47 ... P-ApG 0.55 -0.09 0.44 -0.01 -0.05 0.20 0.23 P-AvG 0.26 0.11 0.34 0.02 -0.01 -0.03"

> Table 5 (`table-wrap[@id='T5']`): "Explained variance R2: Model 1 (GPA 0.303, Math 0.418, German 0.259); Model 2 (GPA 0.344, Math 0.419, German 0.284); Model 3 (GPA 0.726, Math 0.572, German 0.585)."

## Deterministic Forensic Verification

Eight deterministic kernel checks were executed against `pmc_pmc6685139` (`proof.json`):

1. `chk_table4_german_psd` (`correlation_matrix_forensics`, mode `psd_feasibility` -> `CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY`): The published 11x11 German correlation matrix in Table 4 (`decimals = 2`) is non-positive-semidefinite. Its raw minimum eigenvalue is `-0.153419`. Across the full `+/- 0.005` 2-decimal rounding box via Dykstra alternating projections, the minimum eigenvalue remains `-0.116932`, and the minimum L-infinity perturbation required to reach the PSD cone is `0.05155` (more than ten times the `0.005` half-ULP rounding bound).
2. `chk_table2_school_m1_ols` (`correlation_matrix_forensics`, mode `ols_reconstruction` -> `CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY`): Closed-form OLS reconstruction (`R_XY^T R_XX^-1 R_XY`) from Table 2 for School Model 1 (8 motivational predictors predicting `GPAt2`, `N = 345`) yields `R2 = 2.166133`, with a feasible rounding-box interval of `[0.611188, 0.999998]`, contradicting Table 5's reported `R2 = 0.303`.
3. `chk_table2_school_m2_ols` (`correlation_matrix_forensics`, mode `ols_reconstruction` -> `CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY`): For School Model 2 (8 motivational predictors plus general intelligence `g`), OLS reconstruction from Table 2 yields `R2 = 2.669191` (feasible interval `[0.612888, 1.0]`), contradicting Table 5's reported `R2 = 0.344`.
4. `chk_table3_math_m3_ols` (`correlation_matrix_forensics`, mode `ols_reconstruction` -> `CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY`): For Math Model 3 (all 10 predictors predicting `Math Gt2`), closed-form OLS reconstruction from Table 3 yields `R2 = 0.83285` (feasible interval `[0.760323, 0.965766]`), exceeding Table 5's reported `R2 = 0.572` by `+0.261`.
5. `chk_table3_math_psd` (`correlation_matrix_forensics`, mode `psd_feasibility` -> `REPRODUCED_CLEAN`): Table 3 (Math, 11x11) is positive-definite as printed (`min_eigenvalue_raw = 0.028921`, `0.0` required perturbation).
6. `chk_table3_math_m1_ols` (`correlation_matrix_forensics`, mode `ols_reconstruction` -> `REPRODUCED_CLEAN`): Math Model 1 OLS reconstruction yields `R2 = 0.42027` (feasible interval `[0.406754, 0.438925]`), consistent with Table 5's `0.418` (and Math Model 2 likewise gives `0.421243` vs `0.419`).
7. `chk_table1_asc_school_grimmer` (`grimmer` -> `REPRODUCED_CLEAN`): Table 1 School Ability Self-Concept (`N = 345`, 4 items on a 1 to 5 scale, `M = 3.53`, `SD = 0.54`) passes exact GRIM and GRIMMER granularity and parity constraints.
8. `chk_nhst_table2_r011` (`nhst` -> `REPRODUCED_CLEAN`): At `N = 345` (`df = 343`), `r = 0.11` yields exact two-tailed `p = 0.041157 < 0.05`, confirming the Table 2 to 4 significance threshold.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two distinct table-formatting errors explain all confirmed matrix and regression discrepancies:

1. **Transposed `P-ApG` / `P-AvG` entries in rows 1 to 3 of Tables 2 and 4:** In both Table 2 (School) and Table 4 (German), the column header `P-ApG` is misprinted as `P-AgG`, and in the first three rows (`ASC`, `Task Values`, `LG`) the values under `P-AgG` (`P-ApG`) and `P-AvG` are swapped. In Table 2 rows 4 to 5, `P-ApG` correlates positively with `HfS` (`0.29`) and `GPAt0`/`GPAt2` (`0.15`/`0.11`), while `P-AvG` correlates with `FoF` (`0.42`) and `WA` (`0.33`) and near zero with GPA (`-0.03`/`-0.04`), yet rows 1 to 3 assign `0.00, 0.10, 0.09` to `P-AgG` and `0.29, 0.36, 0.36` to `P-AvG`. Swapping those three cell pairs in Table 2 raises the minimum 11x11 eigenvalue from `-0.0181` to `+0.1569` and brings OLS `R2` to `0.3047` (Model 1, feasible `[0.2949, 0.3171]` vs reported `0.303`), `0.3514` (Model 2, `[0.3381, 0.3685]` vs `0.344`), and `0.7257` (Model 3, `[0.7122, 0.7434]` vs `0.726`). Applying the identical three-cell swap in Table 4 (`ASC`: `-0.01/0.38`, `Task Values`: `0.08/0.45`, `LG`: `0.06/0.47`) eliminates non-PSD (`min_eigenvalue` rises from `-0.1534` to `+0.2309`) and brings German OLS `R2` to `0.2609` (`[0.2524, 0.2707]` vs `0.259`), `0.2817` (`[0.2707, 0.2947]` vs `0.284`), and `0.5782` (`[0.5659, 0.5944]` vs `0.585`). In addition, Table 5 itself swaps the `%` share cells for `P-ApG` and `P-AvG` in German Model 1 (`RW = 0.015 / 0.004` printed as `1.4% / 5.7%` instead of `5.8% / 1.5%`) and School Model 3 (`RW = 0.003 / 0.001` printed as `0.2% / 0.5%` instead of `0.4% / 0.1%`).
2. **Sign inversion on `Numerical x Math Gt0` in Table 3:** Table 3 prints `r(Numerical, Math Gt0) = -0.27` while `r(Numerical, Math Gt2) = +0.22` and motivational predictors correlate positively with both. Flipping `-0.27` to `+0.27` raises the 11x11 minimum eigenvalue from `+0.0289` to `+0.1692` and shifts Model 3 OLS `R2` from `0.8329` to `0.5693` (feasible `[0.5538, 0.5909]`), matching Table 5's `0.572`.

## Falsification Checks & Alternative Explanations

Before confirming any discrepancy, three alternative explanations were tested and ruled out:

- **Pairwise missingness or subgroup deletion:** Full-text search of `PMC6685139_fullText.xml` returned zero occurrences of `missing`, `pairwise`, `listwise`, `deletion`, `imputation`, `excluded`, or `dropped`. All four descriptive and correlation tables explicitly state `N = 345`.
- **Two-decimal rounding drift:** Dykstra PSD projection and L-BFGS-B optimization across every entry's `+/- 0.005` rounding box confirmed that Table 4's non-PSD (`min_eigenvalue_in_rounding_box = -0.116932`), Table 2's OLS blow-up (`R2 >= 0.611`), and Table 3 Model 3's `R2` inflation (`[0.7603, 0.9658]`) cannot result from 2-decimal rounding.
- **Relative weights vs OLS total `R2`:** In Johnson and LeBreton's (2004) relative weight decomposition, orthogonalized predictors span the same subspace as the original predictors, so the sum of relative weights equals OLS `R2` identically. Thus Table 5's `R2` totals cannot legitimately diverge from closed-form OLS `R2` on the underlying sample correlation matrix. Moreover, recomputing Johnson relative weights on the counterfactual-corrected matrices reproduces Table 5's weights across all three domains.

## Limitations & Scope of Verdict

This audit covers the canonical PMC JATS XML (`pmc_pmc6685139`), specifically Table 1 descriptive statistics, the 11x11 correlation matrices in Tables 2 to 4, the relative weight totals and percentages in Table 5, and the significance threshold annotations. Raw participant microdata were not publicly deposited (the Data Availability statement notes data are available on request to the corresponding author), and no supplementary spreadsheets or code repositories were linked in the article. Accordingly, the findings establish exact mathematical and typesetting inconsistencies between the published correlation tables (Tables 2 to 4) and the reported regression variance totals (Table 5), while indicating through counterfactual reconstruction that the underlying relative weight analyses in Table 5 are consistent with corrected matrices rather than the printed correlation entries.
