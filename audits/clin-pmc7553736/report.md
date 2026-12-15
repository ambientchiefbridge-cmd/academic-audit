# Audit Report: SARS-CoV-2 immunity: review and applications to phase 3 vaccine candidates

- Work ID: `clin-pmc7553736`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)32137-1`
- PMCID: `PMC7553736`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a narrative Review on SARS-CoV-2 humoral and cellular immunity and phase 3 vaccine candidates published in The Lancet in October 2020 (DOI `10.1016/s0140-6736(20)32137-1`, PMCID `PMC7553736`, OpenAlex `W3093038587`, cited 613 times in the catalog). The canonical source anchor is the JATS XML full text (`pmc_pmc7553736`), pinned by SHA-256 hash `98ad6f8368b2645acd655780068365c71bef45a7015ce1fde6732a7a7dd6e026`. Because this work is a literature review rather than an original clinical trial, the 34 ClinicalTrials.gov identifiers listed in Table 1 (`COVID-19 vaccine clinical trials`) are external reference trials rather than trial registrations owned by the paper, so no `registry_diff` check applies.

## Audited Claims & Verbatim Quotes

Three quantitative count-and-percentage claims summarizing clinical immunology and early-phase vaccine trial cohorts were anchored verbatim from the Review prose: (1) convalescent IgG decline in `"30 (97%) of the 31 symptomatic individuals and in 28 (93%) of the 30 asymptomatic individuals"`; (2) IgG seronegative conversion in `"four (13%) symptomatic individuals and 12 (40%) asymptomatic individuals"`; and (3) four-fold neutralising antibody increases in `"11 (31%) of 36 participants in the middle dose group at day 14 and in 18 (50%) at day 28, and in 15 (42%) of 36 participants in the high-dose group at day 14 and in 27 (75%) at day 28"`.

## Deterministic Forensic Verification

1. `chk-igg-decline-symptomatic-vs-asymptomatic` (`contingency`): The `2x2` contingency table (`[30, 1]` vs `[28, 2]`, totals `31` and `30`, `N=61`) yields `30/31 = 96.774%` (`97%`) and `28/30 = 93.333%` (`93%`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-igg-seronegative-conversion` (`contingency`): The `2x2` contingency table (`[4, 27]` vs `[12, 18]`, totals `31` and `30`, `N=61`) yields `4/31 = 12.903%` (`13%`) and `12/30 = 40.000%` (`40%`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-vaccine-seroconversion-day14` (`contingency`): The day-14 `2x2` contingency table (`[11, 25]` vs `[15, 21]`, totals `36` and `36`, `N=72`) yields `11/36 = 30.556%` (`31%`) and `15/36 = 41.667%` (`42%`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each audited count-and-percentage pair was tested against its exact rounding interval at zero decimal places. For `30/31` (`96.774%`, interval `[96.5, 97.5]`), `28/30` (`93.333%`, `[92.5, 93.5]`), `4/31` (`12.903%`, `[12.5, 13.5]`), `12/30` (`40.000%`, `[39.5, 40.5]`), `11/36` (`30.556%`, `[30.5, 31.5]`), and `15/36` (`41.667%`, `[41.5, 42.5]`), all six percentages match standard rounding cleanly. Additionally, the day-28 figures in the same sentence (`18/36 = 50.0%` and `27/36 = 75.0%`) and the cited Iceland seropositivity count (`1107/1215 = 91.111%`, printed `91.1%`) also match standard rounding.

## Falsification Checks & Alternative Explanations

We checked whether any denominator ambiguity affected the seronegative-conversion sentence (`four (13%) symptomatic individuals and 12 (40%) asymptomatic individuals`). Because the immediately preceding clause in the same sentence states `31 symptomatic individuals` and `30 asymptomatic individuals`, and `4/31` and `12/30` uniquely reproduce `13%` and `40%` (`4/30 = 13.33%` would also round to `13%`, while `31` is the explicitly printed symptomatic group size), the denominators are unambiguous.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict is limited to arithmetic verification of the quantitative proportions quoted in the Review text against their stated denominators. Because this is a narrative Review rather than an original experimental study, Table 1 contains qualitative trial-registry listings and target participant numbers without original outcome data, and the cited primary studies were not independently re-fetched.
