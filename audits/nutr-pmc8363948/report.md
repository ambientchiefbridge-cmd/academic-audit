# Audit Report: Parental education and inequalities in child mortality: a global systematic review and meta-analysis

- Work ID: `nutr-pmc8363948`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00534-1`
- PMCID: `PMC8363948`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the global systematic review, Demographic and Health Survey (DHS) microdata analysis, and MR-BRT meta-regression by Balaj et al. published in The Lancet in 2021 (DOI `10.1016/s0140-6736(21)00534-1`, PMCID `PMC8363948`, PROSPERO `CRD42020141731`). The canonical anchor is the NCBI PMC JATS XML full text (`pmc_pmc8363948`), recorded with its SHA-256 digest in `source_snapshot.json`.

The study synthesizes 186 studies from a systematic review of 5,339 unique records with primary individual-level analyses of 114 DHS surveys across 58 countries (3,112,474 livebirths and 318,619 under-5 deaths), yielding 300 studies across 92 countries and 2,174 extracted effect-size observations (1,811 for maternal education and 363 for paternal education).

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to exact XML XPaths in `proof.json`. In Table 2 (`tbl2`), total observations are `1811` for maternal education and `363` for paternal education. Under `Age interval`, maternal counts read `0–27 days 547 (30·20%)`, `1–11 months 437 (24·13%)`, `1–4 years 26 (1·44%)`, `0–4 years 194 (10·71%)`, `0–11 months 554 (30·59%)`, and `1 month to 4 years 53 (2·93%)`, while paternal counts read `67 (18·46%)`, `60 (16·53%)`, `8 (2·20%)`, `76 (20·94%)`, `134 (36·91%)`, and `18 (4·96%)`. Under `Studied years`, maternal counts span `1970–79` (`76 [4·20%]`) through `2010–19` (`237 [13·09%]`), and paternal counts span `1970–79` (`27 [7·44%]`) through `2010–19` (`12 [3·31%]`). The Results text (`cesec80`) states `2174 extracted effect sizes suitable for analysis`. Table 3 (`tbl3`) reports exposure coefficients per year of schooling of `-0·054 (-0·057 to -0·050)` for maternal education and `-0·046 (-0·051 to -0·042)` for paternal education.

## Deterministic Forensic Verification

All four kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-t2-age-interval-conservation` (`contingency`): Maternal age-interval counts (`547 + 437 + 26 + 194 + 554 + 53 = 1811`) and paternal age-interval counts (`67 + 60 + 8 + 76 + 134 + 18 = 363`) sum to the printed column totals and conserve `2174` total observations. All 12 printed percentages reproduce exactly at two decimal places.
2. `chk-t2-studied-years-conservation` (`contingency`): Decade-stratified maternal counts (`76 + 443 + 555 + 500 + 237 = 1811`) and paternal counts (`27 + 47 + 93 + 184 + 12 = 363`) sum to the printed column totals, and all 10 printed percentages reproduce exactly at two decimal places.
3. `chk-total-observations-conservation` (`supplement_conservation`, `denominator_conservation`): Maternal (`1811`) plus paternal (`363`) observations sum exactly to the `2174` observations reported in Results (`1811 / 2174 = 83.30%` and `363 / 2174 = 16.70%`, matching printed `83·3%` and `16·7%`).
4. `chk-t3-maternal-exposure-coef` (`regression_consistency`): The Table 3 maternal education slope (`-0.054`) lies strictly inside its printed 95% interval (`-0.057` to `-0.050`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every Table 2 percentage in the verified blocks uses `1811` (maternal) or `363` (paternal) as its denominator and rounds to two decimal places without drift. The abstract's dose-response extrapolations also satisfy exponential scaling within one-decimal rounding: a per-year under-5 mortality reduction of `3.04%` (`RR = 0.9696`) yields `1 - 0.9696^6 = 16.90%` at 6 years (printed `16.9%`), `1 - 0.9696^12 = 30.95%` at 12 years (printed `31.0%`), and `1 - 0.9696^16 = 39.00%` at 16 years (printed `39.0%`). Paternal reduction of `1.57%` per year (`RR = 0.9843`) similarly yields `9.06%` at 6 years (printed `9.1%`), `17.30%` at 12 years (printed `17.3%`), and `22.38%` at 16 years (printed `22.4%`).

## Falsification Checks & Alternative Explanations

Two Table 2 sections not counted in the four conservation checks show expected partial sums rather than arithmetic errors. Under `Study design`, the six listed categories sum to `1803` (rather than `1811`) for maternal education because `8` observations come from minor eligible designs listed in Table 1 (`case-cohort` or `non-randomised` trials) that were omitted as rows in Table 2 while keeping `1811` as the percentage denominator (`1114 / 1811 = 61.51%`). Under `GBD super-region`, the seven regional rows sum to `1555` (maternal) and `347` (paternal) because multi-region or global observations are excluded from single-super-region rows while retaining `1811` and `363` as denominators (`773 / 1811 = 42.68%`). In addition, paragraph 56 prints `0.0115%` and `±0.138%` with `%` signs when discussing log-scale random-effects SDs (`0.011` and `0.007` in Table 3 without `%`), which is a unit-notation slip rather than a numerical error (`0.0115 * 12 = 0.138`).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict is limited to the audited Table 2 observation counts and percentages, total observation conservation, and Table 3 coefficient containment inside the cached JATS XML. It does not re-execute the MR-BRT mixed-effects meta-regression, verify individual-level DHS synthetic cohort survival scripts, or inspect supplementary extraction files (`appendix 1` through `appendix 4`).
