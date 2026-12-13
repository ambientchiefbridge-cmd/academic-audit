# Audit Report: Burnout and Mental Health Problems in Biomedical Doctoral Students

- Work ID: `educ-pmc6755223`
- Track: `education-policy`
- DOI: `10.1187/cbe.18-09-0198`
- PMCID: `PMC6755223`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc6755223` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6755223&retmode=xml` (SHA-256: `f28af10c7bcec0aa003f77f556d2e7a999f4b8048ae287e0486d018801ab8128`)

Nagy et al. (2019) conducted a cross-sectional pilot study of `N = 69` biomedical doctoral students (12% of enrolled biomedical doctoral students at a southeastern U.S. school of medicine). Participants completed structured clinical interviews (SCID-5-RV and SCID-5-PD) and self-report questionnaires covering burnout (Modified School Burnout Inventory, SBI), depressive symptoms (PHQ-9), functional impairment (WSAS), employment opportunity appraisal (EOI), graduate program climate (GPCS), research training environment quality (RTES-R), treatment history (THI-M), and academic demographics including scholarly productivity. The article was received on `2018-09-27`, accepted on `2019-03-07`, and published in 2019 (`turnaround_days = 161`) under handling editor Diane K. O'Dowd. All tables, text passages, and statistical claims verified in this report are anchored to the canonical JATS XML record `pmc_pmc6755223`.

## Audited Claims & Verbatim Quotes

We audited 11 primary deterministic checks spanning contingency percentages, GRIM/GRIMMER/SPRITE integer-moment feasibility, NHST correlation and regression F-tests, and 13-variable correlation matrix and OLS reconstruction:

1. **Table 5 & Results prose (past-year mental health service use)**:
   > "Table 5 represents a detailed description of mental health service use. We found that ∼34.4% ( n = 22) of our total participant sample ( n = 69) and 46.9% ( n = 15) of participants who had any current psychiatric disorder ( n = 32) reported" (`.//body`)
   > "Total sample 69 34.4% Subsample: any past year clinical diagnosis 32 46.9%" (`.//table-wrap[@id='T5']`)

2. **Table 3 (lifetime GAD prevalence and zero-missing-data statement)**:
   > "GAD 18.8 (13) 23.5 (16) 3.1 5.7 4.1" (`.//table-wrap[@id='T3']`)
   > "Regarding missing data, all study participants ( N = 69) completed the clinical assessment, and thus none of the variables presented herein contain missing data. The percentages presented for our sample are out of a denominator of 69." (`.//table-wrap[@id='T3']`)

3. **Table 7 & Methods (scholarly productivity mean, SD, and regression sample size)**:
   > "Scholarly productivity 0-55 8.56(8.25) 2.859 13.807 0.15 0.001 0.769 0.000" (`.//table-wrap[@id='T7']`)
   > "overall scholarly productivity (i.e., sum of manuscript productivity, conference presentations, and fellowship submissions). For our scholarly productivity variable, we gave each product equal weight (regardless of type)" (`.//body`)
   > "the total variance (i.e., adjusted R 2 ) explained by model 2 as a whole was 66.5%, F (12, 56) = 12.26, p < 0.05, R 2 change = 0.667, AIC = 267.839." (`.//body`)

4. **Results prose correlations (`p < 0.001` vs Table 6 `p < 0.01` markers)**:
   > "Having a lifetime clinical diagnosis was associated with thoughts related to dropping out ( r S = 0.32, p < 0.001)" (`.//body`)
   > "and research training environment quality ( r S = -0.31, p < 0.001)." (`.//body`)
   > "*Correlation is significant at the p < 0.05 level (two-tailed). **Correlation is significant at the p < 0.01 level (two-tailed)." (`.//table-wrap[@id='T6']`)

