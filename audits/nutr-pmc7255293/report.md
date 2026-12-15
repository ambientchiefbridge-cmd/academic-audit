# Audit Report: RETRACTED: Hydroxychloroquine or chloroquine with or without a macrolide for treatment of COVID-19: a multinational registry analysis

- Work ID: `nutr-pmc7255293`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31180-6`
- PMCID: `PMC7255293`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the retracted multinational registry study published in The Lancet in May 2020 (DOI `10.1016/S0140-6736(20)31180-6`, PMCID `PMC7255293`). The canonical source anchor is the NCBI PMC JATS XML full text (`pmc_pmc7255293`), recorded with its SHA-256 digest in `source_snapshot.json`.

The JATS metadata record an Expression of Concern (`PMC7269709`, June 3, 2020), a Department of Error (`PMC7260510`, May 30, 2020), and formal Retraction (`PMC7274621`, June 5, 2020), reflected by `is_retracted: true` in `work_meta`. This audit tests only the internal arithmetic consistency of the printed summary tables, cohort totals, and Cox regression estimates inside `PMC7255293`, without access to the underlying Surgisphere Surgical Outcomes Collaborative electronic health records.

## Audited Claims & Verbatim Quotes

Seven deterministic checks were anchored to exact XML XPaths in `proof.json`. Table 1 (`tbl1`) prints `Survivors (n=85 334)` and `Non-survivors (n=10 698)` with age, BMI, sex, comorbidity, treatment, and length-of-stay rows. Table 2 (`tbl2`) prints the five treatment strata (`81 144`, `1868`, `3783`, `3016`, `6221`, summing to `96 032`) with age, BMI, and mortality rows. Results (`cesec90`) print overall cohort means (`53·8 years (SD 17·6)` and `27·6 kg/m2 (SD 5·5)`) and Cox hazard ratios (`1·335, 95% CI 1·223–1·457` and `5·106, 4·106–5·983`).

## Deterministic Forensic Verification

1. `chk-t1-sex-counts` (`contingency`): Table 1 sex counts (`40 169` and `45 165` survivors; `4257` and `6441` non-survivors) sum to `85 334` and `10 698` (`N=96 032`), all four percentages (`47.1%`, `52.9%`, `39.8%`, `60.2%`) reproduce at one decimal, and `p < 0.0001` agrees with Fisher/chi-square tests. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-mortality-counts` (`contingency`): Table 2 mortality counts (`7530`, `307`, `839`, `543`, `1479`) sum to `10 698`, arm totals sum to `96 032`, and all five percentages (`9.3%`, `16.4%`, `22.2%`, `18.0%`, `23.8%`) match at one decimal. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-age-conservation` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`): Table 1 age subgroups yield weighted mean `53.869` and pooled SD `[17.59, 17.70]`, overlapping overall `53.8 (17.6)` within rounding. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-age-conservation` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`): Table 2 five-arm age subgroups yield weighted mean `53.831` and pooled SD `[17.58, 17.69]`, matching `53.8 (17.6)`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t2-bmi-conservation` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`): Table 2 five-arm BMI subgroups yield weighted mean `27.542` and pooled SD `[5.44, 5.54]`, matching `27.6 (5.5)` within one-decimal rounding. Verdict: `REPRODUCED_CLEAN`.
6. `chk-hr-mortality-hcq` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): HCQ mortality HR `1.335 (1.223–1.457)` matches geometric midpoint `1.3349` (`z = 0.002`). Verdict: `REPRODUCED_CLEAN`.
7. `chk-hr-arrhythmia-hcq-mac` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): HCQ plus macrolide ventricular arrhythmia HR `5.106 (4.106–5.983)` has geometric midpoint `4.9564` (`z = 0.3096`), within the kernel's `3%` tolerance (`2.93%` relative gap). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across Table 1 and Table 2, all subgroup counts, percentages, and continuous means and SDs for age and BMI satisfy algebraic conservation with the `96 032`-person cohort totals. An uncounted near-threshold asymmetry appears in the ventricular arrhythmia hazard ratio for hydroxychloroquine with a macrolide: `5.106 (4.106–5.983)` has geometric midpoint `4.9564` (a `2.93%` relative difference, just below the `3.0%` kernel threshold). Reproducing `5.106` as the exact log midpoint with upper bound `5.983` would require a lower bound of `5.106^2 / 5.983 = 4.358` rather than `4.106`.

## Falsification Checks & Alternative Explanations

All remaining seven printed hazard ratios in Results have geometric midpoints within `0.002` of their printed point estimates. We also ran variance hyper-uniformity screening on Table 2 age and BMI SDs (`p_left = 0.569` and `p_left = 1.0`), finding no hyper-uniform variance anomaly across the five arms. In Results prose, the reported `mean length of stay in hospital was 9.1 days (SD 6.4)` aligns with Table 1 non-ICU length of stay (`9.0 [6.2]` and `9.8 [7.4]`, weighted mean `9.09`, pooled SD `6.35`), rather than total length of stay (`12.0`).

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies strictly to the deterministic internal arithmetic checks listed above on the printed numbers of `PMC7255293`. It does not validate the authenticity or completeness of the underlying Surgisphere hospital database, which could not be independently audited and led to the journal's June 5, 2020 retraction (`PMC7274621`).
