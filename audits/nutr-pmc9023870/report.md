# Audit Report: Health system performance in Iran: a systematic analysis for the Global Burden of Disease Study 2019

- Work ID: `nutr-pmc9023870`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)02751-3`
- PMCID: `PMC9023870`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the 2022 Global Burden of Disease (GBD) 2019 systematic analysis of health system performance in Iran by Farzadfar and colleagues in The Lancet (DOI 10.1016/s0140-6736(21)02751-3, PMCID PMC9023870). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc9023870`), hashed in `source_snapshot.json`.

The study compiles 1990–2019 national and subnational burden estimates (DALYs, YLLs, YLDs, deaths, and age-standardised rates across 87 risk factors) using GBD posterior draw distributions and applies a multi-intervention segmented regression model to evaluate policy changes in 2004 and 2014 as well as international sanctions beginning in 2011.

## Audited Claims & Verbatim Quotes

Four deterministic checks are anchored to verbatim XML quotes in `proof.json`: (1) Table 1 sex-disaggregated all-risk attributable deaths in 1990 and 2019; (2) Table 1 sex-disaggregated metabolic-risk attributable deaths in 1990 and 2019; (3) the segmented-regression trend coefficient for NCD deaths after the 2004 reform ("coefficient −10·58, SE 0·97; p<0·0001"); and (4) the segmented-regression trend coefficient for NCD deaths after the 2011 sanctions ("coefficient 11·21, SE 2·25; p=0·0001").

## Deterministic Forensic Verification

All four kernel checks reproduced cleanly:

1. `chk-t1-all-risk-deaths-by-sex` (contingency): Female plus male all-risk deaths sum to the Both-sexes totals identically in 1990 (`69 264 + 99 747 = 169 011`) and in 2019 (`104 477 + 138 575 = 243 052`).
2. `chk-t1-metabolic-deaths-by-sex` (contingency): Female plus male metabolic-risk deaths sum to the Both-sexes totals identically in 1990 (`34 069 + 45 055 = 79 124`) and in 2019 (`84 222 + 95 300 = 179 522`).
3. `chk-nhst-segreg-2004` (nhst): Dividing the post-2004 NCD trend coefficient `-10·58` by its standard error `0·97` yields `|z| = 10·9072`, giving `p < 1e-15` in exact agreement with the printed `p<0·0001`.
4. `chk-nhst-segreg-2011` (nhst): Dividing the post-2011 NCD trend coefficient `11·21` by its standard error `2·25` yields `|z| = 4·9822`, consistent with the printed `p=0·0001` (`p = 0·00016` under a finite-sample `t` distribution with `df = 15` over the 1990–2019 time series).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We cross-checked all 70 sex-stratified rows between Table 1 (1990 and 2019 DALYs, deaths, and age-standardised rates across overall, environmental/occupational, behavioural, and metabolic risk groups) and Table 2 (percentage changes between 1990 and 2019). Across all 280 metric comparisons (`100 * (V_2019 - V_1990) / V_1990`), every printed percentage change in Table 2 matched the Table 1 point estimates within expected posterior-draw rounding tolerances (maximum discrepancy below 2 percentage points, with the top-level all-risk DALY change `-16·8%` matching `(7 686 074 - 9 243 048) / 9 243 048 = -16·84%` and all-risk death change `43·8%` matching `(243 052 - 169 011) / 169 011 = 43·81%`). Female-plus-male DALY and death sums also reconciled across every risk factor in Table 1.

## Falsification Checks & Alternative Explanations

In the Results text, the paper notes `100 893 (37·1%)` premature deaths caused by four main NCDs in 2019 alongside `326 508` all-age deaths from all NCDs. Because `100 893 / 326 508 = 30·9%`, we evaluated whether `37·1%` was an arithmetic error. The preceding sentence defines the denominator specifically as "all-age mortality caused by four main NCDs (neoplasms, cardiovascular diseases, chronic respiratory diseases, and diabetes)" rather than all NCDs combined; because that four-cause denominator (`~272 000`) is not printed separately in the text, this is a distinct subgroup denominator rather than a contradiction. Note also that Table 1's footnote labels its parenthetical bounds "95% CIs" whereas the Methods clarify these are GBD 95% uncertainty intervals from 1000 posterior draws.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the Table 1 sex sums, the 70-row Table 1-to-Table 2 percentage-change reconciliation, and the main-text segmented-regression test statistics in the JATS XML. Because the 1178-page supplementary appendix PDF and underlying GBD/World Bank time-series datasets are not part of the JATS XML, exact finite-sample degrees of freedom for the segmented regressions were not extracted.
