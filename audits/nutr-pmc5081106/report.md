# Audit Report: Worldwide trends in diabetes since 1980: a pooled analysis of 751 population-based studies with 4.4 million participants

- Work ID: `nutr-pmc5081106`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)00618-8`
- PMCID: `PMC5081106`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2016 NCD Risk Factor Collaboration (NCD-RisC) pooled analysis of adult diabetes prevalence trends from 1980 to 2014 across 200 countries and territories, published in The Lancet (DOI `10.1016/s0140-6736(16)00618-8`, PMCID `PMC5081106`). The canonical source anchor is the JATS XML full text (`pmc_pmc5081106`), whose SHA-256 digest is recorded in `source_snapshot.json` and verified against live NCBI E-utilities retrieval.

All numerical quantities discussed below are taken directly from the JATS XML prose unless marked as derived. The JATS file contains zero inline XML tables and eight figure captions; no figure pixel data were digitized. The supplementary appendix PDF (`mmc1.pdf`) was inspected externally for model-validation consistency (Appendix 3) but is not part of the canonical source snapshot.

## Audited Claims & Verbatim Quotes

Five claims in the Results section (`sec[@id='cesec80']`) were anchored verbatim and checked against the statistical methods (`sec[@id='cesec60']`):

1. Missing-country distribution: "21 (39%) of the 54 countries without data were in sub-Saharan Africa, 11 (20%) in the Caribbean, seven (13%) in central Europe, four (7%) in central Asia, and the remaining 11 (20%) in other regions."
2. Global country coverage: "The studies covered 146 (73%) of the 200 countries and territories for which estimates were made"
3. Survey period partition: "Nearly a third of surveys and studies (242) were from years before 2000, and the other two-thirds (509) for 2000 and later." paired with "We used data from 751 population-based measurement surveys and studies, which included 4 372 000 participants aged 18 years or older."
4. Global 2014 prevalence in men: "From 1980 to 2014, worldwide age-standardised adult diabetes prevalence increased from 4·3% (95% CrI 2·4–7·0) to 9·0% (7·2–11·1) in men"
5. Global 2014 prevalence in women: "and from 5·0% (2·9–7·9) to 7·9% (6·4–9·7) in women"

## Deterministic Forensic Verification

All five deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-missing-countries-partition` (`contingency`): The five regional counts of countries lacking data (`[21, 11, 7, 4, 11]`) sum to 54. Exact percentages are 38.89%, 20.37%, 12.96%, 7.41%, and 20.37% (derived), matching all five printed integer percentages (39%, 20%, 13%, 7%, 20%).
2. `chk-country-coverage-200` (`contingency`): Covered countries (146) and uncovered countries (54) sum to 200, and 146/200 equals 73.0% (derived), matching the printed 73%.
3. `chk-survey-period-split` (`contingency`): Pre-2000 studies (242) and studies from 2000 onward (509) sum exactly to 751, corresponding to 32.2% and 67.8% (derived), consistent with the printed "Nearly a third" and "two-thirds" descriptions.
4. `chk-global-prevalence-men-ui` (`regression_consistency`): The 2014 global age-standardised prevalence for men (9.0%) lies within its 95% credible interval (7.2% to 11.1%).
5. `chk-global-prevalence-women-ui` (`regression_consistency`): The 2014 global age-standardised prevalence for women (7.9%) lies within its 95% credible interval (6.4% to 9.7%).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each contingency check tests exact integer conservation and rounding consistency under zero-decimal reporting (`half_ulp = 0.5` percentage points). In the 54-country missing-data partition, changing any regional count by even 1 shifts the corresponding percentage by 1.85 percentage points, which exceeds the 0.5-point rounding tolerance and would immediately break one or more printed percentages. In addition, the paper's decomposition of the global increase in adults with diabetes from 108 million in 1980 to 422 million in 2014 attributes 124.8 million (39.7%) to population growth and ageing, 89.7 million (28.5%) to age-specific prevalence rises, and 99.9 million (31.8%) to their interaction; those three components sum to 314.4 million (derived), matching 422 minus 108 (314 million) within integer rounding of the endpoint totals, with shares of 39.70%, 28.53%, and 31.77% (derived).

## Falsification Checks & Alternative Explanations

Bayesian hierarchical model intervals (`95% CrI`) are computed as the 2.5th to 97.5th percentiles of 5000 post-burn-in MCMC draws, so asymmetric interval widths around posterior means are expected and are not flagged as symmetric-CI anomalies. Middle-dot decimal punctuation (`·`) and space thousands separators (`4 372 000`) follow standard Lancet house typography and were parsed intact. The Methods also note that 9% of data used 2hOGTT or HbA1c and 29% used non-standard fasting glucose definitions, leaving 62% on the primary definition; those shares sum cleanly below 100%.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers only the five deterministic checks on printed counts, percentages, and posterior credible-interval containment in the JATS XML full text. It does not independently re-run the Bayesian hierarchical probit MCMC model on the 751 underlying population-based surveys, nor does it audit country-level appendix tables (`mmc1.pdf` pp. 85–94) or figure curves. Reference-level Crossref/OpenAlex checks returned HTTP 429 rate-limiting during automated precheck, so bibliography DOIs were not audited here.
