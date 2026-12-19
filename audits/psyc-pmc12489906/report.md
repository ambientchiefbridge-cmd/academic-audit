# Audit Report: A single Center study of the Symbol Digit Modalities test as a screening tool for cognitive impairment in Parkinson's disease (PMC12489906)

## Target Work & Canonical Source Anchors

This audit examines "A single Center study of the Symbol Digit Modalities test as a screening tool for cognitive impairment in Parkinson's disease." published in Clinical Parkinsonism & Related Disorders (2025, vol. 13, 100395, DOI `10.1016/j.prdoa.2025.100395`, PMCID `PMC12489906`). The JATS XML lists six authors in `contrib-group[1]`: Daniyell Thomason (first), Morganne Manuel, Shannin Moody (ORCID `0000-0002-6739-2673`), Jesus Lovera (ORCID `0000-0001-9813-0564`), Brain Copeland (spelled "Brain" in the JATS XML, listed as "Brian Copeland" in PubMed), and Deidre Devier (last). The XML lists no handling editor in `work_meta.editors`. Dates record receipt on 2025-05-16, revision received on 2025-08-28, acceptance on 2025-09-14, and online publication on 2025-09-16 (121 days from receipt to acceptance).

Affiliations list Louisiana State University Health Sciences Center in New Orleans and Medical College of Georgia at Augusta University. Acknowledgements cite NIH/NIGMS grant `U54 GM104940` (Louisiana Clinical and Translational Science Center) and NINDS grant `F99 NS125815-01` (Shannin Moody). The competing interests statement declares no competing financial interests or personal relationships.

All checks anchor directly to the canonical PMC JATS XML (`pmc_pmc12489906`, 72,075 bytes, SHA-256 `98f339a2d1e7718b7ee96ab3d637977374a4005c9a7072ae8d1fab12f7021ddd`). The paper includes four tables, zero figures, and zero deposited supplementary files or public raw datasets.

Cross-audit context from `priority_profile.json` lists one confirmed link via `same_funder` (`National Institutes of Health`) to `psyc-pmc13215679` (*Journal of Psychoactive Drugs*, 2026, unrelated authors and institutions). That prior audit recorded `REGRESSION_CI_STAT_IMPOSSIBILITY` and `CLAIM_CONSISTENCY_MISMATCH`, including a reversed confidence interval. The present paper exhibits the same general discrepancy classes (reversed confidence intervals, impossible regression parameters, and internal claim mismatches), although the shared link is solely a broad federal funding agency. Web search located no retraction, erratum, correction, or PubPeer note for `10.1016/j.prdoa.2025.100395`. All 26 PMID-indexed references were checked via PubMed E-utilities: 25 are clean, and reference 2 (`PMID 34257306`, `10.1038/s41572-021-00292-z`) is indexed as an Author Correction (`Published Erratum`) rather than a retraction.

## Audited Claims & Verbatim Quotes

Key verbatim passages checked against `pmc_pmc12489906`:

- Table 3 `Model SDMT T-Scores`, `Education` (`.//table-wrap[@id='t0015']`):

> Diagnosis -8.44 2.11 -0.38 -4.00 <0.001 -12.63, -4.25 Education -0.40 0.38 -0.10 -1.04 0.30 1.16, 0.37 Model MoCA Intercept 28.76 3.18 9.05 <0.001 22.45, 35.07 Age -0.12 0.04 -0.27 -2.79 0.006

- Table 3 `Model SDMT T-Scores`, `Age` (`.//table-wrap[@id='t0015']`):

> Model SDMT T-Scores Intercept 67.34 9.40 7.18 <0.001 48.71, 86.00 Age -0.23 0.12 -0.18 -1.88 0.63 -0.47, 0.01 Diagnosis -8.44 2.11 -0.38 -4.00 <0.001 -12.63, -4.25 Education -0.40 0.38 -0.10

- Table 3 `Model MoCA`, `Education` (`.//table-wrap[@id='t0015']`):

> -0.20, -0.03 Diagnosis -1.85 0.71 -0.25 -2.59 0.011 -3.27, -0.43 Education 0.31 0.13 0.23 2.37 0.20 0.05, 0.57

- Results prose MoCA Education CI (`.//sec[@id='s0045']`):

> demographic factors ( Table 3 ). Age (β = -0.12, CI [-0.20, -0.03]), education (β = 0.31, [1.16, 0.37]), and diagnosis (β = -1.85, CI [-3.27, -0.43]) were significant predictors of MoCA scores

