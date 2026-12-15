# Audit Report: Effectiveness of personalised risk information and taster sessions to increase the uptake of smoking cessation services (Start2quit)

- Work ID: `clin-pmc5357975`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)32379-0`
- PMCID: `PMC5357975`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Start2quit randomised controlled trial across 18 NHS Stop Smoking Services (SSSs) in England, published in The Lancet in 2017 (DOI `10.1016/s0140-6736(16)32379-0`, PMCID `PMC5357975`), registered as `ISRCTN76561916`. The canonical anchor is the JATS XML full text (`pmc_pmc5357975`), recorded with its SHA-256 hash in `source_snapshot.json`. In total, 4384 smokers were randomly assigned (3:2) and 4383 formed the intention-to-treat population (2635 intervention, 1748 control).

## Audited Claims & Verbatim Quotes

Four claims were anchored to exact Table 1, Table 2, and Table 4 locations: (1) Table 4 age strata for SSS attendance (`16-40: 31/431 (7·2%)`, `40-64: 92/1048 (8·9%)`, `>=65: 35/277 (12·6%)` in the control group); (2) Table 4 `40-64` percentages (`283/1576 (18·0%)` vs `92/1048 (8·9%)`, and `57/1048 (5·5%)` for 7-day abstinence); (3) Table 2 primary SSS attendance (`458 (17·4%) 158 (9·0%) 2·12 (1·75-2·57) <0·0001`); and (4) seven continuous baseline variables in Table 1 for Carlisle baseline testing.

## Deterministic Forensic Verification

Two Table 4 checks returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`, while the Table 2 primary outcome check and Table 1 Carlisle check returned `REPRODUCED_CLEAN`.

1. `chk-t4-age-control-sum` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Table 4, the Intervention age subgroup denominators sum to 2635 (664+1576+395), matching `n=2635`, but the Control age denominators sum to 1756 (431+1048+277), exceeding `n=1748` by 8 and yielding 4391 total participants against 4383 in the ITT sample.
2. `chk-t4-age-40-64-att-pct` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`): Against the printed denominator `1048`, `92/1048` equals 8.78% (rounds to 8.8%, printed 8.9%) and `57/1048` in the validated abstinence panel equals 5.44% (rounds to 5.4%, printed 5.5%).
3. `chk-t2-primary-sss-or` (`REPRODUCED_CLEAN`): Primary SSS attendance OR 2.12 (95% CI 1.75 to 2.57) yields a geometric midpoint of 2.1207 and Wald p < 0.0001.
4. `chk-t1-carlisle` (`REPRODUCED_CLEAN`): Across seven Table 1 continuous variables, the correlation-adjusted Carlisle-Stouffer p value is 0.9437, consistent with valid randomisation.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A typographical substitution of `1048` for `1040` (or `1039`) in the Control 40-64 row explains all three anomalies simultaneously: `431 + 1040 + 277 = 1748` restores the exact Control sample size, `57/1040 = 5.48%` rounds to the printed `5.5%`, and `92/1039 = 8.855%` (if one control participant lacked age data, giving 1747) rounds to `8.9%` while keeping `57/1039 = 5.49% -> 5.5%`. Notice also that the Table 4 row labels `16-40` and `40-64` overlap at age 40, whereas Methods define `16-39`, `40-64`, and `>65` years.

## Falsification Checks & Alternative Explanations

Missing age data can only reduce subgroup totals below `n=1748`, never inflate them above 1748. By contrast, sex strata (`886 + 862 = 1748`) and IMD quintiles (`215+244+392+453+436 = 1740`, 8 missing) never exceed 1748, and every percentage across all 30+ rows of Tables 1 and 2 matches its stated denominator to one decimal place.

## Limitations & Scope of Verdict

This finding is confined to the Control 40-64 denominator (`1048`) and its two dependent percentages (`8.9%` and `5.5%`) in Table 4. All primary and secondary outcomes in Table 2, Table 1 baseline characteristics, Table 3 continuing-smoker measures, and all Table 4 odds ratios reproduce cleanly.
