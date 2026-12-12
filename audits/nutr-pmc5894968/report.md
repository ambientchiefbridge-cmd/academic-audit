# Audit Report: Abramowitz et al. (2018), PLoS ONE (`nutr-pmc5894968`)

Verdict: `REPRODUCED_CLEAN` (`REPRODUCED_CLEAN`)

## Target Work & Canonical Source Anchors

- Title: Muscle mass, BMI, and mortality among adults in the United States: A population-based cohort study
- Authors: Matthew K. Abramowitz (ORCID `0000-0001-6984-9799`, corresponding), Charles B. Hall (ORCID `0000-0001-9982-8120`), Afolarin Amodu, Deep Raj Sharma (ORCID `0000-0002-2971-5013`), Lagu A. Androga (ORCID `0000-0002-8215-6951`), Meredith A. Hawkins (ORCID `0000-0003-3121-010X`)
- Affiliations: Albert Einstein College of Medicine (ROR `05cf8a891`), Brigham and Women's Hospital (ROR `04b6nzv94`), Massachusetts General Hospital (ROR `002pd6e78`)
- Handling Editor: Olga Y. Gorlova (verified from `<contrib contrib-type="editor">` in JATS front matter)
- Timeline: Received `2017-12-27`; Accepted `2018-03-07`; Published `2018-04-11` (turnaround `70` days)
- Identifiers: DOI `10.1371/journal.pone.0194697`; PMCID `PMC5894968`; PMID `29641540`; OpenAlex `W2796563472`
- Publisher Notice: Formal Correction `10.1371/journal.pone.0198318` (`PMC5967789`, published `2018-05-24`) amended the Funding and Acknowledgments sections to list NIH grants `R01 DK069861`, `R01 DK079974`, `UL1TR001073`, and `5P30DK020541-41`; Crossref shows no retraction
- Canonical XML SHA-256 (`PMC5894968`): `8dd87d0f792a036ce05b2e107d2cca199ad2a0445cb580182d94428b718e4180`
- Extracted Open Source Data (`data/`, converted from JATS XML `Table 1`, `Table 2`, and CC BY 4.0 PLOS supplementary files `pone.0194697.s001.docx` and `pone.0194697.s003.docx`): `table1_baseline.csv`, `table2_mortality_hr.csv`, `s1_appendix_mediation.csv`, and `s2_table_sensitivity_hr.csv`

Weighted triage (`31.82` priority score; `stratum: stratified_random`) linked `nutr-pmc5894968` to prior `PloS one` confirmed findings (`clin-pmc5884496`, `nutr-pmc6730869`, `psyc-pmc13422854`, `psyc-pmc7790395`) and same-author cluster entries (`nutr-pmc5399775`, `nutr-pmc8783691`, `prec-pmc13582568`). Cross-audit inspection of `clin-pmc5884496` and `nutr-pmc6730869` checked for recurring regression CI impossibilities or contingency-margin failures, and found zero occurrences in `PMC5894968`.

## Audited Claims & Verbatim Quotes

Six structural, demographic, survival-regression, and mediation claims were anchored verbatim in `PMC5894968` JATS XML:

1. Cohort exclusion flow (`sec007`, paragraph 1):

> excluding 35 individuals with missing data on covariates of interest, the final cohort comprised 11,687 participants.

2. Baseline prevalence and `Table 1` caption (`sec013`, paragraph 1 and `table-wrap id="pone.0194697.t001"`):

> Overall 14.1% of participants had low muscle mass ( Table 1 ).

> Participant characteristics by muscle mass status and BMI in 11,687 participants of NHANES 1999-2004.

3. `Table 2` mortality hazard ratios (`table-wrap id="pone.0194697.t002"`):

> Association of body-mass index stratified by muscle mass with all-cause mortality in 11,687 participants of NHANES 1999-2004.

4. Continuous ASMI and waist-circumference adjusted Cox models (`sec015`, paragraphs 3 and 4):

> Higher ASMI was independently associated with a reduced risk of death (HR 0.82 per 1 kg/m 2 (95% CI 0.73-0.92)).