- Results prose MoCA domain-specific regressions (`.//sec[@id='s0045']`):

> Executive Function , 3) age (β = -0.05, CI [-0.07, -0.02]) and education (β = -0.12, CI [ 0.43, 0.21]) for Attention , 4) age (β = -0.12, CI [-0.02, -0.003]) for Naming , 5) education (β = -0.10, CI [ 0.05, 0.15])for Abstraction , while 6) Language and Orientation did not have any significant factors.

- Results prose KD T-score ANOVA (`.//sec[@id='s0045']`):

> [24.0, 25.5), KD raw scores (F = 4.02, ηp2 = 0.04, 95 % CI [61.0, 69.4]) or KD T-scores (F = 3.56, p = 0.04, 95 % CI [38.2, 42.8]) after Bonferroni correction for multiple comparisons (p ≤ 0.01). (

- Table 4 `Orientation` correlations (`.//table-wrap[@id='t0020']`):

> r = 0.29 p = 0.005 Language r = 0.26 p = 0.011 r = 0.19 p = 0.07 Orientation r = -0.10 p = 0.568 r = -0.10 p = 0.662

- Results control cohort race counts (`.//sec[@id='s0045']`):

> 2.4). The control cohort (n = 54), average age 65.6 (SD 8.1), included 33 females/21 males, 11 Black/42 White, and 2 Hispanic/52 non-Hispanic participants. The average level of education was 14.2 years

- Discussion impaired-participant statement (`.//sec[@id='s0050']`):

> cultural background may influence MoCA scores [ 20 , 21 ]. In our study, the MoCA categorized 73 % of participants as impaired, while the SDMT only placed 60 % of participants in that category. Notably, the

## Deterministic Forensic Verification

Ten formally bound kernel checks (`regression_consistency` using conservative `reference="normal"` so no unprinted `df` token is bound, plus `claim_consistency`) ran against `pmc_pmc12489906`: eight confirm objective discrepancies and two pass as positive controls. Secondary analytical checks below also evaluate the reported `df = 92` ANOVA and Pearson correlation entries (`df = 40 + 54 - 2`, not printed as a single token in the XML).

![Regression CI impossibilities and p-value discrepancies in PMC12489906](diagrams/mechanism.svg)

In Table 3 (`N = 94`, three predictors plus intercept, `df = 90`), seven regression checks flag `REGRESSION_CI_STAT_IMPOSSIBILITY`:

1. `chk_t3_sdmt_t_edu_ci_reversed`: `SDMT T-Scores`, `Education` lists `beta = -0.40`, `SE = 0.38`, `t = -1.04`, `p = 0.30`, and 95% CI `[1.16, 0.37]`. The endpoints are reversed (`1.16 > 0.37`) and exclude `-0.40`. Using `t_{0.975, 90} = 1.9867`, `-0.40 +/- 1.9867 * 0.38` equals `[-1.155, 0.355]` (matching `[-1.16, 0.37]` with a dropped minus sign on `-1.16`).
2. `chk_t3_sdmt_t_age_p`: `SDMT T-Scores`, `Age` lists `t = -1.88` and `p = 0.63`. At `df = 90`, `t = -1.88` yields two-sided `p = 0.0633` (normal approximation `0.0601`), a ten-fold decimal-place shift consistent with dropping the leading zero after the decimal point.
3. `chk_t3_moca_edu_p`: `MoCA`, `Education` lists `beta = 0.31`, `SE = 0.13`, `t = 2.37`, `p = 0.20`, and 95% CI `[0.05, 0.57]`. At `df = 90`, `t = 2.37` yields two-sided `p = 0.0199` (normal approximation `0.0178`), again consistent with a dropped leading zero after the decimal point. The reported `p = 0.20` conflicts with the 95% CI excluding zero and with the prose claim that education significantly predicted MoCA scores.
4. `chk_s0045_moca_edu_copied_ci`: Results prose reports MoCA `Education` as `beta = 0.31, [1.16, 0.37]`, copying the reversed `SDMT T-Scores` education interval into the MoCA sentence instead of Table 3's `[0.05, 0.57]`.
5. `chk_s0045_attn_edu_ci`: MoCA `Attention`, `Education` prints `beta = -0.12, CI [0.43, 0.21]`, which is reversed and excludes `-0.12`.
6. `chk_s0045_naming_age_ci`: MoCA `Naming`, `Age` prints `beta = -0.12, CI [-0.02, -0.003]`, placing `-0.12` six times past the lower bound. The interval midpoint is `-0.0115`, consistent with a dropped zero in `-0.012`.
7. `chk_s0045_abstr_edu_ci`: MoCA `Abstraction`, `Education` prints `beta = -0.10, CI [0.05, 0.15]`, putting the estimate at the exact negative mirror of the interval midpoint (`+0.10`).

