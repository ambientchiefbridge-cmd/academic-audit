# Audit Report: A Measure of College Student Persistence in the Sciences (PITS)

- Work ID: `educ-pmc5132351`
- Track: `education-policy`
- DOI: `10.1187/cbe.15-09-0185`
- PMCID: `PMC5132351`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

This audit examines *A Measure of College Student Persistence in the Sciences (PITS)* by David I. Hanauer, Mark J. Graham, and Graham F. Hatfull, published in *CBE—Life Sciences Education* (2016, vol. 15, issue 4, ar54). The study evaluates the 36-item Persistence in the Sciences (PITS) survey across six constructs—project ownership–content (10 items), project ownership–emotion (6 items), science self-efficacy (6 items), science identity (5 items), scientific community values (4 items), and networking (5 items)—among undergraduate biology laboratory students at a research university in western Pennsylvania during Fall 2014 and Spring 2015. All analytical claims, sample counts, test statistics, and tabular values were verified directly against the canonical PubMed Central JATS XML source:

- `pmc_pmc5132351` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5132351&retmode=xml` (SHA-256: `fa1bf744ce19ce4a396f84ee01e9e87f4c04deae1c9302ec4a28b4921c5c979d`)

The article establishes a single study cohort of `n = 323` undergraduate students across the Methods section, Table 1 demographic breakdowns, and the partial confirmatory factor analysis (PCFA) before presenting one multiple linear regression (Table 4) and four simple linear regressions (Table 5) predicting self-reported intent to become a research scientist.

## Audited Claims & Verbatim Quotes

All quotes below were extracted and verified via `python tools/desk.py quote educ-pmc5132351`:

1. **Stated study sample size (`n = 323`)**:
   > "The participants in this study were 323 undergraduate students enrolled in nine different biology laboratory courses at the same research university situated" (`pmc_pmc5132351`, `.//body`)
   > "TABLE 1. Demographic characteristics of participants ( n = 323) Characteristic n % Gender Male 112 35 Female 211 65 Class First year 191 59 Sophomore" (`pmc_pmc5132351`, `.//table-wrap[@id='T1']`)
   - Table 1 subgroup counts sum exactly to `323` on every dimension: Gender (`112 + 211 = 323`), Class (`191 + 34 + 12 + 86 = 323`), and Race/ethnic identification (`168 + 29 + 6 + 2 + 8 + 3 + 107 = 323`).
   - In the factor analysis, the text likewise states: `"The 323 students completed the PITS survey with a participant to variable ratio of 9:1"` (`323 / 36 = 8.97`), accompanied by Bartlett's test `"Bartlett’s test indicated that the data were suitable for a factor analysis ( x 2 [630] = 9918.9, p < 0.0001)"` and overall `"Cronbach’s α = 0.96"`.

2. **Nine-predictor multiple regression (`F(9, 323) = 37.357`) and Table 4**:
   > "The ratio of participant to variable was 38:1, which is well above the required ratio for this type of analysis. The regression model was statistically significant ( F (9, 323) = 37.357, p < 0.0001) and accounted for ∼50% of the variance of the intent to become a research scientist ( R 2" (`pmc_pmc5132351`, `.//body`)
   - Table 4 includes an explicit intercept row (`Constant`: `B = -0.514`, `SE-b = 0.313`, `t = -1.62`, `Sig. = 0.104`) and nine predictor items (`R^2 = 0.51`, `adjusted R^2 = 0.49`).

3. **Four simple linear regressions (`df2 = 331` and `df2 = 332`) and Table 5**:
   > "of these variables a significant regression equation was found: project ownership-content: F (1, 332) = 43.05, p < 0.0001; project ownership-emotion: F (1, 332) = 64.3, p < 0.0001; self-efficacy: F (1, 331) = 22.92, p < 0.0001); and networking: F (1, 332) = 73.85, p < 0.0001)." (`pmc_pmc5132351`, `.//body`)
   > "intent to become a research scientist Constant 1.35 0.21 6.39 0.0001 Networking 0.55 0.06 0.42 8.59 0.0001" (`pmc_pmc5132351`, `.//table-wrap[@id='T5']`)

