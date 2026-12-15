# Audit Report: Report of the Lancet Commission on the Value of Death: bringing death back into life

- Work ID: `nutr-pmc8803389`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)02314-x`
- PMCID: `PMC8803389`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Report of the Lancet Commission on the Value of Death, published in The Lancet in 2022 (DOI `10.1016/s0140-6736(21)02314-x`, PMCID `PMC8803389`, OpenAlex `W4206861816`, cited 898 times in the catalog). The canonical source anchor is the JATS XML full text (`pmc_pmc8803389`, SHA-256 `eac10f5cbcb4851af82860cdb2f9342169db7335bd7e7bd4de96cbe57899f05d`). Because this is a Commission report synthesizing international health-system data and policy rather than a clinical trial, no trial registry record applies.

## Audited Claims & Verbatim Quotes

Three explicit count-and-percentage pairs reported in the Commission text were anchored verbatim: (1) Panel 10 acute hospital mortality among critically ill patients with >80% predicted mortality (`"overall acute hospital mortality for these patients was 89·5% (80 593 of 90 047)"`, in `cesec390`); (2) Section 6 end-of-life care mentions in English health and wellbeing board strategies (`"identified 150 strategies, and end-of-life care was mentioned in only 78 (52%)"`, in `cesec130`); and (3) end-of-life care prioritisation in those same 150 strategies (`"and prioritised in only six (4%)."`, in `cesec130`).

## Deterministic Forensic Verification

1. `chk-panel10-icu-mortality` (`contingency`): `80 593` deaths and `9454` survivors sum to `90 047`, and `80 593 / 90 047 = 89.5010%`, matching the printed `89.5%` at one decimal place (`REPRODUCED_CLEAN`).
2. `chk-hwb-eol-mention` (`contingency`): `78` mentioning strategies and `72` non-mentioning strategies sum to `150`, and `78 / 150 = 52.000%`, matching `52%` (`REPRODUCED_CLEAN`).
3. `chk-hwb-eol-priority` (`contingency`): `6` prioritising strategies and `144` non-prioritising strategies sum to `150`, and `6 / 150 = 4.000%`, matching `4%` (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `80 593 of 90 047`, any numerator from `80 548` to `80 637` rounds to `89.5%`, and `80 593` sits within `0.001` percentage points of `89.500%`. For the 150 English strategy documents, both `78/150 = 52%` and `6/150 = 4%` are exact terminating decimals. Beyond the three kernel-verified count-percentage pairs, we also verified the arithmetic consistency of Table 2 (`Place of death` and `Health expenditures in last 30 days of life as % of health expenditures in last 180 days of life`): across all 14 countries with complete place-of-death columns, category percentages sum to `99.9%-100.1%`, and across all six countries with expenditure means (`Belgium 6206/17 022 = 36.46% -> 36%`; `Canada 10 843/23 333 = 46.47% -> 46%`; `Germany 3326/10 033 = 33.15% -> 33%`; `Netherlands 4766/18 414 = 25.88% -> 26%`; `Norway 3646/11 640 = 31.32% -> 31%`; `UK [England] 6934/22 005 = 31.51% -> 32%`), every printed percentage matches standard rounding of the 30-day to 180-day mean ratio.

## Falsification Checks & Alternative Explanations

In Section 6, `152` boards yielded `150` strategies (`2` boards had no identified strategy), and the paper uses `150` rather than `152` as the denominator for `78 (52%)` and `6 (4%)` (`78/152 = 51.3%`, `6/152 = 3.9%`), confirming that the authors consistently used the `150` strategy documents as the stated denominator. In Section 14 (`"over 1600 institutions ... of the 2000 palliative care services in India, 80% are in Kerala"`), `"over 1600"` is explicitly approximate (`1600/2000 = 80%`) and was therefore not treated as an exact count check.

## Limitations & Scope of Verdict

This audit verified internal arithmetic consistency of the explicit count-percentage pairs and Table 2 summaries printed in the Commission report. As a Commission synthesis, primary datasets from the cited underlying studies were not independently re-analyzed. Within the scope of verifiable quantitative claims printed in the text and tables, all checked figures reproduced cleanly.
