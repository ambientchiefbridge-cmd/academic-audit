# Audit Report: Global burden and strength of evidence for 88 risk factors in 204 countries and territories, 1990–2021: a systematic analysis for the Global Burden of Disease Study 2021

- Work ID: `nutr-pmc11120204`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)00933-4`
- PMCID: `PMC11120204`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the GBD 2021 systematic analysis of 88 risk factors across 204 countries and territories and 811 subnational locations from 1990 to 2021, published in The Lancet on May 18, 2024 (DOI `10.1016/s0140-6736(24)00933-4`, cited 3940 times in OpenAlex). The canonical anchor is the NCBI PMC JATS full-text XML (`pmc_pmc11120204`, SHA-256 `61b339b2da3dd70a185b4c753da859b366444db6e705a173a7f7a5342685b409`). Alongside conventional relative-risk and population-attributable-fraction estimates with 95% uncertainty intervals (95% UI), the study introduces Burden of Proof Risk Function (BPRF) star ratings (one to five stars) across `n = 211` selected risk-outcome pairs.

## Audited Claims & Verbatim Quotes

We anchored and tested the BPRF risk-outcome counts in Table 1 (`table-wrap[@id='tbl1']`) and their corresponding percentages in the Summary/Methods overview (`sec[@id='cesec20']`) and Results (`sec[@id='cesec130']`). Table 1 lists `Number of risk–outcome pairs (n=211)` as 52 (one star), 79 (two stars), 55 (three stars), 13 (four stars), and 12 (five stars). The overview states "Of the 211 risk-outcome pairs analysed with the BPRF methodology, 80 (37·9%) received a rating of three to five stars... while 131 (62·1%) received one to two stars". The Results section reports "12 (5·7%)" five-star pairs, "13 (6·1%) risk-outcome pairs" at four stars, "55 (26·0%) pairs" at three stars, "79 (37·4%)" at two stars, and "52 (24·6%)" at one star.

## Deterministic Forensic Verification

Two checks reproduced cleanly and two percentage checks returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`, yielding an overall verdict of `FINDING_CONFIRMED` with `headline_finding_impact` set to `does_not_affect_headline`.

1. `chk-supp-bprf-table1-conservation` (`supplement_conservation`, mode `denominator_conservation`). Table 1 counts `[52, 79, 55, 13, 12]` sum exactly to 211. Verdict: `REPRODUCED_CLEAN`.
2. `chk-cnt-bprf-coarse-split` (`contingency`). The coarse split `[80, 131]` out of 211 reproduces 80/211 = 37.915% (37.9%) and 131/211 = 62.085% (62.1%). Verdict: `REPRODUCED_CLEAN`.
3. `chk-cnt-bprf-four-star-pct` (`contingency`). For 13 of 211 pairs, the exact percentage is 6.1611%, which rounds to 6.2% under both half-up and half-even rounding, contradicting the printed 6.1% by 0.061 percentage points. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
4. `chk-cnt-bprf-three-star-pct` (`contingency`). For 55 of 211 pairs, the exact percentage is 26.0664%, which rounds to 26.1% under both half-up and half-even rounding, contradicting the printed 26.0% by 0.066 percentage points. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram compares the five printed percentages against exact rational arithmetic over denominator `N = 211`. While `12/211 = 5.687%` (5.7%), `79/211 = 37.441%` (37.4%), and `52/211 = 24.645%` (24.6%) reproduce exactly, `13/211 = 6.161%` and `55/211 = 26.066%` both sit above the `.x5` midpoint and therefore round to `6.2%` and `26.1%`. Because two categories are rounded downward by ~0.06 percentage points, the five mutually exclusive star-rating percentages sum to `5.7 + 6.1 + 26.0 + 37.4 + 24.6 = 99.8%` rather than `100.0%`, and the three-to-five-star subtotal sums to `5.7 + 6.1 + 26.0 = 37.8%` versus the paper's own printed subtotal of `80 (37.9%)`.

## Falsification Checks & Alternative Explanations

We tested alternative integer denominators and alternative rounding rules. No integer denominator from 200 to 220 reproduces all seven printed percentages simultaneously: for example, `N = 212` gives `13/212 = 6.13%` (6.1%) but fails four of the remaining percentages (`55/212 = 25.94%`, `79/212 = 37.26%`, `52/212 = 24.53%`, `131/212 = 61.79%`). Truncation (flooring to one decimal place) reproduces `6.1%` and `26.0%` but contradicts `12/211 = 5.687%` (printed `5.7%`), `80/211 = 37.915%` (printed `37.9%`), and `131/211 = 62.085%` (printed `62.1%`), which were rounded up. Table 1 footnotes report no missing or excluded pairs out of `n = 211`.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict is strictly bounded to the two 0.06–0.07 percentage-point rounding discrepancies on the four-star (`13/211`) and three-star (`55/211`) BPRF categories. As noted in `what_still_stands`, the underlying counts (`52, 79, 55, 13, 12`; total `211`), the coarse two-bin split (`37.9%` and `62.1%`), and all GBD 2021 risk-attributable burden and summary exposure value estimates are unaffected.
