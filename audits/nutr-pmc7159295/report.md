# Audit Report: Essential medicines for universal health coverage

- Work ID: `nutr-pmc7159295`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)31599-9`
- PMCID: `PMC7159295`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2017 Lancet Commission on Essential Medicines Policies by Wirtz and colleagues (DOI 10.1016/s0140-6736(16)31599-9, PMCID PMC7159295). The canonical anchor is the Europe PMC JATS XML full text (`pmc_pmc7159295`), recorded with its SHA-256 hash in `source_snapshot.json`.

The Commission develops a global costing model for a basic package of 201 essential medicines in low-income and middle-income countries ($77.4 billion to $151.9 billion, or $12.9 to $25.4 per capita per year), presents 2010 National Health Accounts pharmaceutical and total health expenditure across 182 countries by World Bank income group in Table 3, and synthesises survey evidence on affordability, medicine quality, medicine use, and R&D.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored verbatim in the JATS XML:

1. Table 3 Total TPE and Private TPE weighted means across 182 countries (`.//table-wrap[@id='tbl3']`): `High (n=49) $279·2 (60·9%) $179·2 (39·1%) $458·4 ... Upper-middle (n=53) $39·6 (37·2%) $66·7 (62·8%) $106·3 ... Lower-middle (n=48) $11·9 (32·4%) $24·8 (67·6%) $36·7 ... Low (n=32) $2·0 (22·7%) $6·8 (77·3%) $8·8 ... Total (n=182) $90·2 (54·3%) $75·8 (45·7%) $166·0`.
2. Prose summary immediately above Table 3 (`.//sec[@id='cesec250']`): "mean per capita pharmaceutical expenditure was $8·8 in LICs, $36·9 in lower-MICs, $106·2 in upper-MICs, and $460·1 in HICs ( table 3 )."
3. Table 3 Total THE across the same 182 countries (`.//table-wrap[@id='tbl3']`): `$3014·7`, `$523·4`, `$148·0`, `$34·7`, and Total `$1009·2`.
4. Misoprostol quality distribution (`.//sec[@id='cesec400']`): "119 (55·3%) of 215 products had a level of active ingredient within 90-110% of specifications (between the horizontal lines in the figure), while 85 (39·5%) had less than 90%. More products failed the longer they were stored. In 11 (5·1%) products, more than 110% of stated content was found".
5. Neglected-disease R&D pipeline share (`.//sec[@id='cesec710']`): "only 167 (2·3%) of 7217 products in active development were for 19 of 64 listed neglected diseases".

## Deterministic Forensic Verification

Five checks were executed across `table_ratio_and_subgroup` (`subgroup_weighted_mean_conservation`) and `contingency`:

1. `chk-t3-total-tpe-weighted-mean`: Weighting Table 3's printed income-group Total TPE means ($458.4, $106.3, $36.7, $8.8) by their printed country counts (49, 53, 48, 32; sum = 182) yields $165.597, compared with the printed Total row value of $166.0 (discrepancy $0.403, exceeding the $0.10 rounding bound). Verdict: RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY.
2. `chk-t3-private-tpe-weighted-mean`: Weighting Table 3's printed income-group Private TPE means ($179.2, $66.7, $24.8, $6.8) by (49, 53, 48, 32) yields $75.406, compared with the printed Total row value of $75.8 (discrepancy $0.394 vs $0.10 bound). Verdict: RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY.
3. `chk-t3-total-the-weighted-mean`: Weighting Total THE means ($3014.7, $523.4, $148.0, $34.7) by (49, 53, 48, 32) yields $1009.203, matching the printed $1009.2 cleanly. Verdict: REPRODUCED_CLEAN.
4. `chk-misoprostol-quality-215`: Counts 119 + 85 + 11 sum to 215 and reproduce 55.3%, 39.5%, and 5.1% cleanly. Verdict: REPRODUCED_CLEAN.
5. `chk-neglected-rd-167-of-7217`: 167/7217 equals 2.314%, rounding to 2.3% cleanly. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A direct explanation for the Table 3 TPE discrepancy appears in the Commission's own prose immediately above Table 3, which reports income-group total pharmaceutical expenditure as `$8·8` (LICs), `$36·9` (lower-MICs), `$106·2` (upper-MICs), and `$460·1` (HICs) citing the 2011 WHO World Medicines Situation Report (reference 122). Weighting those prose figures by `(49, 53, 48, 32)` yields `(49*460.1 + 53*106.2 + 48*36.9 + 32*8.8) / 182 = $166.079`, closely matching the `$166.0` Total row, whereas Table 3 itself prints revised subgroup figures (`$458.4`, `$106.3`, `$36.7`, `$8.8`) whose weighted mean is `$165.597`. By contrast, Public TPE (`90.191` vs `$90.2`), Public THE (`716.386` vs `$716.4`), Private THE (`292.817` vs `$292.8`), and Total THE (`1009.203` vs `$1009.2`) all reconcile to within $0.02 across the exact same `n = 49, 53, 48, 32` counts.

## Falsification Checks & Alternative Explanations

We checked whether population weighting or undisclosed missingness in Private TPE could explain the $0.40 gap. Population weighting is ruled out because Public TPE and all three THE columns match unweighted country-count (`49, 53, 48, 32`) means to within $0.02. Table 3's footnotes mention only that essential medicines expenditure cannot be separated from TPE in National Health Accounts and disclose no country exclusions in the Total or Private TPE columns (`n=182` applies to the entire Total row). Thus, retaining an unupdated Total row value (`$166.0` and `$75.8`) alongside revised subgroup cells (`$458.4`, `$106.3`, `$36.7`) is the most parsimonious explanation.

## Limitations & Scope of Verdict

This FINDING_CONFIRMED verdict is confined to the $0.40 per-capita discrepancy between Table 3's income-group rows and Total row for Total TPE and Private TPE. What still stands: the Commission's primary modelled costing ($77.4-$151.9 billion, $12.9-$25.4 per capita), Table 3 Public TPE and all THE columns, the cited quality and R&D counts, and all policy recommendations remain unaffected.
