# Audit Report: Effect of long-lasting insecticidal nets with and without piperonyl butoxide on malaria indicators in Uganda (LLINEUP): a pragmatic, cluster-randomised trial embedded in a national LLIN distribution campaign

- Work ID: `clin-pmc7181182`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)30214-2`
- PMCID: `PMC7181182`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the LLINEUP cluster-randomised trial in eastern and western Uganda evaluating long-lasting insecticidal nets (LLINs) with piperonyl butoxide (PBO) versus non-PBO LLINs across 104 health sub-districts (52 clusters per combined arm), published in The Lancet in 2020 (DOI `10.1016/s0140-6736(20)30214-2`, PMCID `PMC7181182`). The canonical source anchor in `source_snapshot.json` is the PMC JATS XML full text (`pmc_pmc7181182`). The trial was prospectively registered with ISRCTN (`ISRCTN17516395`); no ClinicalTrials.gov JSON record applies.

## Audited Claims & Verbatim Quotes

Six quantitative claims were anchored to exact spans in the JATS XML:

1. Table 1 cluster stratification by region (`.//table-wrap[@id='tbl1']`): `"Number of clusters 52 52 37 32 15 20 Eastern region 17 21 13 16 4 5 Western region 35 31 24 16 11 15"`.
2. Table 1 cluster-level baseline proportions (`.//table-wrap[@id='tbl1']`): `"Household in the lowest tertile of wealth* 33% (17) 34% (20) ... Households with modern house construction* 26% (21) 28% (22) ... Households with at least one LLIN* 64% (14) 66% (14) ... Households with adequate LLINs* 17% (11) 19% (12)"`.
3. Table 2 6-month intention-to-treat (ITT) parasite prevalence counts (`.//table-wrap[@id='tbl2']`): `"6 months Non-PBO LLIN 552/3867 (14%) Reference .. 556/3844 (15%) Reference .. PBO LLIN 418/3798 (11%) 0·78 (0·66-0·92) 0·0038"`.
4. Table 2 12-month ITT parasite prevalence ratio (`.//table-wrap[@id='tbl2']`): `"12 months Non-PBO LLIN 486/3791 (13%) Reference .. 493/3802 (13%) Reference .. PBO LLIN 427/3918 (11%) 0·80 (0·68-0·95) 0·0086"`.
5. Table 2 18-month ITT parasite prevalence ratio (`.//table-wrap[@id='tbl2']`): `"18 months Non-PBO LLIN 544/3980 (14%) Reference .. 558/3976 (14%) Reference .. PBO LLIN 474/3915 (12%) 0·94 (0·80-1·10) 0·46"`.

## Deterministic Forensic Verification

All six checks returned clean results:

1. `chk-t1-clusters-region` (contingency): Regional cluster counts sum to 52 in Non-PBO LLIN (`17 + 35`) and 52 in PBO LLIN (`21 + 31`), and to 38 Eastern and 66 Western (104 total), matching the stratified design in Methods.
2. `chk-baseline-carlisle` (baseline_carlisle): Across the four cluster-level baseline percentages (`n1=52`, `n2=52`), the correlation-adjusted Stouffer statistic is `Z = -0.235` (two-sided `p = 0.814`), consistent with ordinary randomised baseline variation.
3. `chk-t2-itt-parasite-6m` (contingency): At 6 months ITT, `552/3867 = 14.27%` (rounds to `14%`) and `418/3798 = 11.01%` (rounds to `11%`). Across Table 2, every combined-arm numerator and denominator equals the exact sum of the PermaNet and Olyset strata (`440 + 112 = 552`, `2713 + 1154 = 3867`; `275 + 143 = 418`, `2385 + 1413 = 3798`).
4. `chk-t2-itt-pr-6m` (table_ratio_and_subgroup): The geometric midpoint of `[0.66, 0.92]` is `0.779`, matching `0.78` with consistent p-value (`0.0038` vs implied Wald `0.0032`).
5. `chk-t2-itt-pr-12m` (table_ratio_and_subgroup): The geometric midpoint of `[0.68, 0.95]` is `0.804`, matching `0.80` with consistent p-value (`0.0086` vs implied Wald `0.0099`).
6. `chk-t2-itt-pr-18m` (table_ratio_and_subgroup): The geometric midpoint of `[0.80, 1.10]` is `0.938`, matching `0.94` with consistent p-value (`0.46` vs implied Wald `0.44`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All prevalence ratio checks hold within 2-decimal rounding of the printed bounds (`±0.005`), and all Table 2 and Table 3 combined-arm counts conserve the PermaNet plus Olyset subtotals across all 6-month, 12-month, and 18-month ITT and as-treated surveys.

## Falsification Checks & Alternative Explanations

We checked Table 2 and Table 3 across all 36 `n/N (%)` cells and all 36 prevalence ratio CIs, and Table 4 across all 18 density ratio CIs. Every printed `n/N (%)` percentage reproduces at zero decimals, and all log-scale midpoints align with their printed ratios and p values (the minor rounding boundary on Table 4 6-month as-treated PermaNet 3.0 density ratio `0.13 [0.08–0.23]`, geometric midpoint `0.1356`, lies within bound-rounding tolerance). Note that Table 2 contingency testing omits unadjusted chi-square comparison against the printed cluster-adjusted p-value (`0.0038`), because cluster-level correlation inflates variance relative to individual-level chi-square; instead, CI-to-p consistency was verified directly on the cluster-adjusted prevalence ratio.

## Limitations & Scope of Verdict

This audit verified Table 1 cluster stratification and baseline balance, Table 2 primary parasite prevalence counts and ratios, and consistency across Table 3 and Table 4 estimates. Individual cluster-level survey records and appendix tables were not re-executed. Two minor typographical observations in Table 1 were noted but not counted as statistical findings: (a) baseline children tested for parasitaemia in Table 1 sum to `4328 + 4506 = 8834` versus `n=8836` in Results text (a 2-child difference), and (b) two IQR upper bounds in Table 1 (`25% (7-42%)` and `27% (20-42%)`) carry a trailing percent symbol inside parentheses.