5. **Verified clean anchors (hierarchical regression F-tests, Table 6 correlations, Table 8 regression, and Table 7 burnout/PHQ-9 distributions)**:
   > "explaining 1.4% of the variance (i.e., adjusted R 2 ) in burnout, F (3, 65) = 1.32, p = 0.28, Akaike information criterion (AIC) = 334.65." (`.//body`)
   > "Burnout 9-53 28.77(11.07) ... Depression severity 0-23 4.64(4.87)" (`.//table-wrap[@id='T7']`)

## Deterministic Forensic Verification

Deterministic re-execution of the 11 kernel checks yields five confirmed discrepancies and six clean reproductions:

- **`chk_01_table5_service_use_contingency` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Both the prose (`n = 22` of `n = 69`) and Table 5 (`Sample size (N) = 69`) report `34.4%` past-year mental health service use. However, `22 / 69 = 31.884%` (`31.9%`), differing by `2.5` percentage points from `34.4%`.
- **`chk_02_table3_gad_lifetime_contingency` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Table 3 reports lifetime GAD prevalence as `23.5% (16)` out of a declared complete denominator of `N = 69`. Exact division gives `16 / 69 = 23.188%` (`23.2%`), not `23.5%`. All other Table 3 percentages match integer counts divided by `69`.
- **`chk_03_table7_productivity_grim` (`ARITHMETIC_IMPOSSIBILITY`)**: Scholarly productivity is defined as an unweighted sum of discrete items (manuscripts, conference presentations, fellowship submissions) with integer range `0–55` and `N = 69` (confirmed by Model 2 residual degrees of freedom `F(12, 56)`, where `12 + 56 + 1 = 69`). Under `N = 69`, integer sums `590` and `591` produce means `8.5507` (`8.55`) and `8.5652` (`8.57`); no whole-number sum divided by `69` rounds to `8.56`.
- **`chk_04_nhst_lifetime_dx_dropout_r` & `chk_05_nhst_current_dx_training_r` (`MINOR_NHST_DRIFT`)**: For `N = 69` (`df = 67`, two-tailed), `rS = 0.32` gives `t = 2.7646`, `p = 0.00735`, and `rS = -0.31` gives `t = -2.6687`, `p = 0.00954`. Both exceed the narrative claim `p < 0.001` by `0.00635` and `0.00854` respectively, though neither flips statistical significance at `alpha = 0.05`. Four additional correlations in the same paragraph (`r = -0.32`, `r = -0.34`, `r = -0.35`, `r = -0.36`) likewise report `p < 0.001` where exact two-tailed `p`-values are `0.00735`, `0.00426`, `0.00320`, and `0.00238`.
- **Clean checks (`REPRODUCED_CLEAN`)**: Hierarchical regression Model 1 (`F(3, 65) = 1.32`, exact `p = 0.2755`, reported `0.28`) and Model 2 (`F(12, 56) = 12.26`, `p < 1e-10`, reported `< 0.05`) match their stated `df` for `N = 69`. The 13x13 Table 6 correlation matrix is strictly positive semi-definite (`minimum eigenvalue = 0.194508`). Closed-form OLS reconstruction from Table 6 reproduces Model 2 standardized `Beta` coefficients and `R2 = 0.7132` (feasible rounding box `[0.6885, 0.7426]` vs implied `0.724`). Table 7 `Burnout` (`M = 28.77, SD = 11.07`) passes GRIMMER (`sum = 1985`), and `Depression severity` (`M = 4.64, SD = 4.87`) passes SPRITE-MILP.