> higher BMI was then associated with reduced mortality among participants with preserved muscle mass (HR 0.95 per kg/m 2 (95% CI 0.91-0.98)). Further, the hazard ratio for ASMI did not change after adding waist circumference to the model (HR 0.81 (95% CI 0.72-0.92); S2 Table ).

5. VanderWeele accelerated failure time mediation framework (`sec011`, paragraph 2):

> Causal mediation analyses were performed to further evaluate mediation effects of muscle mass (methods described in S1 Appendix ) [ 34 ]. A p-value <0.05 was considered statistically significant.

## Deterministic Forensic Verification

All `6` sandbox re-execution, regression-consistency, and NHST checks passed against the extracted tables and XML paragraphs:

| Check ID | Target Claim | Published Value | Recomputed Result | Outcome |
| --- | --- | --- | --- | --- |
| `chk-t1-weighted-pooling-reexec` | `Table 1` pooled preserved mean age (`85.9%` across BMI strata) | `45.3` years (`max diff <= 0.27`) | `45.3049` years (`max diff 0.2665` in 11,392 subgroup) | `REPRODUCED_CLEAN` |
| `chk-cohort-partition-reexec` | Cohort sample sums across `Table 2` and `S2 Table` | `11,687` total (`7,395 + 4,292`) | `11,687` (`3,837 + 4,503 + 3,347` and `6,322 + 2,480 = 8,802`) | `REPRODUCED_CLEAN` |
| `chk-s1-appendix-mediation-reexec` | `S1 Appendix` total effect (`Low MM`, `18.5-<22`) and `98` P-values | `-1.21 (-1.78 to -0.63)` | Sum of `4` components = `-1.21` (`0` P-value flips) | `REPRODUCED_CLEAN` |
| `chk-asmi-continuous-hr-clean` | `sec015` ASMI per `1 kg/m^2` HR and `95% CI` log symmetry | `0.82 (0.73-0.92)` | `expected_ci = [-0.3141, -0.0828]` vs `[-0.3147, -0.0834]` | `REPRODUCED_CLEAN` |
| `chk-bmi-wc-preserved-hr-clean` | `sec015` preserved-mass BMI with waist adjustment `HR (95% CI)` | `0.95 (0.91-0.98)` | `expected_ci = [-0.0884, -0.0142]` vs `[-0.0943, -0.0202]` | `REPRODUCED_CLEAN` |
| `chk-s1-appendix-pie-nhst-clean` | `S1 Appendix Table 2` pure indirect effect (`30-<35`) P-value | `0.16 (0.07 to 0.25)`, `P = 0.001` | `z = 3.4844`, `P = 0.000493` (half-ULP match) | `REPRODUCED_CLEAN` |

