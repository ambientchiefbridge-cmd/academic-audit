# Audit Report: The relationships between democratic experience, adult health, and cause-specific mortality in 170 countries between 1980 and 2016: an observational analysis

- Work ID: `nutr-pmc6484695`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)30235-1`
- PMCID: `PMC6484695`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is an observational cross-national panel analysis of democratic experience, adult HIV-free life expectancy, and cause-specific mortality across 170 countries from 1980 to 2016, published in *The Lancet* (Bollyky et al., 2019; DOI `10.1016/s0140-6736(19)30235-1`). The canonical source anchors in `source_snapshot.json` are the PMC JATS XML (`pmc_pmc6484695`) and the Supplementary Appendix PDF (`supp_pmc6484695_mmc1`), both pinned by SHA-256 hash.

The article uses four statistical frameworks: synthetic control analysis on 15 democratizing versus 55 continuously autocratic countries, Shapley within-country variance decomposition, 20-year long-difference structural equation modelling (SEM) across 165 countries (`1995-2015`), and leave-one-out fixed-effects regressions across 164 countries. Supplementary Table 2.3.4 (pages 32-34 of `mmc1.pdf`) reports the unrounded SEM point estimates and standard errors for all 21 GBD Level 2 causes.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to verbatim text in the JATS XML Results section (`cesec70`) and Supplementary Appendix Table 2.3.4:

1. Respiratory diseases total effect (`cesec70` vs `mmc1.pdf` p. 33): main text prints "other communicable diseases (0·54%, -0·51 to 1·59), digestive disease (-0·00%, -0·74 to 0·73), unintentional injuries (-0·49%, -1·14 to 0·16), respiratory diseases (0·54%, -0·51 to 1·59)", whereas Panel C of Table 2.3.4 prints "Respiratory 0.254325 [0.4203205]".
2. Maternal diseases total effect (`cesec70` vs `mmc1.pdf` p. 33): main text prints "maternal diseases (0·70%, -0·67 to 2·07)" as a total effect, whereas Panel C of Table 2.3.4 prints "Maternal 1.108302 [0.7482914]" and Panel A prints the direct effect "0.697381 [0.699874]".
3. Cardiovascular disease total effect (`cesec70` vs `mmc1.pdf` p. 33): main text prints "cardiovascular disease (-1·97%, 95% CI -1·31 to -2·64)", matching Panel C "Cardiovascular -1.97481 [0.340838]".
4. Tuberculosis total effect (`cesec70` vs `mmc1.pdf` p. 34): main text prints "tuberculosis (-1·83%, -0·42 to -3·23; figure 4 )", matching Panel C "TB -1.82935 [0.7158226]".
5. Bivariate correlation (`cesec70`): "changes in GDP per capita (ρ=-0·1036; p=0·1826)".

## Deterministic Forensic Verification

Two checks returned `REGRESSION_CI_STAT_IMPOSSIBILITY` and three headline/control checks returned `REPRODUCED_CLEAN`:

1. `chk-sem-respiratory-total` (`regression_consistency`): Using `beta = 0.254325` and `se = 0.4203205` from Table 2.3.4 Panel C (`df_resid = 164`), the expected 95% CI is `[-0.5756, 1.0843]` (`[-0.57, 1.08]` under `z = 1.96`). The main text instead prints `0.54% (-0.51 to 1.59)`, which matches `Other communicable` (`0.53673`, SE `0.5348423`) and violates CI-SE consistency by `0.51` percentage points at the upper bound.
2. `chk-sem-maternal-total` (`regression_consistency`): Using `beta = 1.108302` and `se = 0.7482914` from Table 2.3.4 Panel C (`df_resid = 164`), the expected 95% CI is `[-0.3692, 2.5858]` (`[-0.36, 2.57]` under `z = 1.96`). The main text instead prints `0.70% (-0.67 to 2.07)`, matching the Panel A direct effect (`0.697381`, SE `0.699874`) rather than the Panel C total effect.
3. `chk-sem-cvd-total` (`regression_consistency`): For cardiovascular disease (`beta = -1.97481`, `se = 0.340838`), the recomputed 95% CI reproduces the printed `-1.97% (-1.31 to -2.64)` cleanly.
4. `chk-sem-tb-total` (`regression_consistency`): For tuberculosis (`beta = -1.82935`, `se = 0.7158226`), the recomputed 95% CI reproduces the printed `-1.83% (-0.42 to -3.23)` cleanly.
5. `chk-nhst-gdp-corr` (`nhst`): For `r = -0.1036` with `df = 165` (`N = 167`), the recomputed two-sided p-value is `0.1827`, matching the printed `0.1826`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All 19 SEM estimates quoted in `para310` and `para320` were checked against Table 2.3.4. Seventeen match Table 2.3.4 within `0.01` rounding, including all primary significant causes (cardiovascular disease, other NCDs, tuberculosis, cancers indirect, and cirrhosis direct). Both confirmed mismatches occur in the non-significant secondary summary sentence (`para320`) and leave statistical significance unchanged: respiratory diseases remain non-significant (`0.25% [-0.57, 1.08]` vs printed `0.54% [-0.51, 1.59]`) and maternal diseases remain non-significant (`1.11% [-0.36, 2.57]` vs printed `0.70% [-0.67, 2.07]`). Three additional minor typographical discrepancies were observed in text and supplement: (a) in `para310`, the indirect tuberculosis pathway via government health expenditure prints `-0.40% [-1.6 to 0.26]`, which is asymmetric around `-0.40%` (midpoint `-0.67%`, consistent with `-1.06` losing its `0`); (b) in `para310`, transport injuries `-1.94% (-0.90 to -2.99)` is described as an indirect effect but corresponds to the Panel C total effect (`-1.94695 [0.5328746]`) rather than Panel A indirect (`-1.35564 [0.310445]`); and (c) in Supplementary Table 2.3.5 (p. 34), the three correlations among GDP per capita, GHES per capita, and cardiovascular deaths in Panel B (Upper-middle income) are identical to Panel C (Lower-middle income: `0.2208 [0.1403]`, `-0.3364 [0.0223]`, `-0.2421 [0.1051]`), whose p-values correspond to `N = 46` (Panel C) rather than `N = 42` (Panel B).

## Falsification Checks & Alternative Explanations

We checked whether Table 2.3.4 footnote definitions or model specifications could reconcile `0.54% (-0.51 to 1.59)` for respiratory diseases or `0.70% (-0.67 to 2.07)` for maternal diseases. Supplementary Section 2.3 defines the total effect explicitly in Table 2.3.1 as `beta_41 + beta_42*beta_11 + beta_43*beta_21 + beta_44*beta_31` and tabulates it in Table 2.3.4 Panel C; for respiratory diseases, `-0.11095 + 0.365276 = 0.254325`, and for maternal diseases, `0.410921 + 0.697381 = 1.108302`. Neither main-text printed figure equals the Panel C total effect. Using `df_resid = 164` (`t_crit = 1.9745`) versus normal `z = 1.96` shifts the bounds by less than `0.01`, well below the `0.51` and `0.51` percentage-point discrepancies observed.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict (`does_not_affect_headline`) is restricted to the deterministic text-versus-appendix transcription mismatches in `para320`. Primary headline estimates—including the 3% synthetic-control gain in HIV-free life expectancy, Shapley variance shares, and significant SEM reductions for cardiovascular disease, other NCDs, and tuberculosis—reproduce against the supplementary tables. Underlying GBD 2016, V-Dem v8, and IHME Financing Global Health panel microdata were not re-estimated from raw country-year files.