## Deterministic Forensic Verification

Deterministic kernel checks were executed against `proof.json` across the NHST, regression consistency, and psychometric algebra modules:

| Check ID | Kernel & Scope | Reported Value | Expected / Recomputed | Implied `N` (Delta vs 323) | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `chk_mult_reg_df` | `nhst` (Multiple reg.) | `F(9, 323) = 37.357` | Expected `df2 = 313` (`p < 1e-16`) | `333` (`+10`) | `DF_SAMPLE_SIZE_MISMATCH` |
| `chk_po_content_df` | `nhst` (PO–Content) | `F(1, 332) = 43.05` | Expected `df2 = 321` (`p = 2.0e-10`) | `334` (`+11`) | `DF_SAMPLE_SIZE_MISMATCH` |
| `chk_po_emotion_df` | `nhst` (PO–Emotion) | `F(1, 332) = 64.30` | Expected `df2 = 321` (`p = 1.9e-14`) | `334` (`+11`) | `DF_SAMPLE_SIZE_MISMATCH` |
| `chk_self_eff_df` | `nhst` (Self-Efficacy) | `F(1, 331) = 22.92` | Expected `df2 = 321` (`p = 2.6e-6`) | `333` (`+10`) | `DF_SAMPLE_SIZE_MISMATCH` |
| `chk_networking_df` | `nhst` (Networking) | `F(1, 332) = 73.85` | Expected `df2 = 321` (`p = 3.4e-16`) | `334` (`+11`) | `DF_SAMPLE_SIZE_MISMATCH` |
| `chk_bartlett_chi2_clean` | `nhst` (Bartlett test) | `chi2(630) = 9918.9` | `df = 36*35/2 = 630`, `p < 1e-300` | `n/a` | `REPRODUCED_CLEAN` |
| `chk_t5_networking_reg_clean` | `regression_consistency` | `B=0.55, t=8.59, F=73.85` | `t^2=73.79`, `R^2=0.1818` at `N=334` | `334` (consistent) | `REPRODUCED_CLEAN` |
| `chk_cronbach_alpha_clean` | `clinical_psych_algebra` | `k = 36`, `alpha = 0.96` | Valid bound (`<= 1.0`, `r_bar = 0.400`) | `n/a` | `REPRODUCED_CLEAN` |

All five regression F-tests yield `p < 0.0001` as reported, and all six subscale Cronbach's alpha values (`0.96`, `0.96`, `0.92`, `0.87`, `0.88`, `0.85`) satisfy internal-consistency bounds. However, every single regression model in the paper exhibits residual degrees of freedom requiring `N = 333` or `N = 334` observations rather than the stated `n = 323` cohort. Additionally, the stated participant-to-variable ratio of `"38:1"` for the nine-predictor regression does not match `323 / 9 = 35.89:1` (or `333 / 9 = 37.0:1`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A natural counterfactual hypothesis is that a copy-editing or transcription error placed `N = 323` into the `df2` slot of `F(9, 323)` while the underlying model actually ran on `n = 323` (`df2 = 313`). Algebraic identities refute this hypothesis for both the multiple regression and the simple regressions:

