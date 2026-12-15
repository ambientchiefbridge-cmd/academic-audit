# Audit Report: Application of non-HDL cholesterol for population-based cardiovascular risk stratification: results from the Multinational Cardiovascular Risk Consortium

- Work ID: `nutr-pmc6913519`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)32519-x`
- PMCID: `PMC6913519`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a 2019 risk-evaluation and risk-modelling study from the Multinational Cardiovascular Risk Consortium published in The Lancet, analysing individual-level data across 38 cohorts (398 846 individuals; 199 415 derivation and 199 431 validation) to quantify long-term cardiovascular disease risk by non-HDL cholesterol concentration. The canonical source anchor is the full-text JATS XML (`pmc_pmc6913519`, PMCID PMC6913519), recorded with its SHA-256 hash in `source_snapshot.json`. Because this is a pooled observational cohort risk-modelling study, no clinical trial registry number applies.

## Audited Claims & Verbatim Quotes

Four sets of printed claims from Table 1 (`tbl1`), Table 2 (`tbl2`), and Results (`cesec70`) were audited against the JATS XML. In Table 1, age-band counts across All (`n=398 846`) read `118 731 (32·9%) 179 265 (42·8%) 100 842 (24·3%)` (`398 838` available). In Table 2, non-HDL cholesterol categories in the Derivation cohort read `8194 (5·1%) 42 941 (26·2%) 54 771 (33·4%) 33 463 (20·3%) 24 804 (15·1%)` (`164 173` available). In Results, incident endpoints read `54 542 cardiovascular disease endpoints (37 888 in men, 16 654 in women; 27 185 in the derivation cohort, 27 357 in the validation cohort)`, and the younger-adult (<45 years) highest-cholesterol hazard ratio reads `maximum HR 4·3, 95% CI 3·0–6·1 in women and 4·6, 3·3–6·5 in men, for non-HDL cholesterol ≥5·7 mmol/L`.

## Deterministic Forensic Verification

1. `chk-t1-age-margins` (`contingency`): Unweighted derivation age-band counts (`59 387 + 89 676 + 50 348 = 199 411`) and validation age-band counts (`59 344 + 89 589 + 50 494 = 199 427`) sum exactly to the All column totals (`118 731`, `179 265`, `100 842`; total `398 838`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-nonhdl-margins` (`contingency`): Unweighted derivation (`164 173`) and validation (`164 154`) non-HDL cholesterol category counts sum exactly across all five concentration bands (`16 572`, `85 811`, `109 270`, `67 099`, `49 575`; total `328 327`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-cvd-endpoints-54542` (`supplement_conservation`, `denominator_conservation`): Endpoint counts by sex (`37 888 + 16 654 = 54 542`) and by cohort split (`27 185 + 27 357 = 54 542`) conserve exactly. Verdict: `REPRODUCED_CLEAN`.
4. `chk-hr-women-lt45-nonhdl` (`table_ratio_and_subgroup`): For `HR 4.3 (95% CI 3.0–6.1)`, the geometric midpoint `sqrt(3.0 * 6.1) = 4.278` rounds cleanly to `4.3`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Outside the four formal kernel checks, all 12 columns of Table 1 and all 9 columns of Table 2 were verified for `Derivation + Validation = All` count conservation, with zero mismatches. In addition, the Table 3 lifetime benefit numbers reported in Results (`15.6%` reduced to `3.6%` in women under 45 years with `≥2` risk factors and non-HDL `3.7–4.8 mmol/L`, and `28.8%` reduced to `6.4%` in men) yield `ARR = 12.0%` (`NNT = 1/0.12 = 8.33`, printed `8.3`; `RRR = 12.0/15.6 = 76.9%`, printed `0.77`) in women and `ARR = 22.4%` (`NNT = 1/0.224 = 4.46`, printed `4.5`; `RRR = 22.4/28.8 = 77.8%`, printed `0.78`) in men. The remaining hazard ratios in Results (`1.4 [1.1–1.7]` and `1.1 [1.0–1.3]`) also pass log-midpoint checks.

## Falsification Checks & Alternative Explanations

In Tables 1 and 2, printed percentages differ from unweighted `count / N` ratios (`118 731 / 398 838 = 29.8%` vs printed `32.9%`). As explicitly disclosed in the Table 1 and Table 2 footnotes, summary estimates (`%` and median `[IQR]`) are weighted by the inverse of the inclusion probability for individuals in the Estonian case-cohort dataset while `Totals (n) are not weighted`. Accordingly, unweighted percentage tests were not applied to Tables 1 and 2.

## Limitations & Scope of Verdict

This audit verified unweighted count conservation across Tables 1 and 2, endpoint sums, Table 3 NNT/RRR consistency, and printed Cox hazard ratios from the JATS XML. Individual cohort data, spline curves in Figure 2, and appendix calibration metrics (`pp 16–47`) were not re-estimated.
