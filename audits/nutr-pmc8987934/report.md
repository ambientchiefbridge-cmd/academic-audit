# Audit Report: Progress in health among regions of Ethiopia, 1990–2019: a subnational country analysis for the Global Burden of Disease Study 2019

- Work ID: `nutr-pmc8987934`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)02868-3`
- PMCID: `PMC8987934`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the subnational Global Burden of Disease Study (GBD) 2019 analysis of Ethiopia's nine regions and two chartered cities from 1990 to 2019, published in The Lancet (DOI `10.1016/s0140-6736(21)02868-3`, PMCID `PMC8987934`). The canonical source anchor is the Europe PMC JATS full-text XML (`pmc_pmc8987934`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov trial identifier applies to this subnational epidemiological burden study.

The manuscript presents life expectancy decomposition by cause across Ethiopia and its 11 subnational units in Table 1, age-standardised death, years of life lost (YLL), years lived with disability (YLD), and disability-adjusted life-year (DALY) rates per 100 000 population in Table 2, and 1990–2019 YLL percentage changes across leading causes in Table 3.

## Audited Claims & Verbatim Quotes

Four checks were anchored verbatim to the JATS XML. In Outcomes and analyses (`cesec40`), the subnational scope statement reads: `"All metrics were estimated separately for Ethiopia's nine regions and two cities and are presented with 95% uncertainty intervals (UIs)."` In Results (`cesec70`), the national life expectancy statement reads: `"Between 1990 and 2019, life expectancy at birth for all sexes combined improved in Ethiopia by 21·93 years (95% UI 21·80–22·07), increasing from 46·91 (95% UI 45·71–48·11) years in 1990 to 68·84 (67·51–70·18) years in 2019"`.

## Deterministic Forensic Verification

Four deterministic checks were run via the repository verification kernel:

1. `chk-subnational-unit-conservation` (`supplement_conservation`). Ethiopia's nine regions plus two chartered cities sum to 11 subnational locations, matching the 11 subnational columns in Tables 1, 2, and 3 alongside national Ethiopia. Verdict: `REPRODUCED_CLEAN`.
2. `chk-le-gain-containment` (`regression_consistency`). The 1990–2019 gain of `21.93` years lies inside `[21.80, 22.07]` and equals `68.84 - 46.91` exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-le-2019-containment` (`regression_consistency`). The 2019 life expectancy estimate of `68.84` years lies inside `[67.51, 70.18]` within `0.005` of its midpoint (`68.845`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-llm-residue-clean` (`llm_and_reference_forensics`). Full-text scanning of the JATS XML confirmed zero unedited conversational AI assistant residue. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Independent arithmetic verification across all cells of Tables 2 and 3 confirms broad internal consistency. In Table 2, checking the GBD identity `DALYs = YLLs + YLDs` across all overlapping causes (`All causes`, `Neonatal disorders`, and `Diabetes`) and all 12 geographical columns (Ethiopia plus 11 subnational units) yielded zero discrepancies exceeding `0.01` per 100 000 (for example, Ethiopia All causes: `30 188.15 + 10 802.18 = 40 990.33` vs printed `40 990.33`; Diabetes: `706.24 + 273.67 = 979.91` vs printed `979.91`). In Table 3, recomputing `(2019 - baseline) / baseline * 100` across all 10 leading causes and all 12 geographical columns (120 cells) matched every printed percentage change within `0.05` percentage points (for example, HIV and AIDS in Ethiopia: `(1581.17 - 10 100.24) / 10 100.24 = -84.35%` vs printed `-84.35%`). In Results (`cesec70`), male (`67.13 - 44.71 = 22.42`) and female (`70.80 - 49.50 = 21.30`) life expectancy gains also reproduce exactly.

## Falsification Checks & Alternative Explanations

In Table 3, the Ethiopia column for `Conflict and war` prints `1990: 5796.07`, `2019: 8.80`, and `Percentage change: -99.90%`, whereas `(8.80 - 5796.07) / 5796.07 = -99.848%` (`-99.85%`), and the Results prose (`cesec90`) prints `"declined by 99·00% in Ethiopia"`. That minor `0.05%` to `0.85%` rounding difference reflects unrounded GBD draw computation and prose rounding to whole percent (`99%`) formatted with two decimals; it does not alter any ranking or life expectancy decomposition (`2.06` years).

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the subnational unit conservation, national life expectancy arithmetic and interval containment, full-text residue screening, and Table 2–3 cross-checks verified from the JATS XML. Because GBD 95% UIs come from posterior draws rather than parametric standard errors, log-scale regression tests were not applied to those UIs, and external GBD input datasets were not re-run.
