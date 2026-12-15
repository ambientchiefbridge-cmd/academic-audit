# Audit Report: Measuring universal health coverage based on an index of effective coverage of health services in 204 countries and territories, 1990–2019: a systematic analysis for the Global Burden of Disease Study 2019

- Work ID: `nutr-pmc7562819`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30750-9`
- PMCID: `PMC7562819`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study 2019 (GBD 2019) universal health coverage (UHC) analysis published in The Lancet in 2020, constructing a health-gains-weighted effective coverage index across 204 countries and territories from 1990 to 2019 and projecting UHC population equivalents to 2023 (DOI 10.1016/s0140-6736(20)30750-9, PMCID PMC7562819). The canonical source anchor is the PubMed Central JATS full text (`pmc_pmc7562819`), whose SHA-256 digest is recorded in `source_snapshot.json`. No ClinicalTrials.gov identifier applies because this is a secondary global burden and health-system modelling study.

The JATS file contains three tables (Table 1 listing the 23 effective coverage indicators; Table 2 summarizing content, known-groups, and convergent validity across five UHC indices; and Table 3 projecting 2018-23 UHC effective coverage and population equivalents globally and across seven GBD super-regions) and six figures. No figure image was read for numerical extraction.

## Audited Claims & Verbatim Quotes

The audited claims cover the Table 2 validity proportions across 30 framework matrix cells and 16 a priori country pairs, plus the Table 3 super-region sum of additional population equivalents projected to gain UHC effective coverage from 2018 to 2023. Each verbatim quote in `proof.json` was verified against the JATS XML.

Table 2 reports content validity across 30 cells as 40% (GBD 2019 weighted and unweighted), 33% (GBD 2017), 20% (WHO 2019), and 17% (World Bank 2020), and known-groups validity across 16 country pairs as 94% (mean) and 63% (with uncertainty) for GBD 2019 weighted, 94% and 56% for GBD 2019 unweighted, 94% and 69% for GBD 2017, 75% for WHO 2019, and 56% for World Bank 2020. Table 3 reports Global additional population equivalents from 2018 to 2023 as "388·9 (358·6 to 421·3)" million alongside super-region figures of 9.1, 31.6, 33.6, 43.0, 88.9, 88.2, and 94.5 million.

## Deterministic Forensic Verification

Four deterministic checks were run on Tables 2 and 3.

1. `chk-t2-content-validity` (contingency). Across the 30 matrix cells documented in the Table 2 footnote, the printed zero-decimal percentages correspond to integer cell counts of 12/30 (40.00%, printed 40%), 10/30 (33.33%, printed 33%), 6/30 (20.00%, printed 20%), and 5/30 (16.67%, printed 17%). Verdict: REPRODUCED_CLEAN.
2. `chk-t2-known-groups-mean` (contingency). For mean-value ranking of the 16 country pairs, the printed zero-decimal percentages correspond to 15/16 (93.75%, printed 94%), 12/16 (75.00%, printed 75%), and 9/16 (56.25%, printed 56%). Verdict: REPRODUCED_CLEAN.
3. `chk-t2-known-groups-uncert` (contingency). For uncertainty-adjusted ranking of the 16 country pairs, the printed percentages correspond to 10/16 (62.50%, printed 63%), 9/16 (56.25%, printed 56%), and 11/16 (68.75%, printed 69%). Verdict: REPRODUCED_CLEAN.
4. `chk-t3-added-pop-2018-23` (supplement_conservation). Summing the seven GBD super-region additions in 0.1-million units (91 + 316 + 336 + 430 + 889 + 882 + 945) equals 3889 (388.9 million), matching the printed global total of 388.9 million exactly. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the cell, pair, and population-equivalent conservation paths tested across Tables 2 and 3. Because 30 cells give a step size of 3.33 percentage points and 16 pairs give a step size of 6.25 percentage points, each printed integer percentage in Table 2 maps to a unique integer count.

We also checked the internal consistency of Table 3's 2023 covered and uncovered population equivalents against the 2023 UHC effective coverage index. Computing Covered / (Covered + Not covered) yields 65.23% (printed 65.2) for Central Europe, eastern Europe, and central Asia; 87.13% (87.1) for High income; 65.60% (65.6) for Latin America and Caribbean; 61.88% (61.9) for North Africa and Middle East; 48.44% (48.4) for South Asia; and 46.20% (46.2) for Sub-Saharan Africa.

## Falsification Checks & Alternative Explanations

We examined why Table 3 reports 2018 and 2023 columns when the paper's title spans 1990 to 2019. The Results section ("Counting population equivalents with effective coverage for the UHC billion target") states that 2018 is the baseline year for WHO's five-year GPW13 evaluation period (2019-23), and 388.9 million divided by 5 years equals 77.78 million per year, matching the printed average of 77.8 million per year.

We also checked the 95% uncertainty intervals in Table 3 and confirmed they represent GBD draw-level 2.5th-97.5th percentile intervals rather than Wald normal intervals.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies only to the four Table 2 and Table 3 checks verified here. Country-level 1990-2019 UHC index scores, DALY health-gain weights, stochastic frontier metaregressions, and the online appendices were not re-executed.