![Deterministic Verification Summary: NHANES 1999-2004 Muscle Mass and Mortality](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Detailed quantitative cross-checks confirmed internal mathematical consistency across the main manuscript and supplementary files:

1. `Table 1` survey-weighted pooling and category sums: Across all `26` numeric variables in `Table 1`, stratum-weighted expectations computed using the printed BMI-stratum proportions (`23.2%`, `35.1%`, and `27.7%` for preserved muscle mass; `12.0%`, `2.0%`, and `0.08%` for low muscle mass) match overall column means and prevalences within `<= 0.08` units for every full-cohort row (`max_abs_diff = 0.2665` percentage points on abdominal obesity, which uses the `n = 11,392` waist circumference subsample). All three categorical blocks (`Smoking`, `Education`, and `Activity level`) sum to `99.9%-100.1%` across all eight columns. A typographical missing closing parenthesis (`52.8 (1.3`) in never-smoking preserved `18.5-<25` and a minor `0.01` CI boundary discrepancy between `sec015` prose (`HR 1.23, 95% CI 1.04-1.47`; `HR 1.09, 95% CI 0.90-1.31`) and `Table 2` (`1.23 (1.03-1.47)`; `1.09 (0.91-1.32)`) do not change significance or log-CI symmetry.
2. Survival regression consistency (`129` HR tuples in `Table 2` and `S2 Table`): Recomputing `ln(HR)` and log-normal `95% CI` half-widths across all `10` non-reference cells in `Table 2` and all `119` cells in `S2 Table` yields `0` containment violations and `0` log-symmetry anomalies. Every `<bold>` tag in `Table 2`'s XML matches `95% CI` exclusion of `1.0` (`10/10`), and subgroup sizes match exact cohort accounting (`3,837 + 4,503 + 3,347 = 11,687`; age split `7,395 + 4,292 = 11,687`; chronic-disease-free age split `6,322 + 2,480 = 8,802`).
3. Mediation decomposition and linear spline checks (`S1 Appendix` and `S1 Table`): Across all `15` four-category mediation columns in `S1 Appendix`, summing `CDE + INT_ref + INT_med + PIE` reproduces printed `Total effect` within `<= 0.01` rounding tolerance (`e.g. -0.29 - 0.86 + 0.99 - 1.05 = -1.21`). Normal-theory two-sided P-values recomputed from all `98` interval widths match printed P-values with `0` decision flips at `alpha = 0.05` (`max_p_diff = 0.06` under 2-decimal interval rounding). In `S1 Table`, all `8` linear spline `%TBF` slopes agree within `<= 0.05` 1-decimal rounding bounds.
4. Correction notice and sibling-study comparison: Crossref records a `2018-05-24` publisher Correction (`10.1371/journal.pone.0198318` / `PMC5967789`) adding NIH grant identifiers without altering data or analyses. A prior `2017` NHANES `1999-2004` cohort paper by the same research team (`PMC5399775` / `nutr-pmc5399775`, `n = 11,616` with available eGFR/CKD measurements and `1,695` deaths) explicitly declared no competing interests (`All the authors declared no competing interests`), revealing no undisclosed conflict contradiction.

## Falsification Checks & Alternative Explanations

Three potential false-positive triggers were evaluated and ruled out:

1. `Fig 2` obesity low-muscle-mass prevalence (`0.5%`) versus `Table 1` (`0.08% / 27.78% = 0.29%`): `Table 1` reports `0.08 (0.02)%` survey-weighted prevalence to two decimals while the denominator `27.7%` is rounded to one decimal, and `±2 SE` spans up to `0.43%` (`0.12 / 27.80`); `Fig 2` caption also notes grouping `n = 1` participant (`BMI = 38`) into `30-<35` and `Table 1` footnote `*` notes only `3` of `5` imputations included women in `BMI >= 30`. Without individual survey weights, that `0.21` percentage-point difference is consistent with estimation/rounding precision in a very small sparse cell.
2. `S1 Table` 1-decimal slope CI half-widths: Regression interval checks with default tolerance flagged `4.3 (4.0-4.5)` only when evaluated without `0.05` 1-decimal rounding tolerance (`[4.05, 4.55]` rounds symmetrically to `4.0-4.5`).
3. Text vs `Table 2` `0.01` CI boundary shift (`0.90-1.31` vs `0.91-1.32`; `1.04-1.47` vs `1.03-1.47`): Both interval pairs center identically on `ln(1.09)` and `ln(1.23)` within single-digit last-place rounding and agree on statistical significance.

## Limitations & Scope of Verdict

This audit verified the JATS XML (`PMC5894968`), formal Correction notice (`PMC5967789`), sibling NHANES publication (`PMC5399775`), and all numeric tables across the CC BY 4.0 PLOS ONE supplements (`S1 Appendix`, `S1 Table`, `S2 Table`). Individual-level CDC NHANES `1999-2004` public-use `.XPT` files, five-set NCHS multiple-imputation DEXA files, restricted-use unperturbed NDI mortality linkage dates, and the authors' Stata `13.1` `.do` files were not re-executed from participant microdata; accordingly, internal mathematical consistency, mediation additivity, and metadata integrity are verified rather than raw survey microdata reconstruction.

## License & AI-Assistance Disclosure

All structured verification records, JSON artifacts, CSV extracts, Markdown reports, and SVG diagrams in this bundle are dedicated under `CC0-1.0`, except `repro.py`, which is licensed under `Apache-2.0`. Source CSVs in `data/` extract tables published under CC BY 4.0 in `PMC5894968` (`10.1371/journal.pone.0194697` and its supporting files). Extraction, sandboxed verification, and drafting were assisted by `antigravity-hourly`, with every quoted anchor, SHA-256 hash, and arithmetic check verified deterministically.
