# Audit Report: The Lancet Commission on prostate cancer: planning for the surge in cases

- Work ID: `nutr-pmc7617369`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)00651-2`
- PMCID: `PMC7617369`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is The Lancet Commission on prostate cancer published in The Lancet in 2024 (DOI `10.1016/s0140-6736(24)00651-2`, PMCID `PMC7617369`, OpenAlex `W4393926609`, cited 974 times in the catalog snapshot). The canonical anchor is the NCBI/Europe PMC JATS XML full text (`pmc_pmc7617369`), verified by SHA-256 hash `edcfc7fb807285e1d1cc2a11a2293fd09a8fb7ecbdfb0bc8177cfe11620dd57e` in `source_snapshot.json`. The Commission synthesizes epidemiological data from the International Agency for Research on Cancer (IARC) Global Cancer Observatory and WHO mortality databases across 185 countries and territories and projects global prostate cancer incidence from 1.4 million new cases in 2020 to 2.9 million in 2040. It contains one qualitative summary table (Table 1, metastatic treatment options in low- and middle-income versus high-income countries), eight boxed panels, and nine figures. Clinical trial identifiers `NCT04564027`, `NCT04821622`, and `ISRCTN66357938` are cited only as external ongoing trials within the literature narrative rather than as trials conducted by the Commission, so no registry-alignment check applies.

## Audited Claims & Verbatim Quotes

Three quantitative claims embedded in the Commission text were anchored and verified verbatim against the JATS XML. First, in discussing radical therapy versus watchful waiting (citing SPCG-4), the text reports "Although surgery was associated with a 38% reduction in survival (hazard ratio 0·62 [95% CI 0·44–0·87]; p=0·01)". Second, in Panel 4 on radiotherapy access in Brazil, the text states "Of the 439 health regions in the country, 329 (75%) do not have radiotherapy machines, and 307 (70%) do not have radiation oncologists." Third, in reviewing community PSA screening results, the text states "showed that 14 (3%) of the 422 participants who underwent PSA testing had prostate cancer."

## Deterministic Forensic Verification

Three deterministic forensic checks were executed against the anchored XML quotes:

1. `chk-hr-spcg4-0-62` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Using the reported hazard ratio `0.62` and 95% confidence interval bounds `0.44` and `0.87`, the derived geometric midpoint is `sqrt(0.44 * 0.87) = 0.6187`. This value rounds to `0.62` at two decimal places and sits inside the rounding tolerance `[0.615, 0.625]`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-brazil-radiotherapy-regions` (`contingency`): Treating the 439 health regions as a `1x2` partition (`329` without radiotherapy machines and `110` with radiotherapy machines), `329 / 439 = 74.943%`, which rounds to the printed `75%` at zero decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-psa-testing-14-of-422` (`contingency`): Treating the 422 PSA-tested participants as a `1x2` partition (`14` with prostate cancer and `408` without), `14 / 422 = 3.318%`, which rounds to the printed `3%` at zero decimals. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the log-ratio midpoint check on `0.62 (0.44-0.87)`, perturbing the printed CI bounds across their two-decimal rounding intervals (`0.435` to `0.445` and `0.865` to `0.875`) yields a feasible geometric midpoint range from `0.6134` to `0.6240`, which overlaps the two-decimal rounding interval `[0.615, 0.625]` of `0.62`. For the two percentage checks, `329/439` (`74.943%`) is 0.443 percentage points above the `74.5%` rounding boundary, and `14/422` (`3.318%`) is 0.182 percentage points below the `3.5%` boundary, confirming both integer percentages are stable under standard rounding.

## Falsification Checks & Alternative Explanations

We checked whether any alternative denominator or missingness note applied to the Brazil health-region counts or the PSA-testing cohort. Both passages print the exact integer numerator and denominator in the same sentence (`329` of `439`, and `14` of `422`), leaving no ambiguity about missing observations. For the Commission's secondary mention of `307 (70%)` without radiation oncologists out of `439` regions, `307 / 439 = 69.932%`, which independently rounds to `70%`. Note also that the Lancet middle dot (`·`) is used consistently throughout as the decimal separator and spaces are used as thousands separators (`33 000–42 000`).

## Limitations & Scope of Verdict

This audit verdict (`REPRODUCED_CLEAN`) is restricted to the three deterministically checked quantitative claims in the Commission text. Table 1 is purely qualitative and contains no computable counts or rates. The IARC Global Cancer Observatory 2040 projections shown in Figure 5 rely on underlying country-level registry series and custom annual percent change parameters that are not printed as raw input tables in the JATS XML and were therefore not recomputed. One textual phrasing nuance is noted without flagging a statistical defect: the sentence citing SPCG-4 (`hazard ratio 0·62 [95% CI 0·44–0·87]`) writes "38% reduction in survival" whereas an HR of `0.62` corresponds to a 38% reduction in mortality hazard; CrossRef also records a subsequent erratum (`10.1016/s0140-6736(24)00748-7`).
