# Audit Report: Immunogenicity and safety of a recombinant adenovirus type-5-vectored COVID-19 vaccine in healthy adults aged 18 years or older

- Work ID: `clin-pmc7836858`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31605-6`
- PMCID: `PMC7836858`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the phase 2 randomised, double-blind, placebo-controlled trial reported by Zhu et al. in *The Lancet* (2020; DOI `10.1016/s0140-6736(20)31605-6`), assessing a single-dose recombinant adenovirus type-5 (Ad5)-vectored COVID-19 vaccine at `1 × 10^11` viral particles (`n=253`), `5 × 10^10` viral particles (`n=129`), or placebo (`n=126`) in `508` healthy adults in Wuhan, China. Canonical sources anchored in `source_snapshot.json` are the PubMed Central JATS XML full text (`pmc_pmc7836858`) and the ClinicalTrials.gov record `NCT04341389` (`ctgov_nct04341389`).

Between April 11 and April 16, 2020, `603` volunteers were screened, `95` were excluded, and `508` were randomly assigned in a 2:1:1 ratio across the three study arms. All `508` participants completed 28-day safety follow-up and donated day 0 and day 28 blood samples.

## Audited Claims & Verbatim Quotes

Seven deterministic checks cover trial registration alignment, three-arm baseline characteristics in Table 1, solicited and overall adverse reaction rates in Table 2, and Day 28 RBD-ELISA seroconversion in the Results:

1. Registry citation (`cesec70`): `"This trial is registered with ClinicalTrials.gov , NCT04341389 ."`; primary endpoints (`cesec20`): `"The primary endpoint for safety evaluation was the incidence of adverse reactions within 14 days after the injection."`
2. Table 1 (`tbl1`) age distribution across the three arms (`253`, `129`, `126`): `"18-44 152 (60%) 80 (62%) 77 (61%) 45-54 67 (26%) 32 (25%) 35 (28%) ≥55 34 (13%) 17 (13%) 14 (11%)"`.
3. Table 1 (`tbl1`) pre-existing Ad5 neutralising antibody titre: `"≤1:200, titre 127 (50%) 54 (42%) 61 (48%) >1:200, titre 126 (50%) 75 (58%) 65 (52%)"`.
4. Table 2 (`tbl2`) solicited adverse reactions within 14 days: `"Any 183 (72%) 96 (74%) 46 (37%) <0·0001"` and `"Grade 3 24 (9%) 1 (1%) 0 <0·0001"`.
5. Table 2 (`tbl2`) overall adverse events within 28 days: `"Any 196 (77%) 98 (76%) 61 (48%) <0·0001"`.
6. Results (`cesec90`) Day 28 RBD-ELISA seroconversion: `"244 (96%, 95% CI 93-98) of 253 participants in the 1 × 10^11 viral particles dose group and 125 (97%, 92-99) of 129 participants in the 5 × 10^10 viral particles dose group"`.

## Deterministic Forensic Verification

All seven checks returned `REPRODUCED_CLEAN`:

1. `chk-registry-nct04341389` (`registry_diff` -> `REPRODUCED_CLEAN`): ClinicalTrials.gov record `NCT04341389` was first submitted on `2020-04-07`, `5` days before the `2020-04-12` start date (prospective registration). Actual enrollment (`508`) matches `253 + 129 + 126 = 508`, and all three primary outcomes (14-day adverse reactions, Day 28 anti-RBD ELISA IgG, Day 28 neutralising antibody) match the published endpoints.
2. `chk-t1-age-by-arm` (`contingency` -> `REPRODUCED_CLEAN`): Arm sums equal `253`, `129`, and `126`; stratum sums equal `309`, `134`, and `65` (`508` total), matching the Results text; all nine percentages reproduce at zero decimals.
3. `chk-t1-ad5-by-arm` (`contingency` -> `REPRODUCED_CLEAN`): Counts sum to `253`, `129`, and `126` per arm and `242` (`48%`) vs `266` (`52%`) overall; all six percentages reproduce at zero decimals.
4. `chk-t2-solicited-ae-14d` (`contingency` -> `REPRODUCED_CLEAN`): Counts `183/253` (`72%`), `96/129` (`74%`), and `46/126` (`37%`) reproduce percentages and yield a 3x2 Pearson chi-squared p-value of `2.76e-12`, matching `p < 0.0001`.
5. `chk-t2-grade3-ae-14d` (`contingency` -> `REPRODUCED_CLEAN`): Counts `24/253` (`9%`), `1/129` (`1%`), and `0/126` (`0%`) reproduce percentages and yield a 3x2 Pearson chi-squared p-value of `2.93e-06`, matching `p < 0.0001`.
6. `chk-t2-overall-ae-28d` (`contingency` -> `REPRODUCED_CLEAN`): Counts `196/253` (`77%`), `98/129` (`76%`), and `61/126` (`48%`) reproduce percentages and yield a 3x2 Pearson chi-squared p-value of `6.12e-09`, matching `p < 0.0001`.
7. `chk-results-rbd-elisa-seroconv` (`contingency` -> `REPRODUCED_CLEAN`): `244/253 = 96.44%` rounds to `96%` and `125/129 = 96.90%` rounds to `97%`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across Table 1 and Table 2, a full programmatic sweep of all integer-count percentage cells (`n = 253, 129, 126`) found zero arithmetic mismatches. For Table 2's small-cell rows where Pearson chi-squared assumptions fail (such as `2, 0, 0` or `1, 0, 0`), the Methods disclose using Fisher's exact test alongside the chi-squared test, explaining printed p-values of `0.75` and `1.0`. All checked Results seroconversion counts for RBD-ELISA (`244/253`, `125/129`), pseudovirus neutralising antibodies (`214/253 = 84.58% -> 85%`; `107/129 = 82.95% -> 83%`), and ELISpot (`227/253 = 89.72% -> 90%`; `113/129 = 87.60% -> 88%`) match exact integer rounding.

## Falsification Checks & Alternative Explanations

In `NCT04341389`, the last update post date (`2023-05-24`) falls `907` days after the primary completion date (`2020-11-30`), reflecting post-completion registry maintenance after the July 2020 publication rather than pre-publication outcome switching. Discrepancies seen in Results prose but not counted: (a) live-virus neutralising antibody seroconversion in the `1 × 10^11` group is printed as `148 (59%)` of `253`, where `148/253 = 58.4980%` (consistent with two-step rounding via `58.5%` to `59%`, `0.002` percentage points below `58.5%`); (b) the Results sentence listing systemic solicited reactions `"in the 5 × 10^10 and 1 × 10^11 viral particles dose groups"` quotes `42%/34%` (fatigue), `32%/16%` (fever), and `29%/28%` (headache), swapping the dose-group order relative to Table 2, where columns are correctly labelled.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the seven counted checks on `NCT04341389` alignment, Table 1 baseline counts, Table 2 safety rows, and RBD-ELISA seroconversion counts. It does not independently recompute GMTs, log-transformed ANOVA models, or figures and supplementary appendix tables (`pp 1–17`), which were not included in the JATS XML snapshot.