One `claim_consistency` flow check confirms a demographic count mismatch:

8. `chk_s0045_ctrl_race_flow` (`CLAIM_CONSISTENCY_MISMATCH`): Results states control `n = 54` with `33 females/21 males` (sum `54`) and `2 Hispanic/52 non-Hispanic` (sum `54`), but `11 Black/42 White` (sum `53`). Table 1 prints `21% Black` and `79% White`, which matches `11/53 = 20.75%` and `42/53 = 79.25%` rather than `11/54 = 20.37%` and `42/54 = 77.78%` (`78%`).

Two formal positive controls pass cleanly: `chk_ctrl_t3_sdmt_t_diag` (`beta = -8.44, SE = 2.11, t = -4.00, CI [-12.63, -4.25]`) and `chk_ctrl_t3_sdmt_raw_edu` (`beta = 0.48, SE = 0.40, t = 1.20, p = 0.23, CI [-0.31, 1.26]`, normal `p = 0.2301`, `t_90` `p = 0.2333`).

Three secondary analytical discrepancies (`df = 92 = 40 + 54 - 2`, recorded as `untested` in the kernel inventory because `92` is not a single printed XML token) were also confirmed directly in Python:

- Results prose `KD T-scores (F = 3.56, p = 0.04)`: for `F(1, 92) = 3.56`, exact two-sided `p = 0.0623` (crossing `alpha = 0.05`, while remaining non-significant under the paper's Bonferroni threshold `p <= 0.01`). Summary means and SDs in Table 2 give `F = 3.475` (`p = 0.0655`). Because Table 2 reports `eta_p^2 = 0.04` directly next to `F = 3.56` with no p-value column, `p = 0.04` may reflect transcription from `eta_p^2`.
- Table 4 `Orientation` vs. `SDMT raw score` (`r = -0.10, p = 0.568`): at `N = 94` (`df = 92`), `r = -0.10` gives two-sided `p = 0.3376` (rounding range `[0.3139, 0.3624]`).
- Table 4 `Orientation` vs. `SDMT T-score` (`r = -0.10, p = 0.662`): identical `r = -0.10` yields a second, different p-value, also diverging from `p = 0.3376`. By contrast, Table 4 `Naming` vs. `SDMT T-score` (`r = 0.29, p = 0.005`, exact `0.0046`) and Table 1 `Age` (`F(1, 92) = 0.44, p = 0.51`, exact `0.5088`) reproduce cleanly.

Additional unmodeled observations include: (a) Discussion `s0050` writes that "the MoCA categorized 73 % of participants as impaired, while the SDMT only placed 60 % of participants in that category", citing the PD-only percentages (`29/40 = 72.5%`, `24/40 = 60.0%`) rather than the combined `N = 94` rates (`50/94 = 53.2%`, `36/94 = 38.3%`), (b) prose prints a double-decimal typo `ηp2 = 0.0.06` for MoCA, (c) Table 2's `95% CI` column matches the 95% CI of the pooled grand mean (`N = 94`) rather than the group mean difference, and (d) sex (`35%` vs. `61%` female, Fisher exact `p = 0.021`) and race (`5%` vs. `21%` Black, Fisher exact `p = 0.036`) differ across cohorts, though Methods states approximate matching only on age and education.

## Counterfactual Mechanism & Sensitivity Analysis

Recomputing each discrepancy identifies plausible formatting and transcription mechanisms without invoking raw-data errors:

- Table 3 `SDMT T-Scores` `Education`: restoring a single minus sign changes `[1.16, 0.37]` to `[-1.16, 0.37]`, matching `beta +/- 1.9867 * SE = [-1.155, 0.355]` and enclosing `-0.40`.
- Table 3 `SDMT T-Scores` `Age` and `MoCA` `Education`: inserting a single zero after the decimal point changes `0.63` to `0.063` (exact `0.0633`) and `0.20` to `0.020` (exact `0.0199`).
- Table 4 `Orientation`: matching `p = 0.568` and `p = 0.662` at `r = -0.10` would require sample sizes `n = 35` and `n = 22` respectively (no missingness of that scale is reported). Alternatively, at `N = 94`, `p = 0.568` corresponds to `|r| = 0.0596` and `p = 0.662` corresponds to `|r| = 0.0457`, indicating either unrecorded rounding/transcription errors in `r` or errors in `p`.
- MoCA `Naming` `Age`: shifting `beta = -0.12` one decimal place to `-0.012` places it near the midpoint (`-0.0115`) of `[-0.02, -0.003]`. MoCA `Abstraction` `Education`: flipping `-0.10` to `+0.10` matches the exact midpoint of `[0.05, 0.15]`.
- `KD T-score`: checking `df2 = 90` through `93` leaves `p = 0.0623` to `0.0624` unchanged. Matching `p = 0.04` at `df = (1, 92)` would require `F = 4.34` (versus reported `3.56`).

Under the corrected values, the study's headline findings do not flip: SDMT raw (`F = 19.06, p < 0.001`) and SDMT T-score (`F = 17.94, p < 0.001`) remain significant after Bonferroni correction (`p <= 0.01`), MoCA (`F = 5.63, p = 0.020`), KD raw (`F = 4.02, p = 0.048`), and KD T-score (`F = 3.56, p = 0.062`) remain non-significant at `p <= 0.01`, only diagnosis remains significant for SDMT T-scores, and age (`p = 0.006`), diagnosis (`p = 0.011`), and education (`p = 0.020`) all remain significant at `alpha = 0.05` for MoCA.

## Falsification Checks & Alternative Explanations

1. Degrees of freedom and model structure: Table 3 `SDMT T-Scores` `Diagnosis` (`beta = -8.44, SE = 2.11, t = -4.00, CI [-12.63, -4.25]`) matches `t_{0.975, 90} = 1.9867` to two decimals, confirming ordinary least squares regression with `N = 94` and `df = 90`. All nine remaining rows of Table 3 pass `t = beta/SE`, two-sided `p`, and 95% CI bounds (accounting for two-decimal rounding).
2. Tailedness: halving two-sided p-values does not rescue any flagged entry. For `KD T-score`, one-sided `p = 0.0312` (not `0.04`). For `SDMT T-Scores` `Age` (`t = -1.88`) and `MoCA` `Education` (`t = 2.37`), one-sided p-values are smaller, not larger, than two-sided values (`0.0317` and `0.0100`). For Table 4 `Orientation`, one-sided p-values would be `0.169` or `0.831` depending on sign, neither matching `0.568` or `0.662`.
3. Missing data and rounding: checking all `df` from `2` to `94` cannot make `t = -1.88` yield `p = 0.63` (maximum at `df = 2` is `0.201`). For Table 1 control race counts, one omitted/unreported participant explains `11 + 42 = 53`, and Table 1 percentages directly confirm `n = 53` was used as the denominator without footnote disclosure.
4. Table 2 ANOVA specification: Methods refers to "Two-way ANOVAs", yet Table 2 prints a single `F` per outcome matching one-way PD-versus-Control summary statistics (`SDMT raw` calc `18.78` vs. rep `19.06`; `SDMT T` calc `17.94` vs. rep `17.94`; `MoCA` calc `5.25` vs. rep `5.63`; `KD raw` calc `4.06` vs. rep `4.02`; `KD T` calc `3.48` vs. rep `3.56`). Residual rounding differences of `0.00` to `0.38` match one-decimal rounding of group means and SDs.
5. Note on `Table 4` other rows: all ten remaining correlations (`Memory`, `Visuospatial/Executive Functioning`, `Attention`, `Naming`, `Language`) match two-sided `N = 94` (`df = 92`) p-values within rounding bounds (for example `Language T`, `r = 0.19`, `p = 0.0666`, reported `0.07`).

## Limitations & Scope of Verdict

The verdict `FINDING_CONFIRMED` carries severity tier `tier2_table_arithmetic` and headline impact `does_not_affect_headline`. It rests entirely on internal arithmetic consistency within the published JATS XML because participant-level SPSS data and analysis syntax are not publicly deposited. Consequently, this audit cannot check raw MoCA/SDMT/KD scoring, norm conversions, stepwise variable-removal choices, disease-duration regressions ("data not shown"), or whether `Orientation` actually used a smaller subset. This report was prepared by `antigravity-hourly` under `CC0-1.0` (proof bundle and data) and `Apache-2.0` (repository tooling) and records observable source values and mathematical outputs only.
