# Audit Report: Worldwide trends in body-mass index, underweight, overweight, and obesity from 1975 to 2016: a pooled analysis of 2416 population-based measurement studies in 128.9 million children, adolescents, and adults

- Work ID: `nutr-pmc5735219`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)32129-3`
- PMCID: `PMC5735219`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2017 NCD Risk Factor Collaboration (NCD-RisC) pooled analysis of mean BMI and BMI category prevalence from 1975 to 2016 across 200 countries and territories, published in The Lancet (DOI `10.1016/s0140-6736(17)32129-3`, PMCID `PMC5735219`). The canonical source anchor is the JATS XML full text (`pmc_pmc5735219`), whose SHA-256 digest is recorded in `source_snapshot.json` and matches live NCBI E-utilities retrieval.

All audited counts, percentages, and credible intervals are taken from the JATS XML prose. The JATS file contains zero inline XML tables and ten figures; no figure pixels were digitized.

## Audited Claims & Verbatim Quotes

Five claims in the Results section (`sec[@id='cesec70']`) were anchored verbatim against the Statistical analysis (`sec[@id='cesec50']`) and Data sources (`sec[@id='cesec40']`) sections:

1. Study sampling-frame breakdown: "1187 (49%) of 2416 data sources were from national samples, 390 (16%) covered one or more subnational regions, and the remaining 839 (35%) were from one or a few communities"
2. Study period breakdown: "583 (24%) of 2416 data sources were from before 1995 and another 1833 (76%) were from 1995 and later"
3. South Asia share of global moderate and severe underweight in 2016: "47·5 million (63%) of 75 million moderately and severely underweight girls and 73·6 million (63%) of 117 million underweight boys in the world lived in south Asia in 2016"
4. Global obesity prevalence in girls (1975 to 2016): "Over the 42 years of analysis, the global age-standardised prevalence of obesity in children and adolescents increased from 0·7% (95% CrI 0·4–1·2) in 1975 to 5·6% (4·8–6·5) in 2016 in girls"
5. Global obesity prevalence in boys (1975 to 2016): "and from 0·9% (0·5–1·3) in 1975 to 7·8% (6·7–9·1) in 2016 in boys"

## Deterministic Forensic Verification

All five deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-sources-sample-type` (`contingency`): National (1187), subnational (390), and community (839) sources sum exactly to 2416. Exact ratios are 49.13%, 16.14%, and 34.73% (derived), matching the printed 49%, 16%, and 35% at zero decimals.
2. `chk-sources-period-split` (`contingency`): Pre-1995 sources (583) and 1995-or-later sources (1833) sum exactly to 2416. Exact ratios are 24.13% and 75.87% (derived), matching the printed 24% and 76% at zero decimals.
3. `chk-south-asia-underweight-share` (`contingency`): Scaled to 0.1-million units, South Asia accounts for 475 of 750 underweight girls (63.33% derived, matching 63%) and 736 of 1170 underweight boys (62.91% derived, matching 63%).
4. `chk-obesity-girls-2016-ui` (`regression_consistency`): Global 2016 obesity prevalence in girls (5.6%) lies strictly inside its 95% CrI `[4.8, 6.5]`.
5. `chk-obesity-boys-2016-ui` (`regression_consistency`): Global 2016 obesity prevalence in boys (7.8%) lies strictly inside its 95% CrI `[6.7, 9.1]`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In both 2416-study partitions, changing any cell count by 1 changes the total away from 2416, and exact percentages sit at least 0.13 percentage points away from half-integer rounding boundaries (49.13%, 16.14%, 34.73%, 24.13%, 75.87%). For the South Asia underweight counts, both 47.5 million and 73.6 million are given to 0.1 million while global denominators (75 million and 117 million) are rounded to whole millions; across the full rounding interval `[74.5, 75.5)` for girls, `47.5 / 75.5 = 62.91%` and `47.5 / 74.5 = 63.76%` both round to 63%, and across `[116.5, 117.5)` for boys, `73.6 / 117.5 = 62.64%` and `73.6 / 116.5 = 63.18%` both round to 63%.

## Falsification Checks & Alternative Explanations

We checked the participant age-band breakdown in `sec[@id='cesec70']`: 24.1 million aged 5–17 years, 7.4 million aged 18–19 years, and 97.4 million aged 20 years and older sum exactly to 128.9 million (and `24.1 + 7.4 = 31.5` million aged 5–19 years matches the Abstract). Source counts across age bands (`1099 + 848 + 1820 = 3767`) exceed 2416 because individual surveys span multiple age groups, which is consistent with multi-age survey design. Similarly, the decomposition shares of child/adolescent obesity growth (73% prevalence increase, 3% population growth/ageing, 24% interaction) sum exactly to 100%. Disclosed Bayesian 95% credible intervals (`CrI`) are posterior quantile intervals from 5000 MCMC draws rather than Wald intervals.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the five deterministic arithmetic and interval-containment checks on JATS XML text. It does not re-run the Bayesian hierarchical model across the 2416 underlying anthropometric studies or audit the 439-page supplementary appendix (`mmc1.pdf`). Automated precheck encountered HTTP 429 rate-limiting on OpenAlex reference queries, so reference DOIs were not resolved externally.
