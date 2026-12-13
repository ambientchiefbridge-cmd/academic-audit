# Audit Report: Enhancing Diversity in Undergraduate Science: Self-Efficacy Drives Performance Gains with Active Learning

- Work ID: `educ-pmc5749958`
- Track: `education-policy`
- DOI: `10.1187/cbe.16-12-0344`
- PMCID: `PMC5749958`
- Journal: CBE life sciences education (2017)

## Target Work & Canonical Source Anchors

- `pmc_pmc5749958` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5749958&retmode=xml` (SHA-256: `b404bd7991cfb3d0dd008f471ae259df664f76775061f9929efac27d3b1f6ccf`)
- Supplemental material consulted (not listed in `source_snapshot.json`): `supp_16.4.ar56_CombinedSupMats.pdf` and `supp_16.4.ar56_Raw_data_as_an_excel_file.xlsx` from PMC OA S3 (`PMC5749958.1`).

Ballen et al. (2017) compared student outcomes in a large introductory evolutionary biology course (`BioEE1780`) at Cornell University across two fall semesters: a traditional lecture cohort in Fall 2014 (`n = 204`; 42 URM, 162 non-URM) and an active-learning cohort in Fall 2015 (`n = 217`; 60 URM, 157 non-URM), totaling 421 consenting participants after excluding four students who declined consent. Outcomes included course grades, pre-post gains on a 30-item Knowledge Assessment Instrument (`KAI`, with `N = 58` URM and `N = 196` non-URM paired completers), a 6-item science self-efficacy scale, and a 4-item social belonging survey (three classroom items and one institutional diversity item). The JATS XML record logs receipt on 2016-12-09, revision on 2017-07-03, acceptance on 2017-07-11, and PMC release on 2017-12-01, with Erin L. Dolan as handling editor and IRB approval under protocol `1410005010`.

## Audited Claims & Verbatim Quotes

Nine inferential test tuples in the canonical JATS XML body were anchored and verified: four baseline ANOVA F-tests in Materials and Methods (General Linear Analyses), three focal ANOVA F-tests in Results, and two structural equation model chi-square comparisons in Results.

- Science self-efficacy gain (Results): `"Abilities? Reported self-efficacy increased from 2014 to 2015 equally for all demographic groups ( F (1, 1.73) = 6.55, p = 0.011; Figure 2 and Supplemental Tables S2, S4, and S5)."`
- Classroom social belonging (Results): `"Classroom social belonging (Supplemental Tables S3 and S4) also increased significantly with ALP ( F (1, 2.47) = 4.20, p = 0.041), but only for non-URM students (Supplemental Tables S3 and S6)."`
- Institutional commitment to diversity (Results): `"the degree to which students believed that Cornell demonstrates a commitment to diversity ( F (1, 0.18) = 0.173, p = 0.678)."`
- Baseline incoming math SAT and pre-KAI ANOVAs (Methods): `"An ANOVA showed that incoming math SAT scores (for non-URM students F (1, 26) = 0.007 p = 0.933; for URM students F (1, 4524) = 1.064 p = 0.305) and prelecture KAI scores (for non-URM students F (1, 26.20 ) = 2.13 p = 0.145; for URM students F (1, 3.52) = 0.237 p = 0.628) did not differ significantly between semesters"`
- Mediation model chi-square tests (Results): `"For grades, the inclusion of the direct effect did not improve the fit ( χ 2 (4) = 6.17, p = 0.19); for KAI, the full mediation with no direct effect fitted the data significantly better (χ 2 (4) = 13.7, p = 0.008)."`

## Deterministic Forensic Verification

All seven main-text `F(1, df2)` tuples fail deterministic NHST verification against their printed degrees of freedom, while both chi-square mediation comparisons reproduce cleanly.

1. `nhst_self_efficacy_df_ms_swap` (`DECISION_P_MISMATCH`): Evaluating `F(1, 1.73) = 6.55` yields `p = 0.14373435`, which crosses the `alpha = 0.05` significance threshold opposite to the printed `p = 0.011` (`|delta p| = 0.13273435`).
2. `nhst_social_belonging_df_ms_swap` (`DECISION_P_MISMATCH`): Evaluating `F(1, 2.47) = 4.20` yields `p = 0.15214742`, crossing `alpha = 0.05` opposite to the printed `p = 0.041` (`|delta p| = 0.11114742`).
3. `nhst_diversity_commitment_df_ms_swap` (`MINOR_NHST_DRIFT`): Evaluating `F(1, 0.18) = 0.173` yields `p = 0.86343074`, drifting `0.18543074` above the printed `p = 0.678` without flipping `alpha = 0.05`.
4. `nhst_baseline_urm_sat_math_df` (`DF_SAMPLE_SIZE_MISMATCH`): Reported `df2 = 4524` is incompatible with the URM subgroup size (`N = 102`, expected `df2 <= 100`) and exceeds total course enrollment (`N = 421`) by more than tenfold.
5. `nhst_baseline_nonurm_sat_math_df` (`DF_SAMPLE_SIZE_MISMATCH`): Reported `df2 = 26` is incompatible with the non-URM subgroup size (`N = 319`, expected `df2 <= 317`).
6. `nhst_baseline_nonurm_prekai_df` (`DF_SAMPLE_SIZE_MISMATCH`): Reported fractional `df2 = 26.20` is incompatible with the non-URM KAI sample (`N = 196` paired; `276` pre-KAI) and yields `p = 0.156328` rather than `0.145`.
7. `nhst_baseline_urm_prekai_df` (`DF_SAMPLE_SIZE_MISMATCH`): Reported fractional `df2 = 3.52` is incompatible with the URM KAI sample (`N = 58` paired; `82` pre-KAI) and yields `p = 0.655116` rather than `0.628`.
8. `nhst_mediation_grades_chi2_clean` (`REPRODUCED_CLEAN`): `chi2(4) = 6.17` yields `p = 0.186807`, rounding to `0.19`.
9. `nhst_mediation_kai_chi2_clean` (`REPRODUCED_CLEAN`): `chi2(4) = 13.7` yields `p = 0.008317`, rounding to `0.008`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Re-running all seven ANOVA models on the deposited supplemental PDF tables and raw Excel workbook (`supp_16.4.ar56_Raw_data_as_an_excel_file.xlsx`) establishes a uniform transcription mechanism: in every main-text `F(1, X)` expression, the value `X` placed in the denominator degrees-of-freedom slot is the between-group or effect `Mean Square` from SPSS output rather than the residual `df2`.

- For self-efficacy gain (`Table S2`, `N = 258`, 6 predictors, `df2 = 251`), the Semester effect has `Mean Square = 1.7284` (rounded to `1.73`), `F = 6.5225`, and `p = 0.0112`. Substituting `df2 = 251` with printed `F = 6.55` yields `p = 0.011076`, restoring significance below `0.05`.
- For classroom social belonging (`Table S3`, `N = 277`, 5 predictors, `df2 = 271`), the Semester effect has `Mean Square = 2.4717` (rounded to `2.47`), `F = 4.2023`, and `p = 0.0413`. Substituting `df2 = 271` with `F = 4.20` yields `p = 0.041387`, matching the printed `p = 0.041`.
- For institutional diversity commitment, reproducing the GLM on the `Inclusion` worksheet (semesters 0 and 2, `N = 289`, `df2 = 283`) yields `Mean Square = 0.1859` (truncated to `0.18`), `F = 0.1726`, and `p = 0.6781`, whereas `Table S3` prints `MS = 0.071, F = 0.102, p = 0.750` from column 4 of `Performance and confidence` (`N = 277`, `df2 = 271`).
- For the four baseline ANOVAs, one-way regressions on the raw Excel columns yield exact matches to the printed second parameters: `N = 84` URM SAT Math (`df2 = 82, MS = 4524.12, F = 1.0645, p = 0.3052`), `N = 242` non-URM SAT Math (`df2 = 240, MS = 26.601, F = 0.0070, p = 0.9333`), `N = 276` non-URM pre-KAI (`df2 = 274, MS = 26.203, F = 2.1312, p = 0.1455`), and `N = 82` URM pre-KAI (`df2 = 80, MS = 3.524, F = 0.2369, p = 0.6278`).

## Falsification Checks & Alternative Explanations

We tested benign statistical alternatives before classifying these discrepancies:

1. Welch/Satterthwaite fractional degrees of freedom: Not mentioned in Methods, and the four fractional `df2` values (`1.73`, `2.47`, `0.18`, `26.20`, `3.52`) equal the SPSS `Mean Square` column to two decimal places across all seven models, including `4524` on the SAT scale.
2. Multiplicity or covariate adjustment: Omnibus F-tests are one-sided upper-tail ratios and are not Bonferroni-adjusted; true model covariates are already accounted for in `df2 = 251`, `271`, and `283`.
3. Secondary coding observation in the Excel deposit: In `Performance and confidence`, the formula `Post-course social belonging AVG` (`=AVERAGE(X3:Z3)`) averages columns 1–3, where column 3 (`mean = 3.4574` in 2014, `3.5743` in 2015) aligns with the institutional diversity item (`Inclusion 4`), while column 4 (`mean = 3.9690` / `3.9189`) aligns with the first classroom item (`Inclusion 1`). Re-running the classroom belonging ANOVA on the true three classroom items (`1, 2, 4`) yields `F(1, 271) = 4.0228, p = 0.0459` (`Performance and confidence`) and `F(1, 283) = 8.1377, p = 0.0047` (`Inclusion`), and Cronbach's alpha on those three items is `0.7166` (`0.6904` on `X:Z`, `0.6940` in `Inclusion` semesters 0 and 2) rather than `> 0.8` stated in Methods.

## Limitations & Scope of Verdict

This audit establishes deterministic NHST mismatches in all seven main-text `F(1, df2)` expressions, two of which flip the analytical p-value across `alpha = 0.05` when evaluated as printed. Supplemental cross-checks indicate that the underlying `F` and `p` values in the paper reflect real Type III and one-way ANOVA runs on the deposited data, with the `Mean Square` column substituted for `df2` during manuscript reporting. The mediation SEM covariance matrices and raw `KAI` item-level responses are not part of the Excel workbook; consequently, individual path `Z` tests in Supplemental Tables S5–S6 and item-level `KAI` scoring were not re-estimated from raw responses, and only the two reported mediation `chi2` tests were verified analytically.
