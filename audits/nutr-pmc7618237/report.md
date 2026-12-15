# Audit Report: Benchmarking progress in non-communicable diseases: a global analysis of cause-specific mortality from 2001 to 2019

- Work ID: `nutr-pmc7618237`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)01388-1`
- PMCID: `PMC7618237`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the NCD Countdown 2030 Collaborators article in The Lancet (DOI `10.1016/s0140-6736(25)01388-1`, PMCID `PMC7618237`), which analyses unconditional probabilities of dying from non-communicable diseases (NCDs) between birth and age 80 years across 185 countries and territories from 2001 to 2019 using 2021 WHO Global Health Estimates. The canonical source anchor in `source_snapshot.json` is the PubMed Central JATS XML full text (`pmc_pmc7618237`, SHA-256 `cfa4d5e76630bf5ab3b6cd767e67983686c3e4e08cf66b9e745a81f2aa0aca85`).

The JATS full text contains zero embedded XML tables and nine figure entries, alongside a Supplementary Appendix PDF and a public Zenodo deposit (`10.5281/zenodo.16875485`) containing the R lifetable and Horiuchi decomposition code and an Excel workbook of country-level probabilities of death. All six audited claims in `proof.json` are anchored directly to verbatim passages in `pmc_pmc7618237`.

## Audited Claims & Verbatim Quotes

The audited claims cover five printed country-count and percentage distributions and one manuscript text-integrity check:

1. Global 2010–19 direction of change across 185 countries: "From 2010 to 2019, the probability of dying from an NCD between birth and age 80 years decreased in 152 (82%) of 185 countries for females and in 147 (79%) countries for males; it increased in the remaining 33 (18%) countries for females and 38 (21%) countries for males."
2. Decadal comparison (2010–19 vs 2001–10) across 185 countries: "In 75 (41%) of 185 countries for females and in 73 (39%) countries for males, the change in NCD mortality from 2010 to 2019 was an improvement (ie, larger decline, smaller increase, or reversal of an increase) compared with the change from 2001 to 2010." Combined with the following sentence reporting deterioration in 110 (59%) countries for females and 112 (61%) countries for males.
3. Cause-decomposition subset of 63 countries (51 high-quality plus 12 large-population countries): "Of the 63 countries for which NCD causes of death were analysed, the probability of dying from an NCD before age 80 years decreased in 55 (87%) countries for females and 56 (89%) countries for males; probability of dying increased in the remaining countries."
4. Aggregate cancer contributions in the 63-country subset: "Taken together, cancers contributed towards lowering NCD mortality in 51 (81%) of 63 countries for females and 55 (87%) of 63 for males".
5. Regional direction of change in Latin America and the Caribbean (32 countries): "Latin America and the Caribbean showed the most heterogeneity in the direction of change, with females in 21 (66%) of 32 countries and males in 19 (59%) of 32 countries recording declines."
6. Full-text LLM residue check anchored to the Methods description of the 51 high-quality countries.

## Deterministic Forensic Verification

All six checks were executed with the repository forensic verification suite and returned `REPRODUCED_CLEAN`.

1. `chk-1-global-ncd-direction-185` (`contingency`): Rows `[152, 33]` (females) and `[147, 38]` (males) sum to 185 per sex. Exact proportions are 82.16%, 17.84%, 79.46%, and 20.54%, matching the printed 82%, 18%, 79%, and 21% at 0 decimal places.
2. `chk-2-decadal-comparison-185` (`contingency`): Rows `[75, 110]` (females) and `[73, 112]` (males) sum to 185 per sex. Exact proportions are 40.54%, 59.46%, 39.46%, and 60.54%, matching 41%, 59%, 39%, and 61%.
3. `chk-3-cause-subset-63` (`contingency`): Rows `[55, 8]` (females) and `[56, 7]` (males) sum to 63 per sex, matching 87% (`55/63 = 87.30%`) and 89% (`56/63 = 88.89%`).
4. `chk-4-cancers-direction-63` (`contingency`): Rows `[51, 12]` (females) and `[55, 8]` (males) sum to 63 per sex, matching 81% (`51/63 = 80.95%`) and 87% (`55/63 = 87.30%`).
5. `chk-5-lac-region-32` (`contingency`): Rows `[21, 11]` (females) and `[19, 13]` (males) sum to 32 per sex, matching 66% (`21/32 = 65.62%`) and 59% (`19/32 = 59.38%`).
6. `chk-6-llm-residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue`): Zero unquoted LLM prompt or refusal boilerplate patterns detected in `pmc_pmc7618237`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every contingency check depends solely on mutually exclusive country partitions and integer-rounded percentages. No alternative denominator around 185, 63, or 32 simultaneously reproduces the complementary percentage pairs printed in the Abstract and Results.

In an auxiliary cross-check against the authors' Zenodo workbook (`NCD Countdown 2030 - probabilities of death.xlsx`), regional means for 2010–19 matched the printed summary statements (for example, -6.56 vs printed -6.6 percentage points for females in central Asia, Middle East, and north Africa; -6.71 vs printed -6.7 for males in central and eastern Europe; and -3.10 and -5.10 for high-income western countries). Correlation coefficients between 2010 baseline probability and 2010–19 change computed from the workbook (-0.092 for females and -0.188 for males) match the printed `-0.09` and `-0.19`.

## Falsification Checks & Alternative Explanations

Two minor numerical rounding behaviors were observed in auxiliary files and tested for whether they indicate an error:

1. In the Zenodo workbook rounded to 0.1 percentage points, two countries for females (Syria and Uruguay) and two for males (Antigua and Barbuda and Zambia) print `0` for 2010–19 change, and four female countries (`ARG, AUT, ITA, VEN`), two female countries (`BHR, GUY`), and four male countries (`BFA, MEX, SOM, VNM`) sit exactly on the `±2.0` or `±5.0` percentage-point bin boundaries. In unrounded data, these borderline values fall into the `<2.0` or `<5.0` bins or small positive/negative directions, reconciling the printed counts (`152/33`, `147/38`, and `68/77/40` vs `58/71/56`).
2. In Supplementary Appendix Table 2, the 20 integer-rounded cause-of-death counts before age 80 years sum to `48,840,118` for females (printed total `48,840,119`, difference `-1`) and `74,744,077` for males (printed total `74,744,079`, difference `-2`), consistent with rounding underlying fractional WHO Global Health Estimates death counts to integers.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies specifically to the six deterministic checks anchored to `pmc_pmc7618237` and corroborated by the auxiliary workbook inspection. This audit did not re-estimate life tables from raw WHO Global Health Estimates age-specific death rates or re-execute the Horiuchi decomposition in R, because cause-by-age input rates must be requested directly from WHO. Uncertainty intervals (`95% UI`) in the paper are derived from WHO simulation draws and were not evaluated as symmetric Wald intervals.
