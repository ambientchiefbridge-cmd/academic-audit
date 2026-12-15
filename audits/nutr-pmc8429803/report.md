# Audit Report: Global, regional, and national progress towards Sustainable Development Goal 3.2 for neonatal and child health: all-cause and cause-specific mortality findings from the Global Burden of Disease Study 2019

- Work ID: `nutr-pmc8429803`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01207-1`
- PMCID: `PMC8429803`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Global Burden of Disease Study 2019 assessment of neonatal and under-5 mortality progress towards Sustainable Development Goal 3.2 across 204 countries and territories (The Lancet, 2021, DOI `10.1016/s0140-6736(21)01207-1`, PMCID `PMC8429803`). The canonical source anchor is the Europe PMC JATS XML full text (`pmc_pmc8429803`), verified by SHA-256 hash in `source_snapshot.json`.

All audited values are printed in the JATS XML Results section and Table. In accordance with GBD reporting conventions, 95% uncertainty intervals (`95% UI`) derived from Bayesian posterior draws are not treated as symmetric Wald confidence intervals and were not subjected to log-ratio midpoint tests.

## Audited Claims & Verbatim Quotes

Three deterministic checks were anchored to exact verbatim quotes in the Results text:

1. 2030 SDG reference scenario target attainment: `"154 (75%) of 204 countries are projected to have a U5MR lower than the SDG threshold of 25 under-5 deaths per 1000 livebirths, and 139 (68%) are expected to have an NMR lower than the SDG threshold of 12 neonatal deaths per 1000 livebirths"`.
2. Global neonatal share of under-5 mortality in 2000, 2015, and 2019: `"from 9·65 million (95% UI 9·05-10·30) in 2000, to 6·10 million (5·35-6·91) in 2015, and to 5·05 million (4·27-6·02) in 2019 ... 3·76 million (95% UI 3·53-4·02; 39%) in 2000, 2·82 million (2·48-3·20; 46%) in 2015, and 2·42 million (2·06-2·86; 48%) in 2019"`.
3. Under-5 deaths above the global optimum: `"9·45 million (95% UI 8·86-10·05) under-5 deaths more than the global optimum in 2000 and 4·85 million (4·09-5·80) more than the global optimum in 2019 ... These deaths represent 98% of all 9·65 million under-5 deaths in 2000 and 96% of all 5·05 million under-5 deaths in 2019"`.

## Deterministic Forensic Verification

1. `chk-sdg2030-country-shares` (`contingency`): Dividing 154 and 139 by 204 countries yields 75.49% and 68.14%, reproducing the printed 75% and 68% shares cleanly at zero decimal places. Verdict: clean.
2. `chk-global-neonatal-shares` (`contingency`): Expressing global death counts in thousands, neonatal shares are `3760 / 9650 = 38.96%` (2000), `2820 / 6100 = 46.23%` (2015), and `2420 / 5050 = 47.92%` (2019), reproducing the printed 39%, 46%, and 48% shares cleanly. Verdict: clean.
3. `chk-optimum-excess-shares` (`contingency`): Excess under-5 mortality above the global optimum equals `9450 / 9650 = 97.93%` (2000) and `4850 / 5050 = 96.04%` (2019), reproducing the printed 98% and 96% shares cleanly. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the Table SDI quintiles (Low, Low-middle, Middle, High-middle, and High SDI), printed three-significant-figure neonatal death estimates sum to `3 759 500` in 2000 (versus `3 760 000` Global) and `2 423 900` in 2019 (versus `2 420 000` Global), and 2019 under-5 deaths sum to `5 044 600` (versus `5 050 000` Global), matching within three-significant-figure rounding. Similarly, the better-than-reference 2030 U5MR attainment (`164 / 204 = 80.39% -> 80%`) matches the printed percentage.

## Falsification Checks & Alternative Explanations

Reported 95% UI bounds reflect posterior draw quantiles rather than asymptotic normal approximations, and all global versus SDI-quintile sums match within GBD's disclosed three-significant-figure presentation convention.

## Limitations & Scope of Verdict

This clean verdict is limited to the audited country-count proportions, global neonatal mortality shares, global-optimum excess shares, and SDI aggregation cross-checks in the JATS XML. Underlying GBD 2019 demographic models, Bayesian posterior draws, and 204-country cause-specific appendix tables were not re-computed.
