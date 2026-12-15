# Audit Report: Extracorporeal membrane oxygenation for COVID-19: evolving outcomes from the international Extracorporeal Life Support Organization Registry.

- Work ID: `nutr-pmc8480964`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01960-7`
- PMCID: `PMC8480964`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is an international observational registry cohort study published in The Lancet in 2021 (DOI `10.1016/s0140-6736(21)01960-7`, PMCID `PMC8480964`). The canonical source anchor is the cached JATS full-text XML (`pmc_pmc8480964`), recorded with its SHA-256 hash in `source_snapshot.json`. No clinical trial registration applies because this is a retrospective observational analysis of 4812 patients aged 16 years or older receiving extracorporeal membrane oxygenation (ECMO) for PCR-confirmed COVID-19 across 349 centres in 41 countries in 2020.

Patients were partitioned into three cohorts: group A1 (1182 patients treated on or before May 1, 2020, at 236 early-adopting centres), group A2 (2824 patients treated May 2 to Dec 31, 2020, at early-adopting centres), and group B (806 patients treated May 2 to Dec 31, 2020, at 113 late-adopting centres). All counts, percentages, and hazard ratios reported here come directly from the printed JATS text and Tables 1-3.

## Audited Claims & Verbatim Quotes

Five deterministic checks were performed on Table 3, Table 1, and the adjusted Cox proportional hazards ratios in the Results.

1. Table 3 `Select complications*` row reads: `Select complications * 494 (45%) 1233 (52%) 363 (54%)`, with footnote `*` reading `*Group A1 n=1157, group A2 n=2767, group B n=782.`
2. Table 3 final disposition counts include `In-hospital death 448 (38%) 1488 (53%) 475 (59%)` across total cohort denominators `1182`, `2824`, and `806`.
3. Table 1 sex row reads: `Male * 876 (74%) 2049 (73%) 598 (74%)` and `Female 304 (26%) 775 (27%) 208 (26%)`, with footnote `*Group A1 n=1180.`
4. Results mortality hazard ratios read `HR 0·82 [95% CI 0·70-0·96]` for group A1 versus A2 and `HR 1·42 [1·17-1·73]` for group B versus A2.

## Deterministic Forensic Verification

1. `chk-t3-select-complications-pct` (`contingency`). Evaluating the printed `Select complications*` counts (`494`, `1233`, `363`) against the explicit footnote denominators (`1157`, `2767`, `782`) yields derived percentages of `42.70%` (rounds to `43%`), `44.56%` (rounds to `45%`), and `46.42%` (rounds to `46%`). Each printed percentage (`45%`, `52%`, `54%`) fails integer-rounding agreement with its footnote denominator by `2.3`, `7.4`, and `7.6` percentage points. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t3-disposition-totals` (`contingency`). All six mutually exclusive final disposition categories in Table 3 (`376 + 128 + 212 + 2 + 16 + 448 = 1182`, `623 + 329 + 301 + 5 + 78 + 1488 = 2824`, and `190 + 71 + 47 + 1 + 22 + 475 = 806`) sum to the cohort totals (`4812` overall) and match every printed integer percentage. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-sex-by-cohort` (`contingency`). Table 1 sex counts (`876 + 304 = 1180`, `2049 + 775 = 2824`, `598 + 208 = 806`) match the footnote denominator `1180` for group A1 and full denominators for groups A2 and B, reproducing all six percentages (`74%`, `26%`, `73%`, `27%`, `74%`, `26%`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-hr-a1-vs-a2` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `(0.70, 0.96)` is `0.8198`, matching the printed HR `0.82`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-hr-b-vs-a2` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `(1.17, 1.73)` is `1.4227`, matching the printed HR `1.42`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 3's footnote states that denominators for percentages are listed in the footnotes whenever they differ from the `Last known patient status` row (`1182`, `2824`, `806`), and `*` is attached directly to `Select complications*` with `n=1157, n=2767, n=782`. Beneath that header row, all six individual complication rows (`CNS infraction`, `CNS haemorrhage`, `Haemolysis`, `Pump failure`, `Oxygen failure`, `Circuit change`) reproduce exactly to zero decimal places using `1157`, `2767`, and `782` (for example, `108/1157 = 9.33% -> 9%`, `370/2767 = 13.37% -> 13%`, and `66/782 = 8.44% -> 8%`). In contrast, `494/1157 = 42.7%`, `1233/2767 = 44.6%`, and `363/782 = 46.4%` do not reproduce `45%`, `52%`, and `54%`. Working backward from the printed percentages (`494/0.45`, `1233/0.52`, `363/0.54`) implies denominators near `1098`, `2371`, and `672`, which are not reported in Table 3 or anywhere in the manuscript.

## Falsification Checks & Alternative Explanations

All `n (%)` cells across Tables 1, 2, and 3 were checked against both the cohort totals and every footnote denominator. Out of roughly 170 count-and-percentage cells across the three tables, all cells except the three `Select complications*` cells match their designated denominators to zero decimal places. Using the full cohort denominators (`1182`, `2824`, `806`) yields `41.79%`, `43.66%`, and `45.04%`, which diverge even further from `45%`, `52%`, and `54%`. One plausible explanation is that the composite `Select complications*` indicator had additional missing values compared with the individual complication sub-rows (leaving effective denominators near `1098`, `2371`, and `672`), without an accompanying footnote specifying those smaller denominators. Another minor typographical observation in Table 3 is the spelling `CNS infraction` instead of `CNS infarction` (spelled `CNS infarction` in the Results prose).

## Limitations & Scope of Verdict

This audit covered the published JATS full text and Tables 1-3; the online appendix (pages 1-26) and restricted ELSO Registry dataset were not examined. The `FINDING_CONFIRMED` verdict applies strictly to the denominator-percentage mismatch on the Table 3 summary row `Select complications*`. All final disposition outcomes, individual complication sub-row rates, baseline patient characteristics, pre-ECMO treatment rows, and primary adjusted mortality hazard ratios (including the centre-experience HR `0.56 [95% CI 0.43-0.75]`, geometric midpoint `0.5679`) reproduce cleanly.
