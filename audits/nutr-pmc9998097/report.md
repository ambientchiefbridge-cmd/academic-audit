# Audit Report: Past SARS-CoV-2 infection protection against re-infection: a systematic review and meta-analysis

- Work ID: `nutr-pmc9998097`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)02465-5`
- PMCID: `PMC9998097`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2023 systematic review and Bayesian meta-regression by Stein and colleagues published in The Lancet (DOI `10.1016/s0140-6736(22)02465-5`, PMCID `PMC9998097`, 424 citations in catalog metadata). The canonical source anchor is the full-text JATS XML (`pmc_pmc9998097`), recorded with its SHA-256 hash in `source_snapshot.json`.

All numerical figures reported below are printed in the XML unless marked as derived. The review identifies 65 studies from 19 countries, evaluates risk of bias using National Institutes of Health quality-assessment tools, and fits Bayesian MR-BRT meta-regression models reporting pooled protection percentages with 95% uncertainty intervals (UIs). The XML contains one table (`tbl1`) and four figures. No figure images were inspected; all audited quantities come from printed prose and XML table text.

## Audited Claims & Verbatim Quotes

Four study-count partitions in the Results section (`cesec100`) were audited:

1. Time-since-infection subset (`chk-results-time-since-infection-count`): `"A total of 30 studies included information on time since infection ( figure 1B ); 18 of those studies explicitly analysed protection as a function of time since infection. For the remaining 13 studies, we were able to identify the average time since infection for the study population."`
2. Risk-of-bias quality rating partition (`chk-results-rob-rating-count`): `"14 case-control studies and 51 cohort studies were assessed for risk of bias; 23 studies had a good-quality rating, 32 had a fair-quality rating, and eight had a poor-quality rating (appendix pp 78, 80). ... One report 38 was not assessed because of the scarcity of data for assessment."`
3. Past-infection ascertainment breakdown (`chk-results-ascertainment-count`): `"16 studies relied on antibody testing alone, 38 studies relied on confirmed test (PCR or RAT) history alone, nine studies used a combination of antibody testing and confirmed test history, and two studies did not specify which approach was used."`
4. Included study-design totals (`chk-results-study-design-count`): `"14 case-control studies and 51 cohort studies"` against the 65 identified studies.

## Deterministic Forensic Verification

Four `contingency` checks were executed via the repository's forensic kernel:

1. `chk-results-time-since-infection-count` (`contingency`): Tested `[18, 13]` against the printed total `30`. The sum is `31`, exceeding `30` by `1` (`row_total_mismatch`). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-results-rob-rating-count` (`contingency`): Tested `[23, 32, 8, 1]` against the `65` total studies (`14 + 51`). The three rated categories (`23 + 32 + 8 = 63`) plus `1` unassessed report sum to `64`, leaving `1` study unaccounted for (`row_total_mismatch`). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-results-ascertainment-count` (`contingency`): Tested `[16, 38, 9, 2]` against `65`. The four ascertainment categories sum exactly to `65`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-results-study-design-count` (`contingency`): Tested `[14, 51]` against `65`. The two study-design counts sum exactly to `65`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram compares the two failing study-count partitions with the two clean 65-study partitions. In the time-since-infection sentence, either the stated total should be `31` (`18 + 13`) or the second category (`the remaining 13 studies`) should be `12` (`30 - 18`). In the risk-of-bias paragraph, the design count (`14 + 51 = 65`) includes all 65 studies, while the quality-rating breakdown plus the unassessed report (`23 + 32 + 8 + 1 = 64`) drops one study. Both errors are isolated arithmetic accounting slips of one study in the Results narrative and do not alter the MR-BRT regression inputs or pooled protection estimates.

## Falsification Checks & Alternative Explanations

Three falsification hypotheses were tested. First, we checked whether one study in the time-since-infection subset could belong to both categories (`18` and `13`), but the sentence explicitly phrases the second group as `"For the remaining 13 studies"`, which defines a mutually exclusive complement inside `30`. Second, we checked whether `14 + 51 = 65` excluded report 38, but the paper states `"We identified a total of 65 studies"` and ascertainment categories sum to `65` (`16 + 38 + 9 + 2`), confirming 65 is the full corpus rather than 66. Third, we screened the paper's 95% UIs and confirmed they are disclosed Bayesian simulation intervals (`1000 draws`) on logit-transformed efficacy rather than symmetric Wald CIs, so log-midpoint checks were not applied.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict (`does_not_affect_headline`) is restricted to the two confirmed study-count partition discrepancies in the Results narrative. Two minor prose discrepancies were also noted without kernel counts: adjacent Results paragraphs cite Altarawneh and colleagues (reference 32) for omicron BA.1 protection against BA.4/BA.5 symptomatic disease as `76.1 (54.9–87.3)` and then as `76.2% (66.4–83.1)` (matching Table 1), and the Methods state a search end date of `"Sept 31, 2022"` and software `"R version 1.4.1103"` (an RStudio IDE version string). What still stands: the pooled MR-BRT protection estimates, waning trajectories, and vaccine comparisons remain unaffected.
