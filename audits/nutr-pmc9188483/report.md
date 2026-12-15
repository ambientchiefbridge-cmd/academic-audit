# Audit Report: New dimensions for hospital services and early detection of disease: a Review from the Lancet Commission into liver disease in the UK

- Work ID: `nutr-pmc9188483`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)32396-5`
- PMCID: `PMC9188483`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a Lancet Commission Review on UK hospital liver services and early detection published in The Lancet in 2021 (DOI `10.1016/s0140-6736(20)32396-5`, PMCID `PMC9188483`). The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc9188483`), verified by SHA-256 in `source_snapshot.json`.

The Review synthesises workforce, mortality, alcohol-care, and community-screening data across the four UK nations and includes one data table (`tbl1`) and three figures. No figure images were read, and no values were extracted from figures. Because this is a Commission policy review rather than a clinical trial, no trial registration record applies.

## Audited Claims & Verbatim Quotes

The audited claims cover Table 1 (`tbl1`) specialist alcohol treatment access across UK nations in 2018-19, two English acute-care and workforce statistics in `cesec30`, and a cited hazard ratio for liver disease and COVID-19 mortality in `cesec20`. Table 1 prints `Scotland 26 536 27 474 1·0`, `Wales 8344 12 266 1·5`, `England 75 555 220 731 2·9`, `Northern Ireland 2560 12 548 4·9`, and `UK 112 995 273 019 2·4`, defining the treatment access ratio as `the number of F10 admissions to National Health Service hospitals divided by the number of people accessing specialist alcohol treatment.` Section `cesec30` reports `3352 (24·2%) of 13 865 patients admitted to acute hospitals in England with severe liver disease` dying within 60 days and `153 hepatologists` distributed as `64 (42%)` in seven transplant centres, `71 (46%)` in 46 teaching hospitals, and `18 (12%)` in 99 remaining hospitals. Section `cesec20` cites `hazard ratio 1·75 [95% CI 1·51-2·03]`.

## Deterministic Forensic Verification

Four deterministic checks were executed:

1. `chk-t1-uk-alcohol-access` (contingency). Summing the four UK nations yields `26 536 + 8344 + 75 555 + 2560 = 112 995` accessing treatment and `27 474 + 12 266 + 220 731 + 12 548 = 273 019` F10 hospital admissions, matching both printed UK totals exactly. Verdict: REPRODUCED_CLEAN.
2. `chk-england-acute-mortality` (contingency). Out of `13 865` acute admissions, `3352` deaths yields `24.176%`, reproducing the printed `24.2%` at one decimal place. Verdict: REPRODUCED_CLEAN.
3. `chk-hepatologist-distribution` (contingency). Counts `[64, 71, 18]` sum exactly to `153` and reproduce `42%`, `46%`, and `12%` at zero decimal places. Verdict: REPRODUCED_CLEAN.
4. `chk-cited-liver-covid-hr` (table_ratio_and_subgroup). The geometric midpoint of `1.51` and `2.03` is `1.7508`, matching `1.75`. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every ratio printed in Table 1 for 2018-19 also reproduces from its printed numerator and denominator: `27 474 / 26 536 = 1.0353` (1.0), `12 266 / 8344 = 1.4700` (1.5), `220 731 / 75 555 = 2.9215` (2.9), `12 548 / 2560 = 4.9016` (4.9), and `273 019 / 112 995 = 2.4162` (2.4). Across the other narrative proportions verified in `cesec30`, `cesec40`, `cesec60`, and `cesec80` (`8473/13 865 = 61.1%`, `9/18 = 50%`, `37/141 = 26%`, `222/968 = 23%`), all printed percentages reproduce under standard rounding.

## Falsification Checks & Alternative Explanations

We checked whether any UK nation count in Table 1 failed to sum to the UK total, whether any 2018-19 access ratio diverged from `F10 admissions / treatment access`, and whether any numerator-denominator pair printed in the Review failed integer-percentage rounding. All printed sums, ratios, and percentages reproduce without discrepancy. In `cesec60`, the Alcohol Assertive Outreach Treatment return-on-investment calculation notes `54 369` frequent attenders, `£10 569` net saving per patient (`£13 548 - £2979 = £10 569`), `£575 million` national savings (`54 369 * 10 569 = £574.6M`), and `£161 million` implementation cost (`54 369 * 2979 = £162.0M`); the Review cites `£3.42` return per `£1.00` spent directly from reference 54.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to the four deterministic checks in `proof.json` and the cited narrative ratios verified in the JATS XML. Because this is a Commission Review synthesising secondary national audits, registries, and published literature, the audit does not verify the primary external data sources (such as NHS Digital, Public Health England, or Royal College of Physicians census returns) or the historical 2016-17 and 2017-18 Table 1 ratios whose underlying numerators and denominators are not printed.
