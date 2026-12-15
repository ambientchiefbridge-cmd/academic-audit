# Audit Report: Evaluating the impact of alcohol minimum unit pricing on deaths and hospitalisations in Scotland: a controlled interrupted time series study

- Work ID: `nutr-pmc10154457`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(23)00497-x`
- PMCID: `PMC10154457`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2023 controlled interrupted time series study by Wyper and colleagues published in The Lancet (DOI `10.1016/s0140-6736(23)00497-x`, PMCID `PMC10154457`, 180 citations in catalog metadata). The canonical source anchor is the full-text JATS XML (`pmc_pmc10154457`), recorded with its SHA-256 hash in `source_snapshot.json`.

All numerical figures reported below are printed in the XML unless marked as derived. The study analyses monthly alcohol-attributable deaths and hospitalisations in Scotland versus England from Jan 1, 2012, to Dec 31, 2020, using SARIMA models on log-transformed rates (`cesec20`) and exponentiating coefficients to percentage changes with 95% confidence intervals. The XML contains three tables (`tbl1`, `tbl2`, `tbl3`) and two figures. No figure image was read; all audited quantities come from printed prose and XML table cells.

## Audited Claims & Verbatim Quotes

Six effect estimates across Tables 1, 2, and 3 were audited after transforming printed percentage changes `p` into multiplicative ratios `1 + p/100`:

1. Primary outcome all deaths (`chk-t1-all-deaths`, `tbl1`): `"Deaths All deaths -13·4% (-18·4 to -8·3) -156 (-243 to -69) 0·0004"`.
2. Deaths from chronic causes (`chk-t1-deaths-chronic`, `tbl1`): `"Deaths from chronic causes -14·9% (-20·8 to -8·5) -186 (-253 to -119) <0·0001"`.
3. Primary outcome all hospitalisations (`chk-t1-all-hospitalisations`, `tbl1`): `"Hospitalisations All hospitalisations -4·1% (-8·3 to 0·3) -411 (-908 to 86) 0·064"`.
4. Hospitalisations for chronic causes (`chk-t1-hosp-chronic`, `tbl1`): `"Hospitalisations for chronic causes -7·3% (-9·5 to -4·9) -622 (-880 to -364) <0·0001"`.
5. Deprivation decile 1 deaths (`chk-t2-deaths-decile1`, `tbl2`): `"Deprivation decile 1 (Most deprived) -21·6% (-31·8 to -10·0) -6·8% (-11·9 to -1·3)"`.
6. Unobserved components sensitivity model for deaths (`chk-t3-deaths-ucm`, `tbl3`): `"Modelled using unobserved components model -13·0% (-20·7 to -4·5) -4·4% (-9·8 to 1·4)"`.

## Deterministic Forensic Verification

Six `table_ratio_and_subgroup` (`log_ratio_ci_midpoint`) checks were executed via the repository's forensic kernel:

1. `chk-t1-all-deaths`: Checked `0.866` with `95% CI (0.816 to 0.917)` and `p = 0.0004`. The bound-rounding geometric midpoint interval `[0.8645, 0.86553]` overlaps `[0.8655, 0.8665]`, and the CI excludes `1.0`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-deaths-chronic`: Checked `0.851` with `95% CI (0.792 to 0.915)` and `p < 0.0001`. Derived geometric midpoint is `0.8513`, and implied Wald `p < 0.0001`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-all-hospitalisations`: Checked `0.959` with `95% CI (0.917 to 1.003)` and `p = 0.064`. Derived geometric midpoint is `0.9590`, and implied Wald `p = 0.067`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-hosp-chronic`: Checked `0.927` with `95% CI (0.905 to 0.951)` and `p < 0.0001`. Derived geometric midpoint is `0.9277`, and implied Wald `p < 0.0001`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t2-deaths-decile1`: Checked `0.784` with `95% CI (0.682 to 0.900)`. Derived geometric midpoint is `0.7835`. Verdict: `REPRODUCED_CLEAN`.
6. `chk-t3-deaths-ucm`: Checked `0.870` with `95% CI (0.793 to 0.955)`. Derived geometric midpoint is `0.8702`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the multiplicative transformation (`1 + %/100`) derived from the log-linear rate specification in `cesec20`. Beyond the six counted checks, all remaining rows in Table 1 (`13` rows), Table 2 (`29` subgroup cells), and Table 3 (`14` sensitivity cells) were checked in Python: every percentage change and 95% CI converts to a multiplicative ratio matching its geometric midpoint within rounding tolerance (`<= 0.0010` on the ratio scale). All six absolute annual count estimates (`N per year`) in Table 1 (`-156`, `-186`, `10`, `-411`, `-622`, `146`) also equal the exact arithmetic midpoints of their printed 95% CIs.

## Falsification Checks & Alternative Explanations

We tested two potential sources of mismatch. First, for `All deaths` (`-13.4%`, `95% CI -18.4 to -8.3`, `p = 0.0004`), the derived asymptotic normal Wald `p` from the percentage CI is `< 0.00001`, whereas the printed `p = 0.0004` matches the linear-scale `N per year` CI (`-156`, `95% CI -243 to -69`, implied `z = 3.51`, `p = 0.00044`); both are well below `0.001`, so no significance decision changes. Second, we verified that `cesec20` explicitly states rates were log-transformed before SARIMA estimation and back-transformed, validating the log-scale midpoint test across Tables 1–3.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies to internal consistency of the printed percentage estimates, back-transformed confidence intervals, and p-values across Tables 1–3. Underlying monthly mortality and hospitalisation counts from Public Health Scotland, NHS Digital, and the Office for National Statistics require formal data-access applications (`cesec100`) and were not re-estimated. No discrepancies affecting the reported findings were identified.
