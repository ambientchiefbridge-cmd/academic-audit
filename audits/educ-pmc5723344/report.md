# Audit Report: The Impact of School Climate and School Identification on Academic Achievement: Multilevel Modeling with Student and Teacher Data

- Work ID: `educ-pmc5723344`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2017.02069`
- PMCID: `PMC5723344`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc5723344` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5723344&retmode=xml` (SHA-256: `8e52bcfef70d57425c858af3c6e62ae7574baaaface9642bddaa0cb58c8f9305`)

Maxwell, Reynolds, Lee, Subasic, and Bromhead (2017) analyzed linked survey and national standardized achievement records (2014 NAPLAN numeracy, reading, and writing scores) from `2,257` Grade 7 and 9 students (`1,115` males, `1,142` females; `51.5%` Grade 7, `48.5%` Grade 9) and `760` staff across `17` public high schools in the Australian Capital Territory. Student and staff school climate and school identification were measured on 7-point Likert scales (`SCASIM-St`, 38 items; `SCASIM-Sf`, 36 items), and staff perceptions were aggregated to school means and disaggregated to individual student records. Two-level multilevel structural equation models (MLR estimator in Mplus version 7) tested whether students' school identification mediated the link between student school climate perceptions and NAPLAN achievement, and whether staff school climate perceptions predicted student achievement. The article was received 30 April 2017, accepted 14 November 2017, and published 5 December 2017 (`turnaround_days = 198`) under handling editor Steve Myran.

## Audited Claims & Verbatim Quotes

Five deterministic checks in `proof.json` anchor directly to canonical JATS XML elements in `pmc_pmc5723344`:

- **Table 2 correlation matrix and missingness (`chk_01_table2_psd`)**:
  > "Table 2 Correlations among study variables, means, and standard deviations. Variables 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19" (`.//table-wrap[@id='T2']`)
  > "Numeracy — 2. Reading 0.77 ** — 3. Writing 0.62 ** 0.66 ** — 4. SVA 0.06 ** 0.02 0.07 ** — 5. AcaEmp 0.02 0.94 0.12 0.79 ** — 6. StdRel 0.11 ** 0.04 0.07 ** 0.69 ** 0.61 ** — 7. SfdRel 0.03 -0.01" (`.//table-wrap[@id='T2']`)
  > "0.06 ** 0.07 ** 0.03 0.07 ** -0.03 0.01 0.09 ** 0.16 ** 0.16 ** 0.33 ** 0.85 ** 0.81 ** — 18. SfAcaEmp 0.16 ** 0.15 ** 0.14 ** 0.07 ** 0.06 ** 0.08 ** 0.02 0.11 ** -0.59 ** 0.03 0.15 ** 0.37 **" (`.//table-wrap[@id='T2']`)
  > "The data missing rate was trivial with a maximum of 2.8-0.7% at average. Accordingly a multiple imputations method was employed" (`.//sec[@id='s9']`)
- **Table 2 Gender-Reading significance flag (`chk_02_table2_gender_reading_nhst`)**:
  > "10. Gender a -0.07 ** 0.04 ** 0.19 ** -0.01 -0.01 -0.02 -0.03 -0.02 -0.02 —" (`.//table-wrap[@id='T2']`)
  > "Parental education: below university degree coded 0, university degree or higher coded 1 . * p < 0.05 , ** p < 0.01 ." (`.//table-wrap[@id='T2']`)
- **Table 1 student school identification scale summary (`chk_03_table1_student_schid_grimmer`)**:
  > "Students School identification 4.71 1.44 -0.45 -4.1 0.94" / "Student N = 2,257; Staff N = 760; α = Cronbach's alpha ." (`.//table-wrap[@id='T1']`)
- **Tables 4 and 8 Model 5 staff school climate paths (`chk_04_table4_m5_sfschclim_nhst`, `chk_05_table8_m5_sfschclim_nhst`)**:
  > "SfSchClim — — 7.57 * 3.63 29.67 18.06" (`.//table-wrap[@id='T4']`)
  > "SfSchClim — — 21.21 * 8.55 41.68 † 22.59" (`.//table-wrap[@id='T8']`)
  > "† p < 0.10 ; * p < 0.05 ; ** p < 0.01(two-tailed tests) ." (`.//table-wrap[@id='T4']`)

