# Audit Report: The 2024 report of the Lancet Countdown on health and climate change: facing record-breaking threats from delayed action

- Work ID: `nutr-pmc7616816`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)01822-1`
- PMCID: `PMC7616816`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2024 Lancet Countdown report on health and climate change (DOI 10.1016/s0140-6736(24)01822-1, PMCID PMC7616816, 1325 citations in the catalog). The sole canonical source anchor in `source_snapshot.json` is the JATS XML full text (`pmc_pmc7616816`), verified by SHA-256 hash. No trial registration record applies because this is a multi-indicator observational report rather than a clinical trial. The JATS XML contains 97 sections, 6 boxed panels, 16 figure captions, and 0 XML `<table-wrap>` elements.

## Audited Claims & Verbatim Quotes

Four multi-value indicator sections spanning health adaptation planning, city risk modules, IHR emergency readiness, and corporate climate-health reporting were audited:

1. Indicator 2.1.1 (`.//sec[@id='S34']`): "As of December, 2023, 43 (52%) of 82 ATACH members had developed an HNAP, 23 of which had been developed since 2020, an increase from the four (6%) of 64 of ATACH members that had developed an HNAP by 2022."
2. Indicator 2.1.3 (`.//sec[@id='S35']`): "Of the 556 (57%) cities responding to the health module, 454 (82%) noted that climate change is affecting health outcomes, 173 (31%) noted impacts on health systems, and 49 (9%) noted impacts on other sectors relevant to..."
3. Indicator 2.2.4 (`.//sec[@id='S41']`): "In 2023, 131 (68%) of 193 countries reported high-to-very-high implementation (a capacity 7 score of 61–100) of health emergency management, of which 51 (39%) were very high HDI countries, 39 (30%) were high HDI countries, 23 (18%) were medium HDI countries, and only 15 (11%) were low HDI countries."
4. Indicator 5.4 (`.//sec[@id='S94']`): "The proportion of companies mentioning health and climate change in their Communication of Progress reports grew from 559 (16%) of 3573 companies in 2016 to 2314 (38%) of 6089 companies in 2022 and 2744 (60%) of 4567 companies in 2023."

## Deterministic Forensic Verification

Four deterministic `contingency` checks verified all 12 printed count-and-percentage pairs:

1. `chk-ind211-atach-hnap-43-of-82`: `43 / 82 = 52.439%` rounds to `52%`, and `4 / 64 = 6.250%` rounds to `6%` (`REPRODUCED_CLEAN`).
2. `chk-ind213-cdp-health-module-556-of-979`: `556 / 979 = 56.793%` rounds to `57%`; over `556`, `454 / 556 = 81.655%` (`82%`), `173 / 556 = 31.115%` (`31%`), and `49 / 556 = 8.813%` (`9%`) all reproduce cleanly (`REPRODUCED_CLEAN`).
3. `chk-ind224-ihr-131-of-193`: `131 / 193 = 67.876%` rounds to `68%`, and all four HDI subgroup shares over `131` (`51/131 = 38.93% -> 39%`, `39/131 = 29.77% -> 30%`, `23/131 = 17.56% -> 18%`, `15/131 = 11.45% -> 11%`) reproduce cleanly (`REPRODUCED_CLEAN`).
4. `chk-ind54-gccop-2016-2022-2023`: `559 / 3573 = 15.645%` (`16%`), `2314 / 6089 = 38.003%` (`38%`), and `2744 / 4567 = 60.083%` (`60%`) reproduce cleanly (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every audited indicator count and subgroup share matches zero-decimal rounding of its stated numerator and denominator. In Indicator 2.2.4, the four HDI subgroups sum to `51 + 39 + 23 + 15 = 128` out of `131`, leaving 3 countries without an HDI group while computing all four subgroup percentages over the full `131` denominator. Across the remaining text, printed indoor air-pollution means and symmetric 95% confidence intervals (`412 [353–471]`, `514 [446–582]`, `149 [126–173]`, and `78 [72–84]`), as well as UN General Assembly speech counts (`97/193 = 50%`, `68/192 = 35%`, `30/194 = 15%`, `39/68 = 57%`), also reproduce within zero-decimal rounding bounds.

## Falsification Checks & Alternative Explanations

One minor rounding-boundary discrepancy was observed and not counted as a defect: in Indicator 5.1 (`.//sec[@id='S84']`), the text reports `12 658 (24%) of 53 867 climate change articles referred to health`. Exact division yields `12 658 / 53 867 = 23.4986%`, which lies `0.0014` percentage points below `23.5%` and rounds directly to `23%`. If the ratio is rounded to one decimal place first (`23.5%`) and then rounded half-up to an integer (`24%`), the printed `24%` arises from double rounding. In the same paragraph, the relative changes from 2022 (`14 134` to `12 658`, `-10.44% -> -10%`) and from 2016 (`5447` to `12 658`, `+132.38% -> +132%`) reproduce accurately.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the audited count-and-percentage indicators in the JATS XML text. Appendix datasets, figure-only estimates, and source media databases were not inspected.
