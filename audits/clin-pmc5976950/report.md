# Audit Report: Tranexamic acid for hyperacute primary IntraCerebral Haemorrhage (TICH-2): an international randomised, placebo-controlled, phase 3 superiority trial

- Work ID: `clin-pmc5976950`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31033-x`
- PMCID: `PMC5976950`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is Sprigg et al. (2018), the international phase 3 TICH-2 randomised placebo-controlled trial in The Lancet (DOI 10.1016/s0140-6736(18)31033-x), evaluating intravenous tranexamic acid (n=1161) versus matching placebo (n=1164) within 8 h of acute spontaneous intracerebral haemorrhage across 124 sites in 12 countries. The canonical anchor is the JATS XML full text (`pmc_pmc5976950`), recorded with its SHA-256 hash in `source_snapshot.json`.

The trial is registered with the ISRCTN registry as ISRCTN93732214. Five ClinicalTrials.gov identifiers mentioned in the Discussion (NCT03385928, NCT01702636, NCT02625948, NCT03044184, NCT02866838) belong to separate ongoing trials (STOP-MSU, STOP-AUST, TRAIGE, TRANSACT, TICH-NOAC) and are not registration records for TICH-2. The JATS XML contains two tables (Table 1 and Table 2) and three figures.

## Audited Claims & Verbatim Quotes

Six deterministic checks were run on Table 1 baseline variables, the Results pooled age summary, and Table 2 primary and secondary outcomes. In Table 2, day 90 ordinal primary outcome is printed as "Participants with mRS outcome 1152 1155 Ordinal OR 0·88 (0·76 to 1·03) 0·11", the dichotomised day 90 sensitivity outcome as "mRS >3 814 (71%) 826 (72%) Binary OR 0·82 (0·65 to 1·03) 0·08", and day 2 haematoma expansion as "Participants with haematoma expansion † 265 (25%) 304 (29%) Binary OR 0·80 (0·66 to 0·98) 0·0300". Baseline age in Table 1 prints "69·1 (13·7) [29-97] 68·7 (13·9) [20-101]" for n=1161 and n=1164, while Results state "The mean age was 68·9 years (SD 13·8)".

## Deterministic Forensic Verification

1. `chk-t2-mrs-binary` (contingency): Using the 2307 participants with day 90 mRS assessment (1152 tranexamic acid, 1155 placebo), 814/1152 = 70.66% (printed 71%) and 826/1155 = 71.52% (printed 72%). Both percentages reproduce cleanly at 0 decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-haematoma-exp` (contingency): Using the Results-reported 24 h scan denominators (1054 tranexamic acid, 1058 placebo), 265/1054 = 25.14% (printed 25%) and 304/1058 = 28.73% (printed 29%). Verdict: REPRODUCED_CLEAN.
3. `chk-or-primary-mrs` (table_ratio_and_subgroup): The primary ordinal OR 0.88 (95% CI 0.76-1.03, p=0.11) has a log-scale geometric midpoint of 0.885 and implied Wald p = 0.099. Verdict: REPRODUCED_CLEAN.
4. `chk-or-haematoma-exp` (table_ratio_and_subgroup): The haematoma expansion OR 0.80 (95% CI 0.66-0.98, p=0.0300) has a geometric midpoint of 0.804 and implied Wald p = 0.0269. Verdict: REPRODUCED_CLEAN.
5. `chk-pooled-age-anova` (table_ratio_and_subgroup): Combining tranexamic acid (n=1161, mean 69.1, SD 13.7) and placebo (n=1164, mean 68.7, SD 13.9) gives exact weighted mean 68.900 and ANOVA pooled SD interval [13.748, 13.850], matching the printed overall 68.9 (SD 13.8). Verdict: REPRODUCED_CLEAN.
6. `chk-carlisle-baseline` (baseline_carlisle): Across five continuous baseline measures (Age, GCS, NIHSS, SBP, DBP), correlation-adjusted Carlisle-Stouffer p = 0.540 (unadjusted Stouffer p = 0.288). Note that GCS and NIHSS in Table 1 are printed as whole integers (13 vs 14 and 13 vs 13), which makes the integer-rounded GCS comparison appear more extreme in isolation while the combined test remains clean. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All verified contingency percentages and pooled age moments depend only on the exact denominators reported in Table 2 and the Results text. Had the full ITT denominators (1161 and 1164) been applied to haematoma expansion (265 and 304), naive percentages would be 22.83% and 26.12%, diverging from 25% and 29%; checking the Results prose confirms the exact scanned denominators 1054 and 1058.

## Falsification Checks & Alternative Explanations

We inspected all Table 1 and Table 2 footnotes and minor formatting details. Table 1 footnote explicitly declares missing baseline counts (1 for ethnicity, 1 for antiplatelet therapy, 18 for statin use, 24 for prior stroke/TIA, 27 for ischaemic heart disease, 48 for CT angiography, 52 for haematoma volume), explaining all Table 1 subgroup percentages. Two minor formatting anomalies were observed and not counted as substantive findings: (a) Table 1 prints the placebo Glasgow Coma Scale upper range as "[5.0-150]" instead of "[5.0-15.0]"; (b) Table 2 prints hospital length of stay (63.12 vs 63.73 days) with effect estimate "MD 1.09 (0.97 to 1.24)", p=0.16, whose CI is log-symmetric around 1.097 (consistent with a mislabeled exponentiated ratio rather than an additive mean difference).

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the six verified checks on Table 1 and Table 2 counts, ratios, pooled age, and baseline balance. ISRCTN93732214 registration records, supplementary appendix tables, and individual participant data for adjusted ordinal regression were not included in the source snapshot.
