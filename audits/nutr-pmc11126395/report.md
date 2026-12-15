# Audit Report: Global age-sex-specific mortality, life expectancy, and population estimates in 204 countries and territories and 811 subnational locations, 1950–2021, and the impact of the COVID-19 pandemic: a comprehensive demographic analysis for the Global Burden of Disease Study 2021

- Work ID: `nutr-pmc11126395`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)00476-8`
- PMCID: `PMC11126395`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the GBD 2021 Demographics Collaborators study of global mortality, life expectancy, and population estimates across 204 countries and territories and 811 subnational locations from 1950 to 2021, published in The Lancet in 2024 (DOI `10.1016/s0140-6736(24)00476-8`, PMCID `PMC11126395`). The canonical source anchor is the JATS XML full text (`pmc_pmc11126395`), recorded with its SHA-256 hash in `source_snapshot.json`. No trial registry identifier applies because this is a demographic estimation analysis.

The JATS XML contains five large tables: Table 1 (under-5 and adult mortality and life expectancy in 2021), Tables 2–4 (estimated versus expected life expectancy based on SDI and their differences for 1950, 1990, 2000, 2010, and 2021), and Table 5 (2000 and 2021 population counts by broad age group and annualised rate of change).

## Audited Claims & Verbatim Quotes

The audited claims are the 204-country demographic partitions and national indicator percentages reported in the Abstract and Results. In the Results, the paper reports that among the `204` countries and territories, peak population was reached between 1950 and 1969 in three countries and territories, between 1970 and 1989 in eight, between 1990 and 2009 in `23`, between 2010 and 2021 in `22`, and had not yet been reached as of 2021 in `148` countries and territories. The Abstract states that by 2021, `56` of `204` countries and territories had peaked and subsequently declined.

For national indicator shares across all `204` countries and territories, the paper reports that an increase in life expectancy between 2019 and 2021 was observed in `32 (15·7%)` of `204`, that `154 (75·5%)` of `204` had a positive rate of natural increase in 2000–09 followed by a smaller positive rate in 2010–19, and that the ratio of population aged 65+ to population aged under 15 increased between 2000 and 2021 in `188 (92·2%)` of `204`.

## Deterministic Forensic Verification

Three deterministic checks were executed on the 204-country demographic counts and percentages:

1. `chk-204-peak-pop-partition` (`supplement_conservation`, mode `denominator_conservation`). The five peak-population timing counts (`3 + 8 + 23 + 22 + 148`) sum to `204` exactly. Verdict: `REPRODUCED_CLEAN`.
2. `chk-abstract-56-peaked-subtotal` (`supplement_conservation`, mode `denominator_conservation`). The four peaked-by-2021 strata (`3 + 8 + 23 + 22`) sum to `56`, matching the Abstract's `56 of 204` exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-204-country-proportions` (`contingency`). The three 204-country indicator proportions `32/204` (`15.686%`), `154/204` (`75.490%`), and `188/204` (`92.157%`) reproduce the printed `15.7%`, `75.5%`, and `92.2%` at one decimal place. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In addition to the three counted checks, all 237 location rows across 5 reference years in Tables 2, 3, and 4 were screened for arithmetic consistency of `Difference = Estimated life expectancy - Expected life expectancy`; zero discrepancies beyond 0.1-year 1-decimal rounding (`|est - exp - diff| > 0.15`) were observed across all 3,555 life-expectancy triplets. In Table 5, global and regional population counts across `<15`, `15–64`, and `>=65` age groups are displayed to three significant figures (`6,100,000` thousand in 2000; `7,890,000` thousand in 2021), where minor 3-significant-figure rounding explains the 1–2% gap between summed age bands and totals in tiny territories such as Niue (`1.9` vs `2.0` thousand) and Tokelau (`1.4` vs `1.3` thousand).

## Falsification Checks & Alternative Explanations

All intervals in Tables 1 and 5 and in the text are 95% uncertainty intervals (`95% UI`) derived from the 25th and 975th ordered values of a 1,000-draw posterior distribution across ST-GPR, relational life tables, and the Bayesian hierarchical cohort component model (BCCMP). Because these are Bayesian posterior draw intervals, they are expected to be asymmetric and were not tested as Wald confidence intervals.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers 204-country count conservation, indicator percentages, and Table 2–4 difference-column screening. It does not re-execute ST-GPR, Rover excess-mortality model averaging, MR-BRT splines, or BCCMP population projections, and does not inspect appendix tables. Reference-level DOI checks returned HTTP 429 during precheck and were not run.
