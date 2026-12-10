# Forensic Audit Report: nutr-pmc7051054

## Target Work & Canonical Source Anchors

This audit examines Hagerty, Hutchison, Lowry, and Bryan (2020), "An empirically derived method for measuring human gut microbiome alpha diversity: Demonstrated utility in predicting health-related outcomes among a human clinical sample," in PLoS ONE (DOI: 10.1371/journal.pone.0229204; PMCID: PMC7051054; received 2019-08-22, accepted 2020-01-31, published 2020-03-02). All checks anchor to canonical PubMed Central JATS XML (`pmc_pmc7051054`, SHA-256 `2009f20c5f54...`) and OpenAlex records. Metadata links overlap with prior audited work `clin-pmc12066606` (co-authors Angela D. Bryan and Kent E. Hutchison, University of Colorado Boulder) and journal PLoS ONE (`clin-pmc5884496`, `psyc-pmc12857977`, `psyc-pmc13422854`, `psyc-pmc7790395`); these links reflect metadata overlap only.

## Audited Claims & Verbatim Quotes

Five deterministic checks anchor verbatim to Table 1, Aim 2 regressions, and Reference 1. In Results (`sec[3]/sec[2]/p[2]`), Aim 2 reports: "That is, richness, but not evenness, of species within the human gut microbiome was associated with recent alcohol consumption (b = -.004, p = .037, 95% CI: -0.0074, -0.00024)" and "That is, evenness, but not richness, is significantly associated with participants' scores on the BDI (b = .021, p = .0032, 95% CI: 0.0075, 0.035)". Table 1 summarizes baseline measures for `n = 64`, including `AUDIT 19.39 8.07` (`tr[2]`) and `BDI 12.45 7.54` (`tr[6]`). Reference 1 cites DOI `10.1177/1745691619827010`.

## Deterministic Forensic Verification

All five checks reproduced cleanly. For recent alcohol consumption predicting richness (`df = 62`), the 95% confidence interval `[-0.0074, -0.00024]` centers at `-0.00382` (rounding to `-0.004`) with implied `SE = 0.00179`, yielding two-tailed `p = 0.0369` (reported `0.037`). For BDI predicting evenness (`df = 62`), `[0.0075, 0.035]` centers at `0.02125` (rounding to `0.021`) with implied `SE = 0.00688`, yielding `p = 0.0030`, consistent with `0.0032` under two-significant-digit rounding. At `n = 64`, GRIM confirms integer sums `1241/64 = 19.3906` for AUDIT (`19.39`) and `797/64 = 12.4531` for BDI (`12.45`), plus Age (`2966/64 = 46.3438`) and Drinking Days (`1489/64 = 23.2656`). All 38 DOI references matched OpenAlex.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity checks across two-significant-digit rounding of the Aim 2 confidence limits confirm complete agreement with reported t-distribution p-values at `df = 62`. Factor-loading communalities (`h2`) in Tables 4 and 6 remain within valid `[0, 1]` bounds, and `92.19% Caucasian` matches `59/64 = 92.1875%` exactly.

## Falsification Checks & Alternative Explanations

Two edge cases were screened and ruled out. First, Table 1 reports `Total Drinks/30 Days = 103.82` and `Fruit and Vegetable Servings = 2.57`, neither equal to `k/64` for integer `k`; however, Timeline Followback standard drinks allow fractional beverage conversions and the 10-item screener produces continuous daily averages, violating GRIM's integer-score requirement. Second, Discussion states "49% female" without a numerator count; while `31/64 = 48.4%` and `32/64 = 50.0%`, one missing or non-binary gender response (`31/63 = 49.2%`) makes 49% feasible.

## Limitations & Scope of Verdict

This audit checks internal consistency of reported summary statistics and reference DOIs without re-executing factor analysis or sequencing pipelines on raw data. A clean verdict indicates no deterministic contradiction in audited claims.

Audit artifacts released under CC0-1.0 (data/reports) and Apache-2.0 (code) via antigravity-batch50.
