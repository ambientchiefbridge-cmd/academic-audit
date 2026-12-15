# Audit Report: Global age-sex-specific all-cause mortality and life expectancy estimates for 204 countries and territories and 660 subnational locations, 1950–2023: a demographic analysis for the Global Burden of Disease Study 2023

- Work ID: `nutr-pmc12535839`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)01330-3`
- PMCID: `PMC12535839`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the Global Burden of Disease Study 2023 (GBD 2023) demographic analysis by Schumacher et al., published in The Lancet in October 2025 (DOI `10.1016/s0140-6736(25)01330-3`, PMCID `PMC12535839`). The canonical anchor is the NCBI PMC JATS XML full text (`pmc_pmc12535839`), recorded with its SHA-256 digest in `source_snapshot.json`.

The study introduces the unified OneMod statistical framework (SpXMod generalised linear modelling plus KReg multivariate kernel smoothing) across 24,025 data sources to estimate age-sex-specific all-cause mortality and life expectancy from 1950 to 2023 across 204 countries and territories and 660 subnational locations, reporting posterior means and 95% uncertainty intervals (UIs) from 1,000 draws.

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to exact XML XPaths in `proof.json`. Table 1 (`tbl1`) reports 2023 global under-5 mortality of `36·3 (35·7 to 36·9)` per 1,000, global female and male life expectancy at birth of `76·3 (76·0 to 76·6)` and `71·5 (71·2 to 71·8)` years, and `60 100·0 (59 000·0 to 61 100·0)` thousand total deaths. In Results (`cesec90`), the text states that during 2021–23 `age-standardised mortality rates improved for 194 (95·1%) of 204 countries` with `125 (61·3%) of 204` recovering to 2019 levels, that `157 (77·0%) of 204` experienced life expectancy declines in 2020–21, that `130 (63·7%) of 204` exceeded 2019 life expectancy by 2023, and that female global life expectancy rose from `51·2 (95% UI 50·6–51·7)` years in 1950 to `76·3 (76·0–76·6)` years in 2023, `an increase of 25·1 (24·5–25·7) years`.

## Deterministic Forensic Verification

All four kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-t1-global-u5mr-ui` (`regression_consistency`): Table 1 global under-5 mortality rate (`36.3` per 1,000) lies strictly inside its printed 95% UI (`35.7` to `36.9`). An exhaustive scan of all 2,115 parenthetical UI cells across Table 1 confirmed zero cases of inverted bounds or estimates outside their 95% UIs.
2. `chk-results-recovery-204-countries` (`contingency`): Country counts in 2021–23 (`194 / 204 = 95.10%`, printed `95.1%`; `125 / 204 = 61.27%`, printed `61.3%`) reproduce cleanly at one decimal place.
3. `chk-results-pandemic-decline-countries` (`contingency`): Pandemic life expectancy counts (`157 / 204 = 76.96%`, printed `77.0%`; `130 / 204 = 63.73%`, printed `63.7%`) reproduce cleanly at one decimal place.
4. `chk-results-female-le-gain-conservation` (`supplement_conservation`, `denominator_conservation`): Scaled to tenths of years, 1950 female life expectancy (`51.2`) plus the 1950–2023 gain (`25.1`) equals `76.3` years in 2023 exactly (and likewise for males: `47.9 + 23.6 = 71.5`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We additionally verified every printed `Estimated - Expected = Difference` entry across all 235 rows of Table 2 (females), all 235 rows of Table 3 (males), and all 6 rows of Table 4 (Global and SDI quintiles) across 1950, 1990, 2000, 2010, and 2023. Zero rows exceeded one-decimal rounding tolerance (`0.16` years). In Table 1, summing the seven GBD super-region death totals (`4540.0 + 10700.0 + 3880.0 + 3420.0 + 12500.0 + 16100.0 + 8910.0`) yields `60 050.0` thousand versus `60 100.0` thousand global, consistent with the Methods rule rounding count data to three significant figures.

## Falsification Checks & Alternative Explanations

We examined two potential discrepancies in Results and Discussion that do not constitute deterministic errors from the main text alone. First, Results paragraph 62 reports `194 (95·1%) of 204` countries improved in age-standardised mortality rates during 2021–23, whereas Discussion paragraph 90 refers to `substantial recovery in age-standardised mortality rates for 192 of 204 countries and territories`. Because `appendix 2 table S3A` is external to the cached JATS file, we cannot distinguish whether `192` reflects a minimum-magnitude threshold for "substantial recovery" or an un-updated count from an earlier draft, so it is noted as an unverified observation rather than counted as a defect. Second, the `1`-year rounding offset in Table 4 (`73.8 - 73.7 = 0.1`, `79.5 - 77.9 = 1.6` vs printed `1.7`) reflects unrounded posterior differences rounded independently to one decimal place.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict is limited to the audited Table 1–4 figures, UI containment checks, and Results country-share and life-expectancy arithmetic in the cached JATS XML. It does not re-execute the OneMod/SpXMod/KReg pipeline or audit `appendix 1` and `appendix 2` supplementary tables.
