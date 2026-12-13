# Audit Report: From Growth Mindset to Grit in Chinese Schools: The Mediating Roles of Learning Motivations

- Work ID: `educ-pmc6200841`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2018.02007`
- PMCID: `PMC6200841`
- Journal: Frontiers in Psychology (2018)

## Target Work & Canonical Source Anchors

- `pmc_pmc6200841` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6200841&retmode=xml` (SHA-256: `7d012df2c95a9c112996a25859bd22ec5a00c93461c7d326d7cde2c525be4d2d`)

Zhao et al. (2018) report a cross-sectional survey of 1,842 students (884 males and 958 females, ages 8 to 17, mean age 11.74 years) recruited from one public primary school and one public middle school in Tianjin, China, in September 2017. The study examines whether four types of learning motivation from Self-Determination Theory (external regulation, introjected regulation, identified regulation, and intrinsic motivation) mediate the association between growth mindset and grit. The manuscript reports four confirmatory factor analyses (CFAs) in Methods, an 8x8 Pearson correlation matrix in Table 1, structural equation modeling (SEM) path estimates in Amos (Figure 1), and SPSS macro PROCESS bootstrap mediation estimates in Table 2. Review timestamps in the JATS XML record show the manuscript was received on 2018-02-06, accepted on 2018-10-01, and published on 2018-10-18 (237 days). No external supplementary datasets or analysis scripts were deposited.

## Audited Claims & Verbatim Quotes

Sample size and single-cohort design (`.//sec[@id='s1']`):

> "A total of 1,842 students (884 males and 958 females) from third to ninth grade participated in this study. The average age of these students was 11.74 years old, representing a range from 8 to 17 years"

Confirmatory factor analysis fit statistics for the three measurement instruments and the Harman single-factor common method bias check (`.//sec[@id='s1']`):

> Growth Mindset (8 items): "confirmatory factor analysis with these items produced an acceptable fit: χ 2 /df = 4.02, RMSEA = 0.07, GFI = 0.90, TLI = 0.90, CFI = 0.92. The Cronbach’s alpha for the scale was 0.75."

> Learning Motivations (SRA-Academic): "In this study, a confirmatory factor analysis produced an acceptable fit: χ 2 /df = 3.15, RMSEA = 0.05, GFI = 0.95, TLI = 0.93, CFI = 0.96."

> Grit (8 items): "confirmatory factor analysis with these items produced an acceptable fit: χ 2 /df = 4.49, RMSEA = 0.07, GFI = 0.90, TLI = 0.90, CFI = 0.90. The Cronbach’s alpha of this scale was 0.73."

> Common Method Bias (single-factor CFA): "Analysis testing the hypothesis that a single factor can account for all of the variance in the data ( Podsakoff et al., 2003 ) revealed a poor model fit (χ 2 /df = 20.43, RMSEA = 0.52, TLI = 0.55, CFI = 0.62)"

Bootstrap mediation results in Results (`.//body`) and Table 2 (`.//table-wrap[@id='T2']`):

> "The total mediating effect value was 0.27; these seven mediating paths accounted for 62.94% of the total effect of growth mindset on grit, which is the ratio of indirect effects to the total effects (the predictive value of independent variable on dependent variable)."

> Table 2: Indirect effect 1 (`Value = 0.05`, `Bootstrap SE = 0.02`, `BootstrapLLCI = 0.01`, `BootstrapULCI = 0.11`, `Relative value = 13.05%`); Indirect effect 2 (`Value = 0.10`, `Bootstrap SE = 0.01`, `BootstrapLLCI = 0.04`, `BootstrapULCI = 0.15`, `Relative value = 23.96%`); Indirect effect 3 (`Value = 0.11`, `Bootstrap SE = 0.01`, `BootstrapLLCI = 0.05`, `BootstrapULCI = 0.17`, `Relative value = 24.09%`).

## Deterministic Forensic Verification

All four reported CFA RMSEA values fail closed-form verification under `clinical_psych_algebra` (`sem_cfa_fit_consistency`) at `N = 1,842`:

1. **Common Method Bias Single-Factor CFA (`chk_cmb_cfa_rmsea`)**: With `chi2/df = 20.43` (parameterized as `df = 1080`, `chi2 = 22064.4`, invariant to `df`) and `N = 1,842`, exact `RMSEA = sqrt((20.43 - 1) / 1841) = 0.10273` (`0.10271` under `N`), whereas the paper reports `0.52` (absolute discrepancy `0.41727`, more than five times the computed value).
2. **Growth Mindset CFA (`chk_gm_cfa_rmsea`)**: With `chi2/df = 4.02` (`df = 20`, `chi2 = 80.4`) and `N = 1,842`, exact `RMSEA = 0.04050` (`0.04049` under `N`), whereas the paper reports `0.07` (discrepancy `0.02950`).
3. **Grit CFA (`chk_grit_cfa_rmsea`)**: With `chi2/df = 4.49` (`df = 20`, `chi2 = 89.8`) and `N = 1,842`, exact `RMSEA = 0.04354` (`0.04353` under `N`), whereas the paper reports `0.07` (discrepancy `0.02646`).
4. **Learning Motivations CFA (`chk_motiv_cfa_rmsea`)**: With `chi2/df = 3.15` (`df = 460`, `chi2 = 1449.0`) and `N = 1,842`, exact `RMSEA = 0.03417` (`0.03416` under `N`), whereas the paper reports `0.05` (discrepancy `0.01583`).

Two of the three indirect-effect rows in Table 2 fail `regression_consistency`:

