# Audit Report: Protection by vaccination of children against typhoid fever with a Vi-tetanus toxoid conjugate vaccine in urban Bangladesh: a cluster-randomised trial

- Work ID: `clin-pmc8387974`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)01124-7`
- PMCID: `PMC8387974`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the cluster-randomised trial of the Vi-tetanus toxoid conjugate vaccine (Vi-TT) versus Japanese encephalitis control vaccine (SA 14-14-2) across 150 urban clusters (75 per arm; 311 289 total residents under follow-up) in Mirpur, Dhaka, Bangladesh, published in The Lancet in 2021 (DOI `10.1016/s0140-6736(21)01124-7`, PMCID `PMC8387974`). The canonical source anchor in `source_snapshot.json` is the PMC JATS XML full text (`pmc_pmc8387974`). The trial was registered with ISRCTN (`ISRCTN11643110`); no ClinicalTrials.gov JSON record exists.

## Audited Claims & Verbatim Quotes

Five quantitative claims were anchored to exact spans in the JATS XML:

1. Table 1 individual-level sex distribution (`.//table-wrap[@id='tbl1']`): `"residents 155 448 155 841 ... Sex Male 77 222 (49·7%) 77 389 (49·7%) Female 78 226 (50·3%) 78 452 (50·3%)"`.
2. Table 1 cluster-level ward location (`.//table-wrap[@id='tbl1']`): `"Ward location 2 28 (37·3%) 30 (40·0%) 3 18 (24·0%) 19 (25·3%) 5 29 (38·7%) 26 (34·7%)"`.
3. Table 1 household drinking-water boiling or filtering (`.//table-wrap[@id='tbl1']`): `"Yes 28 963 (75·0%) 28 284 (73·2%) No 9652 (25·0%) 10 328 (26·7%) Missing 6 (<1%) 1 (<1%)"`.
4. Table 1 cluster-level continuous baseline characteristics (`.//table-wrap[@id='tbl1']`): `"Number of clusters 75 75 Number of households 515 (82·5) 515 (76·3) Number of residents 2073 (259·5) 2078 (257·7)"`.
5. Table 2 primary typhoid fever episode counts (`.//table-wrap[@id='tbl2']`): `"Total vaccine protection n=30 685 n=30 882 ... Typhoid fever 192 29 ... Person-years of follow-up 30 253 30 349"`.

## Deterministic Forensic Verification

All five deterministic checks returned clean results:

1. `chk-t1-sex-residents` (contingency): Sex counts sum exactly to `155 448` in the SA 14-14-2 group (`77 222 + 78 226`) and `155 841` in the Vi-TT group (`77 389 + 78 452`; `311 289` total), and all four 1-decimal percentages (`49.7%`, `50.3%`) reproduce exactly.
2. `chk-t1-ward-location` (contingency): Cluster counts across wards 2, 3, and 5 sum to `75` per group (`150` total), and all six 1-decimal percentages reproduce exactly.
3. `chk-t1-boiling-water` (contingency): Household counts (`Yes`, `No`, `Missing`) sum exactly to `38 621` and `38 613` (`77 234` total) and reproduce all four printed percentages (`75.0%`, `25.0%`, `73.2%`, `26.7%`).
4. `chk-baseline-carlisle` (baseline_carlisle): Across the five cluster-level continuous baseline variables (`n1=75`, `n2=75`), the correlation-adjusted Stouffer statistic is `Z = -2.083` (`p = 0.037 > alpha_tail = 0.001`), showing no baseline anomaly after accounting for stratified block randomisation across 12 strata.
5. `chk-t2-typhoid-counts` (contingency): Total protection typhoid episodes (`192` SA 14-14-2, `29` Vi-TT; sum `221`) plus indirect protection episodes (`139` SA 14-14-2, `115` Vi-TT; sum `254`) equal overall protection episodes (`331` SA 14-14-2, `144` Vi-TT; `475` total), matching the counts stated in Results.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also examined the primary protective effectiveness estimates in Table 2 (`85% [97.5% CI 76 to 91]` for total protection; `57% [43 to 68]` for overall protection; `19% [-12 to 41]` for indirect protection) by transforming `PE = (1 - IRR) * 100%` back to the incidence rate ratio scale (`0.15 [0.09–0.24]`, `0.43 [0.32–0.57]`, `0.81 [0.59–1.12]`). All Table 2 incidence rate ratios align with their log-scale geometric midpoints (`0.147`, `0.427`, `0.813`) and all incidence rates (`events / person-years * 100 000`) in Table 2 and Table 3 match within 1 per 100 000 person-years.

## Falsification Checks & Alternative Explanations

In Table 3 (`Indirect vaccine protection`, `5 to <16 years`), the protective effectiveness is printed as `−13% (80 to 29)` (`p = 0.60`), where the lower bound is missing its minus sign (it should read `−80 to 29`, matching `IRR = 1.13` with 95% CI `0.71 to 1.80`). Because this appears in a transformed `1 - IRR` percentage format in a non-significant secondary age subgroup and is clearly a typographic sign omission, it is documented here rather than treated as a statistical contradiction on the primary trial outcomes.

## Limitations & Scope of Verdict

This audit verified Table 1 baseline counts and cluster-level balance, Table 2 typhoid episode conservation, and Table 2–3 incidence rate arithmetic. Individual-level longitudinal census records and Cox regression covariate adjustments were not re-executed. Minor 1 person-year rounding differences occur when summing Table 3 age-group person-years against Table 2 totals (`30 254` vs `30 253`), consistent with integer rounding of fractional person-years.