## Deterministic Forensic Verification

1. **Table 2 Correlation Matrix PSD Feasibility (`chk_01_table2_psd` -> `CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY`)**:
   The published 19x19 Pearson correlation matrix in Table 2 (`N = 2,257`, reported to 2 decimal places except `0.036` and `0.039` in row 14) is not positive semi-definite. Its smallest raw eigenvalue is `-0.485039`. Dykstra alternating projections over the entire `+/-0.005` rounding box yield `min_eigenvalue_in_rounding_box = -0.461853`, and reaching any valid PSD correlation matrix requires an `L_inf` perturbation of at least `0.315476` (over 63 times the 2-decimal half-ULP). Exhaustive 3x3 principal-minor optimization finds seven infeasible 3-variable triples across two disjoint clusters: six triples involving `(Reading, AcaEmp) = 0.94`—most severely `(Reading, AcaEmp, SfdRel) = (0.94, -0.01, 0.81)` with `max_possible_det3_in_rounding_box = -0.52980175`, `(Reading, SVA, AcaEmp)` at `-0.45437625`, and `(Numeracy, Reading, AcaEmp)` at `-0.42431125`—and a seventh independent triple `(Grade, SfSfSdRl, SfAcaEmp) = (-0.03, -0.59, 0.85)` with `max_possible_det3_in_rounding_box = -0.02287225`.
2. **Table 2 Gender-Reading NHST Check (`chk_02_table2_gender_reading_nhst` -> `DECISION_P_MISMATCH`)**:
   Table 2 reports the correlation between student gender and NAPLAN reading as `0.04**` (`p < 0.01`). At `N = 2,257` (`df = 2,255`), `r = 0.04` corresponds to `t = 1.9008` and an exact two-tailed `p = 0.05743`, which crosses the `alpha = 0.01` threshold (and even exceeds `0.05`).
3. **Verified Clean Checks (`chk_03`, `chk_04`, `chk_05` -> `REPRODUCED_CLEAN`)**:
   - `chk_03_table1_student_schid_grimmer`: Table 1 student school identification (`N = 2,257`, 6 items on a 1-7 scale, `M = 4.71`, `SD = 1.44`) passes GRIMMER granularity checks (as do all remaining 9 scale rows in Table 1).
   - `chk_04_table4_m5_sfschclim_nhst`: In Table 4 Model 5 (numeracy), `SfSchClim` (`b = 7.57*`, `s.e. = 3.63`) yields `z = 2.0854`, two-tailed `p = 0.03703 < 0.05`, consistent with `*`.
   - `chk_05_table8_m5_sfschclim_nhst`: In Table 8 Model 5 (writing), `SfSchClim` (`b = 21.21*`, `s.e. = 8.55`) yields `z = 2.4807`, two-tailed `p = 0.01311 < 0.05`, consistent with `*`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Both Table 2 PSD violations isolate to two localized cells rather than global matrix discrepancy. Fixing `Reading-AcaEmp` alone from `0.94` to `0.04` (or `0.00`) still leaves the 19x19 matrix non-PSD (`min_eigenvalue = -0.08835` to `-0.08860`) because `Grade-SfAcaEmp = -0.59` conflicts with `SfSfSdRl-SfAcaEmp = 0.85` and `Grade-SfSfSdRl = -0.03`. Conversely, replacing both `(Reading, AcaEmp)` with `0.04` (which also matches the missing significance asterisk since `p = 0.0574 > 0.05` at `r = 0.04`) and `(Grade, SfAcaEmp)` with `-0.06` (consistent with a decimal-place shift from `-0.059` and matching the `-0.03` to `+0.02` Grade correlations of the other four staff scales) immediately restores strict positive semi-definiteness across all 19 variables (`min_eigenvalue = +0.02824`).