Additional cross-checks identified three structural discrepancies outside the automated check schemas: (1) Table 3 reports `Feeding and eating` past-year prevalence as `5.8% (4)` but lifetime prevalence as `2.9% (2)`, even though past-year cases are a subset of lifetime cases; (2) Table 7 reports `Burnout` observed range `9–53` alongside `Exhaustion` `9–24`, `Cynicism` `3–18`, and `Inadequacy` `2–12`, yet the sum of subscale minimums (`9 + 3 + 2 = 14`) exceeds the reported total minimum (`9`); and (3) Results prose swaps the correlation labels for current (`rS = 0.37`) and lifetime (`rS = 0.51`) psychiatric diagnoses with burnout relative to Table 6 (`5 = lifetime: 0.37`, `6 = current: 0.51`) and Table 8 (`0.37` and `0.52`), and writes `B = -0.36` for employment opportunities in text versus `-0.35` in Table 8.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the three arithmetic discrepancies, a consistent counterfactual pattern of undisclosed denominator shifts explains the observed values. In Table 5, `22 / 64 = 34.375%` rounds to `34.4%`, suggesting that 5 of the 69 participants lacked valid past-year service-use responses on the THI-M. That 5-case drop aligns with the Table 5 subsample denominators relative to Table 3: any current diagnosis drops from `34` (excluding PDs) or `36` (including PDs) to `32`; past-year mood disorder drops from `10` to `6`; and past-year anxiety disorder drops from `22` to `21`. However, both the Table 5 row label and the Results prose retained `N = 69` instead of `N = 64`. In Table 3, `16 / 68 = 23.529%` rounds to `23.5%`, indicating a single-case denominator discrepancy (`68` vs `69`) or rounding/transcription error on the lifetime GAD row.

For scholarly productivity in Table 7, `M = 8.56` is feasible if `N = 68` (`582 / 68 = 8.5588`) or `N = 64` (`548 / 64 = 8.5625`), or if the true sum over `N = 69` was `590` (`8.55`) or `591` (`8.57`). For the six `p < 0.001` prose claims, Table 6 itself flags all six correlations with `**` (`p < 0.01`), indicating that the `**` footnote marker was misread as `p < 0.001` rather than `p < 0.01` when drafting the Results text.

## Falsification Checks & Alternative Explanations

We systematically evaluated benign alternative explanations before confirming each finding:

- **One-tailed vs. two-tailed testing and rounding bounds for NHST**: Table 6 explicitly specifies two-tailed significance tests (`*p < 0.05`, `**p < 0.01`). Even under a hypothetical one-tailed test and maximum `+/-0.005` correlation rounding (`|r| = 0.315` or `0.325`), exact `p` remains `>= 0.0032`, never reaching `p < 0.001`.
- **Pairwise vs. listwise missingness for Scholarly Productivity**: Model 2 (`F(12, 56)`) enters `Productivity` as a predictor and retains `df_total = 12 + 56 = 68` (`N = 69`), establishing complete data for all 69 participants under default SPSS listwise deletion. No fractional item weighting was used; Methods explicitly specifies equal weights (`1`) per scholarly product.
- **Scale bounds and composite scoring**: All other continuous scales in Table 7 (`Burnout`, `Exhaustion`, `Cynicism`, `Inadequacy`, `Depression severity`, `Program climate`, `Research training environment`, `Employment opportunities`, and `Functional impairment`) pass GRIM and GRIMMER at `N = 69`, and the subscale means (`12.61 + 8.74 + 7.42 = 28.77`) sum exactly to the total burnout mean.
- **Disclosed missing data in Table 3 and Table 5**: Table 3 Footnote `a` explicitly rules out missing clinical-assessment data (`denominator of 69`), and Table 5 contains no footnotes disclosing exclusions from the `N = 69` total sample.

## Limitations & Scope of Verdict

This audit relies solely on the canonical JATS XML article (`PMC6755223`); the referenced supplemental material containing individual survey items was not bundled in the canonical XML cache, and raw participant-level SPSS data were not publicly deposited. Consequently, we could not re-execute the primary regression or inspect individual THI-M missingness patterns directly, and the reported discrepancies reflect summary-level arithmetic and internal text-table inconsistencies rather than raw-data inspection. None of the verified discrepancies overturn the study's overall regression model (`F(12, 56) = 12.26`) or primary `alpha = 0.05` significance conclusions.
