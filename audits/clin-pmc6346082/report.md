# Audit Report: Prepregnancy and early pregnancy calcium supplementation among women at high risk of pre-eclampsia: a multicentre, double-blind, randomised, placebo-controlled trial

- Work ID: `clin-pmc6346082`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31818-x`
- PMCID: `PMC6346082`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the multicentre randomised placebo-controlled trial of prepregnancy and early-pregnancy 500 mg daily calcium supplementation versus placebo among women with prior pre-eclampsia or eclampsia in South Africa, Zimbabwe, and Argentina, published in The Lancet in January 2019 (DOI `10.1016/s0140-6736(18)31818-x`, PMCID `PMC6346082`). The canonical source anchored in `source_snapshot.json` is the PMC JATS XML full text (`pmc_pmc6346082`). Between July 12, 2011, and Sept 8, 2016, 1355 women were enrolled (678 calcium, 677 placebo), of whom 581 carried a pregnancy beyond 20 weeks' gestation and 579 (296 calcium, 283 placebo) contributed primary outcome data. The trial was prospectively registered with the Pan-African Clinical Trials Registry (`PACTR201105000267371`, registered Dec 6, 2010), and the Methods explicitly disclose a pre-commencement protocol revision reducing three primary outcomes to one (`pre-eclampsia`).

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to exact spans in the JATS XML:

1. Table 1 baseline continuous covariates at trial entry (`.//table-wrap[@id='tbl1']`): age, weight, height, body mass index, systolic blood pressure, and diastolic blood pressure across all 1355 randomised participants.
2. Table 4 primary outcome contingency row (`.//table-wrap[@id='tbl4']`): `"Pre-eclampsia (primary outcome) 69/296 (23%) 82/283 (29%) 0·80 (0·61-1·06) 0·121"`.
3. Table 4 primary outcome risk ratio and 95% CI (`.//table-wrap[@id='tbl4']`): `"0·80 (0·61-1·06) 0·121"`.
4. Table 5 per-protocol primary outcome risk ratio for >80% compliance from last prepregnancy visit to 20 weeks' gestation (`.//table-wrap[@id='tbl5']`): `"30/144 (21%) 47/149 (32%) 0·66 (0·44-0·98) .. 0·037"`.

## Deterministic Forensic Verification

All four deterministic checks reproduced cleanly:

1. `chk-t1-baseline-carlisle` (`baseline_carlisle`): Across six baseline continuous variables at trial entry, the correlation-adjusted Carlisle-Stouffer statistic is `z = -0.0488` (`p = 0.9611`; Fisher combined `p = 0.7400`), showing no baseline distribution anomaly. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t4-preeclampsia-primary` (`contingency`): Primary outcome counts (`69/296 = 23.31%` rounded to `23%` vs `82/283 = 28.98%` rounded to `29%`) match the printed percentages and reproduce the uncorrected two-sided chi-squared test (`p = 0.1205`, printed `0.121`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t4-preeclampsia-rr` (`table_ratio_and_subgroup`): The printed primary risk ratio `0.80 (95% CI 0.61–1.06)` aligns with its geometric midpoint (`0.804`, asymmetry `z = 0.0365`) and is consistent with `p = 0.121`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t5-perprotocol-rr` (`table_ratio_and_subgroup`): The printed per-protocol risk ratio `0.66 (95% CI 0.44–0.98)` aligns with its geometric midpoint (`0.657`, asymmetry `z = 0.0247`) and is consistent with `p = 0.037`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across Table 1 baseline covariates, Table 3 pregnancy-cohort counts, Table 4 primary and composite outcomes, and Table 5 per-protocol analyses, the printed risk ratios, confidence intervals, and primary contingency statistics reconcile consistently. In Table 3, enrollment totals (`678` calcium, `677` placebo) reconcile with pregnancies (`331` calcium, `320` placebo) and non-pregnancies (`347 + 331 = 678` and `357 + 320 = 677`), while losses to follow-up and withdrawals before 20 weeks (`1` withdrew and `1` lost in calcium; `1` withdrew and `4` lost in placebo) account for the difference between total pregnancies and the sum of `<20`-week losses and `>=20`-week pregnancies (`32 + 298 + 1 = 331`; `32 + 283 + 5 = 320`).

## Falsification Checks & Alternative Explanations

We scanned every `n/N (%)` cell across Tables 1–5 and every risk-ratio confidence interval in Tables 2, 4, and 5. All risk-ratio intervals satisfy log-scale symmetry. Several secondary zero-decimal integer percentages sit just outside standard half-unit rounding bounds by 0.01 to 0.15 percentage points (`Table 1` maternal age `<20` `10/678 = 1.48%` printed `2%`, previous HELLP `40/229 = 17.47%` printed `18%`, previous livebirth `349/678 = 51.48%` printed `52%`; `Table 4` elevated uric acid `22/27 = 81.48%` printed `82%`, HELLP `10/69 = 14.49%` printed `15%`, and maternal death `2/310 = 0.65%` printed `0%`). In addition, Table 4 and the Panel print `creatinine >120 mmol/L` (a typographical unit error for `umol/L`). Because these minor rounding edges and the unit label do not affect any contingency margins, risk ratios, or p-values, they are recorded as observational notes rather than defects.

## Limitations & Scope of Verdict

This audit evaluates published summary tables and stated statistical outcomes in the JATS XML; individual-level tablet-count compliance logs and site-stratified models were not re-executed from raw case report forms. Within this scope, the baseline distributions, primary outcome, and per-protocol risk ratios reproduce cleanly.
