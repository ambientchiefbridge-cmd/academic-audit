# Audit Report: Global, regional, and national burden of household air pollution, 1990–2021: a systematic analysis for the Global Burden of Disease Study 2021

- Work ID: `nutr-pmc11971481`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)02840-x`
- PMCID: `PMC11971481`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the GBD 2021 global, regional, and national systematic analysis of household air pollution (HAP) from solid cooking fuels across 204 countries and territories from 1990 to 2021, published in The Lancet (DOI `10.1016/s0140-6736(24)02840-x`) and catalogued under the `nutrition-epi` track. The canonical source anchor is the PMC JATS XML full text (`pmc_pmc11971481`), hashed via SHA-256 in `source_snapshot.json`.

All numerical figures reported below are printed values from the JATS XML unless labelled as derived. The manuscript includes one table (`tbl1`, reporting solid cooking fuel exposure by fuel type for 1990, 2010, and 2021 and HAP-attributable DALYs in 2021 globally and across seven GBD super-regions) and six figure entries. No figure image was digitized, and no supplementary appendix file was audited.

## Audited Claims & Verbatim Quotes

Three ratio estimates with 95% confidence intervals from the Results (`.//sec[@id='cesec90']`) and Discussion (`.//sec[@id='cesec130']`) sections were anchored verbatim in `proof.json`. First, the dichotomous relative risk for cataract reads: "For cataract, with the burden of proof risk function approach and solid fuel use treated as a dichotomous risk factor ( appendix 1 p 39 ), RR was 2·52 (95% CI 1·36-4·50)." Second and third, the PM2.5 exposure adjustment ratios for males and children relative to females read: "The ratios we estimated were 0·64 (95% CI 0·52–0·79) for males and 0·85 (0·67–1·09) for children." The Methods section (`.//sec[@id='cesec20']`) specifies the MR-BRT Bayesian, regularised, trimmed meta-regression and burden-of-proof risk function framework.

## Deterministic Forensic Verification

Three checks were executed with the repository's deterministic forensic kernel using `table_ratio_and_subgroup` (`mode: log_ratio_ci_midpoint`).

1. `chk-rr-cataract`. For `RR = 2.52` (`95% CI 1.36–4.50`), the derived geometric midpoint of the printed bounds is `2.474`. Under 2-decimal rounding of the bounds, the midpoint range is `2.467` to `2.481`, yielding a log-scale asymmetry `z` of `0.060`, well inside kernel feasibility bounds. Verdict: `REPRODUCED_CLEAN`.
2. `chk-ratio-male-pm25`. For the male exposure ratio `0.64` (`95% CI 0.52–0.79`), the derived geometric midpoint is `0.641`, overlapping the 2-decimal rounding interval `[0.635, 0.645]` for `0.64` (`z = 0.013`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-ratio-child-pm25`. For the child exposure ratio `0.85` (`95% CI 0.67–1.09`), the derived geometric midpoint is `0.855`, touching the upper boundary of the 2-decimal rounding interval `[0.845, 0.855]` for `0.85` (`z = 0.042`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each verified check tests whether the printed ratio lies within plausible log-scale symmetry bounds of its printed 95% CI. Because Bayesian MR-BRT models can produce slight asymmetry from posterior draws or between-study heterogeneity corrections, `chk-rr-cataract` (`0.046` below `2.52`) sits cleanly within the kernel's asymmetry tolerance (`z = 0.060 < 0.35`). Independently, Table 1 (`tbl1`) fuel-specific exposure shares in 2021 sum cleanly to total solid cooking fuel exposure globally (`5.4 + 2.6 + 1.7 + 24.0 = 33.7%` vs printed `33.8%`, within 1-decimal rounding), and the seven super-region 2021 DALY counts sum to `111.54` million against the global `111.0` million (`95% UI 75.1–164.0`).

## Falsification Checks & Alternative Explanations

Two typographical printing errors were observed in Table 1 (`tbl1`) outside the deterministic kernel's check types and are recorded here as uncounted observations:

1. Sub-Saharan Africa wood-fuel exposure (2021): Table 1 prints `61·3% (59·9–2·6)`, where the upper 95% UI bound (`2.6`) is smaller than both the point estimate (`61.3`) and the lower bound (`59.9`), consistent with a dropped tens digit (`62.6`).
2. South Asia DALYs count (2021): Under the column `Number (in millions), all ages`, Table 1 prints `47·2% (31·9–64·9)` with a spurious percent sign; the adjacent `DALYs (%), all ages` column for South Asia prints `6·8% (4·6–9·3)`, and summing the seven super-region counts (`0.835 + 0.0194 + 1.79 + 2.5 + 47.2 + 20.0 + 39.2 = 111.54` million) confirms `47.2` is in millions rather than a percentage.

Additionally, the Discussion contains one minor UI label typo (`96% UI 3·06–3·10` for 2010 global exposed population, where `95% UI` was intended).

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies strictly to the three log-ratio midpoint checks in `proof.json`. It does not verify the underlying MR-BRT exposure-response spline regressions, spatiotemporal Gaussian process regression exposure models, or figures and appendix tables not included in the JATS XML. The two Table 1 printing errors fall outside the repository's 41 kernel check types and are documented here neutrally as uncounted observations.
