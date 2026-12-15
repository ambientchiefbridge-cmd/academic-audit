# Audit Report: Comparison of stapled haemorrhoidopexy with traditional excisional surgery for haemorrhoidal disease (eTHoS)

- Work ID: `clin-pmc5269572`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)31803-7`
- PMCID: `PMC5269572`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the multicentre pragmatic randomised controlled eTHoS trial published in The Lancet in 2016 (DOI `10.1016/s0140-6736(16)31803-7`, PMCID `PMC5269572`), registered as `ISRCTN80061723`. The canonical source anchor is the JATS XML full text (`pmc_pmc5269572`), recorded with its SHA-256 hash in `source_snapshot.json`. Between Jan 13, 2011, and Aug 1, 2014, 777 participants were randomised (389 to stapled haemorrhoidopexy, 388 to traditional excisional surgery), and 774 were included in the baseline analysis (388 vs 386). Note that the JATS text records an online correction on Oct 26, 2016.

## Audited Claims & Verbatim Quotes

Four claims were anchored to exact Table 1 and Table 3 locations: (1) Table 3 further surgical intervention at 24 months (`34/364 (9%) 23/371 (6%) .. 0·11`); (2) Table 3 patient-reported recurrence at 12 months (`94/295 (32%) 39/278 (14%) 2·96 (2·02-4·32) <0·0001`); (3) Table 3 patient-reported recurrence at 24 months (`134/317 (42%) 76/300 (25%) 2·25 (1·46-3·46) <0·0001`); and (4) five continuous baseline variables in Table 1 (`Body-mass index`, `Pain (visual analogue score)`, `EQ-5D-3L`, `Cleveland incontinence score`, and `Haemorrhoid symptom score`).

## Deterministic Forensic Verification

All four deterministic checks returned `REPRODUCED_CLEAN`.

1. `chk-t3-further-surgery` (`contingency`): Further surgical intervention counts (34/364 = 9.34% vs 23/371 = 6.20%) round to the printed 9% and 6%, and the Pearson chi-square test gives p=0.1114, matching the printed p=0.11.
2. `chk-t3-recurrence-12m-or` (`table_ratio_and_subgroup`): The 12-month recurrence OR 2.96 (95% CI 2.02 to 4.32) has a geometric midpoint of 2.9540, matching 2.96 within rounding bounds, and Wald p < 0.0001.
3. `chk-t3-recurrence-24m-or` (`table_ratio_and_subgroup`): The 24-month recurrence OR 2.25 (95% CI 1.46 to 3.46) has a geometric midpoint of 2.2476, matching 2.25 within rounding bounds.
4. `chk-t1-carlisle` (`baseline_carlisle`): Across five Table 1 continuous variables, the correlation-adjusted Stouffer Z is -1.4107 (p=0.1583), well within the expected distribution under minimisation.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 4 (serious adverse events by treatment received, n=338 vs n=352), 24 participants (7.10% -> 7%) and 33 participants (9.38% -> 9%) experienced at least one serious adverse event, while total serious adverse events were 25 and 34; summing the category rows gives 24 and 33 events, consistent with one participant per arm experiencing a second event in the same or pain category. In Table 2, tenesmus category counts sum exactly to the reported follow-up totals at 6 weeks (309 and 305), 12 months (295 and 278), and 24 months (288 and 274).

## Falsification Checks & Alternative Explanations

Under minimisation on baseline EQ-5D-3L, the individual Carlisle component p value for EQ-5D-3L (0.913) and BMI (1.0, due to identical 1-decimal printed means 27.0 vs 27.0) yields an unadjusted independent Stouffer p=0.0145; under the correlation-adjusted envelope (rho=0.5), p is 0.1583 and Fisher combined p is 0.5634, showing no baseline distribution anomaly.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies to the checked Table 1 baseline characteristics, Table 3 recurrence odds ratios and surgical reintervention test, and Table 4 event proportions. The primary 24-month EQ-5D-3L area-under-the-curve difference (-0.073, 95% CI -0.140 to -0.006, p=0.0342) and cost-effectiveness QALY models depend on individual longitudinal responses not contained in the JATS XML and were not recomputed.
