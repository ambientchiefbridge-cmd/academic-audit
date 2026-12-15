# Audit Report: Global, regional, and national disability-adjusted life-years (DALYs) for 333 diseases and injuries and healthy life expectancy (HALE) for 195 countries and territories, 1990-2016: a systematic analysis for the Global Burden of Disease Study 2016

- Work ID: `nutr-pmc5605707`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)32130-x`
- PMCID: `PMC5605707`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study 2016 (GBD 2016) DALYs and healthy life expectancy (HALE) systematic analysis published in *The Lancet* (DOI `10.1016/s0140-6736(17)32130-x`), evaluated under the nutrition-epi track. The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc5605707`), recorded with its SHA-256 hash in `source_snapshot.json`.

The study combines cause-specific mortality (YLLs) and non-fatal health loss (YLDs from DisMod-MR 2.1 with comorbidity simulation) to compute DALYs for 333 diseases and injuries and HALE across 195 countries and territories in 1990, 2006, and 2016. All tabular uncertainty intervals in Tables 1, 2, and 3 are Bayesian `95% UI` bounds across posterior draws and were not evaluated as frequentist log-ratio confidence intervals.

## Audited Claims & Verbatim Quotes

Five quantitative checks were anchored to Table 1 (`tbl1`) and Table 2 (`tbl2`). In Table 1, global `All causes` all-age DALYs are reported as `2 448 430·5` thousand in 1990, `2 490 698·9` thousand in 2006, and `2 391 258·0 (2 184 254·1 to 2 631 699·0)` thousand in 2016, with 2016 age-standardised DALY rate `33 641·0 (30 808·7 to 36 924·3)` per `100 000`. The three Level 1 cause groups report `918 804·8` (2006) and `667 823·7` (2016) thousand DALYs (`9396·8` age-standardised rate) for communicable, maternal, neonatal, and nutritional diseases; `1 312 102·0` (2006) and `1 468 000·0` (2016) thousand DALYs (`20 786·9` rate) for non-communicable diseases; and `259 792·1` (2006) and `255 434·3` (2016) thousand DALYs (`3457·3` rate) for injuries. In Table 2, global 2016 female HALE at birth reads `64·91 (61·88-67·54)` years against life expectancy `75·33 (74·95-75·64)` years.

## Deterministic Forensic Verification

Five deterministic checks were executed by the repository verification kernel.

1. `chk-t1-dalys-2006-conservation` (supplement conservation): In tenths of thousands of DALYs, the three Level 1 2006 totals (`9 188 048 + 13 121 020 + 2 597 921`) sum to `24 906 989`, matching `2 490 698.9` thousand exactly. Verdict: clean.
2. `chk-t1-dalys-2016-conservation` (supplement conservation): In tenths of thousands of DALYs, the three Level 1 2016 totals (`6 678 237 + 14 680 000 + 2 554 343`) sum to `23 912 580`, matching `2 391 258.0` thousand exactly. Verdict: clean.
3. `chk-t1-dalys-asr-2016-conservation` (supplement conservation): In tenths per `100 000`, the three Level 1 2016 age-standardised DALY rates (`93 968 + 207 869 + 34 573`) sum to `336 410`, matching `33 641.0` exactly. Verdict: clean.
4. `chk-t1-all-causes-2016-ui` (regression consistency): Global 2016 all-cause DALYs (`2 391 258.0`) lie strictly inside `[2 184 254.1, 2 631 699.0]`. Verdict: clean.
5. `chk-t2-global-hale-2016-ui` (regression consistency): Global 2016 female HALE at birth (`64.91`) lies strictly inside `[61.88, 67.54]`. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification mechanism diagram](diagrams/mechanism.svg)

Table 1 preserves additive conservation across all three Level 1 cause categories for 1990 (`1 114 176.6 + 1 074 539.5 + 259 714.5 = 2 448 430.6` vs printed `2 448 430.5`, within `0.1` rounding), 2006 (`2 490 698.9` exact), and 2016 (`2 391 258.0` exact for all-age DALYs and `33 641.0` exact for age-standardised rates). Across `328` Table 1 rows with non-zero 1990 and 2016 DALYs, recomputed `(2016 - 1990) / 1990` percentage changes agree with printed `mean percentage changes` within underlying precision, with small differences (`> 2` percentage points) limited to `14` low-magnitude rows (such as G6PD trait at `0.4` to `0.6` per `100 000` and caries of deciduous teeth at `1.8` to `1.8`).

## Falsification Checks & Alternative Explanations

We scanned all `334` rows of Table 1 and all `231` rows of Table 2 (at birth) and Table 3 (at age 65) for any uncertainty-interval containment violations (`point < lower` or `point > upper`) and for any row where HALE exceeded life expectancy in the corresponding sex-year pair. Zero uncertainty-interval violations and zero HALE-above-life-expectancy inversions occurred across all three tables.

## Limitations & Scope of Verdict

The clean verdict covers the audited Table 1 Level 1 additive conservation checks, percentage-change consistency screening, Table 2 and Table 3 uncertainty-interval containment checks, and HALE monotonicity checks. DisMod-MR 2.1 models, comorbidity simulations, and location-specific appendix series were not re-estimated from raw inputs.
