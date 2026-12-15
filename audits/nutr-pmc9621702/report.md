# Audit Report: Elective surgery system strengthening: development, measurement, and validation of the surgical preparedness index across 1632 hospitals in 119 countries

- Work ID: `nutr-pmc9621702`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)01846-3`
- PMCID: `PMC9621702`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the three-phase global study developing and validating the 23-indicator Surgical Preparedness Index (SPI) across 1632 hospitals in 119 countries, published in The Lancet in 2022 (DOI 10.1016/s0140-6736(22)01846-3, 96 citations in catalog metadata). The canonical source anchor is the full-text JATS XML (`pmc_pmc9621702`, SHA-256 recorded in `source_snapshot.json`).

The XML contains five figures (`fig1` to `fig5`), one summary panel (`box1`), and zero inline `<table-wrap>` elements. No figure images or online appendix pages were included in the snapshot, so all checks rely strictly on values printed in the main article text. External OpenAlex reference checks returned HTTP 429 rate limits and were omitted.

## Audited Claims & Verbatim Quotes

Six quantitative claims across Results and Discussion were audited against deterministic kernels:

1. Indicator mean and 95% CI (`cesec70`): "The highest scored indicators were electricity supply (4·38 [95% CI 4·34–4·41]), oxygen supply (4·33 [4·29–4·36]), and perioperative drugs (4·17 [4·34–4·41])."
2. Discussion MIC and LIC hospital count (`cesec80`): "However, data were collected from a large sample of 744 (46·6%) hospitals in MICs and LICs indicating generalisability."
3. Overall and income-group mean SPI (`cesec70`): "The mean SPI scores per hospital was 84·5 (95% CI 84·1–84·9) out of 115 ... There was variation in the mean SPI across subgroups: HICs (88·5 [95% CI 89·0–88·0]), MICs (81·8 [82·5–81·1]), and LICs (66·8 [64·9–68·7])".
4. Funding-group mean SPI (`cesec70`): "public (83·0 [82·5–83·5]) and private or mixed (89·8 [88·9–90·7]) hospitals", paired with counts "1217 (74·6%) of 1632 hospitals assessed were public (government) funded, 196 (12·0%) were private hospitals, and 219 (13·4%) were mixed public and private."
5. Phase 3 SVR < 1 counts by income (`cesec70`): "1217 (74·6%) of 1632 hospitals had an SVR of less than 1 ... Of these 625 (51·4%) hospitals were from HICs, 538 (44·2%) from MICs, and 54 (4·4%) from LICs".
6. Phase 1 Delphi panel sex counts (`cesec70`): "69 members (23 [33%] women; 46 [67%] men; 41 from HICs, 22 from MICs, and six from LICs) from 32 countries."

## Deterministic Forensic Verification

Six deterministic checks were run on the printed figures:

1. `chk-perioperative-drugs-ci` (regression_consistency): The printed mean for perioperative drugs (4.17) lies 0.17 points below the lower bound of its printed 95% CI [4.34, 4.41], which duplicates the 95% CI printed for electricity supply (4.38 [4.34–4.41]) in the same sentence. Verdict: `REGRESSION_CI_STAT_IMPOSSIBILITY`.
2. `chk-discussion-mic-lic-pct` (contingency): Out of 1632 eligible hospitals, 744 equals 45.59% (45.6%), not the printed 46.6%. Moreover, the Results and Abstract report 675 MIC plus 70 LIC hospitals = 745 (45.6%), not 744. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-spi-income-weighted-mean` (table_ratio_and_subgroup, `subgroup_weighted_mean_conservation`): The three income groups sum to all 1632 hospitals (887 + 675 + 70 = 1632), yielding an implied hospital-weighted mean SPI of 84.798 (minimum feasible under one-decimal rounding: 84.748), which exceeds the printed overall hospital mean of 84.5 by 0.298 points (exceeding the 0.10 rounding tolerance). Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
4. `chk-spi-funding-weighted-mean` (table_ratio_and_subgroup, `subgroup_weighted_mean_conservation`): Public (1217) and private or mixed (196 + 219 = 415) hospitals sum to 1632, yielding a weighted mean SPI of 84.729, which matches the income-group weighted mean (84.798) within rounding but exceeds the printed overall hospital mean of 84.5 by 0.229 points. Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
5. `chk-phase3-svr-by-income` (contingency): Counts 625 + 538 + 54 = 1217 (74.6% of 1632), and income-group shares 51.4%, 44.2%, and 4.4% reproduce cleanly at one decimal place. Verdict: `REPRODUCED_CLEAN`.
6. `chk-phase1-delphi-sex` (contingency): Counts 23 + 46 = 69 and percentages 33% and 67% reproduce cleanly at zero decimal places. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each discrepancy arises from an identifiable arithmetic or transcription mechanism. First, the perioperative drugs 95% CI [4.34–4.41] is identical to electricity supply's CI in the preceding clause, placing 4.17 outside the bounds. Second, in the Discussion, 744 (46.6%) differs by one hospital from 675 + 70 = 745 and misses 744/1632 = 45.6% by one percentage point. Third, both exhaustive partitions of the 1632 hospitals (by income group and by funding type) produce weighted SPI means of 84.80 and 84.73, whereas the overall mean is printed as 84.5 (95% CI 84.1–84.9); even shifting every subgroup mean to its lower one-decimal rounding boundary cannot reduce the weighted mean below 84.748 (income) or 84.679 (funding), both above 84.5 + 0.10 = 84.60.

## Falsification Checks & Alternative Explanations

We tested whether an unstated missing-data exclusion could explain the 84.5 overall mean versus the 84.73–84.80 weighted subgroup means; however, the Methods explicitly state a complete-case analysis across all 1632 eligible hospitals and define both overall and subgroup figures as hospital-level means. One possible explanation is that 84.5 was computed across the 4714 individual assessments rather than across the 1632 hospital means, though the text labels 84.5 as the mean SPI score per hospital. For 744 (46.6%), no denominator printed in the paper yields 46.6% (744 / 1597 = 46.59%).

Discrepancies seen but not counted as kernel checks: (a) in Phase 3 mixed-effects regression, private hospitals are reported as `3·01% [0·12 to 5·91]; p<0·0001` (implied symmetric Wald SE = 1.477, z = 2.04, two-sided p ≈ 0.042) and mixed public-private hospitals as `3·20% [1·02 to 5·37]; p=0·0002` (implied Wald SE = 1.110, z = 2.88, p ≈ 0.0039); (b) HIC and MIC SPI 95% CIs are printed in descending order (`89·0–88·0` and `82·5–81·1`) with exact centered point estimates (88.5 and 81.8); (c) the Abstract lists 103 longlisted candidate indicators whereas the Results list 110.

## Limitations & Scope of Verdict

This audit covers only printed quantities in the main JATS XML; the supplementary appendix and REDCap dataset were not audited. What still stands: the 23-indicator SPI framework, the 1632-hospital and 119-country sample totals, the Phase 3 SVR-less-than-1 hospital breakdowns, and the positive association between higher SPI scores and higher planned surgical volume ratios remain intact despite these arithmetic and transcription discrepancies.
