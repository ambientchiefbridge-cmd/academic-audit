# Audit Report: Health security capacities in the context of COVID-19 outbreak: an analysis of International Health Regulations annual report data from 182 countries

- Work ID: `nutr-pmc7271261`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30553-5`
- PMCID: `PMC7271261`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines Kandel and colleagues' March 2020 Lancet analysis of 2018 WHO International Health Regulations State Party Annual Reporting (SPAR) submissions across 182 countries (with 14 State Parties lacking 2018 data excluded). The paper scores 18 SPAR indicators across five composite indices—prevent, detect, respond, enabling function, and operational readiness—categorised into ordinal levels 1 through 5. The canonical source anchor is the PubMed Central JATS XML full text (`pmc_pmc7271261`), recorded with its SHA-256 hash in `source_snapshot.json`. The JATS file contains two panels, two figures, and zero XML tables; all audited numbers come verbatim from the Summary and Results prose.

## Audited Claims & Verbatim Quotes

Five index-level count and percentage distributions out of 182 countries were audited across Summary Findings and Results (`cesec40`, `cesec50`, `cesec60`, `cesec70`, `cesec80`, `cesec90`):

1. Enabling function (`cesec40`): Results paragraph 2 prints `44 (25%) countries had enabling functions at levels 1 or 2`, alongside `36 (20%)` at level 3 and `102 (56%)` at levels 4 or 5. By contrast, Summary Findings and `cesec80` print `44 (24%)`.
2. Prevent capacity (`cesec40` and `cesec50`): Results paragraph 1 prints `52 (28%)` at levels 1 or 2, `49 (27%)` at level 3, and `81 (44%)` at levels 4 or 5. Summary Findings and `cesec50` print `81 [45%]` (`51 [28%]` at level 4 and `30 [17%]` at level 5) and `52 (28%)` (`8 [4%]` at level 1 and `44 [24%]` at level 2).
3. Operational readiness (`cesec90`): prints `32 (18%)` at levels 1 or 2 (`two [1%]` at level 1 and `30 [17%]` at level 2), `46 (25%)` at level 3, and `104 (57%)` at levels 4 or 5 (`66 [36%]` and `38 [21%]`).
4. Detection capacity (`cesec60`): prints `0` at level 1, `10 (5%)` at level 2, `34 (19%)` at level 3, and `138 (76%)` at levels 4 or 5 (`76 [42%]` and `62 [34%]`).
5. Respond capacity (`cesec70`): prints `60 (33%)` at levels 1 or 2 (`16 [9%]` and `44 [24%]`), `44 (24%)` at level 3, and `78 (43%)` at levels 4 or 5 (`43 [24%]` and `35 [19%]`).

## Deterministic Forensic Verification

Five `contingency` checks were executed against the 182-country denominator using exact `Decimal` arithmetic. Three checks returned `CONTINGENCY_MARGIN_IMPOSSIBILITY` and two returned `REPRODUCED_CLEAN`.

1. `chk-enabling-results-p2` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). Enabling function counts (`44 + 36 + 102`) sum to 182, and `36/182` (`19.78%`, rounds to `20%`) and `102/182` (`56.04%`, rounds to `56%`) match. However, `44/182` equals `24.176%`, which rounds to `24%` under both half-up and half-even rules, never `25%`. Results paragraph 2 prints `44 (25%)`, contradicting both arithmetic and the `44 (24%)` printed in Summary Findings and `cesec80`.
2. `chk-prevent-results-p1` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). Prevent counts (`52 + 49 + 81`) sum to 182, and `49/182` equals `26.923%` (`27%`). However, `52/182` equals `28.571%` (rounds to `29%`, printed `28%`) and `81/182` equals `44.505%` (rounds to `45%`, printed `44%` in Results paragraph 1 versus `45%` in Summary Findings and `cesec50`). In `cesec50`, `30/182` at level 5 (`16.484%`, rounds to `16%`) is also printed as `17%`.
3. `chk-op-readiness-levels` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). Operational readiness counts (`2 + 30 + 46 + 66 + 38`) sum to 182, and levels 1, 3, 4, and 5 reproduce cleanly (`1%`, `25%`, `36%`, `21%`). However, `30/182` at level 2 equals `16.484%`, which rounds to `16%`, not the printed `17%` in Summary Findings and `cesec90`.
4. `chk-detect-capacity` (`REPRODUCED_CLEAN`). Counts (`0 + 10 + 34 + 76 + 62 = 182`) and all five percentages (`5%`, `19%`, `42%`, `34%`, `76%`) reproduce identically.
5. `chk-respond-capacity` (`REPRODUCED_CLEAN`). Counts (`16 + 44 + 44 + 43 + 35 = 182`) and all seven percentages (`9%`, `24%`, `33%`, `24%`, `24%`, `19%`, `43%`) reproduce identically.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows how every index sums cleanly to 182 countries while four zero-decimal percentages fail standard rounding and two contradict sibling sections of the same manuscript. At denominator 182, achieving `25%` requires at least 45 countries (`45/182 = 24.73%`), whereas `44/182 = 24.18%` is `0.32` percentage points below the `24.5%` rounding threshold. Similarly, `30/182 = 16.484%` falls `0.016` points below `16.5%` (requiring 31 countries for `17%`), `52/182 = 28.571%` is `0.071` points above `28.5%`, and `81/182 = 44.505%` is `0.005` points above `44.5%`. Notice that in Prevent and Operational readiness, `4% + 24% = 28%`, `28% + 17% = 45%`, and `1% + 17% = 18%` yield sums totaling `100%` across low, moderate, and high tiers, whereas in Results paragraph 2 `25% + 20% + 56%` sums to `101%`.

## Falsification Checks & Alternative Explanations

We tested whether any alternative denominator could reconcile the mismatched percentages. The Methods explicitly state that 182 countries had 2018 SPAR submissions and 14 State Parties lacked data (`182 + 14 = 196` State Parties). Using 196 instead of 182 would yield `44/196 = 22.4%`, `81/196 = 41.3%`, `52/196 = 26.5%`, and `30/196 = 15.3%`, matching none of the printed figures. Moreover, for `44/182` and `81/182`, the paper itself prints two different percentages for the identical count (`25%` vs `24%` for 44; `44%` vs `45%` for 81), ruling out an unstated alternative denominator. Regional percentages printed in `cesec90` (`21/47 = 44.68% -> 45%` in the African Region and `5/23 = 21.74% -> 22%` in the Western Pacific Region) reproduce cleanly.

## Limitations & Scope of Verdict

These confirmed discrepancies are 1-percentage-point rounding or transcription errors in summary percentages and do not alter the underlying integer country counts, the Detection and Respond indices, the regional readiness shares, or the paper's substantive conclusions regarding global IHR capacity gaps (`headline_finding_impact: does_not_affect_headline`). Individual country indicator scores in the 2018 WHO SPAR dataset and the external appendix were not re-aggregated.
