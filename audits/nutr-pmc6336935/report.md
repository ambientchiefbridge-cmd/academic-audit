# Audit Report: Maternal mortality ratios in 2852 Chinese counties, 1996-2015, and achievement of Millennium Development Goal 5 in China: a subnational analysis of the Global Burden of Disease Study 2016

- Work ID: `nutr-pmc6336935`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31712-4`
- PMCID: `PMC6336935`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2019 subnational Global Burden of Disease (GBD 2016) analysis of maternal mortality ratios (MMRs) across 2852 Chinese counties from 1996 to 2015, published in The Lancet (DOI 10.1016/s0140-6736(18)31712-4; PMCID PMC6336935). The canonical anchor is the NCBI PMC JATS XML (`pmc_pmc6336935`), whose SHA-256 digest is recorded in `source_snapshot.json`. Because this is an observational demographic modelling study rather than a clinical trial, no ClinicalTrials.gov record applies.

All values evaluated here are drawn from the JATS XML text and Tables 1 and 2. The Methods describe a Bayesian spatially explicit negative binomial mixed-effects model fitted via INLA in R 3.4.1 across 2732 analytical county units (covering 2852 counties after excluding three newly formed units in Sansha City and Jingmen County), scaled to national GBD 2016 MMR estimates using 1000 posterior draws. Uncertainty intervals (95% UI) in Bayesian posterior draws are asymmetric by construction and were not subjected to symmetric frequentist CI tests.

## Audited Claims & Verbatim Quotes

Four printed county-level and provincial-level count claims were verified deterministically. First, in Results (`cesec90`), acceleration of decline after 2005: "acceleration in decline seen in 2812 (98·6%) counties". Second, in Results (`cesec90`), counties with >20% faster decline in 2005-15: "in 2394 (83·9%) counties the annualised decline increased by more than 20% in the later decade". Third, in Discussion (`cesec100`), counties still above twice the national average in 2015: "461 counties (16·2%) of the 2852 counties in China had maternal mortality ratios at least twice". Fourth, in Results (`cesec90`), provincial Gini trends: "17 (55%) of the 31 provinces have seen decreasing inequality in maternal mortality ratio".

## Deterministic Forensic Verification

1. `chk-counties-accelerated-2005` (contingency). 2812 of 2852 equals 98.597% (derived), matching the printed 98.6% at one decimal place. Verdict: REPRODUCED_CLEAN.
2. `chk-counties-gt20-accel` (contingency). 2394 of 2852 equals 83.941% (derived), matching the printed 83.9%. Additionally, 457 of 2394 counties having >50% improvement equals 19.09%, matching the printed 19.1%. Verdict: REPRODUCED_CLEAN.
3. `chk-counties-2x-national` (contingency). 461 of 2852 equals 16.164% (derived), matching the printed 16.2%. Similarly, 191 counties remaining above the SDG threshold of 70 per 100 000 livebirths equals 6.697% (printed 6.7%). Verdict: REPRODUCED_CLEAN.
4. `chk-provinces-gini-decline` (contingency). 17 of 31 mainland provinces equals 54.839% (derived), matching the printed 55% at zero decimals. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also recomputed the implied annualised rates of decline (ARD) from the printed 1996 and 2015 MMRs in Table 1 (40 top- and bottom-ranked counties) using both compound geometric decline `1 - (MMR_2015/MMR_1996)^(1/19)` and log-linear rate `ln(MMR_1996/MMR_2015)/19`. Every county in Table 1 matches the log-linear ARD formula within 0.1 percentage points (for example, Zanda County: `ln(3510.3/830.5)/19 = 7.59%`, printed 7.6%; Nanhu District: `ln(17.0/3.4)/19 = 8.47%`, printed 8.4%). In Table 2, single-county ethnic minority groups (Tajik 9.8%, Dongxiang 9.3%, Moinba 8.7%, Salar 8.6%, Shui 8.1%) also match `ln(MMR_1996/MMR_2015)/19`, while multi-county ethnic groups differ slightly because Table 2 reports livebirth-weighted averages across constituent counties rather than ratios of group averages. The 25 ethnic minority rows in Table 2 sum to 282 counties, matching the Results statement that >50% of the population belonged to a non-Han minority in 282 counties.

## Falsification Checks & Alternative Explanations

Discrepancy seen but not counted: the Abstract states that "2838 (99·5%) of the 2852 counties had achieved the MDG 5 pace of decline" (leaving 14 counties below pace), whereas the Results section states "99·8% of the counties in China have achieved the target annualised rate of decline in MDG 5" and lists "only six counties" slower than the 5.5% annual MDG 5 target pace (`2846 / 2852 = 99.79% = 99.8%`). Each printed percentage is arithmetically accurate for its respective count (2838/2852 = 99.51%; 2846/2852 = 99.79%), so this appears to reflect an internal text inconsistency (14 vs 6 counties, possibly reflecting differing rounding or posterior-mean vs threshold cutoffs) rather than a computation error in a single table. Because the county-level draw distributions lie in the external appendix, this discrepancy is noted neutrally without elevating it to a kernel failure.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic consistency of county and provincial counts, Table 1/2 rates of decline, and reported percentages in the published JATS XML. Underlying county-level ARMCH registration counts, GBD 2016 national scaling factors, and INLA posterior draws are not included in the JATS XML and were not re-executed.