Secondary anomalies across the remaining tables follow similar localized transcription or copy-paste patterns:
- In Table 2, `AcaEmp-Writing = 0.12` omits `**` despite `p = 1.07e-8` (`t = 5.740`, `df = 2,255`).
- In Table 1, student school identification kurtosis is printed as `-4.1`, violating the mathematical lower bound for excess kurtosis (`kurtosis >= skew^2 - 2 = -1.7975` at `skew = -0.45`), consistent with a decimal shift from `-0.41`.
- In Table 8 Model 4 (writing), `StSchClim` is reported as `1.09** (s.e. = 0.03)` alongside `df = 78`, whereas `StSchClim` is `-6.769 (6.21)` in Model 3, `-6.90 (6.17)` in Model 5, and `-7.00 (6.15)` in Model 6. Every other Model 4 parameter (`Grade = 17.22**`, `Gender = 42.64**`, `Parental education = 30.07**`, `StSchId = 10.89*`, `StSchClimSchID = 1.08**`, `Indirect path = 11.83*`, `Level 2 Intercept = 300.12**`, `Within-school variance = 9703.72**`, `Between-school variance = 82.72`) is identical to Model 5 despite Model 5 adding `SfSchClim = 21.21* (8.55)`, and `1.09** (0.03)` matches the `StSchClim -> StSchId` slope (`1.08**-1.09**, s.e. = 0.03`) rather than a direct climate-to-writing slope. The Results text nevertheless cites `b = 1.09, p < 0.05` as evidence of partial mediation in writing.
- In Table 7, Model 1 prints `chi2 (df) = 0.01(0)**`, Model 2 prints `School size = 0.1 (0.03)` without asterisks (versus `0.01 (0.03)` in Models 1 and 3), and four models across Tables 4, 7, and 8 report `chi2` values (`1892.11(78)` in T4 M5, `2159.15(20)` in T7 M3, `1882.90(78)` in T8 M4, `1779.20(91)` in T8 M6) whose implied single-sample RMSEA values (`0.091` to `0.218`) diverge from the printed `0.03` to `0.05`, whereas the other 11 models match `sqrt((chi2 - df) / (df * 2256))` within `0.006`.

## Falsification Checks & Alternative Explanations

All required falsification tests for `CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY` and `DECISION_P_MISMATCH` were evaluated against the primary XML text:
- **Pairwise deletion / missingness**: Results explicitly confirm minimal missing data (`0.7%` average, `2.8%` maximum) imputed via Mplus multiple imputation, with Table 2 computed on the merged `N = 2,257` dataset. Even hypothetical 2.8% pairwise missingness cannot produce a `0.315476` `L_inf` distance to the PSD cone or a 3x3 determinant of `-0.52980175`.
- **Rounding tolerance**: Full Dykstra projection across `[r - 0.005, r + 0.005]` confirms `min_eigenvalue_in_rounding_box = -0.461853`. For `Gender-Reading = 0.04**`, even at the upper rounding bound `r = 0.045` (`t = 2.139`, `df = 2,255`), two-tailed `p = 0.0325` and one-tailed `p = 0.0163` still fail `p < 0.01`.
- **Tailedness, sample size, and clustering**: Table footnotes specify two-tailed tests (`† p < 0.10; * p < 0.05; ** p < 0.01`). Any smaller pairwise `N` or cluster design effect adjustment (`DEFF > 2`) increases `p` further above `0.05743` rather than bringing it below `0.01`.

## Limitations & Scope of Verdict

This audit verified the JATS full-text XML (`PMC5723344`), Tables 1-8, and inline statistical text. Individual-level raw survey and NAPLAN records, Mplus syntax/output files, and the external DOCX supplement (`Table1.DOCX` containing the staff CFA) were not executed or inspected. Because the core multilevel SEM models operate on latent climate/identification measurement models rather than the bivariate summary table alone, the Table 2 PSD errors and Table 2 `Gender-Reading` star discrepancy do not by themselves invalidate the verified staff-climate slopes in Models 5 of Tables 4 and 8, though the Table 8 Model 4 anomaly directly affects the reported partial-mediation claim for writing. All findings reflect deterministic arithmetic and reporting checks without inference regarding intent.
