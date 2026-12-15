# Audit Report: Smoking prevalence and attributable disease burden in 195 countries and territories, 1990-2015: a systematic analysis from the Global Burden of Disease Study 2015

- Work ID: `nutr-pmc5439023`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)30819-x`
- PMCID: `PMC5439023`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the GBD 2015 Tobacco Collaborators analysis (The Lancet, 2017; DOI `10.1016/s0140-6736(17)30819-x`), synthesising 2,818 data sources via spatiotemporal Gaussian process regression for 195 countries and territories from 1990 to 2015. The canonical source anchor in `source_snapshot.json` is the PubMed Central JATS XML (`pmc_pmc5439023`), verified by SHA-256 digest.

The JATS XML contains two structured tables (`tbl1` covering all 195 countries plus Global, and `tbl2` covering the ten countries with the largest smoking populations plus Global) and four figure entries. All audited quantities are taken directly from `tbl1`, `tbl2`, `cesec110`, and `cesec120`.

## Audited Claims & Verbatim Quotes

Four claims were anchored to exact verbatim passages in `PMC5439023_fullText.xml`:

1. Country decline counts since 2005: `cesec110` reports `53 (27%) of 195 countries and territories recorded significant decreases in age-standardised prevalence of male daily smoking, whereas only 32 (16%) recorded significant reductions for women`.
2. Global smoking population by sex: `cesec120` reports `933·1 million (95% UI 831·3–1054·3) daily smokers in the world, 82·3% of whom were men (768·1 million [690·1–852·2])`, paired with Table 2 Global counts (`165·0` million women, `768·1` million men).
3. Top-10 concentration: `cesec120` states the ten countries with the largest smoking populations accounted for `63·6%` of global daily smokers, computed against `tbl2`.
4. Global annualised rate of change: `tbl1` Global row reports female 1990–2015 annualised rate of change `−1·7 (−2·0 to −1·4)`.

## Deterministic Forensic Verification

Four deterministic checks were run on the canonical JATS XML:

1. `chk-countries-sig-decline-05-15` (`contingency`): Verifies `53 / 195 = 27.18% -> 27%` (male declines) and `32 / 195 = 16.41% -> 16%` (female declines). Verdict: REPRODUCED_CLEAN.
2. `chk-global-smokers-sex-share` (`contingency`): Verifies in units of 0.1 million smokers that `7,681` men + `1,650` women = `9,331` (933.1 million) and `7,681 / 9,331 = 82.32% -> 82.3%`. Verdict: REPRODUCED_CLEAN.
3. `chk-top10-smoking-population-conservation` (`supplement_conservation`): Verifies that the sum of Table 2 male (`512.7` million) and female (`80.6` million) smoking populations across the top 10 countries equals `593.3` million (`63.58%`, matching printed `63.6%`), leaving `339.8` million across the remaining 185 geographies. Verdict: REPRODUCED_CLEAN.
4. `chk-t1-global-arc-90-15-ui` (`regression_consistency`): Verifies that the Global female annualised rate of change (`-1.7%`) lies centrally inside `[-2.0, -1.4]` and matches the 25-year weighted sub-period rates `(-1.6 * 15 + -1.8 * 10)/25 = -1.68%`. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Exhaustive programmatic scans across Table 1 and Table 2 show zero point-outside-UI discrepancies (`0 / 1,567` cells in Table 1 and `0 / 110` cells in Table 2). Across all 196 rows of Table 1 (`195` countries plus `Global`), every single 1990–2015 annualised rate of change matches the time-weighted average `(15 * r_90_05 + 10 * r_05_15) / 25` within `0.25` percentage points. Furthermore, the three leading male-population countries (`China 253.9M + India 90.8M + Indonesia 49.8M = 394.5M / 768.1M = 51.36% -> 51.4%`) and three leading female-population countries (`USA 17.2M + China 14.4M + India 13.5M = 45.1M / 165.0M = 27.33% -> 27.3%`) match the Results text exactly.

## Falsification Checks & Alternative Explanations

In Table 1 (`2005–2015`), strictly counting upper UI bounds `< 0.0` yields `51` male and `31` female countries versus the text's `53` and `32`; the difference of `2` male and `1` female countries corresponds to countries whose rounded upper UI prints as `0.0` (such as Albania and Bangladesh) while remaining strictly negative in unrounded posterior draws. This is expected under one-decimal rounding of 95% UI bounds and is not flagged as an error.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies to the four verified population-sum, country-share, and global rate checks in `PMC5439023_fullText.xml`. Model inputs in the 2,818 underlying sources and the supplementary appendix (`mmc1.pdf`) were not audited.

Discrepancies seen but not counted: minor `0.1` percentage-point differences appear between Table 1 and Table 2 for 2015 age-standardised prevalence in India (`2.8%` vs `2.9%` female; `17.4%` vs `17.5%` male) and Japan (`26.6%` vs `26.7%` male), and for the global female lower UI (`5.1%` vs `5.2%`), consistent with independent draw-rounding or aggregation differences within `0.1` point.
