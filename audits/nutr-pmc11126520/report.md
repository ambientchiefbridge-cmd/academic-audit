# Audit Report: Global burden of 288 causes of death and life expectancy decomposition in 204 countries and territories and 811 subnational locations, 1990–2021: a systematic analysis for the Global Burden of Disease Study 2021

- Work ID: `nutr-pmc11126520`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)00367-2`
- PMCID: `PMC11126520`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study (GBD) 2021 cause-of-death systematic analysis published in The Lancet (DOI 10.1016/s0140-6736(24)00367-2; PMCID PMC11126520; 3847 citations in OpenAlex). It estimates mortality and years of life lost across 288 causes of death, 25 age groups, 204 countries and territories, and 811 subnational locations from 1990 to 2021. The canonical source anchor is the NCBI PMC JATS full text (`pmc_pmc11126520`), recorded with its SHA-256 digest in `source_snapshot.json`. No clinical trial registry record applies to this observational demographic and epidemiological estimation study.

The JATS XML contains two tables (`tbl1`, leading ten Level 3 causes in 2020 and 2021 globally and across seven super-regions; `tbl2`, global deaths, rates per 100 000, and percentage of total deaths due to COVID-19 and other pandemic-related mortality [OPRM] across all 25 age groups) and nine figures. No figure image was read, and all audited quantities are printed in the JATS XML text and tables.

## Audited Claims & Verbatim Quotes

Three sets of printed integer counts were audited from Table 2 (`tbl2`) and Methods (`cesec20`). First, Table 2 reports COVID-19 deaths in 2020 and 2021 across all 25 age groups, including peak adult age bands `65-69 years` (`564 371` in 2020; `957 557` in 2021) and `70-74 years` (`585 549` in 2020; `989 888` in 2021). Second, Table 2 reports 2021 deaths for COVID-19 and OPRM in adjacent middle-adult bands `35-39 years` (`195 380` COVID-19; `69 402` OPRM) and `40-44 years` (`287 099` COVID-19; `102 041` OPRM). Third, Methods state "we separately report on 12 causes of death for the first time: COVID-19, OPRM, pulmonary arterial hypertension, and nine cancer types".

## Deterministic Forensic Verification

Three deterministic checks were executed against the JATS XML:

1. `chk-t2-covid-peak-ages` (`contingency`, `REPRODUCED_CLEAN`). Using the printed Table 2 COVID-19 death counts `[[564371, 957557], [585549, 989888]]` for ages 65-69 and 70-74 across 2020 and 2021, row totals are `1 521 928` and `1 575 437`, and column totals are `1 149 920` and `1 947 445`. No p value is printed in the paper for Table 2, so no significance test comparison was performed.
2. `chk-t2-covid-vs-oprm-2021` (`contingency`, `REPRODUCED_CLEAN`). Using the printed Table 2 2021 counts `[[195380, 69402], [287099, 102041]]` for COVID-19 versus OPRM in ages 35-39 and 40-44, row margins are `264 782` and `389 140`, and column margins are `482 479` and `171 443`, with nearly identical OPRM-to-COVID ratios (`0.3552` and `0.3554`).
3. `chk-methods-12-new-causes` (`supplement_conservation`, `denominator_conservation`, `REPRODUCED_CLEAN`). The four enumerated components (`[1, 1, 1, 9]`) sum exactly to `12`, with zero unexplained gap.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To verify global consistency across all 25 age groups in Table 2, all 25 printed integer death counts were summed externally in Python. The 25-group totals are `4 802 083` COVID-19 deaths in 2020, `7 888 128` COVID-19 deaths in 2021, `1 349 070` OPRM deaths in 2020, and `2 686 924` OPRM deaths in 2021. These sums match the global 3-significant-digit figures printed in Results (`4·80 million` in 2020 and `7·89 million` in 2021) and Table 1 (`4 800 000` in 2020). Cross-checking implied age-group populations from `deaths / rate * 100 000` between COVID-19 and OPRM columns across Table 2 shows agreement within the rounding width of one-decimal mortality rates.

## Falsification Checks & Alternative Explanations

In GBD 2021, uncertainty bounds are reported as 95% uncertainty intervals (`95% UI`) derived from posterior simulation draws rather than symmetric normal-approximation Wald confidence intervals. Accordingly, log-midpoint symmetry checks (`table_ratio_and_subgroup`) were not applied to GBD `95% UI` bounds, and integer granularity tests (`grim` / `grimmer`) were not applied to continuous age-standardised mortality rates or life-expectancy estimates. In addition, the four newly added data-year tallies listed in Methods (`199 + 5 + 21 + 94 = 319` country-years) were checked for internal arithmetic consistency.

## Limitations & Scope of Verdict

This audit is restricted to integer count conservation and internal cross-table arithmetic in the JATS full text (`tbl1`, `tbl2`, and Methods). It does not re-run the Cause of Death Ensemble model (CODEm), inspect appendix tables, or validate raw vital registration inputs across the 56 604 data sources. Within that scope, all audited counts and totals are consistent and yield `REPRODUCED_CLEAN`.
