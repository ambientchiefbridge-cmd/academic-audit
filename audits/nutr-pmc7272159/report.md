# Audit Report: Quality of primary health care in China: challenges and recommendations

- Work ID: `nutr-pmc7272159`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30122-7`
- PMCID: `PMC7272159`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a Lancet Review examining the quality of primary health care in China, published in 2020 (DOI `10.1016/s0140-6736(20)30122-7`, PMCID `PMC7272159`, OpenAlex `W3033181937`, cited 1020 times in the catalog). The canonical source anchor is the JATS XML full text (`pmc_pmc7272159`, SHA-256 `528dad3e054680ab6bace98f174760528e475f8b2eb60a2b96d9675d3911490a`). No ClinicalTrials.gov trial registration applies because this is a health-policy review and state-transition simulation report rather than a clinical trial.

## Audited Claims & Verbatim Quotes

Two institutional count claims in the policy case-study panels were anchored verbatim in section `cesec110`. First, Panel 2 (`How has Shenzhen been reforming its primary health-care system?`) states: `"Public hospitals have established specialty clinics in 432 (62%) of 704 local community health centres, which considerably improved the accessibility and quality"`. Second, Panel 3 (`Examples of functions of primary health-care providers during the coronavirus disease 2019 epidemic`) states: `"For instance, among the 203 primary health-care institutions in Wuhan, 199 set up fever clinics to do screening and triage for people with suspicious symptoms,"`, followed by counts of `201`, `173`, `147`, and `101` institutions across subsequent COVID-19 response duties.

## Deterministic Forensic Verification

1. `chk-panel2-shenzhen-clinics` (`contingency`): Testing the count `432` against the explicit denominator `704` (`[[432, 272]]`) with `reported_pct = 62` at zero decimals yields an exact proportion of `61.3636%`. Under standard nearest-integer rounding (`ROUND_HALF_UP` and `ROUND_HALF_EVEN`), `61.3636%` rounds to `61%`, not `62%`. The kernel flags `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-panel3-wuhan-phc-functions` (`contingency`): All five task counts (`199`, `201`, `173`, `147`, `101`) out of `203` primary health-care institutions in Wuhan (`[[199, 4], [201, 2], [173, 30], [147, 56], [101, 102]]`) are valid non-negative partitions summing to `203`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under standard integer rounding, a reported percentage of `62%` spans the exact interval `[61.5%, 62.5%)`. With a numerator of `432`, achieving at least `61.5%` requires an integer denominator of at most `702` (`432 / 702 = 61.54%`), whereas with a denominator of `704`, achieving at least `61.5%` requires a numerator of at least `433` (`433 / 704 = 61.51%`). The gap between the exact percentage (`61.36%`) and the `62%` rounding threshold (`61.50%`) is `0.14` percentage points (`0.64` percentage points from `62.00%`). Separately, the Table 1 simulation-model totals (`Total economic loss` = discounted cardiovascular event cost + discounted productivity loss + discounted monetised QALYs lost - discounted antihypertensive drug cost) match exactly for the awareness gap (`486 + 2691 + 2609 - 125 = 5661`) and treatment gap (`920 + 5097 + 4942 - 237 = 10 722`), and differ by `1` million yuan from rounding in the control gap (`2725 + 15 938 + 17 521 - 854 = 35 330` vs printed `35 331`).

## Falsification Checks & Alternative Explanations

We checked Panel 2 and the surrounding section `cesec110` for any exclusion or missing-data disclosure that would reduce the Shenzhen denominator below `704` (for instance, restricting to public-only centres). Panel 2 explicitly introduces `704 community health centres in Shenzhen` and repeats `432 (62%) of 704 local community health centres` without a footnote or reduced-denominator qualifier. Because `432 / 704 = 61.36%` is near `61.5%`, an unstated truncation-after-ceiling or hand-rounding of `61.4%` up to `62%` is a plausible benign origin, though under standard arithmetic rounding `61.36%` equals `61%`.

## Limitations & Scope of Verdict

This audit verified only the explicit count-and-percentage pairs in Panels 2 and 3 and the column-sum arithmetic in Table 1 from the JATS XML text. Supplementary appendix files (`appendix 2`) and cited Chinese-language primary sources were not re-executed. As summarized in `what_still_stands`, the underlying Shenzhen and Wuhan counts and the hypertension economic model losses remain intact.