1. **Multiple regression `F`-to-`R^2` conservation**: In an OLS model with `k = 9` predictors and an intercept, `R^2 = (k * F) / (k * F + df2)`. Evaluating `F = 37.357` at the reported `df2 = 323` (`N = 333`) yields `R^2 = 336.213 / 659.213 = 0.51002`, matching the reported `R^2 = 0.51` (and `adjusted R^2 = 0.4964`). Evaluating the same `F = 37.357` at the expected `df2 = 313` (`N = 323`) yields `R^2 = 336.213 / 649.213 = 0.51788` (rounding to `0.52`, not `0.51`).
2. **Simple regression `F`-to-`R^2` and `t`-to-`Beta` conservation (Table 5)**: In all four bivariate models, `t^2` matches `F` within rounding (`6.56^2 = 43.03` vs `43.05`; `8.01^2 = 64.16` vs `64.3`; `4.78^2 = 22.85` vs `22.92`; `8.59^2 = 73.79` vs `73.85`), and `R^2 = F / (F + df2)` matches `Beta^2` and the prose percentages (`11.48%`, `16.23%`, `6.48%`, `18.20%`) when `df2 = 332` (`N = 334`) or `df2 = 331` (`N = 333`).
3. **Additional tabular sensitivity observations**: In Table 4, `"I feel like I belong in the field of science"` reports `t = -01.95` and `Sig. = 0.05` and is described in prose as a significant predictor; recomputing the two-sided `t` p-value yields `p = 0.05204` at `df = 323` (`p = 0.05207` at `df = 313`), which rounds to `0.05` at two decimal places and is therefore not flagged as a decision mismatch under two-decimal rounding tolerance. Table 4's column labeled `sr^2` (for example `0.26` for `"The daily work of a scientist is appealing to me"`) matches squared *partial* correlations `t^2 / (t^2 + 323) = 0.2566` rather than squared *semipartial* correlations `t^2 * (1 - R^2) / 323 = 0.1692`. Finally, Table 2 prints a cross-loading of `−31` (missing `0.`) on the last row, and the PCFA prose states `RMSEA <= 0.8` instead of `0.08`.

## Falsification Checks & Alternative Explanations

Before classifying the five regression degree-of-freedom discrepancies as `DF_SAMPLE_SIZE_MISMATCH`, each benign explanation was tested:

- **Omitted intercept (regression through the origin)**: If an OLS regression omits the intercept, `df2 = N - k` (`323 - 9 = 314` or `323 - 1 = 322`), which still falls short of the reported `df2 = 323`, `331`, and `332`. Moreover, Tables 4 and 5 explicitly report `Constant` rows with nonzero intercepts and `t`-statistics (`-0.514` in Table 4; `1.46`, `1.53`, `1.29`, `1.35` in Table 5).
- **Undisclosed larger initial survey pool before listwise deletion**: A plausible empirical explanation is that 334 students answered at least part of the survey, 333–334 had complete records for the regressions, and only 323 completed all 36 PITS items and demographics for Table 1 and the PCFA. However, no larger initial sample (`N = 333` or `334`), partial-response inclusion rule, or listwise exclusion of 10–11 cases from Table 1 or the PCFA is disclosed anywhere in the text or table footnotes; Methods explicitly states `"The participants in this study were 323 undergraduate students"` and Table 1 is titled `"Demographic characteristics of participants (n = 323)"`.
- **Single-model typographic error**: Because all five independent regression equations exhibit the same `+10` to `+11` observation surplus (`N = 333` for multiple regression and self-efficacy; `N = 334` for the other three simple regressions) and their `F`, `t`, `Beta`, and `R^2` values match `df2 = 323, 331, 332`, a single typo is ruled out.

## Limitations & Scope of Verdict

This audit is restricted to the published JATS XML text and Tables 1–5 of `PMC5132351`; individual-level raw survey responses and the Supplemental Material PDF containing the full PITS questionnaire items were not available in the canonical XML or needed for algebraic verification. Confirming whether the `10` to `11` unrecorded observations in the regression analyses reflect undocumented partial-survey retention (students who answered the outcome item and one subscale but left other PITS items or demographics blank) or an expanded data snapshot requires inspection of the authors' original dataset. Within the published record, the `DF_SAMPLE_SIZE_MISMATCH` verdict documents an unacknowledged sample-size discrepancy between the stated `n = 323` study cohort and the `N = 333–334` observations used in every regression model, while confirming that Bartlett's test, Cronbach's alpha reliability estimates, and the internal regression algebra of Table 5 are consistent at `N = 333–334`.
