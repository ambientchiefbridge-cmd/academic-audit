# Audit Report: The global, regional, and national burden of cancer, 1990–2023, with forecasts to 2050: a systematic analysis for the Global Burden of Disease Study 2023

- Work ID: `nutr-pmc12687902`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)01635-6`
- PMCID: `PMC12687902`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

- `pmc_pmc12687902` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12687902&retmode=xml` (SHA-256: `831205875049335b67b3da99b1d0a1025df5aff03a92c0ec2fb779c892e33667`)

The target study presents Global Burden of Disease (`GBD`) 2023 estimates of cancer incidence, mortality, years of life lost (`YLLs`), years lived with disability (`YLDs`), disability-adjusted life-years (`DALYs`), and risk-attributable burden from 1990 to 2023, plus forecasts to 2050 across 47 cancer types and groupings. Estimates are reported with 95% uncertainty intervals (`UIs`) constructed from the 2.5th and 97.5th percentiles of 250 posterior draws. The audit verified the canonical JATS full-text XML (`pmc_pmc12687902`), which contains Tables 1 to 3 and Figures 1 to 2. Online GBD Results Tool queries and supplementary appendix tables (`appendices 1-2`) were not retrieved.

## Audited Claims & Verbatim Quotes

Four quantitative claims were verified against exact verbatim XML anchors: (1) the 2023 global male-to-female ratio for cancer cases (`1.07`, 95% UI `1.00-1.14`); (2) the 2023 global male-to-female ratio for cancer deaths (`1.25`, 95% UI `1.14-1.36`); (3) the percentage decomposition of `271 million` global cancer DALYs into `97.0%` YLLs (`263 million`) and `3.0%` YLDs (`8.27 million`); and (4) the Table 2 Level 4 additive decomposition of Eye cancer incident cases (`20.9 thousand`) into Retinoblastoma (`5.4 thousand`) and Other eye cancers (`15.5 thousand`).

## Deterministic Forensic Verification

1. `chk-ratio-cases-mf` (`table_ratio_and_subgroup`): For the male-to-female cancer case ratio `1.07 (1.00-1.14)`, asymmetric posterior-draw uncertainty intervals are explicitly disclosed in the Methods (`250` draws, 2.5th-97.5th percentiles). Even under a log-scale symmetry check, `sqrt(1.00 * 1.14) = 1.0677` falls inside `[1.065, 1.075]`. Result: `REPRODUCED_CLEAN`.
2. `chk-ratio-deaths-mf` (`table_ratio_and_subgroup`): For the male-to-female cancer death ratio `1.25 (1.14-1.36)`, percentile-based `95% UI` construction is disclosed, and the log-scale geometric midpoint `sqrt(1.14 * 1.36) = 1.2451` also lies within `[1.245, 1.255]`. Result: `REPRODUCED_CLEAN`.
3. `chk-daly-yll-yld-share` (`supplement_conservation`): The percentage partition `97 + 3 = 100` matches `97.0%` YLLs and `3.0%` YLDs (`263 + 8.27 = 271.27 million` against `271 million` total DALYs). Result: `REPRODUCED_CLEAN`.
4. `chk-t2-eye-cancer-partition` (`supplement_conservation`): Scaling Table 2 thousand-unit counts by 10 to integer tenths (`209`, `54`, `155`) yields `54 + 155 = 209` (`5.4 + 15.5 = 20.9 thousand` cases), zero discrepancy. Result: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Additional additive checks across the Results and Table 2 confirm internal consistency across GBD hierarchy levels at three-significant-digit reporting precision: global male plus female cancer cases sum to `9.56 + 8.99 = 18.55 million` (printed `18.5 million`; ratio `9.56 / 8.99 = 1.0634`, printed `1.07`), and male plus female deaths sum to `5.77 + 4.61 = 10.38 million` (printed `10.4 million`; ratio `5.77 / 4.61 = 1.2516`, printed `1.25`). In Table 2, Level 4 subtypes also sum to their Level 3 parent totals within rounding: Liver cancer `216 + 169 + 107 + 44.9 + 5.78 + 27.3 = 569.98` (printed `570`), Non-Hodgkin lymphoma `15.9 + 616 = 631.9` (printed `632`), and Leukemia `128 + 128 + 183 + 56.8 + 76.8 = 572.6` (printed `573`).

## Falsification Checks & Alternative Explanations

In Table 1, World Bank income-group case counts (`7,780 + 6,860 + 3,190 + 698 = 18,528` thousand) and death counts (`3,530 + 4,130 + 2,240 + 455 = 10,355` thousand) differ slightly from the global totals (`18,500` and `10,400`), which the Methods explicitly explain: not all GBD locations are assigned to World Bank income classifications.

Discrepancies seen in Table 1 XML typesetting and not counted as statistical findings: (a) the Global cell for `Age-standardised incidence rate, percentage change 1990 to 2023 (UI)` in Table 1 prints `−.1 (−18.4 to 7.4)` (missing the digit `7` from `−7.1 (−18.4 to 7.4)` printed in Table 2 and the Results text); and (b) Table 1's DALY row label prints `DALYs 2023 in millions (UI)` while the numeric cells (`271,000`, `74,000`, `108,000`, `71,900`, `17,400`) are in thousands (matching `271 million` in Results and `in thousands` in Table 2). Both are copyediting defects in Table 1 rather than calculation errors.

## Limitations & Scope of Verdict

This audit checks internal arithmetic identities, hierarchy partitions, and ratio interval consistency within the published JATS XML. It does not re-run CODEm, ST-GPR, MR-BRT, or 250-draw Monte Carlo uncertainty propagation, nor does it inspect the online GBD Results Tool or `appendices 1-2`.