5. **Identified Regulation Indirect Path (`chk_table2_identified_ci`)**: For `Value = 0.10` and `Bootstrap SE = 0.01` (`df_resid = 1835`), the expected 95% confidence interval is `[0.0804, 0.1196]`, whereas Table 2 reports `[0.04, 0.15]` (width `0.11`, implied `SE = 0.0281`).
6. **Intrinsic Motivation Indirect Path (`chk_table2_intrinsic_ci`)**: For `Value = 0.11` and `Bootstrap SE = 0.01` (`df_resid = 1835`), the expected 95% confidence interval is `[0.0904, 0.1296]`, whereas Table 2 reports `[0.05, 0.17]` (symmetric half-width `0.060`, six times the reported `SE` and implying `SE = 0.0306`).

Four control checks reproduced cleanly: Table 2 Row 1 (`Value = 0.05`, `SE = 0.02`, `[0.01, 0.11]` vs expected `[0.0108, 0.0892]`); Table 1's 8x8 Pearson correlation matrix (`correlation_matrix_forensics` `psd_feasibility`, minimum eigenvalue `+0.204753`); and Table 1 NHST thresholds (`r = -0.05*` yields `p = 0.03189 < 0.05`; `r = 0.09**` yields `p = 0.00011 < 0.01`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For single-group maximum-likelihood CFA in Amos, RMSEA satisfies `sqrt(max(0, (chi2/df - 1) / (N - 1)))`, which depends exclusively on the reported `chi2/df` ratio and `N` regardless of `df`. Because `(chi2 - df) / (df * (N - 1)) = (chi2/df - 1) / (N - 1)`, the computed RMSEA values (`0.0405`, `0.0342`, `0.0435`, and `0.1027`) are invariant across any specification of `df >= 1`. Perturbing `chi2/df` across the full 2-decimal rounding box (`+/- 0.005`) shifts computed RMSEA by at most `0.00005`. Reproducing the published RMSEA values from the published `chi2/df` ratios would require sample sizes of `N = 617` (Growth Mindset), `N = 861` (Learning Motivations), `N = 713` (Grit), and `N = 73` (Common Method Bias) instead of `N = 1,842`.

In Table 2, an auxiliary arithmetic inconsistency corroborates the SE-versus-CI mismatch. If each `Relative value` equals `Value / T` for a common total effect `T`, Row 1 (`0.05 / 13.05%`) bounds `T` within `[0.3447, 0.4216]` under 2-decimal rounding, whereas Row 3 (`0.11 / 24.09%`) requires `T` within `[0.4358, 0.4775]`. Those intervals are disjoint. Moreover, the three relative percentages sum to `61.10%` (`0.05 + 0.10 + 0.11 = 0.26`), whereas the prose reports `0.27` accounting for `62.94%` across "seven mediating paths" even though only four mediators were modeled and three paths were significant.

## Falsification Checks & Alternative Explanations

We tested five potential benign explanations across the full JATS XML text:

1. **Software denominator variant**: Recomputing RMSEA with `N` rather than `N - 1` changes values by `<= 0.00002` (`0.04049`, `0.03416`, `0.04353`, `0.10271`), leaving every discrepancy intact.
2. **Multi-group CFA**: A multi-group Amos CFA multiplies single-group RMSEA by `sqrt(G)`. No multi-group CFA is mentioned in Methods, and reproducing `RMSEA = 0.52` from `0.1027` would require `G = 26` groups.
3. **Undisclosed subsamples or missingness**: Keyword searches across the XML found zero occurrences of `missing`, `exclud`, `drop`, `subsample`, `pilot`, or `multigroup`. Table 1's significant `r = 0.05*` and non-significant `r = 0.04` also constrain the analytical sample to `1,538 <= N <= 2,400`, consistent with `N = 1,842`.
4. **Bootstrap skewness and rounding**: At `N = 1,842`, both component paths for Identified (`0.30` and `0.34`) and Intrinsic (`0.34` and `0.31`) exceed `10` standard errors from zero (`p < 0.001`), making the product distribution approximately normal and symmetric. Row 3's CI `[0.05, 0.17]` is centered exactly on `0.11` (`+/- 0.060`), ruling out skew; and under 2-decimal rounding `SE = 0.01` is bounded above by `0.01499`, giving maximum normal CI half-width `0.0294`, less than half of `0.060`. Row 1 (`SE = 0.02`, CI width `0.10`) is narrower than Rows 2 and 3 (`SE = 0.01`, CI widths `0.11` and `0.12`), ruling out a uniform scale factor.
5. **OLS vs. SEM differences**: Observed-score OLS regression from Table 1 yields `beta_GM = 0.1866` (vs. `0.16` in Figure 1) and `beta_Intrinsic = 0.1798` (vs. `0.31` in Figure 1). Because Figure 1 estimates latent variables in Amos, differences from observed-score OLS are expected and were not classified as defects.

## Limitations & Scope of Verdict

This audit relies solely on the published JATS XML text, tables, and Figure 1, because raw survey responses, Amos path diagrams with factor loadings, and SPSS PROCESS output logs are unavailable. Consequently, it cannot determine whether the CFA RMSEA discrepancies stem from reporting subsets, transcription errors, or misread fit statistics, nor can it identify whether the Table 2 `Bootstrap SE` column (`0.01`) or the `95% CI` bounds (`[0.04, 0.15]`, `[0.05, 0.17]`) reflect the true sampling variability of the underlying bootstrap draws. All confirmed findings concern strict mathematical and internal consistency properties of the published numbers.
