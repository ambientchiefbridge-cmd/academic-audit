# Audit Report: Effectiveness of interventions to improve drinking water, sanitation, and handwashing with soap on risk of diarrhoeal disease in children in low-income and middle-income settings: a systematic review and meta-analysis

- Work ID: `nutr-pmc9251635`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00937-0`
- PMCID: `PMC9251635`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is Wolf et al. (2022) in *The Lancet* (DOI `10.1016/s0140-6736(22)00937-0`, PMCID `PMC9251635`), a systematic review and meta-analysis evaluating drinking water, sanitation, and handwashing (WASH) interventions against childhood diarrhoea in low-income and middle-income settings. The canonical source anchor is the JATS XML full text (`pmc_pmc9251635`, SHA-256 `9535aa17ee6275b944a058392071dad2062f2a6a40ce24bba528ba0fff2cee9d`), recorded in `source_snapshot.json`.

The JATS XML reflects the post-correction online publication (correction notices dated July 21, 2022, and June 15, 2023) and includes two meta-regression tables (Tables 1 and 2) and four figures. Across 124 included studies, the review extracts 83 drinking water comparisons (78 studies, 62 616 children), 20 sanitation comparisons (19 studies, 40 799 children), and 41 hygiene comparisons (41 studies, 98 416 children), with 12 studies contributing to more than one analysis (two contributing to all three). Across those totals, `78 + 19 + 41 = 138` study-comparisons equals `124 + 10 + 2*2 = 138`, reconciling the overlap counts. This study is a systematic review registered in PROSPERO (`CRD42016043164`), not a clinical trial.

## Audited Claims & Verbatim Quotes

Five focal quantitative claims were extracted verbatim from Tables 1 and 2 and the Results and Discussion sections (`cesec60` and `cesec70`):

1. From Table 1 (`tbl1`), point-of-use (POU) filtration versus unimproved water: `0·50 (0·41-0·60)` with `p value` `<0·0001`.
2. From Table 1 (`tbl1`), improved drinking water on premises with higher water quality versus unimproved water: `0·48 (0·26-0·87)` with `p value` `0·017`.
3. From Table 2 (`tbl2`), basic sanitation services with sewer connection versus unimproved or limited sanitation: `0·53 (0·30-0·93)` with `p value` `0·030`.
4. From Results (`cesec60`), overall random-effects meta-analysis of 41 hygiene comparisons: `RR 0·70 [95% CI 0·64-0·76]`.
5. From Discussion (`cesec70`), sex-disaggregated study reporting: `Only five (4%) of 124 included studies reported results by sex`.

## Deterministic Forensic Verification

1. `chk-rr-pou-filtration` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): For `RR 0.50 (0.41-0.60; p<0.0001)`, the geometric midpoint is `0.496`, which falls inside the bound-rounding interval around `0.50`, and the implied Wald `p` (`9.6e-13`) matches `p<0.0001`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-rr-water-hq-premises` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): For `RR 0.48 (0.26-0.87; p=0.017)`, the geometric midpoint is `0.476` and the implied Wald `p` is `0.0172`, matching `p=0.017` within rounding. Verdict: `REPRODUCED_CLEAN`.
3. `chk-rr-sanitation-sewer` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): For `RR 0.53 (0.30-0.93; p=0.030)`, the geometric midpoint is `0.528` and the implied Wald `p` is `0.0278`, consistent with the printed 3-decimal `p=0.030` given 2-decimal CI bound rounding. Verdict: `REPRODUCED_CLEAN`.
4. `chk-rr-hygiene-pooled` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): For `RR 0.70 (0.64-0.76)`, the geometric midpoint is `0.697`, overlapping `[0.695, 0.705]` under bound rounding. Verdict: `REPRODUCED_CLEAN`.
5. `chk-study-sex-disagg` (`contingency`): Five of 124 included studies equals `4.032%`, matching the printed `4%` at zero decimals. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In addition to the five registered checks, all 20 printed RR and CI cells in Tables 1 and 2 (including the combined-intervention adjustment terms `0.89 [0.74-1.08]` and `0.95 [0.65-1.40]`) and all three overall pooled RRs in the text (`0.68`, `0.76`, `0.70`) were screened for log-scale symmetry and Wald `p`-value agreement. Every printed ratio lies within `0.006` of its geometric midpoint (`0.496` vs `0.50`, `0.476` vs `0.48`, `0.528` vs `0.53`, `0.697` vs `0.70`), and every printed `p`-value matches the implied Wald `p`-value within 2-decimal CI rounding tolerance (largest difference `0.025` at `p=0.79` vs `0.815`, well within bound-rounding sensitivity).

## Falsification Checks & Alternative Explanations

We checked whether any small-`p` differences in Tables 1 and 2 could indicate misreported model outputs or non-symmetric intervals. In random-effects meta-regression (`metareg` in Stata 14.2), confidence intervals and `p`-values are computed on the log-RR scale; small differences between printed `p`-values and Wald `p`-values reconstructed from 2-decimal bounds (such as `0.030` vs `0.0278`, or `0.076` vs `0.0873` for `0.79 [0.60-1.03]`) are accounted for by `±0.005` rounding of the CI endpoints and `t`-distribution degrees of freedom in meta-regression. We also verified study-count conservation across overlapping water, sanitation, and hygiene analyses (`78 + 19 + 41 = 138` comparisons across `124` unique studies).

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the printed meta-regression ratios, confidence intervals, `p`-values, and study-count arithmetic in the JATS XML. Individual study effect sizes and risk-of-bias tables reside in the online appendices (`appendix 1` and `appendix 2`), which are outside the JATS XML source snapshot, so primary study pooling was not re-executed from study-level inputs.
